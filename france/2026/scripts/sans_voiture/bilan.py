from jours import *
offre=np.array([len(off[c])>0 for c in co.code]);part=co.assign(o=offre).groupby('epci').o.transform('mean')
R=co.LIBDENS_AAV.str.startswith('Rural')&(part>=.5);S=co[R].copy();N=len(S);H=S.PMUN23.sum();C=S.C0.sum()
print('périmètre',N,'communes',int(H),'habitants',round(C),'ménages sans voiture ; rural total',int(co.LIBDENS_AAV.str.startswith('Rural').sum()),'EPCI',S.epci.nunique())
for k in('lignes_demi','lignes_jour','tout_demi','tout_jour'):
    b=pd.cut(S[k],[-1,0,2,4,5],labels=['0','1-2','3-4','5']);print(k,{l:(int((b==l).sum()),round(100*(b==l).mean(),1),round(100*S.PMUN23[b==l].sum()/H,1),round(100*S.C0[b==l].sum()/C,1)) for l in b.cat.categories})
print('gagnent avec réservation',int(((S.lignes_demi==0)&(S.tout_demi>0)).sum()))
bon=(PI|(L1<=M)|DH);u={}
for c,nom,v,j,a,b,g in ferme:
    i=ci[c]
    if R[i] and not bon[i,J.index(j)]: u.setdefault((v,j,tuple(g)),{}).setdefault((a,b),set()).add(nom)
tot=set()
for (v,j,g),w in sorted(u.items(),key=lambda z:-len(set().union(*z[1].values()))):
    s=set().union(*w.values());tot|=s;print(len(s),v,j,{f'{a//60}h{a%60:02d}-{b//60}h{b%60:02d}':len(x) for (a,b),x in list(w.items())[:3]},g[:2],sorted(s)[:5])
print('communes qui perdent un jour',len(tot))
co['perim']=R;co.to_pickle('out/final.pkl')
