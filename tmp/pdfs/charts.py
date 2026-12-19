import math
from scipy.integrate import quad
from pathlib import Path
from scipy.interpolate import PchipInterpolator
import numpy as np
def chart(n,xl,yl,xmax,ymax,step,fn,comment):
 a=[r'% '+comment,r'\begin{tikzpicture}[mechanics]',r'\begin{axis}[width=8.1cm,height=%.2fcm,'%(1.6+6.5*ymax/xmax if n!=7 else 8.1),
    r'  xmin=0,xmax=%s,ymin=0,ymax=%s,'%(xmax,ymax),
    r'  xlabel={$%s$},ylabel={$%s$},'%(xl,yl),
    r'  xtick={0,%s,...,%s},ytick={0.2,0.4,...,%s},'%(step,xmax,ymax),
    r'  tick align=inside,axis line style={Guide},tick label style={font=\footnotesize}]',
    r'  \addplot[track,no marks] coordinates {']
 q=['(%.4f,%.6f)'%(v,fn(v) if v else 0) for v in np.linspace(0,xmax,141)]
 a+=['    '+' '.join(q[k:k+5]) for k in range(0,len(q),5)]
 a += [r'  };',r'\end{axis}',r'\end{tikzpicture}']
 Path(f'figures/fig{n:03}.tex').write_text('\n'.join(a)+'\n')
rot=PchipInterpolator([0,.08,.12,.2,.25,.3,.34,.37,.39,.42,.45,.5,.55,.6,.67,.75,.83,.92,1.1,1.25,1.4],[0,.002,.01,.047,.092,.17,.253,.35,.444,.642,.766,.88,.96,1.017,1.062,1.087,1.095,1.087,1.059,1.043,1.037])
chart(4,r'\dfrac{2TI}{\hbar^2}',r'C_{\rm rot}',1.4,1.2,.2,rot,'Shape-preserving interpolation of the printed curve.')
def vib(t):return math.exp(-t)*(t/-math.expm1(-t))**2
chart(5,r'\dfrac{T}{\hbar\omega}',r'c_{\rm vib}',1.4,1,.2,lambda x:vib(1/x),'Equation (49.4).')
chart(7,'x',r'\dfrac{x^3}{\e^x-1}',8,1.6,1,lambda x:x**3/math.expm1(x),'Planck distribution, section 63.')
chart(8,r'\dfrac{T}{\Theta}',r'\dfrac{C}{3N\nu}',1.4,1,.2,lambda x:3*x**3*quad(lambda t:t*t*vib(t),0,1/x)[0],'Debye specific heat, equation (66.8).')
