import sys,subprocess
from concurrent.futures import ThreadPoolExecutor
rows=[l.rstrip('\n').rsplit(' | ',1) for l in open('raw/idx.tsv')]
def dl(i):
    out=f'raw/full/{i}.jpg'
    subprocess.run(['curl','-sL','-m','60','-o',out,f'https://drive.google.com/uc?export=download&id={rows[i-1][1]}'])
with ThreadPoolExecutor(8) as ex: list(ex.map(dl,[int(x) for x in sys.argv[1:]]))
