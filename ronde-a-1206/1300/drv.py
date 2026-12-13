import sys,re,subprocess,os
def ls(i):
    t=subprocess.run(["curl","-s","-m","25",f"https://drive.google.com/embeddedfolderview?id={i}#list"],capture_output=True,text=True).stdout
    return [(n,u) for u,n in re.findall(r'<a href="([^"]+)".*?flip-entry-title">([^<]+)<',t,re.S)]
out=[]
for fid,tag in [("104R-AKoF4cXPpDsrMqr8jGy5slV7E8-2","L"),("1BTVbzfqbYmpsttSf33uqV8mjDDKlZp_N","Q"),("1fhPrChDGk0mudve5erl4CEvu7bxrxGyA","Z")]:
    r=ls(fid); f=[(n,u.split('/d/')[1].split('/')[0]) for n,u in r if '/file/d/' in u and re.search(r'\.(jpe?g|png)',n,re.I)]
    print(tag,len(r),len(f),[n for n,u in r if '/folders/' in u][:5])
    for k,(n,i) in enumerate(f[::max(1,len(f)//8)][:8]):
        subprocess.run(["curl","-s","-m","20","-o",f"d_{tag}{k}.jpg",f"https://drive.google.com/thumbnail?id={i}&sz=w640"]+["-L"])
        out.append((f"d_{tag}{k}.jpg",n,i))
open('drv.txt','w').write("".join(" | ".join(x)+"\n" for x in out))
