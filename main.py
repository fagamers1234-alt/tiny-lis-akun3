import bisect,os
d='/input/';f=os.listdir(d)[0];i=map(int,open(d+f).read().split());g=next;w=open('/output/'+f[:-2]+'out','w')
for _ in[0]*g(i):
 d=[]
 for _ in[0]*g(i):j=bisect.bisect_left(d,x:=g(i));d[j:j+1]=x,
 print(len(d),file=w)
