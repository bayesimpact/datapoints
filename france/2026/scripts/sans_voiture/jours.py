from sources import *
fi=fixe;ci={c:i for i,c in enumerate(co.code)};n=len(co)
co=co.merge(pd.read_pickle('out/rp.pkl')[['code','C0','C_GE1']],how='left',on='code')
hor={j:[heures(h) for h in fi['h_'+j]] for j in J}
def charge(m): 
    r={}
    for j in J:
        z=np.load(f"out/v-{D[j]}-{m}-60-1026.npz");assert list(pd.read_pickle(f'out/r-{D[j]}-{m}-60-1026.pkl').code)==list(co.code);r[j]=(z['B'],z['R'])
    return r
R0,R1=charge('regul'),charge('resa')
def duree(B,R): return np.where((B>4*3600)&(R<22*3600),(R-B)/60,np.inf).min(0)
z5=lambda t=bool:np.zeros((n,5),t)
PI,L0,L1,DH,DJ,TR,FE=z5(),z5(float),z5(float),z5(),z5(),z5(),z5();ferme=[];mem={}
insee=fi.insee_com.values;gui={}
def guichets(v):
    if v not in gui: i=ci.get(v);gui[v]=np.flatnonzero((insee==v)|(pied[i] if i is not None else False))
    return gui[v]
def ligne(q,v,a,b):
    k=(q,v,a,b)
    if k not in mem: B,R=R1[J[q]];mem[k]=bool(((B[:,v]>=a+300)&(R[:,v]<=b-300)).any())
    return mem[k]
for q,j in enumerate(J):
    ouv=np.array([len(h)>0 for h in hor[j]]);PI[:,q]=(pied&ouv).any(1);L0[:,q]=duree(*R0[j]);L1[:,q]=duree(*R1[j])
    for i,c in enumerate(co.code):
        for o in off[c]:
            if j not in o['jours']: continue
            v=ci.get(o['vers']);k=guichets(o['vers'])
            for a,b in o['cr']:
                if b<=a: continue
                bon=any(min(b-600,y)-max(a+600,x)>=VIS for g_ in k for x,y in hor[j][g_])
                if bon: (DH if o['souple'] or b-a<=4*3600 else DJ)[i,q]=True
                elif len(k) and o['type']=='zonal': FE[i,q]=True;ferme.append((c,co.nom[i],o['nom'],j,a//60,b//60,[(fi.lib_fs[g_],fi['h_'+j][g_]) for g_ in k]))
                if v is not None and not bon and ligne(q,v,a,b): TR[i,q]=True
M=300
co['lignes_demi']=(PI|(L0<=M)).sum(1);co['lignes_jour']=(PI|np.isfinite(L0)).sum(1)
co['tout_demi']=(PI|(L1<=M)|DH).sum(1);co['tout_jour']=(PI|np.isfinite(L1)|DH|DJ|TR).sum(1)
co['a_pied']=PI.sum(1);co['ferme']=(FE&~(PI|(L1<=M)|DH)).sum(1);co['dom']=DH.sum(1)
i=d.argmin(1);co['proche_km']=d.min(1)/1000;co['proche']=fi.lib_fs.values[i]
geres={e for e in co.epci.unique() if any(off[c] for c in co.code[co.epci==e])};co['region']=co.epci.isin(geres)
co.to_pickle('out/final.pkl');pd.to_pickle(ferme,'out/ferme.pkl')
if __name__=='__main__':
    print('EPCI avec offre',len(geres),[co.nepci[co.epci==e].iloc[0] for e in geres if not str(co.nepci[co.epci==e].iloc[0]).startswith('CC')][:20])
    for nom,x in(('RNP Région',co[(co.LIBDENS_AAV=='Rural non périurbain')&co.region]),('RNP tout',co[co.LIBDENS_AAV=='Rural non périurbain']),('rural Région',co[co.LIBDENS_AAV.str.startswith('Rural')&co.region])):
        print('\n',nom,len(x),'hab',int(x.PMUN23.sum()),'sans voiture',round(x.C0.sum()),'sur',round(x.C0.sum()+x.C_GE1.sum()))
        for k in('lignes_demi','lignes_jour','tout_demi','tout_jour'): print('  ',k,{l:(int((x[k]==l).sum()),int(x.PMUN23[x[k]==l].sum()),round(x.C0[x[k]==l].sum())) for l in range(6)})
        print('   car à domicile mais guichet fermé un jour au moins',int((x.ferme>0).sum()),'; aucun trajet lignes → trajet avec réservation',int(((x.lignes_jour==0)&(x.tout_jour>0)).sum()),'; demi-journée gagnée',int(((x.lignes_demi==0)&(x.tout_demi>0)).sum()))
