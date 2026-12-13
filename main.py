from os import getenv,listdir
i=getenv('MAKEFUN_INPUT_DIR','/input');o=getenv('MAKEFUN_OUTPUT_DIR','/output')
n=listdir(i)[0];s=iter(open(i+'/'+n).read().split());a=''
for _ in range(int(next(s))):
 r=int(next(s));w=int(next(s))+2
 g='#'*w+''.join('#'+next(s)+'#'for _ in[0]*r)+'#'*w;e=g.index('E');f={g.index('S')};v={*f};d=0
 while f and e not in f:
  f={x+k for x in f for k in(1,-1,w,-w)if g[x+k]!='#'and x+k not in v};v|=f;d+=1
 a+=str(d if e in f else-1)+'\n'
open(o+'/'+n[:-3]+'.out','w').write(a)
