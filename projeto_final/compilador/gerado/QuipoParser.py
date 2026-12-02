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
        4,1,72,538,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,2,19,7,19,2,20,
        7,20,2,21,7,21,2,22,7,22,2,23,7,23,2,24,7,24,2,25,7,25,2,26,7,26,
        2,27,7,27,2,28,7,28,2,29,7,29,2,30,7,30,2,31,7,31,2,32,7,32,2,33,
        7,33,2,34,7,34,2,35,7,35,2,36,7,36,1,0,5,0,76,8,0,10,0,12,0,79,9,
        0,1,0,1,0,4,0,83,8,0,11,0,12,0,84,1,0,5,0,88,8,0,10,0,12,0,91,9,
        0,3,0,93,8,0,1,0,5,0,96,8,0,10,0,12,0,99,9,0,1,0,1,0,1,1,1,1,1,1,
        1,1,3,1,107,8,1,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,3,1,3,1,3,5,3,
        120,8,3,10,3,12,3,123,9,3,1,3,1,3,5,3,127,8,3,10,3,12,3,130,9,3,
        1,3,1,3,4,3,134,8,3,11,3,12,3,135,1,3,5,3,139,8,3,10,3,12,3,142,
        9,3,1,3,5,3,145,8,3,10,3,12,3,148,9,3,1,3,1,3,1,4,1,4,1,4,1,4,1,
        5,1,5,1,5,1,5,1,5,1,5,5,5,162,8,5,10,5,12,5,165,9,5,3,5,167,8,5,
        1,5,1,5,3,5,171,8,5,1,5,1,5,3,5,175,8,5,1,5,1,5,3,5,179,8,5,1,5,
        5,5,182,8,5,10,5,12,5,185,9,5,1,5,1,5,1,6,3,6,190,8,6,1,6,1,6,1,
        6,1,6,1,6,1,6,3,6,198,8,6,1,7,1,7,5,7,202,8,7,10,7,12,7,205,9,7,
        1,7,1,7,4,7,209,8,7,11,7,12,7,210,1,7,5,7,214,8,7,10,7,12,7,217,
        9,7,3,7,219,8,7,1,7,5,7,222,8,7,10,7,12,7,225,9,7,1,7,1,7,1,8,1,
        8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,3,8,238,8,8,1,9,1,9,1,9,1,9,1,9,1,
        9,1,9,1,9,3,9,248,8,9,1,10,1,10,1,10,1,10,1,10,1,10,1,10,1,10,3,
        10,258,8,10,1,11,1,11,1,12,1,12,1,12,1,12,1,13,1,13,5,13,268,8,13,
        10,13,12,13,271,9,13,1,14,1,14,1,14,1,14,1,14,1,14,1,14,1,14,1,14,
        1,14,1,14,1,14,1,14,1,14,1,14,1,14,1,14,1,14,1,14,1,14,1,14,1,14,
        1,14,1,14,3,14,297,8,14,1,15,1,15,1,15,5,15,302,8,15,10,15,12,15,
        305,9,15,1,15,1,15,5,15,309,8,15,10,15,12,15,312,9,15,1,15,1,15,
        5,15,316,8,15,10,15,12,15,319,9,15,1,15,1,15,3,15,323,8,15,3,15,
        325,8,15,1,16,1,16,1,16,5,16,330,8,16,10,16,12,16,333,9,16,1,16,
        1,16,5,16,337,8,16,10,16,12,16,340,9,16,1,16,1,16,4,16,344,8,16,
        11,16,12,16,345,1,16,5,16,349,8,16,10,16,12,16,352,9,16,1,16,5,16,
        355,8,16,10,16,12,16,358,9,16,1,16,1,16,5,16,362,8,16,10,16,12,16,
        365,9,16,1,16,3,16,368,8,16,1,16,5,16,371,8,16,10,16,12,16,374,9,
        16,1,16,1,16,1,17,1,17,1,17,1,17,5,17,382,8,17,10,17,12,17,385,9,
        17,1,17,5,17,388,8,17,10,17,12,17,391,9,17,1,17,1,17,1,18,1,18,1,
        18,3,18,398,8,18,1,19,1,19,1,19,5,19,403,8,19,10,19,12,19,406,9,
        19,1,19,1,19,1,20,1,20,1,20,1,20,1,20,1,20,1,20,1,20,3,20,418,8,
        20,1,20,5,20,421,8,20,10,20,12,20,424,9,20,1,20,1,20,1,21,1,21,1,
        21,3,21,431,8,21,1,22,1,22,3,22,435,8,22,1,23,1,23,1,23,1,23,1,23,
        5,23,442,8,23,10,23,12,23,445,9,23,3,23,447,8,23,1,23,1,23,1,24,
        1,24,1,24,1,24,1,24,3,24,456,8,24,1,25,1,25,1,26,1,26,1,26,5,26,
        463,8,26,10,26,12,26,466,9,26,1,27,1,27,1,27,5,27,471,8,27,10,27,
        12,27,474,9,27,1,28,1,28,1,28,3,28,479,8,28,1,29,1,29,1,29,3,29,
        484,8,29,1,30,1,30,1,30,3,30,489,8,30,1,31,1,31,1,31,5,31,494,8,
        31,10,31,12,31,497,9,31,1,32,1,32,1,32,5,32,502,8,32,10,32,12,32,
        505,9,32,1,33,1,33,1,33,3,33,510,8,33,1,34,1,34,1,34,3,34,515,8,
        34,1,35,1,35,5,35,519,8,35,10,35,12,35,522,9,35,1,36,1,36,1,36,1,
        36,1,36,1,36,1,36,1,36,1,36,1,36,1,36,1,36,3,36,536,8,36,1,36,0,
        0,37,0,2,4,6,8,10,12,14,16,18,20,22,24,26,28,30,32,34,36,38,40,42,
        44,46,48,50,52,54,56,58,60,62,64,66,68,70,72,0,7,1,0,1,2,2,0,1,4,
        67,67,1,0,32,33,1,0,48,49,1,0,44,47,1,0,50,51,2,0,36,37,52,53,586,
        0,77,1,0,0,0,2,106,1,0,0,0,4,108,1,0,0,0,6,116,1,0,0,0,8,151,1,0,
        0,0,10,155,1,0,0,0,12,189,1,0,0,0,14,199,1,0,0,0,16,237,1,0,0,0,
        18,239,1,0,0,0,20,257,1,0,0,0,22,259,1,0,0,0,24,261,1,0,0,0,26,265,
        1,0,0,0,28,296,1,0,0,0,30,298,1,0,0,0,32,326,1,0,0,0,34,377,1,0,
        0,0,36,394,1,0,0,0,38,399,1,0,0,0,40,409,1,0,0,0,42,427,1,0,0,0,
        44,432,1,0,0,0,46,436,1,0,0,0,48,450,1,0,0,0,50,457,1,0,0,0,52,459,
        1,0,0,0,54,467,1,0,0,0,56,478,1,0,0,0,58,480,1,0,0,0,60,485,1,0,
        0,0,62,490,1,0,0,0,64,498,1,0,0,0,66,509,1,0,0,0,68,511,1,0,0,0,
        70,516,1,0,0,0,72,535,1,0,0,0,74,76,5,69,0,0,75,74,1,0,0,0,76,79,
        1,0,0,0,77,75,1,0,0,0,77,78,1,0,0,0,78,92,1,0,0,0,79,77,1,0,0,0,
        80,89,3,2,1,0,81,83,5,69,0,0,82,81,1,0,0,0,83,84,1,0,0,0,84,82,1,
        0,0,0,84,85,1,0,0,0,85,86,1,0,0,0,86,88,3,2,1,0,87,82,1,0,0,0,88,
        91,1,0,0,0,89,87,1,0,0,0,89,90,1,0,0,0,90,93,1,0,0,0,91,89,1,0,0,
        0,92,80,1,0,0,0,92,93,1,0,0,0,93,97,1,0,0,0,94,96,5,69,0,0,95,94,
        1,0,0,0,96,99,1,0,0,0,97,95,1,0,0,0,97,98,1,0,0,0,98,100,1,0,0,0,
        99,97,1,0,0,0,100,101,5,0,0,1,101,1,1,0,0,0,102,107,3,4,2,0,103,
        107,3,6,3,0,104,107,3,10,5,0,105,107,3,16,8,0,106,102,1,0,0,0,106,
        103,1,0,0,0,106,104,1,0,0,0,106,105,1,0,0,0,107,3,1,0,0,0,108,109,
        5,7,0,0,109,110,5,67,0,0,110,111,5,8,0,0,111,112,7,0,0,0,112,113,
        3,50,25,0,113,114,5,13,0,0,114,115,3,50,25,0,115,5,1,0,0,0,116,117,
        5,6,0,0,117,121,5,67,0,0,118,120,5,69,0,0,119,118,1,0,0,0,120,123,
        1,0,0,0,121,119,1,0,0,0,121,122,1,0,0,0,122,124,1,0,0,0,123,121,
        1,0,0,0,124,128,5,42,0,0,125,127,5,69,0,0,126,125,1,0,0,0,127,130,
        1,0,0,0,128,126,1,0,0,0,128,129,1,0,0,0,129,131,1,0,0,0,130,128,
        1,0,0,0,131,140,3,8,4,0,132,134,5,69,0,0,133,132,1,0,0,0,134,135,
        1,0,0,0,135,133,1,0,0,0,135,136,1,0,0,0,136,137,1,0,0,0,137,139,
        3,8,4,0,138,133,1,0,0,0,139,142,1,0,0,0,140,138,1,0,0,0,140,141,
        1,0,0,0,141,146,1,0,0,0,142,140,1,0,0,0,143,145,5,69,0,0,144,143,
        1,0,0,0,145,148,1,0,0,0,146,144,1,0,0,0,146,147,1,0,0,0,147,149,
        1,0,0,0,148,146,1,0,0,0,149,150,5,43,0,0,150,7,1,0,0,0,151,152,5,
        67,0,0,152,153,5,8,0,0,153,154,3,20,10,0,154,9,1,0,0,0,155,156,5,
        23,0,0,156,166,5,67,0,0,157,158,5,24,0,0,158,163,3,12,6,0,159,160,
        5,59,0,0,160,162,3,12,6,0,161,159,1,0,0,0,162,165,1,0,0,0,163,161,
        1,0,0,0,163,164,1,0,0,0,164,167,1,0,0,0,165,163,1,0,0,0,166,157,
        1,0,0,0,166,167,1,0,0,0,167,170,1,0,0,0,168,169,5,26,0,0,169,171,
        3,22,11,0,170,168,1,0,0,0,170,171,1,0,0,0,171,174,1,0,0,0,172,173,
        5,27,0,0,173,175,3,50,25,0,174,172,1,0,0,0,174,175,1,0,0,0,175,178,
        1,0,0,0,176,177,5,28,0,0,177,179,3,50,25,0,178,176,1,0,0,0,178,179,
        1,0,0,0,179,183,1,0,0,0,180,182,5,69,0,0,181,180,1,0,0,0,182,185,
        1,0,0,0,183,181,1,0,0,0,183,184,1,0,0,0,184,186,1,0,0,0,185,183,
        1,0,0,0,186,187,3,14,7,0,187,11,1,0,0,0,188,190,5,25,0,0,189,188,
        1,0,0,0,189,190,1,0,0,0,190,191,1,0,0,0,191,192,5,67,0,0,192,197,
        5,8,0,0,193,198,3,20,10,0,194,195,5,5,0,0,195,196,5,12,0,0,196,198,
        3,22,11,0,197,193,1,0,0,0,197,194,1,0,0,0,198,13,1,0,0,0,199,203,
        5,42,0,0,200,202,5,69,0,0,201,200,1,0,0,0,202,205,1,0,0,0,203,201,
        1,0,0,0,203,204,1,0,0,0,204,218,1,0,0,0,205,203,1,0,0,0,206,215,
        3,16,8,0,207,209,5,69,0,0,208,207,1,0,0,0,209,210,1,0,0,0,210,208,
        1,0,0,0,210,211,1,0,0,0,211,212,1,0,0,0,212,214,3,16,8,0,213,208,
        1,0,0,0,214,217,1,0,0,0,215,213,1,0,0,0,215,216,1,0,0,0,216,219,
        1,0,0,0,217,215,1,0,0,0,218,206,1,0,0,0,218,219,1,0,0,0,219,223,
        1,0,0,0,220,222,5,69,0,0,221,220,1,0,0,0,222,225,1,0,0,0,223,221,
        1,0,0,0,223,224,1,0,0,0,224,226,1,0,0,0,225,223,1,0,0,0,226,227,
        5,43,0,0,227,15,1,0,0,0,228,238,3,18,9,0,229,238,3,24,12,0,230,238,
        3,46,23,0,231,238,3,30,15,0,232,238,3,32,16,0,233,238,3,38,19,0,
        234,238,3,40,20,0,235,238,3,42,21,0,236,238,3,44,22,0,237,228,1,
        0,0,0,237,229,1,0,0,0,237,230,1,0,0,0,237,231,1,0,0,0,237,232,1,
        0,0,0,237,233,1,0,0,0,237,234,1,0,0,0,237,235,1,0,0,0,237,236,1,
        0,0,0,238,17,1,0,0,0,239,240,5,67,0,0,240,241,5,8,0,0,241,247,3,
        20,10,0,242,243,5,9,0,0,243,248,3,50,25,0,244,245,5,10,0,0,245,246,
        5,11,0,0,246,248,3,50,25,0,247,242,1,0,0,0,247,244,1,0,0,0,247,248,
        1,0,0,0,248,19,1,0,0,0,249,258,3,22,11,0,250,251,5,5,0,0,251,252,
        3,50,25,0,252,253,5,13,0,0,253,254,3,50,25,0,254,255,5,12,0,0,255,
        256,3,22,11,0,256,258,1,0,0,0,257,249,1,0,0,0,257,250,1,0,0,0,258,
        21,1,0,0,0,259,260,7,1,0,0,260,23,1,0,0,0,261,262,3,26,13,0,262,
        263,5,14,0,0,263,264,3,50,25,0,264,25,1,0,0,0,265,269,5,67,0,0,266,
        268,3,28,14,0,267,266,1,0,0,0,268,271,1,0,0,0,269,267,1,0,0,0,269,
        270,1,0,0,0,270,27,1,0,0,0,271,269,1,0,0,0,272,273,5,60,0,0,273,
        297,5,64,0,0,274,275,5,60,0,0,275,297,5,67,0,0,276,277,5,60,0,0,
        277,278,5,51,0,0,278,297,5,64,0,0,279,280,5,60,0,0,280,281,5,51,
        0,0,281,297,5,67,0,0,282,283,5,60,0,0,283,284,5,55,0,0,284,285,3,
        50,25,0,285,286,5,56,0,0,286,297,1,0,0,0,287,288,5,60,0,0,288,289,
        5,55,0,0,289,290,3,50,25,0,290,291,5,13,0,0,291,292,3,50,25,0,292,
        293,5,56,0,0,293,297,1,0,0,0,294,295,5,61,0,0,295,297,5,67,0,0,296,
        272,1,0,0,0,296,274,1,0,0,0,296,276,1,0,0,0,296,279,1,0,0,0,296,
        282,1,0,0,0,296,287,1,0,0,0,296,294,1,0,0,0,297,29,1,0,0,0,298,299,
        5,15,0,0,299,303,3,50,25,0,300,302,5,69,0,0,301,300,1,0,0,0,302,
        305,1,0,0,0,303,301,1,0,0,0,303,304,1,0,0,0,304,306,1,0,0,0,305,
        303,1,0,0,0,306,324,3,14,7,0,307,309,5,69,0,0,308,307,1,0,0,0,309,
        312,1,0,0,0,310,308,1,0,0,0,310,311,1,0,0,0,311,313,1,0,0,0,312,
        310,1,0,0,0,313,317,5,16,0,0,314,316,5,69,0,0,315,314,1,0,0,0,316,
        319,1,0,0,0,317,315,1,0,0,0,317,318,1,0,0,0,318,322,1,0,0,0,319,
        317,1,0,0,0,320,323,3,30,15,0,321,323,3,14,7,0,322,320,1,0,0,0,322,
        321,1,0,0,0,323,325,1,0,0,0,324,310,1,0,0,0,324,325,1,0,0,0,325,
        31,1,0,0,0,326,327,5,17,0,0,327,331,3,50,25,0,328,330,5,69,0,0,329,
        328,1,0,0,0,330,333,1,0,0,0,331,329,1,0,0,0,331,332,1,0,0,0,332,
        334,1,0,0,0,333,331,1,0,0,0,334,338,5,42,0,0,335,337,5,69,0,0,336,
        335,1,0,0,0,337,340,1,0,0,0,338,336,1,0,0,0,338,339,1,0,0,0,339,
        341,1,0,0,0,340,338,1,0,0,0,341,350,3,34,17,0,342,344,5,69,0,0,343,
        342,1,0,0,0,344,345,1,0,0,0,345,343,1,0,0,0,345,346,1,0,0,0,346,
        347,1,0,0,0,347,349,3,34,17,0,348,343,1,0,0,0,349,352,1,0,0,0,350,
        348,1,0,0,0,350,351,1,0,0,0,351,367,1,0,0,0,352,350,1,0,0,0,353,
        355,5,69,0,0,354,353,1,0,0,0,355,358,1,0,0,0,356,354,1,0,0,0,356,
        357,1,0,0,0,357,359,1,0,0,0,358,356,1,0,0,0,359,363,5,16,0,0,360,
        362,5,69,0,0,361,360,1,0,0,0,362,365,1,0,0,0,363,361,1,0,0,0,363,
        364,1,0,0,0,364,366,1,0,0,0,365,363,1,0,0,0,366,368,3,14,7,0,367,
        356,1,0,0,0,367,368,1,0,0,0,368,372,1,0,0,0,369,371,5,69,0,0,370,
        369,1,0,0,0,371,374,1,0,0,0,372,370,1,0,0,0,372,373,1,0,0,0,373,
        375,1,0,0,0,374,372,1,0,0,0,375,376,5,43,0,0,376,33,1,0,0,0,377,
        378,5,18,0,0,378,383,3,36,18,0,379,380,5,59,0,0,380,382,3,36,18,
        0,381,379,1,0,0,0,382,385,1,0,0,0,383,381,1,0,0,0,383,384,1,0,0,
        0,384,389,1,0,0,0,385,383,1,0,0,0,386,388,5,69,0,0,387,386,1,0,0,
        0,388,391,1,0,0,0,389,387,1,0,0,0,389,390,1,0,0,0,390,392,1,0,0,
        0,391,389,1,0,0,0,392,393,3,14,7,0,393,35,1,0,0,0,394,397,3,50,25,
        0,395,396,5,13,0,0,396,398,3,50,25,0,397,395,1,0,0,0,397,398,1,0,
        0,0,398,37,1,0,0,0,399,400,5,19,0,0,400,404,3,50,25,0,401,403,5,
        69,0,0,402,401,1,0,0,0,403,406,1,0,0,0,404,402,1,0,0,0,404,405,1,
        0,0,0,405,407,1,0,0,0,406,404,1,0,0,0,407,408,3,14,7,0,408,39,1,
        0,0,0,409,410,5,20,0,0,410,411,5,67,0,0,411,412,5,11,0,0,412,413,
        3,50,25,0,413,414,5,13,0,0,414,417,3,50,25,0,415,416,5,21,0,0,416,
        418,3,50,25,0,417,415,1,0,0,0,417,418,1,0,0,0,418,422,1,0,0,0,419,
        421,5,69,0,0,420,419,1,0,0,0,421,424,1,0,0,0,422,420,1,0,0,0,422,
        423,1,0,0,0,423,425,1,0,0,0,424,422,1,0,0,0,425,426,3,14,7,0,426,
        41,1,0,0,0,427,430,5,22,0,0,428,429,5,15,0,0,429,431,3,50,25,0,430,
        428,1,0,0,0,430,431,1,0,0,0,431,43,1,0,0,0,432,434,5,29,0,0,433,
        435,3,50,25,0,434,433,1,0,0,0,434,435,1,0,0,0,435,45,1,0,0,0,436,
        437,5,67,0,0,437,446,5,57,0,0,438,443,3,48,24,0,439,440,5,59,0,0,
        440,442,3,48,24,0,441,439,1,0,0,0,442,445,1,0,0,0,443,441,1,0,0,
        0,443,444,1,0,0,0,444,447,1,0,0,0,445,443,1,0,0,0,446,438,1,0,0,
        0,446,447,1,0,0,0,447,448,1,0,0,0,448,449,5,58,0,0,449,47,1,0,0,
        0,450,455,3,50,25,0,451,452,5,31,0,0,452,453,3,50,25,0,453,454,7,
        2,0,0,454,456,1,0,0,0,455,451,1,0,0,0,455,456,1,0,0,0,456,49,1,0,
        0,0,457,458,3,52,26,0,458,51,1,0,0,0,459,464,3,54,27,0,460,461,5,
        39,0,0,461,463,3,54,27,0,462,460,1,0,0,0,463,466,1,0,0,0,464,462,
        1,0,0,0,464,465,1,0,0,0,465,53,1,0,0,0,466,464,1,0,0,0,467,472,3,
        56,28,0,468,469,5,38,0,0,469,471,3,56,28,0,470,468,1,0,0,0,471,474,
        1,0,0,0,472,470,1,0,0,0,472,473,1,0,0,0,473,55,1,0,0,0,474,472,1,
        0,0,0,475,476,5,40,0,0,476,479,3,56,28,0,477,479,3,58,29,0,478,475,
        1,0,0,0,478,477,1,0,0,0,479,57,1,0,0,0,480,483,3,60,30,0,481,482,
        7,3,0,0,482,484,3,60,30,0,483,481,1,0,0,0,483,484,1,0,0,0,484,59,
        1,0,0,0,485,488,3,62,31,0,486,487,7,4,0,0,487,489,3,62,31,0,488,
        486,1,0,0,0,488,489,1,0,0,0,489,61,1,0,0,0,490,495,3,64,32,0,491,
        492,7,5,0,0,492,494,3,64,32,0,493,491,1,0,0,0,494,497,1,0,0,0,495,
        493,1,0,0,0,495,496,1,0,0,0,496,63,1,0,0,0,497,495,1,0,0,0,498,503,
        3,66,33,0,499,500,7,6,0,0,500,502,3,66,33,0,501,499,1,0,0,0,502,
        505,1,0,0,0,503,501,1,0,0,0,503,504,1,0,0,0,504,65,1,0,0,0,505,503,
        1,0,0,0,506,507,5,51,0,0,507,510,3,66,33,0,508,510,3,68,34,0,509,
        506,1,0,0,0,509,508,1,0,0,0,510,67,1,0,0,0,511,514,3,70,35,0,512,
        513,5,54,0,0,513,515,3,66,33,0,514,512,1,0,0,0,514,515,1,0,0,0,515,
        69,1,0,0,0,516,520,3,72,36,0,517,519,3,28,14,0,518,517,1,0,0,0,519,
        522,1,0,0,0,520,518,1,0,0,0,520,521,1,0,0,0,521,71,1,0,0,0,522,520,
        1,0,0,0,523,536,5,64,0,0,524,536,5,63,0,0,525,536,5,65,0,0,526,536,
        5,34,0,0,527,536,5,35,0,0,528,536,5,30,0,0,529,536,3,46,23,0,530,
        536,5,67,0,0,531,532,5,55,0,0,532,533,3,50,25,0,533,534,5,56,0,0,
        534,536,1,0,0,0,535,523,1,0,0,0,535,524,1,0,0,0,535,525,1,0,0,0,
        535,526,1,0,0,0,535,527,1,0,0,0,535,528,1,0,0,0,535,529,1,0,0,0,
        535,530,1,0,0,0,535,531,1,0,0,0,536,73,1,0,0,0,64,77,84,89,92,97,
        106,121,128,135,140,146,163,166,170,174,178,183,189,197,203,210,
        215,218,223,237,247,257,269,296,303,310,317,322,324,331,338,345,
        350,356,363,367,372,383,389,397,404,417,422,430,434,443,446,455,
        464,472,478,483,488,495,503,509,514,520,535
    ]

class QuipoParser ( Parser ):

    grammarFileName = "QuipoParser.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "'<<'", "'>>'", "'<='", "'>='", 
                     "'<'", "'>'", "'~='", "'='", "'+'", "'-'", "'*'", "'/'", 
                     "'^'", "'('", "')'", "'['", "']'", "','", "'@'", "':'" ]

    symbolicNames = [ "<INVALID>", "INTEIRO", "REAL", "TEXTO_KW", "LOGICO", 
                      "FILEIRA", "FICHA", "TIPO", "EH", "VALE", "FIXO", 
                      "EM", "DE", "ATE", "RECEBE", "QUANDO", "CONTRARIO", 
                      "CONFORME", "SENDO", "DURANTE", "CONTE", "PULANDO", 
                      "BASTA", "RECEITA", "USA", "MUDA", "DA", "EXIGE", 
                      "GARANTE", "DEVOLVA", "DEVOLVIDO", "COM", "CASAS", 
                      "CASA", "VERDADE", "MENTIRA", "QUOCIENTE", "RESTO", 
                      "OP_E", "OP_OU", "OP_NAO", "OP_PONTO_INVALIDO", "ABRE", 
                      "FECHA", "MENOR_IG", "MAIOR_IG", "MENOR", "MAIOR", 
                      "DIFERENTE", "IGUAL", "MAIS", "MENOS", "VEZES", "BARRA", 
                      "POTENCIA", "APAR", "FPAR", "ACOL", "FCOL", "VIRGULA", 
                      "ARROBA", "DOIS_PONTOS", "ERRO_CIENTIFICO", "REAL_LIT", 
                      "INT_LIT", "TEXTO_LIT", "ERRO_TEXTO", "ID", "ERRO_SIMBOLO", 
                      "NL", "COMENTARIO", "ESPACO", "ERRO_CARACTERE" ]

    RULE_programa = 0
    RULE_item = 1
    RULE_declTipo = 2
    RULE_declFicha = 3
    RULE_campo = 4
    RULE_declReceita = 5
    RULE_param = 6
    RULE_bloco = 7
    RULE_sentenca = 8
    RULE_declaracao = 9
    RULE_tipo = 10
    RULE_tipoBase = 11
    RULE_atribuicao = 12
    RULE_alvo = 13
    RULE_seletor = 14
    RULE_condicional = 15
    RULE_conforme = 16
    RULE_ramo = 17
    RULE_opcao = 18
    RULE_durante = 19
    RULE_conte = 20
    RULE_interrupcao = 21
    RULE_retorno = 22
    RULE_chamada = 23
    RULE_argumento = 24
    RULE_expr = 25
    RULE_ou = 26
    RULE_e = 27
    RULE_nao = 28
    RULE_igualdade = 29
    RULE_relacional = 30
    RULE_aditiva = 31
    RULE_mult = 32
    RULE_unaria = 33
    RULE_potencia = 34
    RULE_posfixa = 35
    RULE_primaria = 36

    ruleNames =  [ "programa", "item", "declTipo", "declFicha", "campo", 
                   "declReceita", "param", "bloco", "sentenca", "declaracao", 
                   "tipo", "tipoBase", "atribuicao", "alvo", "seletor", 
                   "condicional", "conforme", "ramo", "opcao", "durante", 
                   "conte", "interrupcao", "retorno", "chamada", "argumento", 
                   "expr", "ou", "e", "nao", "igualdade", "relacional", 
                   "aditiva", "mult", "unaria", "potencia", "posfixa", "primaria" ]

    EOF = Token.EOF
    INTEIRO=1
    REAL=2
    TEXTO_KW=3
    LOGICO=4
    FILEIRA=5
    FICHA=6
    TIPO=7
    EH=8
    VALE=9
    FIXO=10
    EM=11
    DE=12
    ATE=13
    RECEBE=14
    QUANDO=15
    CONTRARIO=16
    CONFORME=17
    SENDO=18
    DURANTE=19
    CONTE=20
    PULANDO=21
    BASTA=22
    RECEITA=23
    USA=24
    MUDA=25
    DA=26
    EXIGE=27
    GARANTE=28
    DEVOLVA=29
    DEVOLVIDO=30
    COM=31
    CASAS=32
    CASA=33
    VERDADE=34
    MENTIRA=35
    QUOCIENTE=36
    RESTO=37
    OP_E=38
    OP_OU=39
    OP_NAO=40
    OP_PONTO_INVALIDO=41
    ABRE=42
    FECHA=43
    MENOR_IG=44
    MAIOR_IG=45
    MENOR=46
    MAIOR=47
    DIFERENTE=48
    IGUAL=49
    MAIS=50
    MENOS=51
    VEZES=52
    BARRA=53
    POTENCIA=54
    APAR=55
    FPAR=56
    ACOL=57
    FCOL=58
    VIRGULA=59
    ARROBA=60
    DOIS_PONTOS=61
    ERRO_CIENTIFICO=62
    REAL_LIT=63
    INT_LIT=64
    TEXTO_LIT=65
    ERRO_TEXTO=66
    ID=67
    ERRO_SIMBOLO=68
    NL=69
    COMENTARIO=70
    ESPACO=71
    ERRO_CARACTERE=72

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
            self.state = 77
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,0,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 74
                    self.match(QuipoParser.NL) 
                self.state = 79
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,0,self._ctx)

            self.state = 92
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if ((((_la - 6)) & ~0x3f) == 0 and ((1 << (_la - 6)) & 2305843009222306307) != 0):
                self.state = 80
                self.item()
                self.state = 89
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,2,self._ctx)
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt==1:
                        self.state = 82 
                        self._errHandler.sync(self)
                        _la = self._input.LA(1)
                        while True:
                            self.state = 81
                            self.match(QuipoParser.NL)
                            self.state = 84 
                            self._errHandler.sync(self)
                            _la = self._input.LA(1)
                            if not (_la==69):
                                break

                        self.state = 86
                        self.item() 
                    self.state = 91
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,2,self._ctx)



            self.state = 97
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==69:
                self.state = 94
                self.match(QuipoParser.NL)
                self.state = 99
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 100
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
            self.state = 106
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [7]:
                self.enterOuterAlt(localctx, 1)
                self.state = 102
                self.declTipo()
                pass
            elif token in [6]:
                self.enterOuterAlt(localctx, 2)
                self.state = 103
                self.declFicha()
                pass
            elif token in [23]:
                self.enterOuterAlt(localctx, 3)
                self.state = 104
                self.declReceita()
                pass
            elif token in [15, 17, 19, 20, 22, 29, 67]:
                self.enterOuterAlt(localctx, 4)
                self.state = 105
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

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuipoParser.ExprContext)
            else:
                return self.getTypedRuleContext(QuipoParser.ExprContext,i)


        def ATE(self):
            return self.getToken(QuipoParser.ATE, 0)

        def INTEIRO(self):
            return self.getToken(QuipoParser.INTEIRO, 0)

        def REAL(self):
            return self.getToken(QuipoParser.REAL, 0)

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
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 108
            self.match(QuipoParser.TIPO)
            self.state = 109
            self.match(QuipoParser.ID)
            self.state = 110
            self.match(QuipoParser.EH)
            self.state = 111
            _la = self._input.LA(1)
            if not(_la==1 or _la==2):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
            self.state = 112
            self.expr()
            self.state = 113
            self.match(QuipoParser.ATE)
            self.state = 114
            self.expr()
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
        self.enterRule(localctx, 6, self.RULE_declFicha)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 116
            self.match(QuipoParser.FICHA)
            self.state = 117
            self.match(QuipoParser.ID)
            self.state = 121
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==69:
                self.state = 118
                self.match(QuipoParser.NL)
                self.state = 123
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 124
            self.match(QuipoParser.ABRE)
            self.state = 128
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==69:
                self.state = 125
                self.match(QuipoParser.NL)
                self.state = 130
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 131
            self.campo()
            self.state = 140
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,9,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 133 
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    while True:
                        self.state = 132
                        self.match(QuipoParser.NL)
                        self.state = 135 
                        self._errHandler.sync(self)
                        _la = self._input.LA(1)
                        if not (_la==69):
                            break

                    self.state = 137
                    self.campo() 
                self.state = 142
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,9,self._ctx)

            self.state = 146
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==69:
                self.state = 143
                self.match(QuipoParser.NL)
                self.state = 148
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 149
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
        self.enterRule(localctx, 8, self.RULE_campo)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 151
            self.match(QuipoParser.ID)
            self.state = 152
            self.match(QuipoParser.EH)
            self.state = 153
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

        def tipoBase(self):
            return self.getTypedRuleContext(QuipoParser.TipoBaseContext,0)


        def EXIGE(self):
            return self.getToken(QuipoParser.EXIGE, 0)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuipoParser.ExprContext)
            else:
                return self.getTypedRuleContext(QuipoParser.ExprContext,i)


        def GARANTE(self):
            return self.getToken(QuipoParser.GARANTE, 0)

        def NL(self, i:int=None):
            if i is None:
                return self.getTokens(QuipoParser.NL)
            else:
                return self.getToken(QuipoParser.NL, i)

        def VIRGULA(self, i:int=None):
            if i is None:
                return self.getTokens(QuipoParser.VIRGULA)
            else:
                return self.getToken(QuipoParser.VIRGULA, i)

        def getRuleIndex(self):
            return QuipoParser.RULE_declReceita

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDeclReceita" ):
                return visitor.visitDeclReceita(self)
            else:
                return visitor.visitChildren(self)




    def declReceita(self):

        localctx = QuipoParser.DeclReceitaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_declReceita)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 155
            self.match(QuipoParser.RECEITA)
            self.state = 156
            self.match(QuipoParser.ID)
            self.state = 166
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==24:
                self.state = 157
                self.match(QuipoParser.USA)
                self.state = 158
                self.param()
                self.state = 163
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==59:
                    self.state = 159
                    self.match(QuipoParser.VIRGULA)
                    self.state = 160
                    self.param()
                    self.state = 165
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)



            self.state = 170
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==26:
                self.state = 168
                self.match(QuipoParser.DA)
                self.state = 169
                self.tipoBase()


            self.state = 174
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==27:
                self.state = 172
                self.match(QuipoParser.EXIGE)
                self.state = 173
                self.expr()


            self.state = 178
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==28:
                self.state = 176
                self.match(QuipoParser.GARANTE)
                self.state = 177
                self.expr()


            self.state = 183
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==69:
                self.state = 180
                self.match(QuipoParser.NL)
                self.state = 185
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 186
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


        def FILEIRA(self):
            return self.getToken(QuipoParser.FILEIRA, 0)

        def DE(self):
            return self.getToken(QuipoParser.DE, 0)

        def tipoBase(self):
            return self.getTypedRuleContext(QuipoParser.TipoBaseContext,0)


        def MUDA(self):
            return self.getToken(QuipoParser.MUDA, 0)

        def getRuleIndex(self):
            return QuipoParser.RULE_param

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParam" ):
                return visitor.visitParam(self)
            else:
                return visitor.visitChildren(self)




    def param(self):

        localctx = QuipoParser.ParamContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_param)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 189
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==25:
                self.state = 188
                self.match(QuipoParser.MUDA)


            self.state = 191
            self.match(QuipoParser.ID)
            self.state = 192
            self.match(QuipoParser.EH)
            self.state = 197
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,18,self._ctx)
            if la_ == 1:
                self.state = 193
                self.tipo()
                pass

            elif la_ == 2:
                self.state = 194
                self.match(QuipoParser.FILEIRA)
                self.state = 195
                self.match(QuipoParser.DE)
                self.state = 196
                self.tipoBase()
                pass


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
        self.enterRule(localctx, 14, self.RULE_bloco)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 199
            self.match(QuipoParser.ABRE)
            self.state = 203
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,19,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 200
                    self.match(QuipoParser.NL) 
                self.state = 205
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,19,self._ctx)

            self.state = 218
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if ((((_la - 15)) & ~0x3f) == 0 and ((1 << (_la - 15)) & 4503599627387061) != 0):
                self.state = 206
                self.sentenca()
                self.state = 215
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,21,self._ctx)
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt==1:
                        self.state = 208 
                        self._errHandler.sync(self)
                        _la = self._input.LA(1)
                        while True:
                            self.state = 207
                            self.match(QuipoParser.NL)
                            self.state = 210 
                            self._errHandler.sync(self)
                            _la = self._input.LA(1)
                            if not (_la==69):
                                break

                        self.state = 212
                        self.sentenca() 
                    self.state = 217
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,21,self._ctx)



            self.state = 223
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==69:
                self.state = 220
                self.match(QuipoParser.NL)
                self.state = 225
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 226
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


        def conforme(self):
            return self.getTypedRuleContext(QuipoParser.ConformeContext,0)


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
        self.enterRule(localctx, 16, self.RULE_sentenca)
        try:
            self.state = 237
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,24,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 228
                self.declaracao()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 229
                self.atribuicao()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 230
                self.chamada()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 231
                self.condicional()
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 232
                self.conforme()
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 233
                self.durante()
                pass

            elif la_ == 7:
                self.enterOuterAlt(localctx, 7)
                self.state = 234
                self.conte()
                pass

            elif la_ == 8:
                self.enterOuterAlt(localctx, 8)
                self.state = 235
                self.interrupcao()
                pass

            elif la_ == 9:
                self.enterOuterAlt(localctx, 9)
                self.state = 236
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

        def getRuleIndex(self):
            return QuipoParser.RULE_declaracao

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDeclaracao" ):
                return visitor.visitDeclaracao(self)
            else:
                return visitor.visitChildren(self)




    def declaracao(self):

        localctx = QuipoParser.DeclaracaoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_declaracao)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 239
            self.match(QuipoParser.ID)
            self.state = 240
            self.match(QuipoParser.EH)
            self.state = 241
            self.tipo()
            self.state = 247
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [9]:
                self.state = 242
                self.match(QuipoParser.VALE)
                self.state = 243
                self.expr()
                pass
            elif token in [10]:
                self.state = 244
                self.match(QuipoParser.FIXO)
                self.state = 245
                self.match(QuipoParser.EM)
                self.state = 246
                self.expr()
                pass
            elif token in [-1, 43, 69]:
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


    class TipoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return QuipoParser.RULE_tipo

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class TipoSimplesContext(TipoContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a QuipoParser.TipoContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def tipoBase(self):
            return self.getTypedRuleContext(QuipoParser.TipoBaseContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTipoSimples" ):
                return visitor.visitTipoSimples(self)
            else:
                return visitor.visitChildren(self)


    class TipoFileiraContext(TipoContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a QuipoParser.TipoContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def FILEIRA(self):
            return self.getToken(QuipoParser.FILEIRA, 0)
        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuipoParser.ExprContext)
            else:
                return self.getTypedRuleContext(QuipoParser.ExprContext,i)

        def ATE(self):
            return self.getToken(QuipoParser.ATE, 0)
        def DE(self):
            return self.getToken(QuipoParser.DE, 0)
        def tipoBase(self):
            return self.getTypedRuleContext(QuipoParser.TipoBaseContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTipoFileira" ):
                return visitor.visitTipoFileira(self)
            else:
                return visitor.visitChildren(self)



    def tipo(self):

        localctx = QuipoParser.TipoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_tipo)
        try:
            self.state = 257
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [1, 2, 3, 4, 67]:
                localctx = QuipoParser.TipoSimplesContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 249
                self.tipoBase()
                pass
            elif token in [5]:
                localctx = QuipoParser.TipoFileiraContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 250
                self.match(QuipoParser.FILEIRA)
                self.state = 251
                self.expr()
                self.state = 252
                self.match(QuipoParser.ATE)
                self.state = 253
                self.expr()
                self.state = 254
                self.match(QuipoParser.DE)
                self.state = 255
                self.tipoBase()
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


    class TipoBaseContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def INTEIRO(self):
            return self.getToken(QuipoParser.INTEIRO, 0)

        def REAL(self):
            return self.getToken(QuipoParser.REAL, 0)

        def TEXTO_KW(self):
            return self.getToken(QuipoParser.TEXTO_KW, 0)

        def LOGICO(self):
            return self.getToken(QuipoParser.LOGICO, 0)

        def ID(self):
            return self.getToken(QuipoParser.ID, 0)

        def getRuleIndex(self):
            return QuipoParser.RULE_tipoBase

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTipoBase" ):
                return visitor.visitTipoBase(self)
            else:
                return visitor.visitChildren(self)




    def tipoBase(self):

        localctx = QuipoParser.TipoBaseContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_tipoBase)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 259
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 30) != 0) or _la==67):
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
        self.enterRule(localctx, 24, self.RULE_atribuicao)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 261
            self.alvo()
            self.state = 262
            self.match(QuipoParser.RECEBE)
            self.state = 263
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
        self.enterRule(localctx, 26, self.RULE_alvo)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 265
            self.match(QuipoParser.ID)
            self.state = 269
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==60 or _la==61:
                self.state = 266
                self.seletor()
                self.state = 271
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


        def getRuleIndex(self):
            return QuipoParser.RULE_seletor

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class IndiceInteiroContext(SeletorContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a QuipoParser.SeletorContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ARROBA(self):
            return self.getToken(QuipoParser.ARROBA, 0)
        def INT_LIT(self):
            return self.getToken(QuipoParser.INT_LIT, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIndiceInteiro" ):
                return visitor.visitIndiceInteiro(self)
            else:
                return visitor.visitChildren(self)


    class IndiceNomeNegativoContext(SeletorContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a QuipoParser.SeletorContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ARROBA(self):
            return self.getToken(QuipoParser.ARROBA, 0)
        def MENOS(self):
            return self.getToken(QuipoParser.MENOS, 0)
        def ID(self):
            return self.getToken(QuipoParser.ID, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIndiceNomeNegativo" ):
                return visitor.visitIndiceNomeNegativo(self)
            else:
                return visitor.visitChildren(self)


    class IndiceInteiroNegativoContext(SeletorContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a QuipoParser.SeletorContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ARROBA(self):
            return self.getToken(QuipoParser.ARROBA, 0)
        def MENOS(self):
            return self.getToken(QuipoParser.MENOS, 0)
        def INT_LIT(self):
            return self.getToken(QuipoParser.INT_LIT, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIndiceInteiroNegativo" ):
                return visitor.visitIndiceInteiroNegativo(self)
            else:
                return visitor.visitChildren(self)


    class IndiceNomeContext(SeletorContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a QuipoParser.SeletorContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ARROBA(self):
            return self.getToken(QuipoParser.ARROBA, 0)
        def ID(self):
            return self.getToken(QuipoParser.ID, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIndiceNome" ):
                return visitor.visitIndiceNome(self)
            else:
                return visitor.visitChildren(self)


    class IndiceExprContext(SeletorContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a QuipoParser.SeletorContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ARROBA(self):
            return self.getToken(QuipoParser.ARROBA, 0)
        def APAR(self):
            return self.getToken(QuipoParser.APAR, 0)
        def expr(self):
            return self.getTypedRuleContext(QuipoParser.ExprContext,0)

        def FPAR(self):
            return self.getToken(QuipoParser.FPAR, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIndiceExpr" ):
                return visitor.visitIndiceExpr(self)
            else:
                return visitor.visitChildren(self)


    class FatiaContext(SeletorContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a QuipoParser.SeletorContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ARROBA(self):
            return self.getToken(QuipoParser.ARROBA, 0)
        def APAR(self):
            return self.getToken(QuipoParser.APAR, 0)
        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuipoParser.ExprContext)
            else:
                return self.getTypedRuleContext(QuipoParser.ExprContext,i)

        def ATE(self):
            return self.getToken(QuipoParser.ATE, 0)
        def FPAR(self):
            return self.getToken(QuipoParser.FPAR, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFatia" ):
                return visitor.visitFatia(self)
            else:
                return visitor.visitChildren(self)


    class CampoFichaContext(SeletorContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a QuipoParser.SeletorContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def DOIS_PONTOS(self):
            return self.getToken(QuipoParser.DOIS_PONTOS, 0)
        def ID(self):
            return self.getToken(QuipoParser.ID, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCampoFicha" ):
                return visitor.visitCampoFicha(self)
            else:
                return visitor.visitChildren(self)



    def seletor(self):

        localctx = QuipoParser.SeletorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 28, self.RULE_seletor)
        try:
            self.state = 296
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,28,self._ctx)
            if la_ == 1:
                localctx = QuipoParser.IndiceInteiroContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 272
                self.match(QuipoParser.ARROBA)
                self.state = 273
                self.match(QuipoParser.INT_LIT)
                pass

            elif la_ == 2:
                localctx = QuipoParser.IndiceNomeContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 274
                self.match(QuipoParser.ARROBA)
                self.state = 275
                self.match(QuipoParser.ID)
                pass

            elif la_ == 3:
                localctx = QuipoParser.IndiceInteiroNegativoContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 276
                self.match(QuipoParser.ARROBA)
                self.state = 277
                self.match(QuipoParser.MENOS)
                self.state = 278
                self.match(QuipoParser.INT_LIT)
                pass

            elif la_ == 4:
                localctx = QuipoParser.IndiceNomeNegativoContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 279
                self.match(QuipoParser.ARROBA)
                self.state = 280
                self.match(QuipoParser.MENOS)
                self.state = 281
                self.match(QuipoParser.ID)
                pass

            elif la_ == 5:
                localctx = QuipoParser.IndiceExprContext(self, localctx)
                self.enterOuterAlt(localctx, 5)
                self.state = 282
                self.match(QuipoParser.ARROBA)
                self.state = 283
                self.match(QuipoParser.APAR)
                self.state = 284
                self.expr()
                self.state = 285
                self.match(QuipoParser.FPAR)
                pass

            elif la_ == 6:
                localctx = QuipoParser.FatiaContext(self, localctx)
                self.enterOuterAlt(localctx, 6)
                self.state = 287
                self.match(QuipoParser.ARROBA)
                self.state = 288
                self.match(QuipoParser.APAR)
                self.state = 289
                self.expr()
                self.state = 290
                self.match(QuipoParser.ATE)
                self.state = 291
                self.expr()
                self.state = 292
                self.match(QuipoParser.FPAR)
                pass

            elif la_ == 7:
                localctx = QuipoParser.CampoFichaContext(self, localctx)
                self.enterOuterAlt(localctx, 7)
                self.state = 294
                self.match(QuipoParser.DOIS_PONTOS)
                self.state = 295
                self.match(QuipoParser.ID)
                pass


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


        def NL(self, i:int=None):
            if i is None:
                return self.getTokens(QuipoParser.NL)
            else:
                return self.getToken(QuipoParser.NL, i)

        def CONTRARIO(self):
            return self.getToken(QuipoParser.CONTRARIO, 0)

        def condicional(self):
            return self.getTypedRuleContext(QuipoParser.CondicionalContext,0)


        def getRuleIndex(self):
            return QuipoParser.RULE_condicional

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCondicional" ):
                return visitor.visitCondicional(self)
            else:
                return visitor.visitChildren(self)




    def condicional(self):

        localctx = QuipoParser.CondicionalContext(self, self._ctx, self.state)
        self.enterRule(localctx, 30, self.RULE_condicional)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 298
            self.match(QuipoParser.QUANDO)
            self.state = 299
            self.expr()
            self.state = 303
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==69:
                self.state = 300
                self.match(QuipoParser.NL)
                self.state = 305
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 306
            self.bloco()
            self.state = 324
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,33,self._ctx)
            if la_ == 1:
                self.state = 310
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==69:
                    self.state = 307
                    self.match(QuipoParser.NL)
                    self.state = 312
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                self.state = 313
                self.match(QuipoParser.CONTRARIO)
                self.state = 317
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==69:
                    self.state = 314
                    self.match(QuipoParser.NL)
                    self.state = 319
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                self.state = 322
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [15]:
                    self.state = 320
                    self.condicional()
                    pass
                elif token in [42]:
                    self.state = 321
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


    class ConformeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def CONFORME(self):
            return self.getToken(QuipoParser.CONFORME, 0)

        def expr(self):
            return self.getTypedRuleContext(QuipoParser.ExprContext,0)


        def ABRE(self):
            return self.getToken(QuipoParser.ABRE, 0)

        def ramo(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuipoParser.RamoContext)
            else:
                return self.getTypedRuleContext(QuipoParser.RamoContext,i)


        def FECHA(self):
            return self.getToken(QuipoParser.FECHA, 0)

        def NL(self, i:int=None):
            if i is None:
                return self.getTokens(QuipoParser.NL)
            else:
                return self.getToken(QuipoParser.NL, i)

        def CONTRARIO(self):
            return self.getToken(QuipoParser.CONTRARIO, 0)

        def bloco(self):
            return self.getTypedRuleContext(QuipoParser.BlocoContext,0)


        def getRuleIndex(self):
            return QuipoParser.RULE_conforme

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitConforme" ):
                return visitor.visitConforme(self)
            else:
                return visitor.visitChildren(self)




    def conforme(self):

        localctx = QuipoParser.ConformeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 32, self.RULE_conforme)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 326
            self.match(QuipoParser.CONFORME)
            self.state = 327
            self.expr()
            self.state = 331
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==69:
                self.state = 328
                self.match(QuipoParser.NL)
                self.state = 333
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 334
            self.match(QuipoParser.ABRE)
            self.state = 338
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==69:
                self.state = 335
                self.match(QuipoParser.NL)
                self.state = 340
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 341
            self.ramo()
            self.state = 350
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,37,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 343 
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    while True:
                        self.state = 342
                        self.match(QuipoParser.NL)
                        self.state = 345 
                        self._errHandler.sync(self)
                        _la = self._input.LA(1)
                        if not (_la==69):
                            break

                    self.state = 347
                    self.ramo() 
                self.state = 352
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,37,self._ctx)

            self.state = 367
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,40,self._ctx)
            if la_ == 1:
                self.state = 356
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==69:
                    self.state = 353
                    self.match(QuipoParser.NL)
                    self.state = 358
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                self.state = 359
                self.match(QuipoParser.CONTRARIO)
                self.state = 363
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==69:
                    self.state = 360
                    self.match(QuipoParser.NL)
                    self.state = 365
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                self.state = 366
                self.bloco()


            self.state = 372
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==69:
                self.state = 369
                self.match(QuipoParser.NL)
                self.state = 374
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 375
            self.match(QuipoParser.FECHA)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class RamoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def SENDO(self):
            return self.getToken(QuipoParser.SENDO, 0)

        def opcao(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuipoParser.OpcaoContext)
            else:
                return self.getTypedRuleContext(QuipoParser.OpcaoContext,i)


        def bloco(self):
            return self.getTypedRuleContext(QuipoParser.BlocoContext,0)


        def VIRGULA(self, i:int=None):
            if i is None:
                return self.getTokens(QuipoParser.VIRGULA)
            else:
                return self.getToken(QuipoParser.VIRGULA, i)

        def NL(self, i:int=None):
            if i is None:
                return self.getTokens(QuipoParser.NL)
            else:
                return self.getToken(QuipoParser.NL, i)

        def getRuleIndex(self):
            return QuipoParser.RULE_ramo

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRamo" ):
                return visitor.visitRamo(self)
            else:
                return visitor.visitChildren(self)




    def ramo(self):

        localctx = QuipoParser.RamoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 34, self.RULE_ramo)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 377
            self.match(QuipoParser.SENDO)
            self.state = 378
            self.opcao()
            self.state = 383
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==59:
                self.state = 379
                self.match(QuipoParser.VIRGULA)
                self.state = 380
                self.opcao()
                self.state = 385
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 389
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==69:
                self.state = 386
                self.match(QuipoParser.NL)
                self.state = 391
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 392
            self.bloco()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class OpcaoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuipoParser.ExprContext)
            else:
                return self.getTypedRuleContext(QuipoParser.ExprContext,i)


        def ATE(self):
            return self.getToken(QuipoParser.ATE, 0)

        def getRuleIndex(self):
            return QuipoParser.RULE_opcao

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOpcao" ):
                return visitor.visitOpcao(self)
            else:
                return visitor.visitChildren(self)




    def opcao(self):

        localctx = QuipoParser.OpcaoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 36, self.RULE_opcao)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 394
            self.expr()
            self.state = 397
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==13:
                self.state = 395
                self.match(QuipoParser.ATE)
                self.state = 396
                self.expr()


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


        def NL(self, i:int=None):
            if i is None:
                return self.getTokens(QuipoParser.NL)
            else:
                return self.getToken(QuipoParser.NL, i)

        def getRuleIndex(self):
            return QuipoParser.RULE_durante

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDurante" ):
                return visitor.visitDurante(self)
            else:
                return visitor.visitChildren(self)




    def durante(self):

        localctx = QuipoParser.DuranteContext(self, self._ctx, self.state)
        self.enterRule(localctx, 38, self.RULE_durante)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 399
            self.match(QuipoParser.DURANTE)
            self.state = 400
            self.expr()
            self.state = 404
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==69:
                self.state = 401
                self.match(QuipoParser.NL)
                self.state = 406
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 407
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

        def NL(self, i:int=None):
            if i is None:
                return self.getTokens(QuipoParser.NL)
            else:
                return self.getToken(QuipoParser.NL, i)

        def getRuleIndex(self):
            return QuipoParser.RULE_conte

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitConte" ):
                return visitor.visitConte(self)
            else:
                return visitor.visitChildren(self)




    def conte(self):

        localctx = QuipoParser.ConteContext(self, self._ctx, self.state)
        self.enterRule(localctx, 40, self.RULE_conte)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 409
            self.match(QuipoParser.CONTE)
            self.state = 410
            self.match(QuipoParser.ID)
            self.state = 411
            self.match(QuipoParser.EM)
            self.state = 412
            self.expr()
            self.state = 413
            self.match(QuipoParser.ATE)
            self.state = 414
            self.expr()
            self.state = 417
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==21:
                self.state = 415
                self.match(QuipoParser.PULANDO)
                self.state = 416
                self.expr()


            self.state = 422
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==69:
                self.state = 419
                self.match(QuipoParser.NL)
                self.state = 424
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 425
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

        def QUANDO(self):
            return self.getToken(QuipoParser.QUANDO, 0)

        def expr(self):
            return self.getTypedRuleContext(QuipoParser.ExprContext,0)


        def getRuleIndex(self):
            return QuipoParser.RULE_interrupcao

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInterrupcao" ):
                return visitor.visitInterrupcao(self)
            else:
                return visitor.visitChildren(self)




    def interrupcao(self):

        localctx = QuipoParser.InterrupcaoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 42, self.RULE_interrupcao)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 427
            self.match(QuipoParser.BASTA)
            self.state = 430
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==15:
                self.state = 428
                self.match(QuipoParser.QUANDO)
                self.state = 429
                self.expr()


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
        self.enterRule(localctx, 44, self.RULE_retorno)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 432
            self.match(QuipoParser.DEVOLVA)
            self.state = 434
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if ((((_la - 30)) & ~0x3f) == 0 and ((1 << (_la - 30)) & 197604148273) != 0):
                self.state = 433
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


        def VIRGULA(self, i:int=None):
            if i is None:
                return self.getTokens(QuipoParser.VIRGULA)
            else:
                return self.getToken(QuipoParser.VIRGULA, i)

        def getRuleIndex(self):
            return QuipoParser.RULE_chamada

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitChamada" ):
                return visitor.visitChamada(self)
            else:
                return visitor.visitChildren(self)




    def chamada(self):

        localctx = QuipoParser.ChamadaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 46, self.RULE_chamada)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 436
            self.match(QuipoParser.ID)
            self.state = 437
            self.match(QuipoParser.ACOL)
            self.state = 446
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if ((((_la - 30)) & ~0x3f) == 0 and ((1 << (_la - 30)) & 197604148273) != 0):
                self.state = 438
                self.argumento()
                self.state = 443
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==59:
                    self.state = 439
                    self.match(QuipoParser.VIRGULA)
                    self.state = 440
                    self.argumento()
                    self.state = 445
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)



            self.state = 448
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

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuipoParser.ExprContext)
            else:
                return self.getTypedRuleContext(QuipoParser.ExprContext,i)


        def COM(self):
            return self.getToken(QuipoParser.COM, 0)

        def CASAS(self):
            return self.getToken(QuipoParser.CASAS, 0)

        def CASA(self):
            return self.getToken(QuipoParser.CASA, 0)

        def getRuleIndex(self):
            return QuipoParser.RULE_argumento

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArgumento" ):
                return visitor.visitArgumento(self)
            else:
                return visitor.visitChildren(self)




    def argumento(self):

        localctx = QuipoParser.ArgumentoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 48, self.RULE_argumento)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 450
            self.expr()
            self.state = 455
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==31:
                self.state = 451
                self.match(QuipoParser.COM)
                self.state = 452
                self.expr()
                self.state = 453
                _la = self._input.LA(1)
                if not(_la==32 or _la==33):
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
        self.enterRule(localctx, 50, self.RULE_expr)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 457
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


        def OP_OU(self, i:int=None):
            if i is None:
                return self.getTokens(QuipoParser.OP_OU)
            else:
                return self.getToken(QuipoParser.OP_OU, i)

        def getRuleIndex(self):
            return QuipoParser.RULE_ou

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOu" ):
                return visitor.visitOu(self)
            else:
                return visitor.visitChildren(self)




    def ou(self):

        localctx = QuipoParser.OuContext(self, self._ctx, self.state)
        self.enterRule(localctx, 52, self.RULE_ou)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 459
            self.e()
            self.state = 464
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==39:
                self.state = 460
                self.match(QuipoParser.OP_OU)
                self.state = 461
                self.e()
                self.state = 466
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


        def OP_E(self, i:int=None):
            if i is None:
                return self.getTokens(QuipoParser.OP_E)
            else:
                return self.getToken(QuipoParser.OP_E, i)

        def getRuleIndex(self):
            return QuipoParser.RULE_e

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitE" ):
                return visitor.visitE(self)
            else:
                return visitor.visitChildren(self)




    def e(self):

        localctx = QuipoParser.EContext(self, self._ctx, self.state)
        self.enterRule(localctx, 54, self.RULE_e)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 467
            self.nao()
            self.state = 472
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==38:
                self.state = 468
                self.match(QuipoParser.OP_E)
                self.state = 469
                self.nao()
                self.state = 474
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

        def OP_NAO(self):
            return self.getToken(QuipoParser.OP_NAO, 0)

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
        self.enterRule(localctx, 56, self.RULE_nao)
        try:
            self.state = 478
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [40]:
                self.enterOuterAlt(localctx, 1)
                self.state = 475
                self.match(QuipoParser.OP_NAO)
                self.state = 476
                self.nao()
                pass
            elif token in [30, 34, 35, 51, 55, 63, 64, 65, 67]:
                self.enterOuterAlt(localctx, 2)
                self.state = 477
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

        def DIFERENTE(self):
            return self.getToken(QuipoParser.DIFERENTE, 0)

        def getRuleIndex(self):
            return QuipoParser.RULE_igualdade

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIgualdade" ):
                return visitor.visitIgualdade(self)
            else:
                return visitor.visitChildren(self)




    def igualdade(self):

        localctx = QuipoParser.IgualdadeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 58, self.RULE_igualdade)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 480
            self.relacional()
            self.state = 483
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==48 or _la==49:
                self.state = 481
                _la = self._input.LA(1)
                if not(_la==48 or _la==49):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 482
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

        def MENOR_IG(self):
            return self.getToken(QuipoParser.MENOR_IG, 0)

        def MAIOR(self):
            return self.getToken(QuipoParser.MAIOR, 0)

        def MAIOR_IG(self):
            return self.getToken(QuipoParser.MAIOR_IG, 0)

        def getRuleIndex(self):
            return QuipoParser.RULE_relacional

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRelacional" ):
                return visitor.visitRelacional(self)
            else:
                return visitor.visitChildren(self)




    def relacional(self):

        localctx = QuipoParser.RelacionalContext(self, self._ctx, self.state)
        self.enterRule(localctx, 60, self.RULE_relacional)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 485
            self.aditiva()
            self.state = 488
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 263882790666240) != 0):
                self.state = 486
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 263882790666240) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 487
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
        self.enterRule(localctx, 62, self.RULE_aditiva)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 490
            self.mult()
            self.state = 495
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==50 or _la==51:
                self.state = 491
                _la = self._input.LA(1)
                if not(_la==50 or _la==51):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 492
                self.mult()
                self.state = 497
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
        self.enterRule(localctx, 64, self.RULE_mult)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 498
            self.unaria()
            self.state = 503
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 13511005040541696) != 0):
                self.state = 499
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 13511005040541696) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 500
                self.unaria()
                self.state = 505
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
        self.enterRule(localctx, 66, self.RULE_unaria)
        try:
            self.state = 509
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [51]:
                self.enterOuterAlt(localctx, 1)
                self.state = 506
                self.match(QuipoParser.MENOS)
                self.state = 507
                self.unaria()
                pass
            elif token in [30, 34, 35, 55, 63, 64, 65, 67]:
                self.enterOuterAlt(localctx, 2)
                self.state = 508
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


        def POTENCIA(self):
            return self.getToken(QuipoParser.POTENCIA, 0)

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
        self.enterRule(localctx, 68, self.RULE_potencia)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 511
            self.posfixa()
            self.state = 514
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==54:
                self.state = 512
                self.match(QuipoParser.POTENCIA)
                self.state = 513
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
        self.enterRule(localctx, 70, self.RULE_posfixa)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 516
            self.primaria()
            self.state = 520
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==60 or _la==61:
                self.state = 517
                self.seletor()
                self.state = 522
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

        def DEVOLVIDO(self):
            return self.getToken(QuipoParser.DEVOLVIDO, 0)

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
        self.enterRule(localctx, 72, self.RULE_primaria)
        try:
            self.state = 535
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,63,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 523
                self.match(QuipoParser.INT_LIT)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 524
                self.match(QuipoParser.REAL_LIT)
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 525
                self.match(QuipoParser.TEXTO_LIT)
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 526
                self.match(QuipoParser.VERDADE)
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 527
                self.match(QuipoParser.MENTIRA)
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 528
                self.match(QuipoParser.DEVOLVIDO)
                pass

            elif la_ == 7:
                self.enterOuterAlt(localctx, 7)
                self.state = 529
                self.chamada()
                pass

            elif la_ == 8:
                self.enterOuterAlt(localctx, 8)
                self.state = 530
                self.match(QuipoParser.ID)
                pass

            elif la_ == 9:
                self.enterOuterAlt(localctx, 9)
                self.state = 531
                self.match(QuipoParser.APAR)
                self.state = 532
                self.expr()
                self.state = 533
                self.match(QuipoParser.FPAR)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





