from scipy.optimize import brentq
from scipy.integrate import quad
import numpy as np
from pathlib import Path
a=[r'% Reduced van der Waals equation (84.1). Horizontal levels satisfy the equal-area rule.',
r'\begin{tikzpicture}[mechanics,x=3cm,y=4.5cm]',
r'\phaseaxes{3.12}{1.91}{V}{P}']
def xy(x,y):return '(%.6f,%.6f)'%(x,y)
def path(x1,x2):
 q=[xy(z,p(z)) for z in np.linspace(x1,x2,max(24,int(52*(x2-x1))))]
 return 'plot coordinates {\n'+'\n'.join('  '+' '.join(q[j:j+5]) for j in range(0,len(q),5))+'\n}'
ends=[]
for t in [1.13,1.048,1,.971,.925,.886]:
 def p(v):return 8*t/(3*v-1)-3/v**2
 x=brentq(lambda v:p(v)-1.82,.334,1)
 end=2.95
 a+=['% T/Tc = '+str(t)]
 if t>=1:
  a+=[(r'\draw[track] ' if t>1 else r'\draw[FieldTeal,very thick] ')+path(x,end)+';']
  continue
 f=lambda v:(3*v-1)**2-4*t*v**3
 l=brentq(f,.334,1);r=brentq(f,1,10)
 def roots(y):
  g=lambda v:p(v)-y
  return brentq(g,.334,l),brentq(g,l,r),brentq(g,r,20)
 def area(y):
  a,_,b=roots(y)
  return quad(lambda x:p(x)-y,a,b)[0]
 y=brentq(area,p(l)+1e-6,p(r)-1e-6)
 u,v,w=roots(y)
 print(t,u,v,w,y,area(y))
 ends.append((xy(u,y),xy(w,y)))
 if t==.925:
  for z1,z2,cl in [(u,v,'BodyBlue'),(v,w,'ForceRed')]:
   a+=[r'\path[fill='+cl+r'!18,postaction={pattern=north east lines,pattern color='+cl+r'}] '+path(z1,z2)+' -- cycle;']
 a+=[r'\draw[guide] '+xy(u,y)+'--'+xy(w,y)+';',r'\draw[track] '+path(x,l)+';',r'\draw[isotherm,densely dashed] '+path(l,r)+';',r'\draw[track] '+path(r,end)+';']
a+=[r'\draw[FieldTeal,dashed] plot[smooth] coordinates {'+' '.join([q[0] for q in ends[::-1]]+['(.842,.969)','(1,1)','(1.18,.976)']+[q[1] for q in ends])+'};',r'\node[pt,label={[inner sep=2pt]above:K}] at (1,1) {};',r'\end{tikzpicture}']
Path('figures/fig019.tex').write_text('\n'.join(a)+'\n')
