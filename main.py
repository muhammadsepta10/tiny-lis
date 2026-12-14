from bisect import*
from glob import*
b,=glob('/input/*')
c=open('/output'+b[6:-2]+'out','w')
for n in list(open(b))[2::2]:
 i=[]
 for a in map(int,n.split()):y=bisect(i,a-1);i[y:y+1]=a,
 print(len(i),file=c)