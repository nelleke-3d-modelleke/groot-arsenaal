"""lokale assen: x langs de havengevel naar het oostzuidoosten, y het gebouw in (noordnoordoost), oorsprong = midden havengevel, z = 0 = maaiveld = NAP + 3,8 m"""
import numpy as np,os
P=os.path.dirname(os.path.abspath(__file__)); a,h=77700,390400; O=np.array((77759.805,390319.585)); EX=np.array((.84163701,-.54004365)); EY=np.array((.54004365,.84163701)); Z0=3.8; D=np.load(P+'/dsm.npy'); T=np.load(P+'/dtm.npy')
def lok(X,Y): X,Y=np.asarray(X,float)-O[0],np.asarray(Y,float)-O[1]; return X*EX[0]+Y*EX[1],X*EY[0]+Y*EY[1]
def rd(x,y): x,y=np.asarray(x,float),np.asarray(y,float); return O[0]+x*EX[0]+y*EY[0],O[1]+x*EX[1]+y*EY[1]
def _v(A,x,y):
    X,Y=rd(x,y); i=((h-Y)*2).astype(int); j=((X-a)*2).astype(int); ok=(i>=0)&(i<A.shape[0])&(j>=0)&(j<A.shape[1]); return np.where(ok,A[i.clip(0,A.shape[0]-1),j.clip(0,A.shape[1]-1)],np.nan)
def H(x,y): return _v(D,x,y)
def HT(x,y): return _v(T,x,y)
