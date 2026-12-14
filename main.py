import os,bisect
T,=os.listdir('/input')
s=open('/output/'+T[:-2]+'out','w')
for n in list(open('/input/'+T))[2::2]:
 i=[]
 for a in map(int,n.split()):y=bisect.bisect(i,a-1);i[y:y+1]=a,
 print(len(i),file=s)