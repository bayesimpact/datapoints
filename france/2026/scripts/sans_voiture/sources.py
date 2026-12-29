# Croise, jour par jour, les lignes et trains, le transport à la demande et les heures d'ouverture des guichets.
import pandas as pd,numpy as np,json,re,os,unicodedata,sys
J=['lundi','mardi','mercredi','jeudi','vendredi'];D={'lundi':'2027-01-11','mardi':'2027-01-12','mercredi':'2027-01-13','jeudi':'2027-01-14','vendredi':'2027-01-15'}
VIS=3600;V=4000/3600/1.3;na=lambda s:unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode()
co=pd.DataFrame([dict(code=c['code'],nom=c['nom'],epci=c.get('codeEpci'),nepci=(c.get('epci') or {}).get('nom'),lon=(c.get('mairie')or c['centre'])['coordinates'][0],lat=(c.get('mairie')or c['centre'])['coordinates'][1]) for c in json.load(open('communes2.json'))])
g=pd.read_excel('dens/g2026.xlsx',header=4,dtype={'CODGEO':str})[['CODGEO','PMUN23','LIBDENS_AAV']];co=co.merge(g,left_on='code',right_on='CODGEO',how='left')
f=pd.read_csv('fs/liste.csv',sep=';',dtype=str);f['lat']=f.latitude.astype(float);f['lon']=f.longitude.astype(float);fixe=f[~f.format_fs.isin(['Bus_équivalent','Itinérante'])&f.lat.between(46,49.2)&f.lon.between(-.6,3.9)].reset_index(drop=True)
P=lambda t:np.c_[t.lon.values*np.cos(np.radians(47.5))*111195,t.lat.values*111195]
def heures(h): return [tuple(int(z[:2])*3600+int(z[3:])*60 for z in p) for p in re.findall(r'(\d\d:\d\d) - (\d\d:\d\d)',h if isinstance(h,str) else '')]
def hh(s):
    m=re.match(r'\s*(\d{1,2})\s*[Hh:]\s*(\d{0,2})',s or '');return int(m[1])*3600+int(m[2] or 0)*60 if m else None
def jours(s):
    s=na(s);j=['lundi','mardi','mercredi','jeudi','vendredi','samedi','dimanche']
    m=re.search(r'(?:du )?(\w+) au (\w+)',s)
    if m and m[1] in j and m[2] in j: return set(j[j.index(m[1]):j.index(m[2])+1])
    if 'tous les jours' in s: return set(j)
    return {x for x in j if x in s}
pc,pf=P(co),P(fixe);d=np.hypot(pc[:,None,0]-pf[None,:,0],pc[:,None,1]-pf[None,:,1]);pied=d/V<=1800
off={};inconnu=[]
for c in co.code:
    p=f'tad/{c}.json'
    if not os.path.exists(p): continue
    off[c]=[]
    for z in json.load(open(p)):
        for t in z['transports']:
            js=jours(t['days'] or '')
            cr=[(hh(x['departure']),hh(x['arrival'])) for x in t['global_times']]
            souple=False
            if not cr and t['times_type']=='horaires_fixes_detailles':
                # Un horaire par arrêt : toute arrivée suivie d'un retour plus tard, dans la même commune.
                dd={hh(h) for x in t['stop_points'] for h in x['times']['departures']};rr={hh(h) for x in t['stop_points'] for h in x['times']['arrivals']}
                cr=[(p,q) for p in dd for q in rr if p is not None and q is not None and q>p]
            if not cr and t['times_type']=='horaires_variables':
                souple=True;cr=[tuple(hh(h) for h in re.split(r'\s*-\s*',v)) for v in t['variable_times_slots']]
            if not js or not cr or any(None in x for x in cr): inconnu.append((c,z['label'],t['days'],t['times_type'],json.dumps(t['global_times'])[:80],json.dumps(t['variable_times_slots'])[:160]))
            # La Région rattache « Contres » (41) au code d'une commune du Cher du même nom.
            vers='41059' if (z['insee'],c[:2])==('18071','41') else z['insee']
            off[c].append(dict(vers=vers,nom=z['label'],jours=js,cr=cr,type=t['type'],souple=souple,ligne=t['connection'],flyer=z['flyer'],arrets=[x['name'] for x in t['stop_points']],var=t['variable_times_slots'],pts=t['stop_points']))
if __name__=='__main__':
    print('communes lues',len(off),'avec offre',sum(bool(v) for v in off.values()),'offres',sum(map(len,off.values())),'à lire à la main',len(inconnu))
    from collections import Counter
    print(Counter(o['type'] for v in off.values() for o in v));print(Counter(x[3] for x in inconnu));[print(x) for x in inconnu[:12]]
