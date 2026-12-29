# Le fichier de la page : une ligne par commune, sa place sur la carte et ses jours avec et sans réservation.
import json,re,math,sys
from bilan import *
def ouverture(v,j,a,b): return max([min(b*60,y)-max(a*60,x) for g_ in guichets(v) for x,y in hor[j][g_]]+[-1])
nm=dict(zip(co.nom,co.code));perdu=set()
for c,nom,v,j,a,b,g in ferme:
    i=ci[c]
    if R[i] and not bon[i,J.index(j)] and all(min(b*60,heures(h)[k][1])-max(a*60,heures(h)[k][0])<=0 for _,h in g for k in range(len(heures(h)))): perdu.add(c)
print('jour perdu, guichet vraiment fermé',len(perdu))
fg=set(insee);bourg={c for c in co.code[co.perim&(co.tout_demi==0)] if off[c] and not any(len(guichets(o['vers'])) for o in off[c])};print('bourg sans guichet fixe',len(bourg),'commun avec perdu',len(bourg&perdu))
W=600;k=math.cos(math.radians(47.4));x=co.lon*k;y=-co.lat;e=(W-12)/max(x.max()-x.min(),y.max()-y.min());X=((x-x.min())*e+6).round().astype(int);Y=((y-y.min())*e+6).round().astype(int)
fsn=lambda s:re.sub(r"^France [Ss]ervices (de la |de l'|de |d'|du )?",'',s).strip()
cl=lambda n:0 if n==0 else 1 if n<3 else 2
P=co.perim
d={'_':'Calcul : dépôt datapoints, dossier mobilite. Communes rurales où la Région organise le transport, semaine du 11 au 15 janvier 2027.',
 'taille':[int(X.max()+6),int(Y.max()+6)],
 'communes':[[r.nom,int(X[i]),int(Y[i]),int(r.lignes_demi),int(r.tout_demi),round(float(r.proche_km))] for i,r in co[P].iterrows()],
 'autres':[[int(X[i]),int(Y[i])] for i in co.index[~P]],
 'rural':int(co.LIBDENS_AAV.str.startswith('Rural').sum()),'habitants':int(H),'perdu':len(perdu),'bourg':len(bourg)}
import collections
print({k_:collections.Counter(cl(c[k_]) for c in d['communes']) for k_ in(3,4)},d['taille'],len(d['autres']))
json.dump(d,open(sys.argv[1],'w'),ensure_ascii=False,separators=(',',':'))
