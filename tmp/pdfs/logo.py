from config import *
import cv2,numpy as np
p=fitz.open(source)
im=p[3].get_pixmap(clip=(202,516,267,569),matrix=fitz.Matrix(6,6),colorspace=fitz.csGRAY)
m=np.frombuffer(im.samples,dtype=np.uint8).reshape(im.height,im.width)
cv2.imwrite("tmp/pdfs/logo.png",m)
cs,_=cv2.findContours(cv2.threshold(m,145,255,cv2.THRESH_BINARY_INV)[1],cv2.RETR_LIST,cv2.CHAIN_APPROX_SIMPLE)
out=['% Elsevier tree, traced from the supplied title page.',r'\begin{tikzpicture}[x=.0055cm,y=-.0055cm]',r'\fill[even odd rule]']
for c in cs:
 if abs(cv2.contourArea(c))<3:continue
 pts=cv2.approxPolyDP(c,0.76,True)[:,0]
 out.append('--'.join(f'({x},{y})' for x,y in pts)+'--cycle')
Path('figures/imprint.tex').write_text('\n'.join(out)+';\n\\end{tikzpicture}\n')
