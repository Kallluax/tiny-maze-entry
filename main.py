import glob;f=glob.glob('/input/*')[0]
d=open(f).read().split()[1:];o=''
while d:
 r,c=map(int,d[:2]);g='#'.join(d[2:r+2]+['#'*c]);d=d[r+2:];s,e=map(g.find,'SE');v=s={s};k=0
 while s and{e}-s:s={p+x for p in s for x in(1,-1,-~c,~c)if g[p+x]>'#'}-v;v|=s;k+=1
 o+=f"{s and k or-1}\n"
open('/output/'+f[7:-2]+'out','w').write(o)