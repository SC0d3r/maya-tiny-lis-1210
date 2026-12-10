import os,bisect
f,=os.listdir('/input')
b=open('/output/'+f[:-2]+'out','w')
for r in[*open('/input/'+f)][2::2]:
 a=[]
 for n in map(int,r.split()):a[(s:=bisect.bisect_left(a,n)):s+1]=n,
 print(len(a),file=b)
