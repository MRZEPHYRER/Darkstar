from notes import *
for i in range(64):
 t0=.424+(320+i*.5)*b+.08
 print('%.2f'%t0,peaks(t0,5100))
