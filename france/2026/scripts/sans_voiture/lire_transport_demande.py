# Lit l'offre « Rémi+ à la demande » de chaque commune de la région, une réponse par fichier. Reprend où il en est.
import json,os,sys,time,urllib.request
from concurrent.futures import ThreadPoolExecutor
D=os.path.dirname(os.path.abspath(__file__));O=D+'/tad';os.makedirs(O,exist_ok=True)
C=json.load(open(D+'/codes.json'));arret=[0]
def lire(c):
    f=f'{O}/{c}.json'
    if os.path.exists(f) or arret[0]>=8: return
    for essai in(1,2,3):
        try:
            r=urllib.request.Request(f'https://bo.remi-centrevaldeloire.fr/fr/api/tad?insee={c}',headers={'User-Agent':'Mozilla/5.0 (compatible; lecture-horaires/1.0)','Accept':'application/json'})
            b=urllib.request.urlopen(r,timeout=30).read();json.loads(b);open(f+'.t','wb').write(b);os.replace(f+'.t',f);arret[0]=0;break
        except Exception as e:
            print(c,essai,e,flush=True);time.sleep(5*essai)
    else: arret[0]+=1
    time.sleep(.25)
with ThreadPoolExecutor(2) as p: list(p.map(lire,C))
n=len([x for x in os.listdir(O) if x.endswith('.json')]);print('lues',n,'sur',len(C),'arrêt' if arret[0]>=8 else 'fin',flush=True)
