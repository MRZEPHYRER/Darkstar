"""Immutable source plates. Override one etched stroke and the repeated II note only."""
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
film=here.parent/'film.py'
sys.path.insert(0,str(film.parent))
def intervention(path):
 src=Path(path).read_text('utf-8-sig')
 if path=='ch7/idol.glsl':
  # Remove the gold lip stroke for both the positive and the negative print.
  # Keep the contour table, singing motion, pupil and eyelash in register.
  start=src.index(' float gild=ga((q.y-.12)')
  end=src.index(' return c;',start)
  assert 'line((q.y-.121-.135*x)' in src[start:end]
  return src[:start]+src[end:]
 if path=='ch2/letters.glsl':
  start=src.index('// IV. The same note holes')
  end=src.index('vec3 wings(',start)
  return src[:start]+(here/'traces.glsl').read_text('utf-8-sig')+'\n'+src[end:]
 return src

def render():
 src=film.read_text('utf-8-sig')
 entry="def read(name):return Path(name).read_text('utf-8-sig')"
 assert src.count(entry)==1
 exec(compile(src.replace(entry,'read=intervention'),str(film),'exec'),
      {'__file__':str(film),'__name__':'__main__','intervention':intervention})

if __name__=='__main__':render()

