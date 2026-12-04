import json,os,re,sys
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda w:w!='I'and w[0].isupper()
L=lambda s:' '.join(x.lower()for x in W(s))
a=sys.argv
if len(a)>2:i,o=a[1],a[2]
else:
 f=sorted(x for x in os.listdir('/input')if x[-3:]=='.in')[0];i='/input/'+f;o='/output/'+f[:-3]+'.out';os.makedirs('/output',exist_ok=1)
d=json.load(open(i));m=d['message'];s={w.lower()for w in W(m)if len(w)>2}
u=[x[6:]for x in d['history']if x[0]=='u'];c=[x[11:]for x in d['history']if x[0]=='c']
r=[]
for l in u:
 if any(len(w)>2 and w.lower()in s for w in W(l)):r+=[w for w in W(l)if N(w)]
p=M[d['mood']].capitalize()+', '+d['name']
if r:p+=', I remember '+' and '.join(r)
p+='. I am here for you.'
if c and L(p)==L(c[-1]):p+=' again'
open(o,'w').write(json.dumps({'reply':p,'remember':['mentioned '+w for w in W(m)if N(w)]})+'\n')
