"""One impression with the original articulated joints and the same cut profile."""
from ch5.plate import Atlas, human
def score(original,read):
 source=human(original,read)
 lead=source[:source.index('// 1. A string')]+'\nlayout(set=0,binding=5) uniform texture2D strokes;\n'
 post=source[source.index('void main(){'):].replace('*.00352;', '*.00542;')
 face=read('ch5/cue.glsl').split('vec3 picture(')[0]
 return '\n'.join([lead,read('ch4/stock.glsl'),read('ch5/rim.glsl'),face,read('ch5v2/waves.glsl'),read('ch5v2/new.glsl'),post])
