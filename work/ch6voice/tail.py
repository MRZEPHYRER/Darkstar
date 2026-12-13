from find import *
lag=round((576/2.3-240)*sr)
a=tail[lag:]
if __name__=='__main__':
 im=Image.new('RGB',(1536,920))
 for j in range(2): im.paste(spec(j*16,(j+1)*16,a),(0,j*460))
 im.save('tail.png')
 for j in range(32):
  y=a[round((t0-389+j/rate)*sr):round((t0-389+(j+1)/rate)*sr)]
  print('%5.2f'%(t0+j/rate),j,' '.join('%3d'%(10*np.log10(np.mean(w*w)+1e-15)) for w in np.array_split(y,12)))

