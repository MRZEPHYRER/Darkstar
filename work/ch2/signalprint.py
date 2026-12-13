from silver import silver_plate
def score(original,read):
    bridge=silver_plate(original)
    pre=bridge[:bridge.index('// I. Seed')]
    pre=pre.replace('vec4 phase;', 'vec4 phase;vec4 reed;vec4 choir;')
    tail=bridge[bridge.index('float pound('):bridge.index('vec3 eclipse(')]
    tail+=bridge[bridge.index('vec3 corona('):bridge.index('// A metallic ping')]
    # Retain the penumbra at the end of the print instead of cutting to nothing.
    tail=tail.replace('float k=sm(32.,31.28,br);','float k=1.;')
    tail=tail.replace('c=mix(c,K,sm(31.39,31.97,br));','')
    post=bridge[bridge.index('void main(){'):]
    return '\n'.join([pre,tail,read('ch2/press.glsl'),read('ch2/voice.glsl'),read('ch2/letters.glsl'),read('ch2/rest.glsl'),read('ch2/cue.glsl'),post])
