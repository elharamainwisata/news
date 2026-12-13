import sys,re,html,subprocess
def ls(i):
    t=subprocess.run(['curl','-sL',f'https://drive.google.com/embeddedfolderview?id={i}#list'],capture_output=True,text=True).stdout
    return [(u,html.unescape(n)) for u,n in re.findall(r'<a href="([^"]+)".*?<div class="flip-entry-title">(.*?)</div>',t,re.S)]
if __name__=='__main__':
    for u,n in ls(sys.argv[1]): print(n,'|',re.sub(r'.*/(folders|d)/','',u).split('/')[0].split('?')[0])
