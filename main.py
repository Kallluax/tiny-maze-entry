import os;f,=os.listdir('/input');_,*t=open('/input/'+f).read().split();p=open('/output/'+f[:-3]+'.out','w')
while t:
 r,w=map(int,t[:2]);a='#'.join(t[2:2+r]);t=t[2+r:];f={a.find('S')};d=a.find('E');r=f;i=0
 while d not in f and f:i+=1;f={n for e in f for n in(e-w-1,e+w+1,e-1,e+1)if-1<n<len(a)and a[n]>'#'}-r;r|=f
 print(i if d in f else-1,file=p)