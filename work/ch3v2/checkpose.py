from cutouts import *
from math import sqrt
score=np.load(Path(__file__).resolve().parents[1]/'ch3/curves.npy')
S=setup()
bounds=[10,10,10,10]
duet=[]
pref=None
for frame in range(12542,14216):
 b=(frame/60-.424)*2.3-448
 for m in range(1+int(47.8<b<63.9)):
  a,s,h=paint(S,b,bool(m),score[frame,25:28])
  yy,xx=np.where(a[::3,::3,0]>90)
  if xx.min()*3<6 or xx.max()*3>D-7 or yy.min()*3<6 or yy.max()*3>D-7:print('atlas near edge',frame,b)
  if b>=64:continue
  n=b-32
  xa=-.063-.167*sm(32,44,b)-.123*sm(47.9,51,b)+.122*sm(50,59,b)
  xb=.334-.168*sm(50,59,b)
  def songline(x):
   turn=sm(46,53.5,b)
   close=sm(54,64,b)
   y=.104*sin(2.07*x+.134*b+.48)-.068*cos(4.31*x-.146*b+.4)
   y+=.079*sin(.179*b)+.031*sin(7.01*x-.27*b+.85)*score[frame,22]
   y+=x*(.17-.42*turn)+.10-.074*turn
   y-=.11*sm(32,37,b)+.057*sm(47.95,50,b)-.046*sm(45.8,48,b)
   e=.075*sin(2.78*x+.122*b-1.37)-.053*cos(4.3*x-.101*b)+.112*sin(1.51*x-.131*b+1.5)+.023*sin(x*7.5-b*.267)
   y=e+(y-e)*sm(31.9,35.9,b)
   return y*(1-close)+(.037*x-.097)*close
  if b<60:
   y=songline(xb if m else xa)
   q=np.array([.5+y+(yy.min()*3-304)*.002*s,.5-y-(yy.max()*3-304)*.002*s,.89-(xx.max()*3-448)*.002,.89+(xx.min()*3-448)*.002])
   if q.min()<0:print(round(frame/60,3),q.round(3),b,m)
   bounds=np.minimum(bounds,q)
print('minimum margin',bounds)

