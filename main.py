from bisect import*
from glob import*
p=glob('/input/*.in')[0]
a=[*map(int,open(p,'rb').read().split())]
r=[];i=1
for _ in range(a[0]):
 n=a[i];i+=1;t=[]
 for x in a[i:i+n]:
  j=bisect_left(t,x)
  if j==len(t):t.append(x)
  else:t[j]=x
 i+=n;r.append(len(t))
open('/output/'+p[7:-3]+'.out','w').write('\n'.join(map(str,r)))
