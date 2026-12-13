from env import *
def bands(y):
    channels=[profile(eq(y,*pair),7,s=44) for pair in [(1200,3600),(3600,8200),(8200,13500)]]
    return np.array(channels)
def local(b,p):
    center=round((t0-389+b/rate)*sr/44)
    return p[:,center-100:center+340]
z=bands(m)
r=bands(a)
if __name__=='__main__':
 for b in np.r_[beats,beats[:15]+32]:
  w=local(b,z)
  h=local(b,r) if b<32 else w
  curve0=np.mean(h[:2],0)
  curve1=np.mean(np.minimum(h[:2],w[:2]-.5),0)
  print(f'{b:5.1f}',' '.join('%2d'%abs(k) for k in curve0[20:181:10]),' | ',' '.join('%2d'%abs(k) for k in curve1[180:420:15]))

