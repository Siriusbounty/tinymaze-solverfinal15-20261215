import glob,re;f,=glob.glob('/input/*');w=open(f'/output/{f[7:-2]}out','w').write;a=re.split('.* .*',open(f).read())[1:]
for g in a:
 C=g.index('\n',1);v=s=e=d=0
 for c in g:v+=v+(c>'#');s+=s+(c=='S');e+=e+(c=='E')
 while s*(s&e<1):v^=s;d+=1;s=(s<<C|s>>C|s<<1|s>>1)&v
 w(f'{s and d or-1}\n')