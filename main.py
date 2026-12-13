import os
i=os.listdir('/input')[0];t=iter(open('/input/'+i).read().split());o=[];n=lambda:int(next(t))
for _ in range(n()):
 R,C=n(),n();g='#'.join(next(t)for _ in range(R));W=C+1;e=g.find('E');f=v={g.find('S')};a=0
 while f and e not in f:f={y for x in f for y in(x-1,x+1,x-W,x+W)if 0<=y<len(g)and g[y]!='#'}-v;v|=f;a+=1
 o.append(str(a if e in f else-1))
os.makedirs('/output',exist_ok=1);open('/output/'+i[:-3]+'.out','w').write('\n'.join(o))
