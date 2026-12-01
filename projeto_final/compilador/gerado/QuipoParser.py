# Generated from gramatica/QuipoParser.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,64,449,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,2,19,7,19,2,20,
        7,20,2,21,7,21,2,22,7,22,2,23,7,23,2,24,7,24,2,25,7,25,2,26,7,26,
        2,27,7,27,2,28,7,28,2,29,7,29,2,30,7,30,2,31,7,31,2,32,7,32,2,33,
        7,33,2,34,7,34,2,35,7,35,2,36,7,36,2,37,7,37,2,38,7,38,2,39,7,39,
        2,40,7,40,1,0,5,0,84,8,0,10,0,12,0,87,9,0,1,0,1,0,4,0,91,8,0,11,
        0,12,0,92,1,0,5,0,96,8,0,10,0,12,0,99,9,0,3,0,101,8,0,1,0,5,0,104,
        8,0,10,0,12,0,107,9,0,1,0,1,0,1,1,1,1,1,1,1,1,3,1,115,8,1,1,2,1,
        2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,3,1,3,1,4,3,4,129,8,4,1,4,1,4,3,
        4,133,8,4,1,5,1,5,1,5,1,5,5,5,139,8,5,10,5,12,5,142,9,5,1,5,1,5,
        4,5,146,8,5,11,5,12,5,147,1,5,5,5,151,8,5,10,5,12,5,154,9,5,1,5,
        5,5,157,8,5,10,5,12,5,160,9,5,1,5,1,5,1,6,1,6,1,6,1,6,1,7,1,7,1,
        7,1,7,1,7,1,7,5,7,174,8,7,10,7,12,7,177,9,7,3,7,179,8,7,1,7,1,7,
        3,7,183,8,7,1,7,1,7,3,7,187,8,7,1,7,1,7,1,8,1,8,1,8,1,8,1,9,1,9,
        3,9,197,8,9,1,10,1,10,5,10,201,8,10,10,10,12,10,204,9,10,1,10,1,
        10,4,10,208,8,10,11,10,12,10,209,1,10,5,10,213,8,10,10,10,12,10,
        216,9,10,3,10,218,8,10,1,10,5,10,221,8,10,10,10,12,10,224,9,10,1,
        10,1,10,1,11,1,11,1,11,1,11,1,11,1,11,1,11,1,11,3,11,236,8,11,1,
        12,1,12,1,12,1,12,1,12,1,12,1,12,1,12,3,12,246,8,12,1,13,3,13,249,
        8,13,1,13,1,13,1,13,1,13,3,13,255,8,13,1,14,1,14,1,14,1,14,1,14,
        1,14,1,14,1,14,1,14,3,14,266,8,14,1,15,3,15,269,8,15,1,15,1,15,3,
        15,273,8,15,1,16,1,16,3,16,277,8,16,1,17,1,17,1,18,1,18,1,18,1,18,
        1,19,1,19,5,19,287,8,19,10,19,12,19,290,9,19,1,20,1,20,1,20,1,20,
        3,20,296,8,20,1,21,3,21,299,8,21,1,21,1,21,1,21,1,21,1,21,1,21,3,
        21,307,8,21,1,22,1,22,1,22,1,22,5,22,313,8,22,10,22,12,22,316,9,
        22,1,22,1,22,1,22,3,22,321,8,22,3,22,323,8,22,1,23,1,23,1,23,1,23,
        1,24,1,24,1,24,1,24,1,24,1,24,1,24,1,24,3,24,337,8,24,1,24,3,24,
        340,8,24,1,24,1,24,1,25,1,25,1,26,1,26,3,26,348,8,26,1,27,1,27,1,
        27,1,27,1,27,5,27,355,8,27,10,27,12,27,358,9,27,3,27,360,8,27,1,
        27,1,27,1,28,1,28,1,28,1,28,3,28,368,8,28,1,29,1,29,1,30,1,30,1,
        30,5,30,375,8,30,10,30,12,30,378,9,30,1,31,1,31,1,31,5,31,383,8,
        31,10,31,12,31,386,9,31,1,32,1,32,1,32,3,32,391,8,32,1,33,1,33,1,
        33,3,33,396,8,33,1,34,1,34,1,34,3,34,401,8,34,1,35,1,35,1,35,5,35,
        406,8,35,10,35,12,35,409,9,35,1,36,1,36,1,36,5,36,414,8,36,10,36,
        12,36,417,9,36,1,37,1,37,1,37,3,37,422,8,37,1,38,1,38,1,38,3,38,
        427,8,38,1,39,1,39,5,39,431,8,39,10,39,12,39,434,9,39,1,40,1,40,
        1,40,1,40,1,40,1,40,1,40,1,40,1,40,1,40,1,40,3,40,447,8,40,1,40,
        0,0,41,0,2,4,6,8,10,12,14,16,18,20,22,24,26,28,30,32,34,36,38,40,
        42,44,46,48,50,52,54,56,58,60,62,64,66,68,70,72,74,76,78,80,0,7,
        1,0,1,2,1,0,56,57,1,0,1,4,2,0,35,35,43,43,1,0,39,42,1,0,44,45,2,
        0,30,31,46,47,480,0,85,1,0,0,0,2,114,1,0,0,0,4,116,1,0,0,0,6,125,
        1,0,0,0,8,132,1,0,0,0,10,134,1,0,0,0,12,163,1,0,0,0,14,167,1,0,0,
        0,16,190,1,0,0,0,18,196,1,0,0,0,20,198,1,0,0,0,22,235,1,0,0,0,24,
        237,1,0,0,0,26,254,1,0,0,0,28,265,1,0,0,0,30,272,1,0,0,0,32,276,
        1,0,0,0,34,278,1,0,0,0,36,280,1,0,0,0,38,284,1,0,0,0,40,295,1,0,
        0,0,42,306,1,0,0,0,44,308,1,0,0,0,46,324,1,0,0,0,48,328,1,0,0,0,
        50,343,1,0,0,0,52,345,1,0,0,0,54,349,1,0,0,0,56,363,1,0,0,0,58,369,
        1,0,0,0,60,371,1,0,0,0,62,379,1,0,0,0,64,390,1,0,0,0,66,392,1,0,
        0,0,68,397,1,0,0,0,70,402,1,0,0,0,72,410,1,0,0,0,74,421,1,0,0,0,
        76,423,1,0,0,0,78,428,1,0,0,0,80,446,1,0,0,0,82,84,5,62,0,0,83,82,
        1,0,0,0,84,87,1,0,0,0,85,83,1,0,0,0,85,86,1,0,0,0,86,100,1,0,0,0,
        87,85,1,0,0,0,88,97,3,2,1,0,89,91,5,62,0,0,90,89,1,0,0,0,91,92,1,
        0,0,0,92,90,1,0,0,0,92,93,1,0,0,0,93,94,1,0,0,0,94,96,3,2,1,0,95,
        90,1,0,0,0,96,99,1,0,0,0,97,95,1,0,0,0,97,98,1,0,0,0,98,101,1,0,
        0,0,99,97,1,0,0,0,100,88,1,0,0,0,100,101,1,0,0,0,101,105,1,0,0,0,
        102,104,5,62,0,0,103,102,1,0,0,0,104,107,1,0,0,0,105,103,1,0,0,0,
        105,106,1,0,0,0,106,108,1,0,0,0,107,105,1,0,0,0,108,109,5,0,0,1,
        109,1,1,0,0,0,110,115,3,4,2,0,111,115,3,10,5,0,112,115,3,14,7,0,
        113,115,3,22,11,0,114,110,1,0,0,0,114,111,1,0,0,0,114,112,1,0,0,
        0,114,113,1,0,0,0,115,3,1,0,0,0,116,117,5,7,0,0,117,118,5,60,0,0,
        118,119,5,9,0,0,119,120,3,6,3,0,120,121,5,13,0,0,121,122,3,8,4,0,
        122,123,5,8,0,0,123,124,3,8,4,0,124,5,1,0,0,0,125,126,7,0,0,0,126,
        7,1,0,0,0,127,129,5,45,0,0,128,127,1,0,0,0,128,129,1,0,0,0,129,130,
        1,0,0,0,130,133,7,1,0,0,131,133,5,60,0,0,132,128,1,0,0,0,132,131,
        1,0,0,0,133,9,1,0,0,0,134,135,5,6,0,0,135,136,5,60,0,0,136,140,5,
        33,0,0,137,139,5,62,0,0,138,137,1,0,0,0,139,142,1,0,0,0,140,138,
        1,0,0,0,140,141,1,0,0,0,141,143,1,0,0,0,142,140,1,0,0,0,143,152,
        3,12,6,0,144,146,5,62,0,0,145,144,1,0,0,0,146,147,1,0,0,0,147,145,
        1,0,0,0,147,148,1,0,0,0,148,149,1,0,0,0,149,151,3,12,6,0,150,145,
        1,0,0,0,151,154,1,0,0,0,152,150,1,0,0,0,152,153,1,0,0,0,153,158,
        1,0,0,0,154,152,1,0,0,0,155,157,5,62,0,0,156,155,1,0,0,0,157,160,
        1,0,0,0,158,156,1,0,0,0,158,159,1,0,0,0,159,161,1,0,0,0,160,158,
        1,0,0,0,161,162,5,34,0,0,162,11,1,0,0,0,163,164,5,60,0,0,164,165,
        5,9,0,0,165,166,3,28,14,0,166,13,1,0,0,0,167,168,5,21,0,0,168,178,
        5,60,0,0,169,170,5,22,0,0,170,175,3,16,8,0,171,172,5,53,0,0,172,
        174,3,16,8,0,173,171,1,0,0,0,174,177,1,0,0,0,175,173,1,0,0,0,175,
        176,1,0,0,0,176,179,1,0,0,0,177,175,1,0,0,0,178,169,1,0,0,0,178,
        179,1,0,0,0,179,182,1,0,0,0,180,181,5,23,0,0,181,183,3,18,9,0,182,
        180,1,0,0,0,182,183,1,0,0,0,183,186,1,0,0,0,184,185,5,24,0,0,185,
        187,3,58,29,0,186,184,1,0,0,0,186,187,1,0,0,0,187,188,1,0,0,0,188,
        189,3,20,10,0,189,15,1,0,0,0,190,191,5,60,0,0,191,192,5,9,0,0,192,
        193,3,28,14,0,193,17,1,0,0,0,194,197,3,34,17,0,195,197,5,60,0,0,
        196,194,1,0,0,0,196,195,1,0,0,0,197,19,1,0,0,0,198,202,5,33,0,0,
        199,201,5,62,0,0,200,199,1,0,0,0,201,204,1,0,0,0,202,200,1,0,0,0,
        202,203,1,0,0,0,203,217,1,0,0,0,204,202,1,0,0,0,205,214,3,22,11,
        0,206,208,5,62,0,0,207,206,1,0,0,0,208,209,1,0,0,0,209,207,1,0,0,
        0,209,210,1,0,0,0,210,211,1,0,0,0,211,213,3,22,11,0,212,207,1,0,
        0,0,213,216,1,0,0,0,214,212,1,0,0,0,214,215,1,0,0,0,215,218,1,0,
        0,0,216,214,1,0,0,0,217,205,1,0,0,0,217,218,1,0,0,0,218,222,1,0,
        0,0,219,221,5,62,0,0,220,219,1,0,0,0,221,224,1,0,0,0,222,220,1,0,
        0,0,222,223,1,0,0,0,223,225,1,0,0,0,224,222,1,0,0,0,225,226,5,34,
        0,0,226,21,1,0,0,0,227,236,3,24,12,0,228,236,3,36,18,0,229,236,3,
        54,27,0,230,236,3,44,22,0,231,236,3,46,23,0,232,236,3,48,24,0,233,
        236,3,50,25,0,234,236,3,52,26,0,235,227,1,0,0,0,235,228,1,0,0,0,
        235,229,1,0,0,0,235,230,1,0,0,0,235,231,1,0,0,0,235,232,1,0,0,0,
        235,233,1,0,0,0,235,234,1,0,0,0,236,23,1,0,0,0,237,238,5,60,0,0,
        238,239,5,9,0,0,239,245,3,28,14,0,240,241,5,10,0,0,241,246,3,58,
        29,0,242,243,5,11,0,0,243,244,5,12,0,0,244,246,3,26,13,0,245,240,
        1,0,0,0,245,242,1,0,0,0,245,246,1,0,0,0,246,25,1,0,0,0,247,249,5,
        45,0,0,248,247,1,0,0,0,248,249,1,0,0,0,249,250,1,0,0,0,250,255,7,
        1,0,0,251,255,5,58,0,0,252,255,5,28,0,0,253,255,5,29,0,0,254,248,
        1,0,0,0,254,251,1,0,0,0,254,252,1,0,0,0,254,253,1,0,0,0,255,27,1,
        0,0,0,256,266,3,34,17,0,257,258,5,5,0,0,258,259,3,30,15,0,259,260,
        5,8,0,0,260,261,3,30,15,0,261,262,5,13,0,0,262,263,3,32,16,0,263,
        266,1,0,0,0,264,266,5,60,0,0,265,256,1,0,0,0,265,257,1,0,0,0,265,
        264,1,0,0,0,266,29,1,0,0,0,267,269,5,45,0,0,268,267,1,0,0,0,268,
        269,1,0,0,0,269,270,1,0,0,0,270,273,5,57,0,0,271,273,5,60,0,0,272,
        268,1,0,0,0,272,271,1,0,0,0,273,31,1,0,0,0,274,277,3,34,17,0,275,
        277,5,60,0,0,276,274,1,0,0,0,276,275,1,0,0,0,277,33,1,0,0,0,278,
        279,7,2,0,0,279,35,1,0,0,0,280,281,3,38,19,0,281,282,5,14,0,0,282,
        283,3,58,29,0,283,37,1,0,0,0,284,288,5,60,0,0,285,287,3,40,20,0,
        286,285,1,0,0,0,287,290,1,0,0,0,288,286,1,0,0,0,288,289,1,0,0,0,
        289,39,1,0,0,0,290,288,1,0,0,0,291,292,5,54,0,0,292,296,3,42,21,
        0,293,294,5,55,0,0,294,296,5,60,0,0,295,291,1,0,0,0,295,293,1,0,
        0,0,296,41,1,0,0,0,297,299,5,45,0,0,298,297,1,0,0,0,298,299,1,0,
        0,0,299,300,1,0,0,0,300,307,5,57,0,0,301,307,5,60,0,0,302,303,5,
        51,0,0,303,304,3,58,29,0,304,305,5,52,0,0,305,307,1,0,0,0,306,298,
        1,0,0,0,306,301,1,0,0,0,306,302,1,0,0,0,307,43,1,0,0,0,308,309,5,
        15,0,0,309,310,3,58,29,0,310,322,3,20,10,0,311,313,5,62,0,0,312,
        311,1,0,0,0,313,316,1,0,0,0,314,312,1,0,0,0,314,315,1,0,0,0,315,
        317,1,0,0,0,316,314,1,0,0,0,317,320,5,16,0,0,318,321,3,44,22,0,319,
        321,3,20,10,0,320,318,1,0,0,0,320,319,1,0,0,0,321,323,1,0,0,0,322,
        314,1,0,0,0,322,323,1,0,0,0,323,45,1,0,0,0,324,325,5,17,0,0,325,
        326,3,58,29,0,326,327,3,20,10,0,327,47,1,0,0,0,328,329,5,18,0,0,
        329,330,5,60,0,0,330,331,5,12,0,0,331,332,3,58,29,0,332,333,5,8,
        0,0,333,339,3,58,29,0,334,336,5,19,0,0,335,337,5,45,0,0,336,335,
        1,0,0,0,336,337,1,0,0,0,337,338,1,0,0,0,338,340,5,57,0,0,339,334,
        1,0,0,0,339,340,1,0,0,0,340,341,1,0,0,0,341,342,3,20,10,0,342,49,
        1,0,0,0,343,344,5,20,0,0,344,51,1,0,0,0,345,347,5,25,0,0,346,348,
        3,58,29,0,347,346,1,0,0,0,347,348,1,0,0,0,348,53,1,0,0,0,349,350,
        5,60,0,0,350,359,5,49,0,0,351,356,3,56,28,0,352,353,5,53,0,0,353,
        355,3,56,28,0,354,352,1,0,0,0,355,358,1,0,0,0,356,354,1,0,0,0,356,
        357,1,0,0,0,357,360,1,0,0,0,358,356,1,0,0,0,359,351,1,0,0,0,359,
        360,1,0,0,0,360,361,1,0,0,0,361,362,5,50,0,0,362,55,1,0,0,0,363,
        367,3,58,29,0,364,365,5,26,0,0,365,366,5,57,0,0,366,368,5,27,0,0,
        367,364,1,0,0,0,367,368,1,0,0,0,368,57,1,0,0,0,369,370,3,60,30,0,
        370,59,1,0,0,0,371,376,3,62,31,0,372,373,5,38,0,0,373,375,3,62,31,
        0,374,372,1,0,0,0,375,378,1,0,0,0,376,374,1,0,0,0,376,377,1,0,0,
        0,377,61,1,0,0,0,378,376,1,0,0,0,379,384,3,64,32,0,380,381,5,37,
        0,0,381,383,3,64,32,0,382,380,1,0,0,0,383,386,1,0,0,0,384,382,1,
        0,0,0,384,385,1,0,0,0,385,63,1,0,0,0,386,384,1,0,0,0,387,388,5,36,
        0,0,388,391,3,64,32,0,389,391,3,66,33,0,390,387,1,0,0,0,390,389,
        1,0,0,0,391,65,1,0,0,0,392,395,3,68,34,0,393,394,7,3,0,0,394,396,
        3,68,34,0,395,393,1,0,0,0,395,396,1,0,0,0,396,67,1,0,0,0,397,400,
        3,70,35,0,398,399,7,4,0,0,399,401,3,70,35,0,400,398,1,0,0,0,400,
        401,1,0,0,0,401,69,1,0,0,0,402,407,3,72,36,0,403,404,7,5,0,0,404,
        406,3,72,36,0,405,403,1,0,0,0,406,409,1,0,0,0,407,405,1,0,0,0,407,
        408,1,0,0,0,408,71,1,0,0,0,409,407,1,0,0,0,410,415,3,74,37,0,411,
        412,7,6,0,0,412,414,3,74,37,0,413,411,1,0,0,0,414,417,1,0,0,0,415,
        413,1,0,0,0,415,416,1,0,0,0,416,73,1,0,0,0,417,415,1,0,0,0,418,419,
        5,45,0,0,419,422,3,74,37,0,420,422,3,76,38,0,421,418,1,0,0,0,421,
        420,1,0,0,0,422,75,1,0,0,0,423,426,3,78,39,0,424,425,5,48,0,0,425,
        427,3,74,37,0,426,424,1,0,0,0,426,427,1,0,0,0,427,77,1,0,0,0,428,
        432,3,80,40,0,429,431,3,40,20,0,430,429,1,0,0,0,431,434,1,0,0,0,
        432,430,1,0,0,0,432,433,1,0,0,0,433,79,1,0,0,0,434,432,1,0,0,0,435,
        447,5,57,0,0,436,447,5,56,0,0,437,447,5,58,0,0,438,447,5,28,0,0,
        439,447,5,29,0,0,440,447,3,54,27,0,441,447,5,60,0,0,442,443,5,51,
        0,0,443,444,3,58,29,0,444,445,5,52,0,0,445,447,1,0,0,0,446,435,1,
        0,0,0,446,436,1,0,0,0,446,437,1,0,0,0,446,438,1,0,0,0,446,439,1,
        0,0,0,446,440,1,0,0,0,446,441,1,0,0,0,446,442,1,0,0,0,447,81,1,0,
        0,0,54,85,92,97,100,105,114,128,132,140,147,152,158,175,178,182,
        186,196,202,209,214,217,222,235,245,248,254,265,268,272,276,288,
        295,298,306,314,320,322,336,339,347,356,359,367,376,384,390,395,
        400,407,415,421,426,432,446
    ]

class QuipoParser ( Parser ):

    grammarFileName = "QuipoParser.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'inteiro'", "'real'", "'texto'", "<INVALID>", 
                     "'fileira'", "'ficha'", "'tipo'", "<INVALID>", "<INVALID>", 
                     "'vale'", "'fixo'", "'em'", "'de'", "'recebe'", "'quando'", 
                     "<INVALID>", "'durante'", "'conte'", "'pulando'", "'basta'", 
                     "'receita'", "'usa'", "<INVALID>", "'exige'", "'devolva'", 
                     "'com'", "<INVALID>", "'verdade'", "'mentira'", "'quociente'", 
                     "'resto'", "<INVALID>", "'<<'", "'>>'", "'~='", "<INVALID>", 
                     "'.e.'", "'.ou.'", "'<='", "'>='", "'<'", "'>'", "'='", 
                     "'+'", "'-'", "'*'", "'/'", "'^'", "'['", "']'", "'('", 
                     "')'", "','", "'@'", "':'", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "'\\n'" ]

    symbolicNames = [ "<INVALID>", "T_INTEIRO", "T_REAL", "T_TEXTO", "T_LOGICO", 
                      "FILEIRA", "FICHA", "TIPO", "ATE", "EH", "VALE", "FIXO", 
                      "EM", "DE", "RECEBE", "QUANDO", "CONTRARIO", "DURANTE", 
                      "CONTE", "PULANDO", "BASTA", "RECEITA", "USA", "DA", 
                      "EXIGE", "DEVOLVA", "COM", "CASAS", "VERDADE", "MENTIRA", 
                      "QUOCIENTE", "RESTO", "HABITO", "ABRE", "FECHA", "DIF", 
                      "NAO", "E_LOG", "OU_LOG", "MENORIG", "MAIORIG", "MENOR", 
                      "MAIOR", "IGUAL", "MAIS", "MENOS", "VEZES", "BARRA", 
                      "POT", "ACOL", "FCOL", "APAR", "FPAR", "VIRG", "ARROBA", 
                      "DOISP", "REAL_LIT", "INT_LIT", "TEXTO_LIT", "TEXTO_ABERTO", 
                      "ID", "COMENTARIO", "NL", "ESPACO", "ERRO" ]

    RULE_programa = 0
    RULE_item = 1
    RULE_declTipo = 2
    RULE_tipoNumerico = 3
    RULE_limiteNum = 4
    RULE_declFicha = 5
    RULE_campo = 6
    RULE_declReceita = 7
    RULE_param = 8
    RULE_tipoRetorno = 9
    RULE_bloco = 10
    RULE_sentenca = 11
    RULE_declaracao = 12
    RULE_literal = 13
    RULE_tipo = 14
    RULE_limite = 15
    RULE_tipoElem = 16
    RULE_tipoBasico = 17
    RULE_atribuicao = 18
    RULE_alvo = 19
    RULE_seletor = 20
    RULE_indice = 21
    RULE_condicional = 22
    RULE_durante = 23
    RULE_conte = 24
    RULE_interrupcao = 25
    RULE_retorno = 26
    RULE_chamada = 27
    RULE_argumento = 28
    RULE_expr = 29
    RULE_ou = 30
    RULE_e = 31
    RULE_nao = 32
    RULE_igualdade = 33
    RULE_relacional = 34
    RULE_aditiva = 35
    RULE_mult = 36
    RULE_unaria = 37
    RULE_potencia = 38
    RULE_posfixa = 39
    RULE_primaria = 40

    ruleNames =  [ "programa", "item", "declTipo", "tipoNumerico", "limiteNum", 
                   "declFicha", "campo", "declReceita", "param", "tipoRetorno", 
                   "bloco", "sentenca", "declaracao", "literal", "tipo", 
                   "limite", "tipoElem", "tipoBasico", "atribuicao", "alvo", 
                   "seletor", "indice", "condicional", "durante", "conte", 
                   "interrupcao", "retorno", "chamada", "argumento", "expr", 
                   "ou", "e", "nao", "igualdade", "relacional", "aditiva", 
                   "mult", "unaria", "potencia", "posfixa", "primaria" ]

    EOF = Token.EOF
    T_INTEIRO=1
    T_REAL=2
    T_TEXTO=3
    T_LOGICO=4
    FILEIRA=5
    FICHA=6
    TIPO=7
    ATE=8
    EH=9
    VALE=10
    FIXO=11
    EM=12
    DE=13
    RECEBE=14
    QUANDO=15
    CONTRARIO=16
    DURANTE=17
    CONTE=18
    PULANDO=19
    BASTA=20
    RECEITA=21
    USA=22
    DA=23
    EXIGE=24
    DEVOLVA=25
    COM=26
    CASAS=27
    VERDADE=28
    MENTIRA=29
    QUOCIENTE=30
    RESTO=31
    HABITO=32
    ABRE=33
    FECHA=34
    DIF=35
    NAO=36
    E_LOG=37
    OU_LOG=38
    MENORIG=39
    MAIORIG=40
    MENOR=41
    MAIOR=42
    IGUAL=43
    MAIS=44
    MENOS=45
    VEZES=46
    BARRA=47
    POT=48
    ACOL=49
    FCOL=50
    APAR=51
    FPAR=52
    VIRG=53
    ARROBA=54
    DOISP=55
    REAL_LIT=56
    INT_LIT=57
    TEXTO_LIT=58
    TEXTO_ABERTO=59
    ID=60
    COMENTARIO=61
    NL=62
    ESPACO=63
    ERRO=64

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EOF(self):
            return self.getToken(QuipoParser.EOF, 0)

        def NL(self, i:int=None):
            if i is None:
                return self.getTokens(QuipoParser.NL)
            else:
                return self.getToken(QuipoParser.NL, i)

        def item(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuipoParser.ItemContext)
            else:
                return self.getTypedRuleContext(QuipoParser.ItemContext,i)


        def getRuleIndex(self):
            return QuipoParser.RULE_programa

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrograma" ):
                return visitor.visitPrograma(self)
            else:
                return visitor.visitChildren(self)




    def programa(self):

        localctx = QuipoParser.ProgramaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_programa)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 85
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,0,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 82
                    self.match(QuipoParser.NL) 
                self.state = 87
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,0,self._ctx)

            self.state = 100
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 1152921504643973312) != 0):
                self.state = 88
                self.item()
                self.state = 97
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,2,self._ctx)
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt==1:
                        self.state = 90 
                        self._errHandler.sync(self)
                        _la = self._input.LA(1)
                        while True:
                            self.state = 89
                            self.match(QuipoParser.NL)
                            self.state = 92 
                            self._errHandler.sync(self)
                            _la = self._input.LA(1)
                            if not (_la==62):
                                break

                        self.state = 94
                        self.item() 
                    self.state = 99
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,2,self._ctx)



            self.state = 105
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==62:
                self.state = 102
                self.match(QuipoParser.NL)
                self.state = 107
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 108
            self.match(QuipoParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ItemContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def declTipo(self):
            return self.getTypedRuleContext(QuipoParser.DeclTipoContext,0)


        def declFicha(self):
            return self.getTypedRuleContext(QuipoParser.DeclFichaContext,0)


        def declReceita(self):
            return self.getTypedRuleContext(QuipoParser.DeclReceitaContext,0)


        def sentenca(self):
            return self.getTypedRuleContext(QuipoParser.SentencaContext,0)


        def getRuleIndex(self):
            return QuipoParser.RULE_item

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitItem" ):
                return visitor.visitItem(self)
            else:
                return visitor.visitChildren(self)




    def item(self):

        localctx = QuipoParser.ItemContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_item)
        try:
            self.state = 114
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [7]:
                self.enterOuterAlt(localctx, 1)
                self.state = 110
                self.declTipo()
                pass
            elif token in [6]:
                self.enterOuterAlt(localctx, 2)
                self.state = 111
                self.declFicha()
                pass
            elif token in [21]:
                self.enterOuterAlt(localctx, 3)
                self.state = 112
                self.declReceita()
                pass
            elif token in [15, 17, 18, 20, 25, 60]:
                self.enterOuterAlt(localctx, 4)
                self.state = 113
                self.sentenca()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DeclTipoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def TIPO(self):
            return self.getToken(QuipoParser.TIPO, 0)

        def ID(self):
            return self.getToken(QuipoParser.ID, 0)

        def EH(self):
            return self.getToken(QuipoParser.EH, 0)

        def tipoNumerico(self):
            return self.getTypedRuleContext(QuipoParser.TipoNumericoContext,0)


        def DE(self):
            return self.getToken(QuipoParser.DE, 0)

        def limiteNum(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuipoParser.LimiteNumContext)
            else:
                return self.getTypedRuleContext(QuipoParser.LimiteNumContext,i)


        def ATE(self):
            return self.getToken(QuipoParser.ATE, 0)

        def getRuleIndex(self):
            return QuipoParser.RULE_declTipo

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDeclTipo" ):
                return visitor.visitDeclTipo(self)
            else:
                return visitor.visitChildren(self)




    def declTipo(self):

        localctx = QuipoParser.DeclTipoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_declTipo)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 116
            self.match(QuipoParser.TIPO)
            self.state = 117
            self.match(QuipoParser.ID)
            self.state = 118
            self.match(QuipoParser.EH)
            self.state = 119
            self.tipoNumerico()
            self.state = 120
            self.match(QuipoParser.DE)
            self.state = 121
            self.limiteNum()
            self.state = 122
            self.match(QuipoParser.ATE)
            self.state = 123
            self.limiteNum()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TipoNumericoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def T_INTEIRO(self):
            return self.getToken(QuipoParser.T_INTEIRO, 0)

        def T_REAL(self):
            return self.getToken(QuipoParser.T_REAL, 0)

        def getRuleIndex(self):
            return QuipoParser.RULE_tipoNumerico

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTipoNumerico" ):
                return visitor.visitTipoNumerico(self)
            else:
                return visitor.visitChildren(self)




    def tipoNumerico(self):

        localctx = QuipoParser.TipoNumericoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_tipoNumerico)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 125
            _la = self._input.LA(1)
            if not(_la==1 or _la==2):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LimiteNumContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def INT_LIT(self):
            return self.getToken(QuipoParser.INT_LIT, 0)

        def REAL_LIT(self):
            return self.getToken(QuipoParser.REAL_LIT, 0)

        def MENOS(self):
            return self.getToken(QuipoParser.MENOS, 0)

        def ID(self):
            return self.getToken(QuipoParser.ID, 0)

        def getRuleIndex(self):
            return QuipoParser.RULE_limiteNum

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLimiteNum" ):
                return visitor.visitLimiteNum(self)
            else:
                return visitor.visitChildren(self)




    def limiteNum(self):

        localctx = QuipoParser.LimiteNumContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_limiteNum)
        self._la = 0 # Token type
        try:
            self.state = 132
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [45, 56, 57]:
                self.enterOuterAlt(localctx, 1)
                self.state = 128
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==45:
                    self.state = 127
                    self.match(QuipoParser.MENOS)


                self.state = 130
                _la = self._input.LA(1)
                if not(_la==56 or _la==57):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                pass
            elif token in [60]:
                self.enterOuterAlt(localctx, 2)
                self.state = 131
                self.match(QuipoParser.ID)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DeclFichaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def FICHA(self):
            return self.getToken(QuipoParser.FICHA, 0)

        def ID(self):
            return self.getToken(QuipoParser.ID, 0)

        def ABRE(self):
            return self.getToken(QuipoParser.ABRE, 0)

        def campo(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuipoParser.CampoContext)
            else:
                return self.getTypedRuleContext(QuipoParser.CampoContext,i)


        def FECHA(self):
            return self.getToken(QuipoParser.FECHA, 0)

        def NL(self, i:int=None):
            if i is None:
                return self.getTokens(QuipoParser.NL)
            else:
                return self.getToken(QuipoParser.NL, i)

        def getRuleIndex(self):
            return QuipoParser.RULE_declFicha

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDeclFicha" ):
                return visitor.visitDeclFicha(self)
            else:
                return visitor.visitChildren(self)




    def declFicha(self):

        localctx = QuipoParser.DeclFichaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_declFicha)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 134
            self.match(QuipoParser.FICHA)
            self.state = 135
            self.match(QuipoParser.ID)
            self.state = 136
            self.match(QuipoParser.ABRE)
            self.state = 140
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==62:
                self.state = 137
                self.match(QuipoParser.NL)
                self.state = 142
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 143
            self.campo()
            self.state = 152
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,10,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 145 
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    while True:
                        self.state = 144
                        self.match(QuipoParser.NL)
                        self.state = 147 
                        self._errHandler.sync(self)
                        _la = self._input.LA(1)
                        if not (_la==62):
                            break

                    self.state = 149
                    self.campo() 
                self.state = 154
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,10,self._ctx)

            self.state = 158
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==62:
                self.state = 155
                self.match(QuipoParser.NL)
                self.state = 160
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 161
            self.match(QuipoParser.FECHA)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CampoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(QuipoParser.ID, 0)

        def EH(self):
            return self.getToken(QuipoParser.EH, 0)

        def tipo(self):
            return self.getTypedRuleContext(QuipoParser.TipoContext,0)


        def getRuleIndex(self):
            return QuipoParser.RULE_campo

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCampo" ):
                return visitor.visitCampo(self)
            else:
                return visitor.visitChildren(self)




    def campo(self):

        localctx = QuipoParser.CampoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_campo)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 163
            self.match(QuipoParser.ID)
            self.state = 164
            self.match(QuipoParser.EH)
            self.state = 165
            self.tipo()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DeclReceitaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def RECEITA(self):
            return self.getToken(QuipoParser.RECEITA, 0)

        def ID(self):
            return self.getToken(QuipoParser.ID, 0)

        def bloco(self):
            return self.getTypedRuleContext(QuipoParser.BlocoContext,0)


        def USA(self):
            return self.getToken(QuipoParser.USA, 0)

        def param(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuipoParser.ParamContext)
            else:
                return self.getTypedRuleContext(QuipoParser.ParamContext,i)


        def DA(self):
            return self.getToken(QuipoParser.DA, 0)

        def tipoRetorno(self):
            return self.getTypedRuleContext(QuipoParser.TipoRetornoContext,0)


        def EXIGE(self):
            return self.getToken(QuipoParser.EXIGE, 0)

        def expr(self):
            return self.getTypedRuleContext(QuipoParser.ExprContext,0)


        def VIRG(self, i:int=None):
            if i is None:
                return self.getTokens(QuipoParser.VIRG)
            else:
                return self.getToken(QuipoParser.VIRG, i)

        def getRuleIndex(self):
            return QuipoParser.RULE_declReceita

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDeclReceita" ):
                return visitor.visitDeclReceita(self)
            else:
                return visitor.visitChildren(self)




    def declReceita(self):

        localctx = QuipoParser.DeclReceitaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_declReceita)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 167
            self.match(QuipoParser.RECEITA)
            self.state = 168
            self.match(QuipoParser.ID)
            self.state = 178
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==22:
                self.state = 169
                self.match(QuipoParser.USA)
                self.state = 170
                self.param()
                self.state = 175
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==53:
                    self.state = 171
                    self.match(QuipoParser.VIRG)
                    self.state = 172
                    self.param()
                    self.state = 177
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)



            self.state = 182
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==23:
                self.state = 180
                self.match(QuipoParser.DA)
                self.state = 181
                self.tipoRetorno()


            self.state = 186
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==24:
                self.state = 184
                self.match(QuipoParser.EXIGE)
                self.state = 185
                self.expr()


            self.state = 188
            self.bloco()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ParamContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(QuipoParser.ID, 0)

        def EH(self):
            return self.getToken(QuipoParser.EH, 0)

        def tipo(self):
            return self.getTypedRuleContext(QuipoParser.TipoContext,0)


        def getRuleIndex(self):
            return QuipoParser.RULE_param

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParam" ):
                return visitor.visitParam(self)
            else:
                return visitor.visitChildren(self)




    def param(self):

        localctx = QuipoParser.ParamContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_param)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 190
            self.match(QuipoParser.ID)
            self.state = 191
            self.match(QuipoParser.EH)
            self.state = 192
            self.tipo()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TipoRetornoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def tipoBasico(self):
            return self.getTypedRuleContext(QuipoParser.TipoBasicoContext,0)


        def ID(self):
            return self.getToken(QuipoParser.ID, 0)

        def getRuleIndex(self):
            return QuipoParser.RULE_tipoRetorno

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTipoRetorno" ):
                return visitor.visitTipoRetorno(self)
            else:
                return visitor.visitChildren(self)




    def tipoRetorno(self):

        localctx = QuipoParser.TipoRetornoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_tipoRetorno)
        try:
            self.state = 196
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [1, 2, 3, 4]:
                self.enterOuterAlt(localctx, 1)
                self.state = 194
                self.tipoBasico()
                pass
            elif token in [60]:
                self.enterOuterAlt(localctx, 2)
                self.state = 195
                self.match(QuipoParser.ID)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BlocoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ABRE(self):
            return self.getToken(QuipoParser.ABRE, 0)

        def FECHA(self):
            return self.getToken(QuipoParser.FECHA, 0)

        def NL(self, i:int=None):
            if i is None:
                return self.getTokens(QuipoParser.NL)
            else:
                return self.getToken(QuipoParser.NL, i)

        def sentenca(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuipoParser.SentencaContext)
            else:
                return self.getTypedRuleContext(QuipoParser.SentencaContext,i)


        def getRuleIndex(self):
            return QuipoParser.RULE_bloco

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBloco" ):
                return visitor.visitBloco(self)
            else:
                return visitor.visitChildren(self)




    def bloco(self):

        localctx = QuipoParser.BlocoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_bloco)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 198
            self.match(QuipoParser.ABRE)
            self.state = 202
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,17,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 199
                    self.match(QuipoParser.NL) 
                self.state = 204
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,17,self._ctx)

            self.state = 217
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 1152921504641875968) != 0):
                self.state = 205
                self.sentenca()
                self.state = 214
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,19,self._ctx)
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt==1:
                        self.state = 207 
                        self._errHandler.sync(self)
                        _la = self._input.LA(1)
                        while True:
                            self.state = 206
                            self.match(QuipoParser.NL)
                            self.state = 209 
                            self._errHandler.sync(self)
                            _la = self._input.LA(1)
                            if not (_la==62):
                                break

                        self.state = 211
                        self.sentenca() 
                    self.state = 216
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,19,self._ctx)



            self.state = 222
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==62:
                self.state = 219
                self.match(QuipoParser.NL)
                self.state = 224
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 225
            self.match(QuipoParser.FECHA)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SentencaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def declaracao(self):
            return self.getTypedRuleContext(QuipoParser.DeclaracaoContext,0)


        def atribuicao(self):
            return self.getTypedRuleContext(QuipoParser.AtribuicaoContext,0)


        def chamada(self):
            return self.getTypedRuleContext(QuipoParser.ChamadaContext,0)


        def condicional(self):
            return self.getTypedRuleContext(QuipoParser.CondicionalContext,0)


        def durante(self):
            return self.getTypedRuleContext(QuipoParser.DuranteContext,0)


        def conte(self):
            return self.getTypedRuleContext(QuipoParser.ConteContext,0)


        def interrupcao(self):
            return self.getTypedRuleContext(QuipoParser.InterrupcaoContext,0)


        def retorno(self):
            return self.getTypedRuleContext(QuipoParser.RetornoContext,0)


        def getRuleIndex(self):
            return QuipoParser.RULE_sentenca

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSentenca" ):
                return visitor.visitSentenca(self)
            else:
                return visitor.visitChildren(self)




    def sentenca(self):

        localctx = QuipoParser.SentencaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_sentenca)
        try:
            self.state = 235
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,22,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 227
                self.declaracao()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 228
                self.atribuicao()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 229
                self.chamada()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 230
                self.condicional()
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 231
                self.durante()
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 232
                self.conte()
                pass

            elif la_ == 7:
                self.enterOuterAlt(localctx, 7)
                self.state = 233
                self.interrupcao()
                pass

            elif la_ == 8:
                self.enterOuterAlt(localctx, 8)
                self.state = 234
                self.retorno()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DeclaracaoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(QuipoParser.ID, 0)

        def EH(self):
            return self.getToken(QuipoParser.EH, 0)

        def tipo(self):
            return self.getTypedRuleContext(QuipoParser.TipoContext,0)


        def VALE(self):
            return self.getToken(QuipoParser.VALE, 0)

        def expr(self):
            return self.getTypedRuleContext(QuipoParser.ExprContext,0)


        def FIXO(self):
            return self.getToken(QuipoParser.FIXO, 0)

        def EM(self):
            return self.getToken(QuipoParser.EM, 0)

        def literal(self):
            return self.getTypedRuleContext(QuipoParser.LiteralContext,0)


        def getRuleIndex(self):
            return QuipoParser.RULE_declaracao

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDeclaracao" ):
                return visitor.visitDeclaracao(self)
            else:
                return visitor.visitChildren(self)




    def declaracao(self):

        localctx = QuipoParser.DeclaracaoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_declaracao)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 237
            self.match(QuipoParser.ID)
            self.state = 238
            self.match(QuipoParser.EH)
            self.state = 239
            self.tipo()
            self.state = 245
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [10]:
                self.state = 240
                self.match(QuipoParser.VALE)
                self.state = 241
                self.expr()
                pass
            elif token in [11]:
                self.state = 242
                self.match(QuipoParser.FIXO)
                self.state = 243
                self.match(QuipoParser.EM)
                self.state = 244
                self.literal()
                pass
            elif token in [-1, 34, 62]:
                pass
            else:
                pass
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LiteralContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def INT_LIT(self):
            return self.getToken(QuipoParser.INT_LIT, 0)

        def REAL_LIT(self):
            return self.getToken(QuipoParser.REAL_LIT, 0)

        def MENOS(self):
            return self.getToken(QuipoParser.MENOS, 0)

        def TEXTO_LIT(self):
            return self.getToken(QuipoParser.TEXTO_LIT, 0)

        def VERDADE(self):
            return self.getToken(QuipoParser.VERDADE, 0)

        def MENTIRA(self):
            return self.getToken(QuipoParser.MENTIRA, 0)

        def getRuleIndex(self):
            return QuipoParser.RULE_literal

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLiteral" ):
                return visitor.visitLiteral(self)
            else:
                return visitor.visitChildren(self)




    def literal(self):

        localctx = QuipoParser.LiteralContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_literal)
        self._la = 0 # Token type
        try:
            self.state = 254
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [45, 56, 57]:
                self.enterOuterAlt(localctx, 1)
                self.state = 248
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==45:
                    self.state = 247
                    self.match(QuipoParser.MENOS)


                self.state = 250
                _la = self._input.LA(1)
                if not(_la==56 or _la==57):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                pass
            elif token in [58]:
                self.enterOuterAlt(localctx, 2)
                self.state = 251
                self.match(QuipoParser.TEXTO_LIT)
                pass
            elif token in [28]:
                self.enterOuterAlt(localctx, 3)
                self.state = 252
                self.match(QuipoParser.VERDADE)
                pass
            elif token in [29]:
                self.enterOuterAlt(localctx, 4)
                self.state = 253
                self.match(QuipoParser.MENTIRA)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TipoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def tipoBasico(self):
            return self.getTypedRuleContext(QuipoParser.TipoBasicoContext,0)


        def FILEIRA(self):
            return self.getToken(QuipoParser.FILEIRA, 0)

        def limite(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuipoParser.LimiteContext)
            else:
                return self.getTypedRuleContext(QuipoParser.LimiteContext,i)


        def ATE(self):
            return self.getToken(QuipoParser.ATE, 0)

        def DE(self):
            return self.getToken(QuipoParser.DE, 0)

        def tipoElem(self):
            return self.getTypedRuleContext(QuipoParser.TipoElemContext,0)


        def ID(self):
            return self.getToken(QuipoParser.ID, 0)

        def getRuleIndex(self):
            return QuipoParser.RULE_tipo

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTipo" ):
                return visitor.visitTipo(self)
            else:
                return visitor.visitChildren(self)




    def tipo(self):

        localctx = QuipoParser.TipoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 28, self.RULE_tipo)
        try:
            self.state = 265
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [1, 2, 3, 4]:
                self.enterOuterAlt(localctx, 1)
                self.state = 256
                self.tipoBasico()
                pass
            elif token in [5]:
                self.enterOuterAlt(localctx, 2)
                self.state = 257
                self.match(QuipoParser.FILEIRA)
                self.state = 258
                self.limite()
                self.state = 259
                self.match(QuipoParser.ATE)
                self.state = 260
                self.limite()
                self.state = 261
                self.match(QuipoParser.DE)
                self.state = 262
                self.tipoElem()
                pass
            elif token in [60]:
                self.enterOuterAlt(localctx, 3)
                self.state = 264
                self.match(QuipoParser.ID)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LimiteContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def INT_LIT(self):
            return self.getToken(QuipoParser.INT_LIT, 0)

        def MENOS(self):
            return self.getToken(QuipoParser.MENOS, 0)

        def ID(self):
            return self.getToken(QuipoParser.ID, 0)

        def getRuleIndex(self):
            return QuipoParser.RULE_limite

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLimite" ):
                return visitor.visitLimite(self)
            else:
                return visitor.visitChildren(self)




    def limite(self):

        localctx = QuipoParser.LimiteContext(self, self._ctx, self.state)
        self.enterRule(localctx, 30, self.RULE_limite)
        self._la = 0 # Token type
        try:
            self.state = 272
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [45, 57]:
                self.enterOuterAlt(localctx, 1)
                self.state = 268
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==45:
                    self.state = 267
                    self.match(QuipoParser.MENOS)


                self.state = 270
                self.match(QuipoParser.INT_LIT)
                pass
            elif token in [60]:
                self.enterOuterAlt(localctx, 2)
                self.state = 271
                self.match(QuipoParser.ID)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TipoElemContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def tipoBasico(self):
            return self.getTypedRuleContext(QuipoParser.TipoBasicoContext,0)


        def ID(self):
            return self.getToken(QuipoParser.ID, 0)

        def getRuleIndex(self):
            return QuipoParser.RULE_tipoElem

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTipoElem" ):
                return visitor.visitTipoElem(self)
            else:
                return visitor.visitChildren(self)




    def tipoElem(self):

        localctx = QuipoParser.TipoElemContext(self, self._ctx, self.state)
        self.enterRule(localctx, 32, self.RULE_tipoElem)
        try:
            self.state = 276
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [1, 2, 3, 4]:
                self.enterOuterAlt(localctx, 1)
                self.state = 274
                self.tipoBasico()
                pass
            elif token in [60]:
                self.enterOuterAlt(localctx, 2)
                self.state = 275
                self.match(QuipoParser.ID)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TipoBasicoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def T_INTEIRO(self):
            return self.getToken(QuipoParser.T_INTEIRO, 0)

        def T_REAL(self):
            return self.getToken(QuipoParser.T_REAL, 0)

        def T_TEXTO(self):
            return self.getToken(QuipoParser.T_TEXTO, 0)

        def T_LOGICO(self):
            return self.getToken(QuipoParser.T_LOGICO, 0)

        def getRuleIndex(self):
            return QuipoParser.RULE_tipoBasico

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTipoBasico" ):
                return visitor.visitTipoBasico(self)
            else:
                return visitor.visitChildren(self)




    def tipoBasico(self):

        localctx = QuipoParser.TipoBasicoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 34, self.RULE_tipoBasico)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 278
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 30) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AtribuicaoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def alvo(self):
            return self.getTypedRuleContext(QuipoParser.AlvoContext,0)


        def RECEBE(self):
            return self.getToken(QuipoParser.RECEBE, 0)

        def expr(self):
            return self.getTypedRuleContext(QuipoParser.ExprContext,0)


        def getRuleIndex(self):
            return QuipoParser.RULE_atribuicao

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAtribuicao" ):
                return visitor.visitAtribuicao(self)
            else:
                return visitor.visitChildren(self)




    def atribuicao(self):

        localctx = QuipoParser.AtribuicaoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 36, self.RULE_atribuicao)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 280
            self.alvo()
            self.state = 281
            self.match(QuipoParser.RECEBE)
            self.state = 282
            self.expr()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AlvoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(QuipoParser.ID, 0)

        def seletor(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuipoParser.SeletorContext)
            else:
                return self.getTypedRuleContext(QuipoParser.SeletorContext,i)


        def getRuleIndex(self):
            return QuipoParser.RULE_alvo

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAlvo" ):
                return visitor.visitAlvo(self)
            else:
                return visitor.visitChildren(self)




    def alvo(self):

        localctx = QuipoParser.AlvoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 38, self.RULE_alvo)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 284
            self.match(QuipoParser.ID)
            self.state = 288
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==54 or _la==55:
                self.state = 285
                self.seletor()
                self.state = 290
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SeletorContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ARROBA(self):
            return self.getToken(QuipoParser.ARROBA, 0)

        def indice(self):
            return self.getTypedRuleContext(QuipoParser.IndiceContext,0)


        def DOISP(self):
            return self.getToken(QuipoParser.DOISP, 0)

        def ID(self):
            return self.getToken(QuipoParser.ID, 0)

        def getRuleIndex(self):
            return QuipoParser.RULE_seletor

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSeletor" ):
                return visitor.visitSeletor(self)
            else:
                return visitor.visitChildren(self)




    def seletor(self):

        localctx = QuipoParser.SeletorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 40, self.RULE_seletor)
        try:
            self.state = 295
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [54]:
                self.enterOuterAlt(localctx, 1)
                self.state = 291
                self.match(QuipoParser.ARROBA)
                self.state = 292
                self.indice()
                pass
            elif token in [55]:
                self.enterOuterAlt(localctx, 2)
                self.state = 293
                self.match(QuipoParser.DOISP)
                self.state = 294
                self.match(QuipoParser.ID)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IndiceContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def INT_LIT(self):
            return self.getToken(QuipoParser.INT_LIT, 0)

        def MENOS(self):
            return self.getToken(QuipoParser.MENOS, 0)

        def ID(self):
            return self.getToken(QuipoParser.ID, 0)

        def APAR(self):
            return self.getToken(QuipoParser.APAR, 0)

        def expr(self):
            return self.getTypedRuleContext(QuipoParser.ExprContext,0)


        def FPAR(self):
            return self.getToken(QuipoParser.FPAR, 0)

        def getRuleIndex(self):
            return QuipoParser.RULE_indice

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIndice" ):
                return visitor.visitIndice(self)
            else:
                return visitor.visitChildren(self)




    def indice(self):

        localctx = QuipoParser.IndiceContext(self, self._ctx, self.state)
        self.enterRule(localctx, 42, self.RULE_indice)
        self._la = 0 # Token type
        try:
            self.state = 306
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [45, 57]:
                self.enterOuterAlt(localctx, 1)
                self.state = 298
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==45:
                    self.state = 297
                    self.match(QuipoParser.MENOS)


                self.state = 300
                self.match(QuipoParser.INT_LIT)
                pass
            elif token in [60]:
                self.enterOuterAlt(localctx, 2)
                self.state = 301
                self.match(QuipoParser.ID)
                pass
            elif token in [51]:
                self.enterOuterAlt(localctx, 3)
                self.state = 302
                self.match(QuipoParser.APAR)
                self.state = 303
                self.expr()
                self.state = 304
                self.match(QuipoParser.FPAR)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CondicionalContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def QUANDO(self):
            return self.getToken(QuipoParser.QUANDO, 0)

        def expr(self):
            return self.getTypedRuleContext(QuipoParser.ExprContext,0)


        def bloco(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuipoParser.BlocoContext)
            else:
                return self.getTypedRuleContext(QuipoParser.BlocoContext,i)


        def CONTRARIO(self):
            return self.getToken(QuipoParser.CONTRARIO, 0)

        def condicional(self):
            return self.getTypedRuleContext(QuipoParser.CondicionalContext,0)


        def NL(self, i:int=None):
            if i is None:
                return self.getTokens(QuipoParser.NL)
            else:
                return self.getToken(QuipoParser.NL, i)

        def getRuleIndex(self):
            return QuipoParser.RULE_condicional

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCondicional" ):
                return visitor.visitCondicional(self)
            else:
                return visitor.visitChildren(self)




    def condicional(self):

        localctx = QuipoParser.CondicionalContext(self, self._ctx, self.state)
        self.enterRule(localctx, 44, self.RULE_condicional)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 308
            self.match(QuipoParser.QUANDO)
            self.state = 309
            self.expr()
            self.state = 310
            self.bloco()
            self.state = 322
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,36,self._ctx)
            if la_ == 1:
                self.state = 314
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==62:
                    self.state = 311
                    self.match(QuipoParser.NL)
                    self.state = 316
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                self.state = 317
                self.match(QuipoParser.CONTRARIO)
                self.state = 320
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [15]:
                    self.state = 318
                    self.condicional()
                    pass
                elif token in [33]:
                    self.state = 319
                    self.bloco()
                    pass
                else:
                    raise NoViableAltException(self)



        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DuranteContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def DURANTE(self):
            return self.getToken(QuipoParser.DURANTE, 0)

        def expr(self):
            return self.getTypedRuleContext(QuipoParser.ExprContext,0)


        def bloco(self):
            return self.getTypedRuleContext(QuipoParser.BlocoContext,0)


        def getRuleIndex(self):
            return QuipoParser.RULE_durante

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDurante" ):
                return visitor.visitDurante(self)
            else:
                return visitor.visitChildren(self)




    def durante(self):

        localctx = QuipoParser.DuranteContext(self, self._ctx, self.state)
        self.enterRule(localctx, 46, self.RULE_durante)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 324
            self.match(QuipoParser.DURANTE)
            self.state = 325
            self.expr()
            self.state = 326
            self.bloco()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConteContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def CONTE(self):
            return self.getToken(QuipoParser.CONTE, 0)

        def ID(self):
            return self.getToken(QuipoParser.ID, 0)

        def EM(self):
            return self.getToken(QuipoParser.EM, 0)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuipoParser.ExprContext)
            else:
                return self.getTypedRuleContext(QuipoParser.ExprContext,i)


        def ATE(self):
            return self.getToken(QuipoParser.ATE, 0)

        def bloco(self):
            return self.getTypedRuleContext(QuipoParser.BlocoContext,0)


        def PULANDO(self):
            return self.getToken(QuipoParser.PULANDO, 0)

        def INT_LIT(self):
            return self.getToken(QuipoParser.INT_LIT, 0)

        def MENOS(self):
            return self.getToken(QuipoParser.MENOS, 0)

        def getRuleIndex(self):
            return QuipoParser.RULE_conte

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitConte" ):
                return visitor.visitConte(self)
            else:
                return visitor.visitChildren(self)




    def conte(self):

        localctx = QuipoParser.ConteContext(self, self._ctx, self.state)
        self.enterRule(localctx, 48, self.RULE_conte)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 328
            self.match(QuipoParser.CONTE)
            self.state = 329
            self.match(QuipoParser.ID)
            self.state = 330
            self.match(QuipoParser.EM)
            self.state = 331
            self.expr()
            self.state = 332
            self.match(QuipoParser.ATE)
            self.state = 333
            self.expr()
            self.state = 339
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==19:
                self.state = 334
                self.match(QuipoParser.PULANDO)
                self.state = 336
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==45:
                    self.state = 335
                    self.match(QuipoParser.MENOS)


                self.state = 338
                self.match(QuipoParser.INT_LIT)


            self.state = 341
            self.bloco()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class InterrupcaoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def BASTA(self):
            return self.getToken(QuipoParser.BASTA, 0)

        def getRuleIndex(self):
            return QuipoParser.RULE_interrupcao

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInterrupcao" ):
                return visitor.visitInterrupcao(self)
            else:
                return visitor.visitChildren(self)




    def interrupcao(self):

        localctx = QuipoParser.InterrupcaoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 50, self.RULE_interrupcao)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 343
            self.match(QuipoParser.BASTA)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class RetornoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def DEVOLVA(self):
            return self.getToken(QuipoParser.DEVOLVA, 0)

        def expr(self):
            return self.getTypedRuleContext(QuipoParser.ExprContext,0)


        def getRuleIndex(self):
            return QuipoParser.RULE_retorno

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRetorno" ):
                return visitor.visitRetorno(self)
            else:
                return visitor.visitChildren(self)




    def retorno(self):

        localctx = QuipoParser.RetornoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 52, self.RULE_retorno)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 345
            self.match(QuipoParser.DEVOLVA)
            self.state = 347
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 1659611716582899712) != 0):
                self.state = 346
                self.expr()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ChamadaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(QuipoParser.ID, 0)

        def ACOL(self):
            return self.getToken(QuipoParser.ACOL, 0)

        def FCOL(self):
            return self.getToken(QuipoParser.FCOL, 0)

        def argumento(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuipoParser.ArgumentoContext)
            else:
                return self.getTypedRuleContext(QuipoParser.ArgumentoContext,i)


        def VIRG(self, i:int=None):
            if i is None:
                return self.getTokens(QuipoParser.VIRG)
            else:
                return self.getToken(QuipoParser.VIRG, i)

        def getRuleIndex(self):
            return QuipoParser.RULE_chamada

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitChamada" ):
                return visitor.visitChamada(self)
            else:
                return visitor.visitChildren(self)




    def chamada(self):

        localctx = QuipoParser.ChamadaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 54, self.RULE_chamada)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 349
            self.match(QuipoParser.ID)
            self.state = 350
            self.match(QuipoParser.ACOL)
            self.state = 359
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 1659611716582899712) != 0):
                self.state = 351
                self.argumento()
                self.state = 356
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==53:
                    self.state = 352
                    self.match(QuipoParser.VIRG)
                    self.state = 353
                    self.argumento()
                    self.state = 358
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)



            self.state = 361
            self.match(QuipoParser.FCOL)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ArgumentoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self):
            return self.getTypedRuleContext(QuipoParser.ExprContext,0)


        def COM(self):
            return self.getToken(QuipoParser.COM, 0)

        def INT_LIT(self):
            return self.getToken(QuipoParser.INT_LIT, 0)

        def CASAS(self):
            return self.getToken(QuipoParser.CASAS, 0)

        def getRuleIndex(self):
            return QuipoParser.RULE_argumento

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArgumento" ):
                return visitor.visitArgumento(self)
            else:
                return visitor.visitChildren(self)




    def argumento(self):

        localctx = QuipoParser.ArgumentoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 56, self.RULE_argumento)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 363
            self.expr()
            self.state = 367
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==26:
                self.state = 364
                self.match(QuipoParser.COM)
                self.state = 365
                self.match(QuipoParser.INT_LIT)
                self.state = 366
                self.match(QuipoParser.CASAS)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ou(self):
            return self.getTypedRuleContext(QuipoParser.OuContext,0)


        def getRuleIndex(self):
            return QuipoParser.RULE_expr

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExpr" ):
                return visitor.visitExpr(self)
            else:
                return visitor.visitChildren(self)




    def expr(self):

        localctx = QuipoParser.ExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 58, self.RULE_expr)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 369
            self.ou()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class OuContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def e(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuipoParser.EContext)
            else:
                return self.getTypedRuleContext(QuipoParser.EContext,i)


        def OU_LOG(self, i:int=None):
            if i is None:
                return self.getTokens(QuipoParser.OU_LOG)
            else:
                return self.getToken(QuipoParser.OU_LOG, i)

        def getRuleIndex(self):
            return QuipoParser.RULE_ou

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOu" ):
                return visitor.visitOu(self)
            else:
                return visitor.visitChildren(self)




    def ou(self):

        localctx = QuipoParser.OuContext(self, self._ctx, self.state)
        self.enterRule(localctx, 60, self.RULE_ou)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 371
            self.e()
            self.state = 376
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==38:
                self.state = 372
                self.match(QuipoParser.OU_LOG)
                self.state = 373
                self.e()
                self.state = 378
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class EContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def nao(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuipoParser.NaoContext)
            else:
                return self.getTypedRuleContext(QuipoParser.NaoContext,i)


        def E_LOG(self, i:int=None):
            if i is None:
                return self.getTokens(QuipoParser.E_LOG)
            else:
                return self.getToken(QuipoParser.E_LOG, i)

        def getRuleIndex(self):
            return QuipoParser.RULE_e

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitE" ):
                return visitor.visitE(self)
            else:
                return visitor.visitChildren(self)




    def e(self):

        localctx = QuipoParser.EContext(self, self._ctx, self.state)
        self.enterRule(localctx, 62, self.RULE_e)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 379
            self.nao()
            self.state = 384
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==37:
                self.state = 380
                self.match(QuipoParser.E_LOG)
                self.state = 381
                self.nao()
                self.state = 386
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class NaoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NAO(self):
            return self.getToken(QuipoParser.NAO, 0)

        def nao(self):
            return self.getTypedRuleContext(QuipoParser.NaoContext,0)


        def igualdade(self):
            return self.getTypedRuleContext(QuipoParser.IgualdadeContext,0)


        def getRuleIndex(self):
            return QuipoParser.RULE_nao

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNao" ):
                return visitor.visitNao(self)
            else:
                return visitor.visitChildren(self)




    def nao(self):

        localctx = QuipoParser.NaoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 64, self.RULE_nao)
        try:
            self.state = 390
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [36]:
                self.enterOuterAlt(localctx, 1)
                self.state = 387
                self.match(QuipoParser.NAO)
                self.state = 388
                self.nao()
                pass
            elif token in [28, 29, 45, 51, 56, 57, 58, 60]:
                self.enterOuterAlt(localctx, 2)
                self.state = 389
                self.igualdade()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IgualdadeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def relacional(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuipoParser.RelacionalContext)
            else:
                return self.getTypedRuleContext(QuipoParser.RelacionalContext,i)


        def IGUAL(self):
            return self.getToken(QuipoParser.IGUAL, 0)

        def DIF(self):
            return self.getToken(QuipoParser.DIF, 0)

        def getRuleIndex(self):
            return QuipoParser.RULE_igualdade

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIgualdade" ):
                return visitor.visitIgualdade(self)
            else:
                return visitor.visitChildren(self)




    def igualdade(self):

        localctx = QuipoParser.IgualdadeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 66, self.RULE_igualdade)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 392
            self.relacional()
            self.state = 395
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==35 or _la==43:
                self.state = 393
                _la = self._input.LA(1)
                if not(_la==35 or _la==43):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 394
                self.relacional()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class RelacionalContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def aditiva(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuipoParser.AditivaContext)
            else:
                return self.getTypedRuleContext(QuipoParser.AditivaContext,i)


        def MENOR(self):
            return self.getToken(QuipoParser.MENOR, 0)

        def MENORIG(self):
            return self.getToken(QuipoParser.MENORIG, 0)

        def MAIOR(self):
            return self.getToken(QuipoParser.MAIOR, 0)

        def MAIORIG(self):
            return self.getToken(QuipoParser.MAIORIG, 0)

        def getRuleIndex(self):
            return QuipoParser.RULE_relacional

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRelacional" ):
                return visitor.visitRelacional(self)
            else:
                return visitor.visitChildren(self)




    def relacional(self):

        localctx = QuipoParser.RelacionalContext(self, self._ctx, self.state)
        self.enterRule(localctx, 68, self.RULE_relacional)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 397
            self.aditiva()
            self.state = 400
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 8246337208320) != 0):
                self.state = 398
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 8246337208320) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 399
                self.aditiva()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AditivaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def mult(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuipoParser.MultContext)
            else:
                return self.getTypedRuleContext(QuipoParser.MultContext,i)


        def MAIS(self, i:int=None):
            if i is None:
                return self.getTokens(QuipoParser.MAIS)
            else:
                return self.getToken(QuipoParser.MAIS, i)

        def MENOS(self, i:int=None):
            if i is None:
                return self.getTokens(QuipoParser.MENOS)
            else:
                return self.getToken(QuipoParser.MENOS, i)

        def getRuleIndex(self):
            return QuipoParser.RULE_aditiva

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAditiva" ):
                return visitor.visitAditiva(self)
            else:
                return visitor.visitChildren(self)




    def aditiva(self):

        localctx = QuipoParser.AditivaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 70, self.RULE_aditiva)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 402
            self.mult()
            self.state = 407
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==44 or _la==45:
                self.state = 403
                _la = self._input.LA(1)
                if not(_la==44 or _la==45):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 404
                self.mult()
                self.state = 409
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class MultContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def unaria(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuipoParser.UnariaContext)
            else:
                return self.getTypedRuleContext(QuipoParser.UnariaContext,i)


        def VEZES(self, i:int=None):
            if i is None:
                return self.getTokens(QuipoParser.VEZES)
            else:
                return self.getToken(QuipoParser.VEZES, i)

        def BARRA(self, i:int=None):
            if i is None:
                return self.getTokens(QuipoParser.BARRA)
            else:
                return self.getToken(QuipoParser.BARRA, i)

        def QUOCIENTE(self, i:int=None):
            if i is None:
                return self.getTokens(QuipoParser.QUOCIENTE)
            else:
                return self.getToken(QuipoParser.QUOCIENTE, i)

        def RESTO(self, i:int=None):
            if i is None:
                return self.getTokens(QuipoParser.RESTO)
            else:
                return self.getToken(QuipoParser.RESTO, i)

        def getRuleIndex(self):
            return QuipoParser.RULE_mult

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMult" ):
                return visitor.visitMult(self)
            else:
                return visitor.visitChildren(self)




    def mult(self):

        localctx = QuipoParser.MultContext(self, self._ctx, self.state)
        self.enterRule(localctx, 72, self.RULE_mult)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 410
            self.unaria()
            self.state = 415
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 211109453758464) != 0):
                self.state = 411
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 211109453758464) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 412
                self.unaria()
                self.state = 417
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class UnariaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def MENOS(self):
            return self.getToken(QuipoParser.MENOS, 0)

        def unaria(self):
            return self.getTypedRuleContext(QuipoParser.UnariaContext,0)


        def potencia(self):
            return self.getTypedRuleContext(QuipoParser.PotenciaContext,0)


        def getRuleIndex(self):
            return QuipoParser.RULE_unaria

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitUnaria" ):
                return visitor.visitUnaria(self)
            else:
                return visitor.visitChildren(self)




    def unaria(self):

        localctx = QuipoParser.UnariaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 74, self.RULE_unaria)
        try:
            self.state = 421
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [45]:
                self.enterOuterAlt(localctx, 1)
                self.state = 418
                self.match(QuipoParser.MENOS)
                self.state = 419
                self.unaria()
                pass
            elif token in [28, 29, 51, 56, 57, 58, 60]:
                self.enterOuterAlt(localctx, 2)
                self.state = 420
                self.potencia()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PotenciaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def posfixa(self):
            return self.getTypedRuleContext(QuipoParser.PosfixaContext,0)


        def POT(self):
            return self.getToken(QuipoParser.POT, 0)

        def unaria(self):
            return self.getTypedRuleContext(QuipoParser.UnariaContext,0)


        def getRuleIndex(self):
            return QuipoParser.RULE_potencia

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPotencia" ):
                return visitor.visitPotencia(self)
            else:
                return visitor.visitChildren(self)




    def potencia(self):

        localctx = QuipoParser.PotenciaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 76, self.RULE_potencia)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 423
            self.posfixa()
            self.state = 426
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==48:
                self.state = 424
                self.match(QuipoParser.POT)
                self.state = 425
                self.unaria()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PosfixaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def primaria(self):
            return self.getTypedRuleContext(QuipoParser.PrimariaContext,0)


        def seletor(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuipoParser.SeletorContext)
            else:
                return self.getTypedRuleContext(QuipoParser.SeletorContext,i)


        def getRuleIndex(self):
            return QuipoParser.RULE_posfixa

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPosfixa" ):
                return visitor.visitPosfixa(self)
            else:
                return visitor.visitChildren(self)




    def posfixa(self):

        localctx = QuipoParser.PosfixaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 78, self.RULE_posfixa)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 428
            self.primaria()
            self.state = 432
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==54 or _la==55:
                self.state = 429
                self.seletor()
                self.state = 434
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PrimariaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def INT_LIT(self):
            return self.getToken(QuipoParser.INT_LIT, 0)

        def REAL_LIT(self):
            return self.getToken(QuipoParser.REAL_LIT, 0)

        def TEXTO_LIT(self):
            return self.getToken(QuipoParser.TEXTO_LIT, 0)

        def VERDADE(self):
            return self.getToken(QuipoParser.VERDADE, 0)

        def MENTIRA(self):
            return self.getToken(QuipoParser.MENTIRA, 0)

        def chamada(self):
            return self.getTypedRuleContext(QuipoParser.ChamadaContext,0)


        def ID(self):
            return self.getToken(QuipoParser.ID, 0)

        def APAR(self):
            return self.getToken(QuipoParser.APAR, 0)

        def expr(self):
            return self.getTypedRuleContext(QuipoParser.ExprContext,0)


        def FPAR(self):
            return self.getToken(QuipoParser.FPAR, 0)

        def getRuleIndex(self):
            return QuipoParser.RULE_primaria

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrimaria" ):
                return visitor.visitPrimaria(self)
            else:
                return visitor.visitChildren(self)




    def primaria(self):

        localctx = QuipoParser.PrimariaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 80, self.RULE_primaria)
        try:
            self.state = 446
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,53,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 435
                self.match(QuipoParser.INT_LIT)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 436
                self.match(QuipoParser.REAL_LIT)
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 437
                self.match(QuipoParser.TEXTO_LIT)
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 438
                self.match(QuipoParser.VERDADE)
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 439
                self.match(QuipoParser.MENTIRA)
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 440
                self.chamada()
                pass

            elif la_ == 7:
                self.enterOuterAlt(localctx, 7)
                self.state = 441
                self.match(QuipoParser.ID)
                pass

            elif la_ == 8:
                self.enterOuterAlt(localctx, 8)
                self.state = 442
                self.match(QuipoParser.APAR)
                self.state = 443
                self.expr()
                self.state = 444
                self.match(QuipoParser.FPAR)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





