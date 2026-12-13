"""VI. Pulse, scratch, strings and a moving point of tangency. Project timeline at 60 fps."""
from pathlib import Path
import numpy as np
import json
from scipy import ndimage as nd
from scipy.interpolate import PchipInterpolator
root=Path(__file__).resolve().parent
code=(root.parent/'sound.py').read_text('utf8').split('np.save(')[0]
exec(code.replace('arange(0,115','arange(0,481').replace('print(f1,f2','if False: print(f1,f2'))
start=.424+896/2.3
beat=(t-start)*2.3
def ramp(lo,hi,b=beat):
 u=np.clip((b-lo)/(hi-lo),0.,1.)
 return u*u*(3-2*u)
def norm(q,blur,first=0,last=184):
 lo,hi=np.percentile(q[(beat>first)&(beat<last)],[7,96])
 return nd.gaussian_filter1d(scale(q,lo,hi),blur)
def continuous(table):
 z=np.array(table)
 y=PchipInterpolator(z[:,0],z[:,1:])(np.clip(beat,z[0,0],z[-1,0]))
 return y,np.gradient(y,2.3/60,axis=0)
# Centre of the pin, radius of the star, tilt of the outer normal. Down is positive.
limb=[
 [-1,-.077,.005,2.18,.087],[0,-.099,.0088,2.146,.0816],
 [4,.128,-.032,1.846,-.183],[8,.21,.039,1.41,-.258],
 [12,.093,.12,1.14,.257],[16,.017,.017,1.068,.56],
 [21,.136,-.103,1.316,.37],[26,.436,-.017,1.87,-.18],
 [32,.311,.074,2.14,-.33],[37,.235,.019,1.79,-.238],
 [43,.147,-.122,1.304,.114],[48,.33,-.08,1.046,.279],
 [54,.389,.067,.913,.211],[60,.167,.029,.82,-.092],[63.96,.178,-.073,.84,-.068],
 [68,.355,-.057,.963,.16],[73,.385,.036,1.31,.36],
 [80,.21,-.024,1.526,.856],[85,.105,-.172,1.865,1.27],
 [92,.169,-.069,2.57,1.817],[96,.071,-.123,2.944,1.95],
 [102,-.029,-.183,2.676,1.717],[108,.042,-.148,2.306,1.31],
 [113,.207,-.106,1.735,1.089],[120,.107,-.138,1.152,1.316],
 [125.68,-.026,-.103,.963,1.842],[128,-.135,-.048,.882,2.01]]
# On the orchestral rise compose from the centre. Counter-move in the last two bars.
for b0,x0,y0,r,theta in [
 (132,.082,-.497,.631,2.115),(138,.114,-.213,.467,2.47),
 (144,.022,-.066,.363,2.865),(150,-.156,.025,.325,3.56),
 (157,-.088,.048,.339,4.79),(163,.026,.017,.373,5.57),
 (170,.082,-.062,.427,6.15),(175,.017,-.015,.489,6.72),
 (180,0,.0,.79,7.45),(183.95,0,.0,1.071,7.87),(193,0,0,1.078,7.95)]:
 limb.append([b0,x0+r*np.cos(theta),y0+r*np.sin(theta),r,theta])
geo,rate=continuous(limb)
# A drawn palm passes its last contact to the right hand of the much smaller figure.
# The latter is always the single V2 cut, never doubled.
solo=[
 [-1,-.52,.36,.1,-.09],[28,-.59,.351,.93,.105],[32,-.447,.286,1.084,.096],
 [36,-.406,.183,1.158,.192],[42,-.296,.11,1.022,.226],
 [47,-.276,.135,1.091,.268],[51,-.339,.192,1.241,.147],
 [56,-.472,.25,1.39,.081],[60,-.35,.231,1.25,.186],[64,-.413,.108,1.06,.184],
 [69,-.421,.202,.885,.19],[74,-.645,.519,.771,.019],[80,-.736,.692,.646,-.2],[192,-.76,.79,.6,0]]
palm,dpalm=continuous(solo)
dancer=[
 [-2,-.109,.071,.162,.15],[62,-.109,.071,.162,.15],[68,-.103,.019,.175,.13],
 [72,-.227,.032,.179,.107],[78,-.329,-.042,.182,-.193],
 [84,-.376,-.096,.177,-.293],[90,-.238,.042,.159,-.064],
 [96,-.099,.106,.123,.09],[102,-.231,.134,.115,.23],
 [108,-.314,.06,.132,.259],[114,-.257,.025,.147,.164],
 [121,-.154,.096,.122,.019],[125.66,-.213,.159,.115,-.116],
 [128,-.31,.217,.11,-.36],[133,-.467,.174,.103,-.691],
 [138,-.547,.107,.095,-1.082],[144,-.572,.192,.079,-1.986],
 [151,-.436,.371,.065,-2.90],[158,-.082,.424,.053,-3.75],
 [166,.318,.36,.043,-4.741],[173,.645,-.218,.023,-6.1],
 [184,.926,-.421,.007,-6.7],[193,.94,-.431,.006,-6.71]]
girl,dgirl=continuous(dancer)
voice=norm(channel(326,700),5,0,66)
hush=norm(channel(1220,4440),3.5,0,65)
choir=norm(channel(220,470),13)
shadow=norm(channel(43,101),4,64,183)
air=channel(6400,9800)
wind=nd.gaussian_filter1d(scale(air,-55,-21),8)
crackle=nd.gaussian_filter1d(onset(air,3,10,-57),1.15)
rising=norm(channel(1440,5530),12,112,184)
grain=norm(channel(88,176),5,64,110)
cues=json.loads((root.parent/'ch6timing/vi-cues.json').read_text('utf-8-sig'))
bass=np.zeros((len(t),4))
for i,item in enumerate(cues['bass']):
 delta=beat-item['beat']
 mask=delta>=-.017
 bass[mask,1]=bass[mask,0]
 bass[mask,0]=delta[mask]
 bass[mask,2]=i+1
 bass[mask,3]=np.minimum(1.1,10**((item['peak_db']+6)/20))
print('Bass cues', len(cues['bass']))
breath=np.zeros((len(t),4))
path=root.parent/'ch6voice/voice.csv'
if path.exists():
 notes=np.loadtxt(path,delimiter=',',skiprows=1)
 for time,end,w,g in notes:
  at=(t-time)*2.3
  ring=ramp(-.04,.106,at)*np.exp(-np.maximum(0,at-.106)*3.7)*w
  breath[:,0]+=ring
  breath[:,1]+=ramp(-.03,.163,at)*ramp(.24,-.01,(t-end)*2.3)*w
  breath[:,2]+=ramp(0,.972,at)
  breath[:,3]=np.where(at>=0,g,breath[:,3])
 print('Syllables',len(notes))
else:print('Voice cue data pending')
data=np.zeros((len(t),68))
data[:,:20]=a
data[:,20:28]=np.column_stack((voice,hush,choir,shadow,crackle,wind,rising,grain))
# tones 0-2,3,4-5,6-7,8,9
data[:,28:40]=np.column_stack((geo,rate,breath))
data[:,40:44]=np.column_stack((voice,hush,choir,shadow))
data[:,44:52]=np.column_stack((palm,dpalm))
data[:,52:60]=np.column_stack((girl,dgirl))
data[:,60:64]=bass
data[:,64:68]=np.column_stack((crackle,wind,rising,grain))
old=np.load(root.parent/'ch5v2/curves.npy')
for sl in (slice(0,20),slice(40,64)):
 w=ramp(5.3,6.9)[:len(old),None]
 data[:len(old),sl]=(1-w)*old[:,sl]+w*data[:len(old),sl]
np.save(root/'curves.npy',data.astype('f'))
print('Start %.6f, handoff %.6f'%(start,start+192/2.3))
marks=[[(sec-start)*2.3,i%5,w,g] for i,(sec,stop,w,g) in enumerate(notes)]
for i,p in enumerate(cues['bass']):
 if p['beat']<129:marks.append([p['beat'],i,.75,10])
for j,b0 in enumerate([108,112,116,120,124,126,128,132,136,140,144,146,148,150,152,154,156,158,160,162,164,166,168,170,172,174,176,178,180,182]):
 marks.append([b0,j,1.,16])
np.save(root/'strokes.npy',np.array(sorted(marks),dtype='f'))
print('Stroke banks',len(marks))
