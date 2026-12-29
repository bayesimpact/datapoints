# Aller-retour dans la journée, de chaque mairie de la région vers un guichet France services ouvert.
import pandas as pd, numpy as np, json, sys, re, time
from numba import njit, prange, set_num_threads
set_num_threads(5)
JOUR=sys.argv[1]; RESA=sys.argv[2]=='resa'; VIS=int(sys.argv[3])*60 if len(sys.argv)>3 else 3600; RAY=float(sys.argv[4]) if len(sys.argv)>4 else 1026.
V=4000/3600/1.3   # 4 km/h, avec un détour de 30 % par rapport au vol d'oiseau
d=pd.Timestamp(JOUR); jn=['monday','tuesday','wednesday','thursday','friday','saturday','sunday'][d.day_of_week]; hj=['h_lundi','h_mardi','h_mercredi','h_jeudi','h_vendredi','h_samedi'][d.day_of_week]
S=[];X=[]
for n in('jv','sncf'):
    s,t,x,c,cd=pd.read_pickle(f'out/{n}.pkl'); D=d.strftime('%Y%m%d'); a=set()
    if c is not None: a|=set(c[(c[jn]=='1')&(c.start_date<=D)&(c.end_date>=D)].service_id)
    k=cd[cd.date==D]; a|=set(k[k.exception_type=='1'].service_id); a-=set(k[k.exception_type=='2'].service_id)
    t=t[t.service_id.isin(a)]; x=x[x.trip_id.isin(set(t.trip_id))].copy(); S.append(s);X.append(x); print(n,JOUR,'courses',len(t),flush=True)
s=pd.concat(S).drop_duplicates('stop_id'); s=s[(s.stop_lat.between(46,49.2))&(s.stop_lon.between(-.6,3.9))]
x=pd.concat(X); x=x[x.stop_id.isin(set(s.stop_id))]; s=s[s.stop_id.isin(set(x.stop_id))].reset_index(drop=True)
ids=pd.Series(s.index,index=s.stop_id); x['s']=x.stop_id.map(ids).astype('int32'); x=x.sort_values(['trip_id','stop_sequence'],kind='stable'); tr=pd.factorize(x.trip_id)[0]
ok={0,3}|({2} if RESA else set()); pu=x.pickup_type.isin(ok).values; do=x.drop_off_type.isin(ok).values
m=tr[1:]==tr[:-1]; sv=x.s.values
C=dict(ds=sv[:-1][m],as_=sv[1:][m],dt=x.d.values[:-1][m],at=x.a.values[1:][m],tr=tr[:-1][m],pu=pu[:-1][m],do=do[1:][m])
o=np.lexsort((C['at'],C['dt'])); C={k:v[o] for k,v in C.items()}; NT=tr.max()+1; NS=len(s); print('arrêts',NS,'tronçons',len(o),flush=True)
lat0=np.cos(np.radians(47.5)); P=lambda la,lo:np.c_[np.asarray(lo)*lat0*111195,np.asarray(la)*111195]
ps=P(s.stop_lat,s.stop_lon)
def voisins(A,B,r):
    # paires (i,j) à moins de r mètres, par cases
    from collections import defaultdict
    g=defaultdict(list)
    for j,(a,b) in enumerate(B): g[int(a//r),int(b//r)].append(j)
    I=[];J=[];W=[]
    for i,(a,b) in enumerate(A):
        u,v=int(a//r),int(b//r)
        for p in(-1,0,1):
            for q in(-1,0,1):
                for j in g.get((u+p,v+q),()):
                    l=np.hypot(a-B[j][0],b-B[j][1])
                    if l<=r: I.append(i);J.append(j);W.append(l/V)
    I=np.array(I,int);J=np.array(J,np.int32);W=np.array(W,float); ptr=np.searchsorted(I,np.arange(len(A)+1)); return ptr,J,W
fp,fj,fw=voisins(ps,ps,500.); fw=np.maximum(fw,0)+120
com=[c for c in json.load(open('communes2.json'))]; co=pd.DataFrame(dict(code=[c['code'] for c in com],nom=[c['nom'] for c in com],pop=[c.get('population',0) for c in com],epci=[c.get('codeEpci') for c in com],lon=[(c.get('mairie')or c['centre'])['coordinates'][0] for c in com],lat=[(c.get('mairie')or c['centre'])['coordinates'][1] for c in com]))
pc=P(co.lat,co.lon); cp,cj,cw=voisins(pc,ps,RAY)
f=pd.read_csv('fs/liste.csv',sep=';',dtype=str); f['lat']=f.latitude.str.replace(',','.').astype(float); f['lon']=f.longitude.str.replace(',','.').astype(float)
f=f[~f.format_fs.isin(['Bus_équivalent','Itinérante'])&f.lat.between(46,49.2)&f.lon.between(-.6,3.9)&f[hj].notna()]
pf=P(f.lat,f.lon); near=np.array([np.min(np.hypot(*(pc-q).T))<40000 for q in pf]); f=f[near].reset_index(drop=True); pf=pf[near]
F=[];T=[]
for i,h in enumerate(f[hj]):
    for a,b in re.findall(r'(\d\d:\d\d) - (\d\d:\d\d)',h):
        a,b=[int(z[:2])*3600+int(z[3:])*60 for z in(a,b)]
        for t in range(a,b-VIS+1,900): F.append(i);T.append(t)
F=np.array(F,np.int64);T=np.array(T,float); gp,gj,gw=voisins(pf,ps,RAY); print('guichets ouverts',len(f),'créneaux',len(F),flush=True)
@njit(parallel=True,cache=False)
def tout(ds,as_,dt,at,tr,pu,do,NT,NS,fp,fj,fw,cp,cj,cw,gp,gj,gw,F,T,VIS,NC):
    nv=len(F); BB=np.full((nv,NC),-1e9); RR=np.full((nv,NC),1e9); n=len(ds)
    for v in prange(nv):
        L=np.full(NS,-1e9); B=np.full(NS,-1e9); ts=np.zeros(NT,np.bool_)
        for k in range(gp[F[v]],gp[F[v]+1]): L[gj[k]]=T[v]-gw[k]
        i1=np.searchsorted(dt,T[v])
        for c in range(i1-1,-1,-1):
            if not ts[tr[c]] and do[c] and at[c]<=L[as_[c]]: ts[tr[c]]=True
            if ts[tr[c]] and pu[c]:
                p=ds[c]
                if dt[c]>B[p]:
                    B[p]=dt[c]
                    for k in range(fp[p],fp[p+1]):
                        q=fj[k]; z=dt[c]-fw[k]
                        if z>L[q]: L[q]=z
        for o in range(NC):
            for k in range(cp[o],cp[o+1]):
                z=B[cj[k]]-cw[k]-60
                if z>BB[v,o]: BB[v,o]=z
        E=np.full(NS,1e9); A=np.full(NS,1e9); ts[:]=False; t0=T[v]+VIS
        for k in range(gp[F[v]],gp[F[v]+1]): E[gj[k]]=t0+gw[k]+60
        for c in range(np.searchsorted(dt,t0),n):
            if not ts[tr[c]] and pu[c] and E[ds[c]]<=dt[c]: ts[tr[c]]=True
            if ts[tr[c]] and do[c]:
                p=as_[c]
                if at[c]<A[p]:
                    A[p]=at[c]
                    for k in range(fp[p],fp[p+1]):
                        q=fj[k]; z=at[c]+fw[k]
                        if z<E[q]: E[q]=z
        for o in range(NC):
            for k in range(cp[o],cp[o+1]):
                z=A[cj[k]]+cw[k]
                if z<RR[v,o]: RR[v,o]=z
    return BB,RR
t0=time.time(); B,R=tout(C['ds'],C['as_'],C['dt'],C['at'],C['tr'],C['pu'],C['do'],NT,NS,fp,fj,fw,cp,cj,cw,gp,gj,gw,F,T,float(VIS),len(co)); print('calcul',round(time.time()-t0),'s',flush=True)
A=np.where((B>4*3600)&(R<22*3600),R-B,1e9); i=A.argmin(0); a=A.min(0); j=np.arange(len(co))
co['absence_min']=np.where(a<1e8,a/60,np.nan); co['depart']=np.where(a<1e8,B[i,j],np.nan); co['retour']=np.where(a<1e8,R[i,j],np.nan); co['visite']=np.where(a<1e8,T[i],np.nan); co['guichet']=np.where(a<1e8,f.id_fs.values[F[i]],None)
Q=np.hypot(pc[:,None,0]-pf[None,:,0],pc[:,None,1]-pf[None,:,1]); co['proche_km']=Q.min(1)/1000; co['proche']=f.id_fs.values[Q.argmin(1)]; co['arret']=(cp[1:]-cp[:-1])
np.savez_compressed(f'out/v-{JOUR}-{"resa" if RESA else "regul"}-{VIS//60}-{int(RAY)}.npz',B=B.astype('float32'),R=R.astype('float32'),F=F,T=T,fs=f.id_fs.values.astype(str),code=co.code.values.astype(str))
co.to_pickle(f'out/r-{JOUR}-{"resa" if RESA else "regul"}-{VIS//60}-{int(RAY)}.pkl')
w=co.proche_km*1000/V/60<=30; r=co.absence_min.notna(); print('communes',len(co),'| à pied',int(w.sum()),'| aller-retour possible',int((r&~w).sum()),'| aucun',int((~r&~w).sum()),'| habitants aucun',int(co['pop'][~r&~w].sum()))
