from bisect import*
from glob import*
f,=glob('/input/*')
w=open('/output'+f[6:-2]+'out','w')
for l in list(open(f))[2::2]:
 s=[]
 for x in map(int,l.split()):i=bisect(s,x-1);s[i:i+1]=x,
 print(len(s),file=w)