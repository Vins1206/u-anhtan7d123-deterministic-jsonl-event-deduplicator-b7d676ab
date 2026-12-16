from json import*
from os import environ,listdir
e=environ.get;i=e("MAKEFUN_INPUT_DIR","/input");o=e("MAKEFUN_OUTPUT_DIR","/output");f=listdir(i)[0];d={}
for l in open(i+"/"+f,"rb").read().decode().split("\n"):
 try:r=loads(l,parse_constant=int);a=r["id"];t=r["ts"]
 except:continue
 if type(a)==str and a and type(t)==int and t>d.get(a,(-9e99,))[0]:d[a]=t,a,r
print(*(dumps(r,ensure_ascii=1,separators=",:")for t,a,r in sorted(d.values())),sep="\n",file=open(o+"/"+f[:-2]+"out","w"))
