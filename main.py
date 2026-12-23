from os import*
from re import*
f=listdir('/input')[0]
open('/output/'+f[:-2]+'out','w').write(str(sum(map(int,findall('took=(\d+)ms',open('/input/'+f).read())))))