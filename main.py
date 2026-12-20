from os import chdir,getenv,listdir
from re import findall
chdir(getenv('MAKEFUN_INPUT_DIR','/input'))
f=listdir()[0]
s=sum(map(int,findall(r'took=(\d{1,30})ms',open(f).read())))
chdir(getenv('MAKEFUN_OUTPUT_DIR','/output'))
open(f[:-2]+'out','w').write(str(s))
