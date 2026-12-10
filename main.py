import os,bisect
f,=os.listdir('/input')
s=''
for l in[*open('/input/'+f)][2::2]:
 a=[]
 for x in map(int,l.split()):a[(p:=bisect.bisect_left(a,x)):p+1]=x,
 s+=f'{len(a)}\n'
open('/output/'+f[:-2]+'out','w').write(s)