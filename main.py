import os,bisect
[f]=os.listdir('/input')
o=''
for m in[*open('/input/'+f)][2::2]:
 a=[]
 for x in map(int,m.split()):a[(p:=bisect.bisect_left(a,x)):p+1]=x,
 o+=f'{len(a)}\n'
open('/output/'+f[:-2]+'out','w').write(o)