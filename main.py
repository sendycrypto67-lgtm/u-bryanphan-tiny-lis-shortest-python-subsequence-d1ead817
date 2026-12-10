from bisect import*
import os
I=os.getenv('MAKEFUN_INPUT_DIR','/input')
O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0]
g=iter(open(I+'/'+f).read().split())
w=open(O+'/'+f[:-2]+'out','w')
for _ in[0]*int(next(g)):
 b=[]
 for _ in[0]*int(next(g)):
  j=bisect_left(b,x:=int(next(g)));b[j:j+1]=[x]
 print(len(b),file=w)
