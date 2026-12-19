import fitz,re
from pathlib import Path
q=Path('tmp/pdfs')
r=Path('/Users/gauss/Downloads/Quantum-Electrodynamics')
t=r/'tmp/pdfs'
fitz.TOOLS.mupdf_display_errors(False)
d=fitz.open('Statistical-Physics-1.pdf')
s='\n'.join((q/'layer'/f'{n:03}.txt').read_text() for n in range(6,10))
s=s.replace('IS. The free','15. The free')
s=re.sub(r'^.*(?:[A-Z]{4}|Contents).*?$','',s,flags=re.M)
s=re.sub(r' +',' ',re.sub(r'\s+',' ',s))
titles=re.findall(r'(\d{1,3})\. *([A-Z].*?) +(\d+)(?= )',s)
out=[]
for j,(n,name,p) in enumerate(titles,1):
 if int(n)!=j:print('gap',j,n);break
 if n=='33':name=r'Expansion in powers of \texorpdfstring{$\hbar$}{ℏ}'
 i=int(p)+19
 out.append(f'{i} §{n}. {name}')
 if name[:14].lower() not in (q/'layer'/f'{i:03}.txt').read_text().replace('\n',' ').lower():print('check',i,name)
print(len(out),out[-2:]);(q/'sections').write_text('\n'.join(out)+'\n')
ss=(t/'config.py').read_text()
ss=ss[:ss.index('source=')]+r'''fitz.TOOLS.mupdf_display_errors(False)
source='Statistical-Physics-1.pdf'
starts=[0,20,53,98,130,177,210,244,270,282,324,336,352,420,465,536,558]
titles='|The Fundamental Principles of Statistical Physics|Thermodynamic Quantities|The Gibbs Distribution|Ideal Gases|The Fermi and Bose Distributions|Solids|Non-ideal Gases|Phase Equilibrium|Solutions|Chemical Reactions|Properties of Matter at Very High Density|Fluctuations|The Symmetry of Crystals|Phase Transitions of the Second Kind and Critical Phenomena|Surfaces'.split('|')
'''+ss[ss.index('def texfile'):]
ss=ss[:ss.index('figpages=')]+'''figpages=[50,75,0,160,163,187,204,219,233,0,247,271,272,272,0,277,277,278,0,309,309,311,311,0,312,312,312,0,313,313,314,0,316,316,0,0,317,0,318,318,319,320,0,321,321,322,0,322,0,343,345,351,399,400,424,425,427,427,427,0,0,471,476,0,489,0,515,516,517,519,519,520,527,532,0,549,551,552]
'''+ss[ss.index("if __name__"):]
(q/'config.py').write_text(ss)
(q/'convert.py').write_text((t/'convert.py').read_text().replace('str(i-14)','str(i-19)'))
(q/'pair.py').write_text((t/'pair.py').read_text().replace('+14:v','+19:v'))
(q/'base.py').write_text((t/'base.py').read_text().replace('QM|ECM|Fields|Mechanics|PK','QE|Elasticity|Fields|Mechanics|Electrodynamics|Quantum Mechanics'))
exec('c=Path('+(t/'init.py').read_text().rsplit('c=Path(',1)[1].replace('Quantum-Electrodynamics','Statistical-Physics-1'))
ss=(r/'main.tex').read_text().replace('Berestetskii, Lifshitz & Pitaevskii, Course of Theoretical Physics, Vol. 4','Landau & Lifshitz, Course of Theoretical Physics, Vol. 5').replace('QUANTUM ELECTRODYNAMICS (Second edition)','STATISTICAL PHYSICS, PART 1 (Third edition)').replace('QUANTUM ELECTRODYNAMICS','STATISTICAL PHYSICS, PART 1').replace('Quantum Electrodynamics, Volume 4','Statistical Physics, Part 1, Volume 5').replace('V. B. Berestetskii, E. M. Lifshitz and L. P. Pitaevskii','L. D. Landau and E. M. Lifshitz').replace(r'V.\,B.~BERESTETSKII \and E.\,M.~LIFSHITZ \and L.\,P.~PITAEVSKII',r'L.\,D.~LANDAU \and E.\,M.~LIFSHITZ')
ss=ss.replace('\\input{introduction}\n','').replace(r'\backmatter','\\input{chapter15}\n\\backmatter').replace('\\input{preface}\n\\tableofcontents','\\tableofcontents\n\\input{parttwo}\n\\input{preface}')
ss=ss[:ss.index(r'\runningtitle{39}')]+r'''\runningtitle{16}{Relations between thermodynamic derivatives}
\runningtitle{24}{Dependence on the number of particles}
\runningtitle{36}{Thermodynamic relations from the Gibbs distribution}
\runningtitle{47}{Rotation of unlike diatomic molecules}
\runningtitle{48}{Rotation of like diatomic molecules}
\runningtitle{50}{Electronic angular momentum in diatomic gases}
\runningtitle{77}{Virial coefficient and scattering amplitude}
\runningtitle{99}{Intersection of singular curves}
\runningtitle{119}{Time correlations of several variables}
\runningtitle{125}{Fluctuation-dissipation theorem for several variables}
\runningtitle{136}{Symmetry of normal lattice vibrations}
\runningtitle{145}{Change in symmetry at a phase transition}
\runningtitle{151}{Second-kind transitions in a two-dimensional lattice}
\runningtitle{163}{Phases in one-dimensional systems}
'''+ss[ss.index(r'\renewcommand{\chaptermark}'):]
ss=ss.replace(r'\usepackage{array,booktabs,tabularx,mathrsfs}',r'\usepackage{array,booktabs,tabularx,mathrsfs,multirow,longtable}')
Path('main.tex').write_text(ss)
Path('tools/chapter.py').write_text((r/'tools/chapter.py').read_text().replace('range(1, 15)','range(1, 16)').replace('1 + len(re.findall','len(re.findall'))
Path('diagram-styles.tex').write_text((r/'diagram-styles.tex').read_text().split(' motion/.default=.55')[0]+' motion/.default=.55\n}\n')
