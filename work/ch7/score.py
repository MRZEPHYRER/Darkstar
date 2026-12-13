"""Theophany, framewise registration. The optical axes are in frame heights."""
from pathlib import Path
import numpy as np,json
from scipy.interpolate import PchipInterpolator
from scipy import ndimage as nd
root=Path(__file__).resolve().parent
code=(root.parent/'sound.py').read_text('utf8').split('np.save(')[0]
exec(code.replace('arange(0,115','arange(0,561').replace('print(f1,f2','if False: print(f1,f2'))
beat=(t-.424)*2.3-1088.
cues=json.loads((root.parent/'ch7timing/vii-cues.json').read_text('utf-8-sig'))
def norm(ch,j,k,d):return nd.gaussian_filter1d(scale(ch,j,k),d)
def ramp(l,r,z=beat):
 f=scale(z,l,r)
 return f*f*(3-2*f)
def path(rows):
 u=np.array(rows)
 g=PchipInterpolator(u[:,0],u[:,1:],axis=0)
 z=beat.clip(u[0,0],u[-1,0])
 return g(z),g.derivative()(z)
# Rotate the eccentrically cut ring through the frame. Prepare a tangent on the right.
star,dstar=path([
 [-.1,0,0,.331,-.04],[.6,.002,.004,.392,.093],[2.87,-.024,.038,.446,.42],
 [7.93,-.074,-.021,.315,.195],[12.25,.053,-.057,.287,-.07],
 [15.99,.136,.004,.371,-.16],[18.6,.278,.154,.529,-.29],
 [23.96,.296,.207,.61,-.32],[27.,.14,.529,.733,-.52],
 [31.9,-.09,.758,.86,-.42],[35,-.223,.68,.901,-.32],
 [39.92,-.364,.158,.62,.029],[44,-.263,-.022,.435,.29],
 [48,-.072,.0,.32,.38],[51.6,.027,-.025,.304,.24],
 [55.8,.098,-.021,.39,.18],[60,-.019,.042,.482,.19],
 [63.98,-.417,.139,.704,-.166],[66,-.635,.159,.793,-.12],
 [71,-.815,.016,.999,.023],[76,-.834,-.144,1.153,.127],
 [80,-.683,-.209,1.128,.227],[84,-.71,-.174,1.027,.174],
 [88,-.84,-.07,.979,.045],[93,-1.185,.142,1.241,-.128],
 [96,-1.52,.272,1.651,-.168],[101,-1.595,.394,1.864,-.223],
 [104,-1.58,.34,1.872,-.189],[109,-1.373,.112,1.545,-.123],
 [112,-1.11,.067,1.213,-.086],[118,-.93,-.095,1.183,.05],
 [122,-.667,-.201,1.096,.18],[126,-.622,-.104,.911,.105],
 [128,-.615,-.03,.876,.081],[194,-.6,0,.8,.08]])
girl,dgirl=path([
 [-.1,.0,.005,.032,-.44],[3.,-.023,.065,.071,-.176],
 [8.,-.078,-.031,.12,-.06],[12,.042,-.124,.182,.057],
 [16,.185,-.102,.219,.23],[20,.188,-.111,.208,.109],
 [24,.014,-.123,.096,.05],[28,-.152,-.164,.111,.6],
 [31.95,-.301,-.139,.142,.11],[36,-.092,-.209,.224,-.21],
 [40,.198,-.08,.29,-.38],[44,.079,-.063,.247,-.28],
 [48,-.061,-.104,.297,.04],[51,-.017,-.143,.391,.142],
 [56,.066,-.142,.482,.116],[59,.084,-.196,.633,.057],
 [62,.108,-.22,.791,-.07],[64,.129,-.135,.922,-.173],
 [71,.148,-.102,.94,-.28],[192,0,0,.1,0]])
# Mouth and lid close on different vowels. The last strand catches the nose of the arc.
face,dface=path([
 [-1,0,0,1.2,.0],[58,-.01,-.045,1.44,0.],[64,-.026,-.081,1.687,.01],
 [68,-.051,-.054,1.457,.75],[72,.001,-.06,1.549,1.],
 [78,.032,-.115,1.912,.34],[80,.008,-.13,1.761,.07],
 [87,.047,-.093,1.414,.81],[89,.019,-.087,1.512,.59],
 [95,-.02,-.104,1.96,.09],[98,.0,-.083,2.04,.7],[102,.006,-.041,1.787,.95],
 [105,.049,-.096,1.691,.39],[110,.002,-.04,1.462,0.],[113,-.024,-.081,1.638,.32],
 [119,-.013,-.094,2.291,.92],[124,-.008,-.046,2.886,.4],[128,.0,.0,3.16,.008],[193,0,0,1.5,.008]])
sounds=np.zeros((len(t),4))
lane=np.zeros((len(t),4))
bank=np.zeros((len(t),4))
for item in cues['root_changes']+cues['events']:
 k=item['kind'];b0=item['beat']
 delta=beat-b0
 i=item['frame']
 col={'root':0,'kick':1,'voice_fragment':2,'voice':2,'pluck':2,'glitch_tick':3}.get(k)
 if col is None:continue
 strength=1
 if k=='root' and b0>=64:strength=.39
 if k=='voice' and b0>=176:strength=.9
 power=strength*np.exp(-np.maximum(0,delta[i:])*[1.11,3.27,3.51,6.7][col])
 sounds[i:,col]=np.maximum(sounds[i:,col],power)
 if k in ('root','pluck','voice_fragment','voice'):
  lane[i:,0]=np.maximum(0,delta[i:])
  lane[i:,1]=b0
  lane[i:,2]=item.get('hz',(.5+.5*np.sin(b0*.66))*200+240)
  lane[i:,3]+=1.
for i,item in enumerate(cues['slices']):
 j=item['frame']; k=item['end_frame']
 bank[j:k,0]=i+1
 bank[j:k,1]=i%2 if i<28 else 0
 bank[j:k,2]=np.maximum(beat[j:k]-item['beat'],0)
 bank[j:k,3]=i//2
# Six different armatures, increasingly broken apart as the digital answers get shorter.
cuts=[
 (.15,.04,.47,-.146,-.01,-.12,.39,.09),(.07,-.013,.378,.137,.049,-.15,.436,-.18),
 (-.73,.0,.88,-.09,.01,-.05,.54,.2),(-.413,.16,.74,-.28,.05,-.107,.25,.43),
 (-.314,.073,.436,.44,.128,-.04,.174,-.18),(.061,-.124,.405,.017,.03,-.04,.366,-.19),
 (-.11,.69,.88,-.24,-.055,-.13,.175,.11),(-.73,.083,.94,-.125,.051,-.054,.4,.15),
 (.01,.01,.537,-.39,.005,-.258,.82,-.197),(.051,.019,.412,.12,.005,-.19,.603,.024),
 (-.925,.151,.984,-.17,.049,-.05,.712,.13),(-.98,.213,1.325,-.147,.154,-.11,.539,-.02),
 (.394,.039,.56,.345,-.146,-.074,.208,-.36),(.231,.076,.381,.361,.092,.008,.126,-.2),
 (.009,-.041,.278,.16,.005,-.114,.36,-.122),(.061,.005,.517,.518,.095,-.199,.64,-.136)]
for i,base in enumerate(cuts):
 sel=bank[:,0]==1+i
 u=bank[sel,2]
 o=1.-np.exp(-u*1.74)
 sign=(-1)**i
 star[sel]=np.array(base[:4])+np.column_stack((.079*sign*o,-.049*o,sign*.089*o,.175*sign*o))
 girl[sel]=np.array(base[4:])+np.column_stack((.039*sign*o,-.058*o,sign*.052*o,.27*sign*o))
 dstar[sel]=0;dgirl[sel]=0
 face[sel,2]=1.724+.776*o
 face[sel,3]=1.-.89*o
# Repeated plucks carve out the same circle, the unaccompanied syllables leave it open.
for i,item in enumerate(cues['slices'][16:],16):
 j=item['frame']; k=item['end_frame']
 u=bank[j:k,2]; birth=1.-np.exp(-u*1.9)
 j0=i//2-8
 if i<=27:
  sid=(-1)**j0
  am=float(i%2)
  rad=.189+.031*j0+.23*am-.096*(j0>=4)
  star[j:k]=np.column_stack((sid*(.19*(1.-.17*j0)+.049*birth),.031*np.sin(u+i),rad+.073*birth,u*.1))
  girl[j:k]=np.column_stack((star[j:k,0],star[j:k,1]-.036-.04*am+u*.008,.136+.132*am-.026*birth,.11*sid*(1.-birth)))
 else:
  z=beat[j:k]-184
  star[j:k]=np.column_stack((.0*z,.0*z,.109+.0135*z+.058*ramp(5,8,z),.0*z))
  girl[j:k]=np.column_stack((.0*z,.0*z-.025,.051+.009*z,.017*z))
 dstar[j:k]=0;dgirl[j:k]=0
data=np.zeros((len(t),68))
data[:,:20]=a
low=norm(channel(30,94),-39,-13,3.)
vox=norm(channel(290,880),-37,-13,6)
high=norm(channel(2500,8400),-53,-19,1.6)
air=norm(channel(8300,10750),-59,-24,1.2)
edge=nd.gaussian_filter1d(onset(channel(2600,10650),3,14,-43),1.)
data[:,20:28]=np.column_stack((low,vox,high,air,edge,vox,high,low))
data[:,28:]=np.column_stack((star,dstar,girl,dgirl,face,dface,sounds,lane,bank,low,vox,high,air))
np.save(root/'curves.npy',data.astype('f'))
print('VII',data.shape,'score range',beat[28408],beat[33416], 'beats')

