# Lit les deux fichiers d'horaires et garde, en colonnes, ce que le calcul lit pour n'importe quel jour.
import pandas as pd, numpy as np, sys
def sec(s):
    h=s.str.split(':',expand=True).astype(float); return (h[0]*3600+h[1]*60+h[2])
def lire(d,nom):
    s=pd.read_csv(d+'stops.txt',usecols=lambda c:c in('stop_id','stop_name','stop_lat','stop_lon'),dtype={'stop_id':str})
    t=pd.read_csv(d+'trips.txt',usecols=['trip_id','route_id','service_id'],dtype=str)
    r=pd.read_csv(d+'routes.txt',usecols=['route_id','agency_id','route_short_name','route_long_name','route_type'],dtype=str)
    x=pd.read_csv(d+'stop_times.txt',usecols=lambda c:c in('trip_id','arrival_time','departure_time','stop_id','stop_sequence','pickup_type','drop_off_type'),dtype={'trip_id':str,'stop_id':str,'arrival_time':str,'departure_time':str})
    for c in('pickup_type','drop_off_type'):
        if c not in x: x[c]=0
        x[c]=x[c].fillna(0).astype('int8')
    u=pd.unique(pd.concat([x.arrival_time,x.departure_time]).dropna());m=pd.Series(sec(pd.Series(u)).values,index=u)
    x['a']=x.arrival_time.map(m);x['d']=x.departure_time.map(m)
    print(nom,'passages',len(x),'sans heure',int(x.a.isna().sum()),flush=True)
    for z in(s,t,r,x):
        for c in('stop_id','trip_id','route_id','service_id'):
            if c in z: z[c]=nom+'|'+z[c]
    x=x.drop(columns=['arrival_time','departure_time'])
    cd=pd.read_csv(d+'calendar_dates.txt',dtype=str);cd['service_id']=nom+'|'+cd.service_id
    try: c=pd.read_csv(d+'calendar.txt',dtype=str);c['service_id']=nom+'|'+c.service_id
    except FileNotFoundError: c=None
    pd.to_pickle((s,t.merge(r),x,c,cd),f'out/{nom}.pkl')
lire({'jv':'jv/x/','sncf':'sncf/x/'}[sys.argv[1]],sys.argv[1])
