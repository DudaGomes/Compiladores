# Cópia da parte 'ir' do llvmlite 0.50 (licença BSD, ver LICENSE), que é Python puro:
# monta o LLVM IR sem precisar instalar nada. Se o llvmlite completo estiver
# instalado com pip, ele é usado no lugar desta cópia.
from ._version import get_versions
__version__ = get_versions()['version']
del get_versions
ir_layer_typed_pointers_enabled = True
