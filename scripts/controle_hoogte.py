"""Vergelijkt het dak van het model met de laserhoogte (AHN, lokaal/dsm.npy). Draaien: python3 controle_hoogte.py"""
import json,os,sys,numpy as np
R=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,R+'/lokaal'); import lok
Z=np.load(R+'/../renders/scene.npz'); meta=json.loads(str(Z['meta'])); g=np.full((500,1300),-9.)          # hoogtekaart 0,05 m, x -32..33, y -3..22
for i,(n,k) in enumerate(meta):
    if not n.startswith(('Dak - kap',)): continue
    v,f=Z['v%d'%i]/1000,Z['f%d'%i]
    for m in Z['m%d'%i]:
        w=v@m[:3,:3].T+m[:3,3]/1000; t=w[f[:,:3]]
        for a,b,c in t:
            n_=max(2,int(max(np.linalg.norm(b-a),np.linalg.norm(c-a))/.045)); 
            if n_>1500: n_=1500
            s,q=np.meshgrid(np.linspace(0,1,n_),np.linspace(0,1,n_)); o=s+q<=1; p=a+(b-a)*s[o][:,None]+(c-a)*q[o][:,None]; j=((p[:,0]+32)/.05).astype(int); l=((p[:,1]+3)/.05).astype(int); ok=(j>=0)&(j<1300)&(l>=0)&(l<500); np.maximum.at(g,(l[ok],j[ok]),p[ok,2])
def vgl(nm,x0,x1,y0,y1):
    x,y=np.meshgrid(np.arange(x0,x1,.5),np.arange(y0,y1,.5)); h=lok.H(x,y)-lok.Z0; m=g[((y+3)/.05).astype(int),((x+32)/.05).astype(int)]; d=(h-m)[(m>0)&np.isfinite(h)]; print(end='' if len(d) else 'geen laserpunten: '+nm+'\n'); d=d if len(d) else np.array([np.nan]); print('%-28s %4d punten  laser-model mediaan %+.2f m, 80%% tussen %+.2f en %+.2f'%(nm,len(d),np.median(d),*np.percentile(d,(10,90))))
for a,b in((-30,-10),(-10,10),(10,30)): vgl('pleinzijde x %d..%d'%(a,b),a,b,8.6,13.2)
vgl('pleinzijde onderaan',-30,30,13.2,15.2); vgl('havenzijde (weinig punten)',-30,30,3,7.2)
x=np.arange(-29,30,.5); print('nok laser mediaan %.2f, model 19.33'%np.nanmedian(np.nanmax([lok.H(x,y)-lok.Z0 for y in(7.4,7.85,8.3)],0)))
print('goot laser mediaan %.2f, model 11.33'%np.nanmedian(lok.H(x,-.2)-lok.Z0))
