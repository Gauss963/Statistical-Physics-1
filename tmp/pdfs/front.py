from config import *
def text(n):return (root/'layer'/f'{n:03}.txt').read_text()
def chunk(n,l,r):
 a=text(n).splitlines()[l:r]
 return ' '.join(v.strip() for v in a).replace('\xad ','').strip()
out=r'''% Source PDF 10
\frontchapter{Contents of Part 2}
\begingroup
\newcommand{\ptchapter}[1]{\par\Needspace{5\baselineskip}\medskip\centerline{\bfseries #1}\smallskip}
\newcommand{\ptitem}[2]{\par\noindent\hangindent=3em\makebox[3em][l]{\S#1.}#2\par}
\emph{Preface}\par
\emph{Notation}\par
'''
k=0
for i in [10,11,12]:
 if i>10:out+='% Source PDF '+str(i)+'\n'
 for l in text(i).splitlines():
  l=l.strip()
  if l in ('','X','ix','xi','i','§','Contents of part 2','CONTENTS OF PART 2','Preface','Notation','Index'):continue
  l=l.replace('1. THE NORMAL','I. THE NORMAL').replace('AT T = 0','AT $T=0$').replace('Green*s',"Green's").replace('ferromagnct','ferromagnet').replace('A-point',r'$\lambda$-point').replace('Ø operators',r'$\Psi$ operators')
  if re.match('^[IVX]+[.] ',l):
   out+=r'\ptchapter{'+l+'}\n'
  else:
   m=re.match(r'^§?\s*(\d+)\. (.*)',l)
   if not m:print('ERR',l);continue
   k+=1;assert int(m[1])==k
   out+=r'\ptitem{'+m[1]+'}{'+m[2]+'}\n'
assert k==91
Path('parttwo.tex').write_text(out+r'''\medskip\noindent Index\par
\endgroup
% Source PDF 13
\clearpage\thispagestyle{empty}\null\vfill
\centerline{\itshape This page intentionally left blank}\vfill\null\clearpage
''')
s=''
for a,b,head,last in [(14,15,'Preface to the Third Russian Edition',-3),(16,17,'From the Prefaces to Previous Russian Editions',-3)]:
 x=chunk(a,2,-1)+'\n% Source PDF '+str(b)+'\n'+chunk(b,2,last)
 for start in ['New sections','The chapters','Some sections','They will','The first version','Lastly,','Yet the work','Statistical physics and','We have tried','In the discussion','An ideal gas']:
  x=x.replace(' '+start,'\n\n'+start)
 for word in ['Pitaevskil','Pitaevskfl','Dzyaloshinskil','Pokrovskil']:x=x.replace(word,word.split('i')[-1]) if False else x.replace(word,word[:-2]+r'i\u{\i}')
 x=x.replace('theory^of','theory of').replace('IN THIS',r'\lead{In this}').replace('IT IS',r'\lead{It is}').replace('after Mechanics and Electrodynamics of Continuous Media','after '+r'\emph{Mechanics} and \emph{Electrodynamics of Continuous Media}')
 s+='% Source PDF '+str(a)+'\n'+r'\frontchapter{'+head+'}\n'+x+'\n\n'
 s+=r'''\medskip\noindent\emph{Moscow}\hfill\textsc{E. M. Lifshitz}\\
\emph{May 1975}

''' if a==14 else r'''\medskip\noindent\hfill\textsc{L. D. Landau}\\
\emph{1937--9}\hfill\textsc{E. M. Lifshitz}
'''
Path('preface.tex').write_text(s)
