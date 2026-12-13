"""A third impression of the same printing plate."""
from silver import silver_plate
def score(original,read):
    bridge=silver_plate(original)
    pre=bridge[:bridge.index('// I. Seed')]
    pre=pre.replace('vec4 phase;', 'vec4 phase;vec4 cantus;vec4 volume;vec4 tones[10];')
    post=bridge[bridge.index('void main(){'):]
    return '\n'.join([pre,read('ch3/copper.glsl'),read('ch3/thread.glsl'),read('ch3/solo.glsl'),read('ch3/presence.glsl'),read('ch3/tutti.glsl'),read('ch3/cue.glsl'),post])
