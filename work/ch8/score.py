"""Plenitude. Abscissae are absolute musical beats less 1280. Positions in paper heights."""
from pathlib import Path
import numpy as np,json
from scipy.interpolate import PchipInterpolator
from scipy import ndimage as nd
root=Path(__file__).resolve().parent
code=(root.parent/'sound.py').read_text('utf8').split('np.save(')[0]
exec(code.replace('arange(0,115','arange(0,645').replace('print(f1,f2','if False: print(f1,f2'))
q=(t-.424)*2.3-1280
def ramp(l,r,z=q):
 u=scale(z,l,r)
 return u*u*(3-2*u)
def path(rows):
 u=np.array(rows)
 g=PchipInterpolator(u[:,0],u[:,1:],axis=0)
 z=q.clip(u[0,0],u[-1,0])
 return g(z)
# Coordinates of the moving point of tangency. The centre is R below it, in local axes.
rim=path([
 [-.03,0,-.275,.275,0],[.27,.004,-.318,.334,-.003],
 [1.14,.013,-.39,.433,.009],[2.8,.021,-.421,.591,.044],
 [5.6,.086,-.204,.991,.092],[8.,.115,.059,1.98,.117],
 [11,.148,.173,3.716,.031],[16,.085,.153,6.82,-.115],
 [21,-.202,.032,3.94,-.315],[24,-.29,-.041,2.092,-.51],
 [28,-.08,-.047,1.148,-.295],[30.86,.098,.043,.941,.028],
 [32,.075,.068,.93,.091],[35,.022,.023,1.6,.305],
 [39,-.139,.113,2.88,.42],[42,-.289,.089,3.95,.625],
 [45,-.114,-.099,1.78,.98],[48,.147,-.069,.99,1.35],
 [52,.212,-.007,1.231,1.53],[56,.104,.047,1.16,1.023],
 [59,-.137,.143,2.45,.573],[64,-.205,.066,5.231,.067],
 [69,-.025,.11,3.414,-.271],[73,.241,.187,1.873,-.47],
 [77,.199,.11,1.47,-.317],[80,.042,.146,2.172,-.14],
 [84,-.04,.163,3.412,.024],[88,0,.114,4.728,.135],
 [93,.097,.028,6.72,.048],[96,-.009,-.035,7.318,-.037],
 [100,-.113,-.085,4.755,-.189],[104,-.113,.006,2.063,-.157],
 [108,.067,.113,1.82,.013],[112,.122,.085,2.91,.184],
 [116,.027,.029,4.92,.016],[120,-.064,-.042,8.42,-.082],
 [124,-.03,-.053,10.81,-.008],[128,0,.008,12.71,.0],
 [132,.118,.066,6.62,-.131],[136,.193,-.048,2.12,-.44],
 [140,.147,-.142,1.38,-.76],[144,-.015,-.165,1.32,-1.032],
 [149,-.273,-.056,2.087,-1.77],[152,-.314,-.073,2.56,-2.173],
 [156,-.152,-.162,3.27,-2.813],[160,.082,-.169,2.29,-3.235],
 [164,.183,-.083,1.36,-3.45],[168,.221,.008,.982,-3.47],
 [173,.127,.212,.641,-3.331],[176,.071,.347,.455,-3.16],
 [181,-.063,.288,.303,-3.046],[184,-.024,.344,.339,-3.071],
 [188,.007,.389,.392,-3.161],[190,.002,.354,.359,-3.149],[192,.0,.315,.315,-np.pi]])
body=path([
 [-.02,0,-.025,.123,.136],[1,-.001,-.041,.119,.142],[4,-.021,-.044,.093,.09],
 [8,-.019,-.027,.071,-.19],[13,.034,.025,.059,-.065],
 [16,.007,.067,.048,.094],[20,-.154,.014,.063,.27],
 [24,-.32,-.098,.121,.66],[27,-.193,-.17,.141,.193],
 [30.98,.027,-.017,.088,-.177],[32,.032,.008,.092,-.235],
 [35,-.119,-.123,.132,-.61],[40,-.34,-.075,.109,-.327],
 [43,-.127,.003,.139,.12],[48,.228,.009,.157,.38],
 [51,.323,-.053,.079,.19],[55,.213,.001,.06,-.03],
 [59,-.046,-.038,.089,-.39],[64,-.211,-.06,.146,-.288],
 [69,-.112,.013,.105,-.121],[72,.104,.059,.098,.16],
 [76,.229,-.086,.174,.39],[80,.127,-.123,.218,.23],
 [84,-.078,-.095,.293,.019],[88,-.11,-.126,.345,-.114],
 [92,-.031,-.195,.418,-.047],[96,.014,-.199,.477,.051],
 [100,.03,-.164,.401,.148],[104,-.052,-.123,.356,.03],
 [108,-.042,-.178,.475,-.112],[112,.097,-.166,.428,-.154],
 [116,.123,-.103,.302,-.017],[120,.03,-.136,.259,.107],
 [124,-.012,-.168,.314,.018],[128,0,-.171,.448,-.015],
 [133,.063,-.092,.303,.181],[137,.132,-.056,.166,.495],
 [140,.02,-.031,.132,.729],[144,-.222,-.003,.118,.449],
 [148,-.34,.068,.097,.035],[152,-.232,.095,.078,-.319],
 [156,.04,.064,.116,-.52],[160,.159,.012,.184,-.32],
 [164,.297,-.059,.146,.133],[168,.177,-.021,.132,.22],
 [173,-.017,-.088,.157,.246],[176,-.074,-.161,.248,.1],
 [181,-.023,-.131,.287,-.036],[184,.017,-.094,.253,-.086],
 [188,-.006,-.133,.377,-.032],[190,0,-.088,.29,.028],[192,0,-.057,.213,.028]])
# A sliver of her own fabric becomes the edge of the star.
merge=ramp(79,93)*(1.-ramp(128,136))
rim[:,1]=(1-merge)*rim[:,1]+merge*(body[:,1]+(.24+.046*np.sin(.19*q))*body[:,2])
def diff(z):return np.gradient(z,2.3/60.,axis=0)
def norm(energy,blur=2):
 lo,hi=np.percentile(energy[(q>0)&(q<192)],[4,97])
 return nd.gaussian_filter1d(scale(energy,lo,hi),blur)
vocal=norm(channel(293,789),6)
mid=norm(channel(970,3150),5)
lift=norm(channel(2880,8250),9)
low=norm(channel(32,97),2)
air=norm(channel(7300,10400),3)
four=ramp(31.71,32.)*(1.-ramp(120.,128.))
tide=np.cumsum((.86+vocal*.047+lift*.1+four*.33)*2.3/60.)
tide-=tide[33417]
gold=.43+.48*ramp(4,13)-.59*ramp(19,31)+.25*ramp(37,50)-.28*ramp(50,61)+.71*ramp(66,91)-.93*ramp(123,131)+.61*ramp(153,181)
wind=ramp(0,5)-ramp(26,32)+ramp(32,39)-.51*ramp(58,64)+.45*ramp(72,89)-ramp(122,130)+.44*ramp(132,148)+.61*ramp(161,188)


cues=json.loads((root.parent/'ch8timing/viii-cues.json').read_text('utf-8-sig'))
def impulses(items,decay):
 e=np.zeros(len(t))
 for item in items:
  i=item['frame']; value=np.clip(item.get('strength',1.),.26,1.)
  e[i]=max(e[i],value)
 return hold(e,decay)
def elapsed(items):
 last=np.zeros_like(q)-20
 for item in items:last[item['frame']:]=item['beat']
 return (q-last).clip(0,32)
def field(items,key,default):
 out=np.full_like(q,float(default))
 for item in items:out[item['frame']:]=item.get(key,default)
 return out
notes=cues['notes'];roots=cues['root_changes']
drums=[z for z in cues['drums'] if 'kick' in z['kind']]
chord=elapsed(roots)
pulse=elapsed(drums)
progress=elapsed(notes)
syllables=impulses(cues['vocals'],.62)
stroke=impulses(notes,.099)
accent=impulses(cues['hits'],.346)
hot=impulses(roots,.511)
snap=impulses(drums,.18)
nib=field(notes,'pitch',.4)
data=np.zeros((len(t),68))
data[:,:20]=a
data[:,20:28]=np.column_stack((low,mid,lift,air,accent,vocal,stroke,low))
data[:,28:44]=np.column_stack((rim,diff(rim),body,diff(body)))
data[:,44:48]=np.column_stack((tide,merge,gold,wind))
data[:,48:52]=np.column_stack((chord,progress,nib,hot))
data[:,52:56]=np.column_stack((pulse,snap,stroke,four))
data[:,56:60]=np.column_stack((accent,syllables,lift,vocal))
data[:,60:64]=np.column_stack((low,mid,lift,air))
mute=np.zeros_like(t)
serial=np.zeros_like(t)
for i,g in enumerate(cues['gates']):
 start=g['frame']; end=max(start+1,round(g['end_seconds']*60))
 mute[start:end]=1.
 serial[start:]=i+1
rimshot=impulses([v for v in cues['drums'] if v['kind']=='snare'],.095)
cymbal=impulses([v for v in cues['drums'] if v['kind']=='hat'],.067)
data[:,64:68]=np.column_stack((mute,serial,rimshot,cymbal))
tracks=[]
for i,item in enumerate(notes):
 s=item.get('slot',i)
 direction=(-1)**int((s//6)+item.get('cell',0))
 tracks.append([item['beat'],item['pitch'],np.clip(item['strength'],.18,1),direction])
np.save(root/'notes.npy',np.array(tracks,dtype='f'))
np.save(root/'curves.npy',data.astype('f'))
print('VIII. Arps',len(notes),'kicks',len(drums),'chords',len(roots),'shape',data.shape)

