/* Quipo — biblioteca de execução.
 *
 * É ligada a todo programa gerado pelo compilador. Faz a entrada e a saída
 * (mostre, exiba, pegue_*, acabou), as reduções sobre fileiras e as
 * verificações do Ada que são mais simples de escrever em C. Toda função
 * que pode parar o programa recebe a linha do código-fonte.
 *
 * Os símbolos começam com qp_ para não colidir com as receitas do usuário,
 * que na IR começam com qr_.
 */
#include <limits.h>
#include <math.h>
#include <pthread.h>
#include <signal.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/resource.h>
#include <unistd.h>

/* ------------------------------------------------------------ erros */

static void qp_para(int linha, const char *fmt, const char *a, const char *b,
                    const char *c, const char *d) {
    fflush(stdout);
    fprintf(stderr, "Erro de execução na linha %d: ", linha);
    fprintf(stderr, fmt, a, b, c, d);
    fputc('\n', stderr);
    exit(1);
}

/* real com o menor número de casas que o representa, com pelo menos uma */
static void real_curto(char *buf, size_t n, double x) {
    for (int p = 1; p <= 17; p++) {
        snprintf(buf, n, "%.*f", p, x);
        if (strtod(buf, NULL) == x) return;
    }
    snprintf(buf, n, "%.17g", x);
}

void qp_erro(int linha, const char *msg) { qp_para(linha, "%s", msg, 0, 0, 0); }
void qp_erro_estouro(int linha) { qp_erro(linha, "estouro de inteiro"); }
void qp_erro_divisao(int linha) { qp_erro(linha, "divisão por zero"); }

void qp_erro_exige(int linha, const char *receita) {
    qp_para(linha, "exigência de '%s' não atendida", receita, 0, 0, 0);
}
void qp_erro_garante(int linha, const char *receita) {
    qp_para(linha, "garantia de '%s' não atendida", receita, 0, 0, 0);
}
void qp_erro_sem_devolva(int linha, const char *receita) {
    qp_para(linha, "receita '%s' terminou sem devolva", receita, 0, 0, 0);
}

/* ------------------------------------------------------------ faixas */

int32_t qp_confere_inteiro(int32_t v, int32_t lo, int32_t hi, const char *tipo, int linha) {
    if (v < lo || v > hi) {
        char a[16], b[16], c[16];
        snprintf(a, sizeof a, "%d", v);
        snprintf(b, sizeof b, "%d", lo);
        snprintf(c, sizeof c, "%d", hi);
        qp_para(linha, "valor %s fora da faixa %s até %s do tipo '%s'", a, b, c, tipo);
    }
    return v;
}

double qp_confere_real(double v, double lo, double hi, const char *tipo, int linha) {
    if (!(v >= lo && v <= hi)) {
        char a[64], b[64], c[64];
        real_curto(a, sizeof a, v);
        real_curto(b, sizeof b, lo);
        real_curto(c, sizeof c, hi);
        qp_para(linha, "valor %s fora da faixa %s até %s do tipo '%s'", a, b, c, tipo);
    }
    return v;
}

/* devolve a posição (a partir de 0) do índice i numa fileira lo até hi */
int32_t qp_indice(int32_t i, int32_t lo, int32_t hi, const char *nome, int linha) {
    if (i < lo || i > hi) {
        char a[16], b[16], c[16];
        snprintf(a, sizeof a, "%d", i);
        snprintf(b, sizeof b, "%d", lo);
        snprintf(c, sizeof c, "%d", hi);
        qp_para(linha, "índice %s fora da faixa %s até %s da fileira '%s'", a, b, c, nome);
    }
    return i - lo;
}

/* fatia a até b de uma fileira lo até hi (b = a - 1 é a fatia vazia) */
void qp_confere_fatia(int32_t a, int32_t b, int32_t lo, int32_t hi, const char *nome, int linha) {
    int ok;
    if ((int64_t)b >= a) ok = a >= lo && b <= hi;
    else if ((int64_t)b == (int64_t)a - 1) ok = a >= lo && (int64_t)a <= (int64_t)hi + 1;
    else ok = 0;
    if (!ok) {
        char x[48], y[48];
        snprintf(x, sizeof x, "%d até %d", a, b);
        snprintf(y, sizeof y, "%d até %d", lo, hi);
        qp_para(linha, "fatia %s fora da faixa %s da fileira '%s'", x, y, nome, 0);
    }
}

/* ------------------------------------------------------------ aritmética */

int32_t qp_quociente(int32_t a, int32_t b, int linha) {
    if (b == 0) qp_erro_divisao(linha);
    if (b == -1) {
        if (a == INT32_MIN) qp_erro_estouro(linha);
        return -a;
    }
    return a / b;
}

int32_t qp_resto(int32_t a, int32_t b, int linha) {
    if (b == 0) qp_erro_divisao(linha);
    if (b == -1) return 0;
    return a % b;
}

int32_t qp_potencia_inteiro(int32_t base, int32_t exp, int linha) {
    if (exp < 0) qp_erro(linha, "expoente inteiro negativo");
    int64_t r = 1;
    for (int32_t i = 0; i < exp; i++) {
        r *= base;
        if (r > INT32_MAX || r < INT32_MIN) qp_erro_estouro(linha);
        if (r == 0 || r == 1) break;          /* 0 e 1 não mudam mais */
        if (r == -1) {                        /* alterna entre -1 e 1 */
            if ((exp - i - 1) % 2 == 1) r = 1;
            break;
        }
    }
    return (int32_t)r;
}

double qp_potencia_real(double base, double exp, int linha) {
    if (base < 0 && exp != floor(exp)) qp_erro(linha, "potência real inválida");
    if (base == 0 && exp < 0) qp_erro_divisao(linha);
    return pow(base, exp);
}

double qp_raiz(double x, int linha) {
    if (x < 0) qp_erro(linha, "raiz de número negativo");
    return sqrt(x);
}

int32_t qp_absoluto(int32_t x, int linha) {
    if (x == INT32_MIN) qp_erro_estouro(linha);
    return x < 0 ? -x : x;
}

static int32_t real_para_inteiro(double x, int linha) {
    if (!(x > -2147483649.0 && x < 2147483648.0)) qp_erro_estouro(linha);
    return (int32_t)x;
}

int32_t qp_inteiro_de(double x, int linha) { return real_para_inteiro(trunc(x), linha); }
int32_t qp_arredonde(double x, int linha) { return real_para_inteiro(round(x), linha); }

/* número de caracteres (não de bytes) de um texto UTF-8 */
int32_t qp_tamanho_texto(const char *s) {
    int32_t n = 0;
    for (; *s; s++)
        if (((unsigned char)*s & 0xC0) != 0x80) n++;
    return n;
}

int32_t qp_compara_texto(const char *a, const char *b) { return strcmp(a, b); }

/* ------------------------------------------------------------ reduções */

static void vazia(int32_t n, const char *nativa, int linha) {
    if (n <= 0) qp_para(linha, "fileira vazia em '%s'", nativa, 0, 0, 0);
}

int32_t qp_soma_inteiro(const int32_t *v, int32_t n, int linha) {
    int64_t s = 0;
    for (int32_t i = 0; i < n; i++) {
        s += v[i];
        if (s > INT32_MAX || s < INT32_MIN) qp_erro_estouro(linha);
    }
    return (int32_t)s;
}

int32_t qp_produto_inteiro(const int32_t *v, int32_t n, int linha) {
    int64_t p = 1;
    for (int32_t i = 0; i < n; i++) {
        p *= v[i];
        if (p > INT32_MAX || p < INT32_MIN) qp_erro_estouro(linha);
    }
    return (int32_t)p;
}

int32_t qp_maior_inteiro(const int32_t *v, int32_t n, int linha) {
    vazia(n, "maior_de", linha);
    int32_t m = v[0];
    for (int32_t i = 1; i < n; i++) if (v[i] > m) m = v[i];
    return m;
}

int32_t qp_menor_inteiro(const int32_t *v, int32_t n, int linha) {
    vazia(n, "menor_de", linha);
    int32_t m = v[0];
    for (int32_t i = 1; i < n; i++) if (v[i] < m) m = v[i];
    return m;
}

double qp_media_inteiro(const int32_t *v, int32_t n, int linha) {
    vazia(n, "media_de", linha);
    int64_t s = 0;
    for (int32_t i = 0; i < n; i++) s += v[i];
    return (double)s / n;
}

double qp_soma_real(const double *v, int32_t n, int linha) {
    (void)linha;
    double s = 0;
    for (int32_t i = 0; i < n; i++) s += v[i];
    return s;
}

double qp_produto_real(const double *v, int32_t n, int linha) {
    (void)linha;
    double p = 1;
    for (int32_t i = 0; i < n; i++) p *= v[i];
    return p;
}

double qp_maior_real(const double *v, int32_t n, int linha) {
    vazia(n, "maior_de", linha);
    double m = v[0];
    for (int32_t i = 1; i < n; i++) if (v[i] > m) m = v[i];
    return m;
}

double qp_menor_real(const double *v, int32_t n, int linha) {
    vazia(n, "menor_de", linha);
    double m = v[0];
    for (int32_t i = 1; i < n; i++) if (v[i] < m) m = v[i];
    return m;
}

double qp_media_real(const double *v, int32_t n, int linha) {
    vazia(n, "media_de", linha);
    double s = 0;
    for (int32_t i = 0; i < n; i++) s += v[i];
    return s / n;
}

/* ------------------------------------------------------------ saída */

void qp_mostra_inteiro(int32_t x) { printf("%d", x); }
void qp_mostra_real(double x, int32_t casas) { printf("%.*f", casas, x); }
void qp_mostra_texto(const char *s) { fputs(s, stdout); }
void qp_mostra_logico(int8_t b) { fputs(b ? "verdade" : "mentira", stdout); }
void qp_nova_linha(void) { putchar('\n'); }

/* ------------------------------------------------------------ entrada */

static int espaco(int c) { return c == ' ' || c == '\t' || c == '\n' || c == '\r' || c == '\f' || c == '\v'; }

static int pula_espacos(void) {
    int c;
    while ((c = getchar()) != EOF && espaco(c)) {}
    return c;
}

int8_t qp_acabou(void) {
    int c = pula_espacos();
    if (c == EOF) return 1;
    ungetc(c, stdin);
    return 0;
}

/* lê uma palavra inteira; guarda até max-1 bytes sem partir um caractere UTF-8 */
static void le_palavra(char *buf, size_t max, int linha) {
    int c = pula_espacos();
    if (c == EOF) qp_erro(linha, "entrada acabou");
    size_t n = 0;
    int cheio = 0;
    while (c != EOF && !espaco(c)) {
        if (!cheio) {
            if (n + 1 < max) buf[n++] = (char)c;
            else {
                cheio = 1;
                while (n > 0 && ((unsigned char)buf[n - 1] & 0xC0) == 0x80) n--;  /* continuação */
                if (n > 0 && ((unsigned char)buf[n - 1] & 0xC0) == 0xC0) n--;     /* início incompleto */
            }
        }
        c = getchar();
    }
    buf[n] = '\0';
}

int32_t qp_pegue_inteiro(int linha) {
    char buf[256];
    le_palavra(buf, sizeof buf, linha);
    const char *p = buf;
    if (*p == '-') p++;
    if (!*p) qp_erro(linha, "entrada inválida: esperado um inteiro");
    for (const char *q = p; *q; q++)
        if (*q < '0' || *q > '9') qp_erro(linha, "entrada inválida: esperado um inteiro");
    if (strlen(p) > 11) qp_erro(linha, "entrada inválida: esperado um inteiro");
    long long v = strtoll(buf, NULL, 10);
    if (v < INT32_MIN || v > INT32_MAX) qp_erro(linha, "entrada inválida: esperado um inteiro");
    return (int32_t)v;
}

double qp_pegue_real(int linha) {
    char buf[256];
    le_palavra(buf, sizeof buf, linha);
    const char *p = buf;
    if (*p == '-') p++;
    int dig = 0;
    while (*p >= '0' && *p <= '9') { p++; dig++; }
    int ok = dig > 0;
    if (ok && *p == '.') {
        p++;
        int dec = 0;
        while (*p >= '0' && *p <= '9') { p++; dec++; }
        ok = dec > 0;
    }
    if (!ok || *p) qp_erro(linha, "entrada inválida: esperado um real");
    return strtod(buf, NULL);
}

char *qp_pegue_texto(int linha) {
    char buf[256];
    le_palavra(buf, sizeof buf, linha);
    char *s = malloc(strlen(buf) + 1);
    if (!s) qp_erro(linha, "memória esgotada");
    strcpy(s, buf);
    return s;
}

/* ------------------------------------------------------------ memória */

/* espaço de uma variável local grande (fileira), que não cabe na pilha;
 * a receita o libera com free antes de cada ret */
void *qp_aloca(int64_t bytes) {
    void *p = malloc((size_t)bytes);
    if (!p) qp_erro(0, "memória esgotada");
    return p;
}

/* ------------------------------------------------------------ pilha esgotada */

/* Recursão sem fim esgota a pilha. Em vez de "falha de segmentação", o programa
 * para com uma mensagem, como o Storage_Error do Ada.
 *
 * 1. Toda receita, ao começar, chama qp_confere_pilha (a chamada está na IR).
 *    Quando falta menos de FOLGA_PILHA para o fim da pilha, o programa para pelo
 *    caminho normal: esvazia a saída padrão, escreve a mensagem e sai com 1.
 * 2. Reserva: se mesmo assim a pilha estourar (SIGSEGV/SIGBUS dentro da pilha),
 *    um tratador de sinal escreve a mesma mensagem. Dentro de um tratador só se
 *    usam funções seguras para sinais (write e _exit; nada de printf ou fflush). */
#define MSG_PILHA "Erro de execução: pilha esgotada (recursão sem fim ou profunda demais)\n"
#define FOLGA_PILHA (1024 * 1024)

static char *topo_pilha, *fundo_pilha;     /* a pilha cresce do topo para o fundo */
static char *limite_pilha;                 /* fundo + folga; NULL = não conferir */

void qp_confere_pilha(void) {
    char aqui;
    if (limite_pilha && &aqui < limite_pilha) {
        fflush(stdout);
        fputs(MSG_PILHA, stderr);
        exit(1);
    }
}

static char pilha_reserva[65536];          /* pilha própria do tratador (sigaltstack) */

static void pilha_esgotada(int sinal, siginfo_t *info, void *contexto) {
    (void)contexto;
    char *onde = (char *)info->si_addr;
    if (fundo_pilha && onde >= fundo_pilha - FOLGA_PILHA && onde < topo_pilha) {
        if (write(2, MSG_PILHA, sizeof MSG_PILHA - 1) < 0) {}
        _exit(1);
    }
    signal(sinal, SIG_DFL);                /* outra falha: o sistema a trata como sempre */
}

/* onde a pilha do programa começa e qual o seu tamanho */
static void mede_pilha(void) {
    size_t tamanho;
#ifdef __APPLE__
    topo_pilha = (char *)pthread_get_stackaddr_np(pthread_self());
    tamanho = pthread_get_stacksize_np(pthread_self());     /* 256 MB: -stack_size no clang */
#else
    char aqui;
    struct rlimit r;
    topo_pilha = &aqui;                    /* perto do topo (acima ficam só argv e ambiente) */
    tamanho = (getrlimit(RLIMIT_STACK, &r) == 0 && r.rlim_cur != RLIM_INFINITY) ? r.rlim_cur : 0;
#endif
    if (tamanho > 2 * FOLGA_PILHA) {
        fundo_pilha = topo_pilha - tamanho;
        limite_pilha = fundo_pilha + FOLGA_PILHA;
    }
}

__attribute__((constructor)) static void qp_inicia(void) {
    mede_pilha();
    stack_t ss;
    ss.ss_sp = pilha_reserva;
    ss.ss_size = sizeof pilha_reserva;
    ss.ss_flags = 0;
    if (sigaltstack(&ss, NULL) == 0) {
        struct sigaction sa;
        memset(&sa, 0, sizeof sa);
        sa.sa_sigaction = pilha_esgotada;
        sa.sa_flags = SA_ONSTACK | SA_SIGINFO;
        sigemptyset(&sa.sa_mask);
        sigaction(SIGSEGV, &sa, NULL);
        sigaction(SIGBUS, &sa, NULL);      /* no macOS, o estouro de pilha pode vir como SIGBUS */
    }
}

/* ------------------------------------------------------------ início e fim */

void qp_fim(void) { fflush(stdout); }
