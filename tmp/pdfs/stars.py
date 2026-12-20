from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import PchipInterpolator
def write(n,opts,curves,labels,comment):
 t=[r'% '+comment,r'\begin{tikzpicture}[mechanics]',r'\begin{axis}[xmin=0,ymin=0,tick align=inside,tick pos=left,axis line style={Guide},',r' tick label style={font=\footnotesize},'+opts+']']
 for color,x,y in curves:
  t.append(r'\addplot['+color+r',no marks] coordinates {')
  coords=['(%.5f,%.7f)'%p for p in zip(x,y)]
  t+=[' '+' '.join(coords[i:i+5]) for i in range(0,len(coords),5)]+['};']
 t+=[labels,r'\end{axis}',r'\end{tikzpicture}']
 Path(f'figures/fig{n:03d}.tex').write_text('\n'.join(t)+'\n')
def lane(n):
 y=solve_ivp(lambda x,z:(z[1],-2*z[1]/x-max(z[0],0)**n),(1e-6,7),(1,-1e-6/3),events=lambda x,z:z[0],dense_output=True,rtol=1.e-10,atol=1.e-13)
 r=y.t_events[0][0]
 print(n,r,-r/3/y.sol(r)[1])
 return np.clip(y.sol(x*r)[0],0,1)**n
x=np.linspace(0,1,181)
write(50,r'''width=9.9cm,height=9.9cm,xmax=1,ymax=1,xtick={0,.1,...,1},ytick={.1,.2,...,1},
 xlabel={$\dfrac rR$},ylabel={$\dfrac{\rho(r)}{\rho(0)}$}''',[('track',x,lane(1.5)),('isotherm',x,lane(3))],r'''\node[BodyBlue] at (axis cs:.445,.68) {$1$};
\node[ForceRed] at (axis cs:.18,.68) {$2$};''',r'Numerical Lane--Emden profiles (indices 3/2 and 3), radius scaled by the first zero.')
for i,X,Y,opt,labels in [
 (51,range(14),[1.46,1.44,1.397,1.33,1.225,1.10,.942,.79,.66,.55,.459,.386,.326,.28],r'''width=8.5cm,height=9.5cm,xmax=13,ymax=1.5,
 xtick={0,2,...,12},ytick={.2,.4,...,1.4},xlabel={$R\quad(10^8\,\mathrm{cm})$},ylabel={$M\quad(\odot)$}''',''),
 (52,[9.4,10,11,12,14,16,18,20,22,24,26,28,30,32],[.76,.759,.748,.719,.635,.536,.45,.376,.309,.253,.202,.164,.13,.104],r'''width=11.8cm,height=6.8cm,xmax=32,ymax=.8,clip=false,
 xtick={0,4,...,32},ytick={.2,.4,...,.8},xlabel={$R\quad(\mathrm{km})$},ylabel={$M\quad(\odot)$}''',r'''\draw[guide] (axis cs:0,.76)--(axis cs:9.4,.76)--(axis cs:9.4,0);
\fill[ForceRed] (axis cs:9.4,.76) circle (1.5pt);
\node[below right,ForceRed] at (axis cs:.25,.76) {$M_{\max}$};
\node[right,ForceRed] at (axis cs:9.4,.085) {$R_{\min}$};''')]:
 x=np.linspace(X[0],X[-1],126)
 write(i,opt,[('track',x,PchipInterpolator(X,Y)(x))],labels,'Interpolated from the printed mass-radius curve. Values between ticks are approximate.')
