from os import listdir as l
from re import*
f=l('/input')[0]
open('/output/'+f[:-2]+'out','w').write(str(sum(map(int,findall(r'took=([0-9]{1,30})ms',open('/input/'+f).read())))))