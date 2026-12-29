import duckdb,pandas as pd
P="'rp/princ.parquet'"
d=duckdb.sql(f"""select GEO as code, CARS, OBS_VALUE v from {P} where GEO_OBJECT='COM' and year(TIME_PERIOD)=2023 and RP_MEASURE='DWELLINGS' and OCS='DW_MAIN' and CARS in ('C0','C_GE1') and L_STAY='_T' and TDW='_T' and NRG_SRC='_T' and CARPARK='_T' and NOR='_T' and TSH='_T' and BUILD_END='_T'""").df()
print(len(d),d.duplicated(['code','CARS']).sum());w=d.pivot(index='code',columns='CARS',values='v').reset_index()
g=pd.read_excel('dens/g2026.xlsx',header=4,dtype={'CODGEO':str})[['CODGEO','LIBDENS_AAV','PMUN23']].rename(columns={'CODGEO':'code'})
m=g.merge(w,how='left',on='code');print('sans donnée',m.C0.isna().sum())
def r(x): return round(100*x.C0.sum()/(x.C0.sum()+x.C_GE1.sum()),2)
f=m[~m.code.str.startswith('976')]
print('France hors Mayotte',{k:r(x) for k,x in f.groupby('LIBDENS_AAV')},r(f))
c=m[m.code.str[:2].isin(['18','28','36','37','41','45'])];print('Centre-Val de Loire',{k:(r(x),round(x.C0.sum()),len(x),int(x.PMUN23.sum())) for k,x in c.groupby('LIBDENS_AAV')},r(c),round(c.C0.sum()))
c.to_pickle('out/rp.pkl')
