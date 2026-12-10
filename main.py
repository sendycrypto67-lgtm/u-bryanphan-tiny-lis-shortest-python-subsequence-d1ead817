from bisect import*
from glob import*
f=glob('/input/*')[0]
g=iter(open(f).read().split())
w=open('/output/'+f[7:-2]+'out','w')
for _ in[0]*int(next(g)):
 b=[]
 for _ in[0]*int(next(g)):
  j=bisect_left(b,x:=int(next(g)));b[j:j+1]=[x]
 print(len(b),file=w)
