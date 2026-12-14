from glob import glob;s=open(o:=glob('/input/*')[0]);t=open(o.replace('in','out'),'w')
for i in range(int(next(s))):
 r,c=map(int,next(s).split());c+=1;r=''.join(next(s)for i in range(r))+'#'*c;i,e=map(r.index,'SE');p=[i];o={i:0}
 for i in p:
  for n in i+c,i-c,i+1,i-1:
   if r[n]>'#'and n not in o:o[n]=o[i]+1;p.append(n)
 print(o.get(e,-1),file=t)
