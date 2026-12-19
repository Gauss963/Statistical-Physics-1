from pathlib import Path
import re,json,fitz
root=Path('tmp/pdfs')
fitz.TOOLS.mupdf_display_errors(False)
source='Statistical-Physics-1.pdf'
starts=[0,20,53,98,130,177,210,244,270,282,324,336,352,420,465,536,558]
titles='|The Fundamental Principles of Statistical Physics|Thermodynamic Quantities|The Gibbs Distribution|Ideal Gases|The Fermi and Bose Distributions|Solids|Non-ideal Gases|Phase Equilibrium|Solutions|Chemical Reactions|Properties of Matter at Very High Density|Fluctuations|The Symmetry of Crystals|Phase Transitions of the Second Kind and Critical Phenomena|Surfaces'.split('|')
def texfile(i):return f'chapter{i}.tex' if i else 'introduction.tex'
sp=[];sections=[]
for l in (root/'sections').read_text().splitlines():
 p,n,t=re.match(r'(\d+) §(\d+)\. (.*)',l).groups()
 sp.append(int(p));sections.append(t)
figpages=[50, 75, 81, 160, 163, 186, 204, 219, 233, 242, 247, 271, 272, 272, 273, 277, 277, 278, 280, 309, 309, 311, 311, 312, 312, 312, 312, 313, 313, 313, 314, 315, 316, 316, 317, 317, 317, 317, 318, 318, 319, 320, 320, 321, 321, 322, 322, 322, 322, 343, 345, 351, 399, 400, 424, 425, 427, 427, 427, 465, 467, 471, 476, 476, 489, 512, 515, 516, 517, 519, 519, 520, 527, 532, 535, 549, 551, 552]
if __name__=='__main__':
 d=fitz.open(source)
 lines=[[[*line['bbox'],''.join(s['text'] for s in line['spans'])] for block in p.get_text('dict',flags=0)['blocks'] for line in block.get('lines',[])] for p in d]
 (root/'lines.json').write_text(json.dumps(lines,ensure_ascii=False))
def final(s):
 s=re.sub(r"('+)(_(?:\{[^{}]+\}|[a-zA-Z0-9]))(?= *\^)",r'\2\1',s)
 s=re.sub(r"(\\mathcal\{E\}|[pv])_(\d)'_\{(\\m(?:ax|in))\}",r"\1'_{\2\,\3}",s)
 s=re.sub(r'\\(?:text|mathrm|operatorname)\{(\\nabla[^{}]*)\}',r'\1 ',s)
 return s
_clean=final
def final(s):
 s=_clean(s)
 s=re.sub(r"('+)\s*\^(\{[^{}]+\}|\\[A-Za-z]+|[0-9A-Za-z*])",lambda m:"^{"+(r"\prime "*len(m[1]))+m[2].strip('{}')+"}",s)
 s=re.sub(r'(?<![a-zA-Z\\])d\s*(?=\\(?:cos|sin|ln|Gamma|mathscr|Phi|Delta|Theta|Pi|Sigma|bm|varepsilon|ell|bar|dot|hat)(?![A-Za-z]))',r'\\dd ',s)
 return s
def movenote(t,anchor,key):
 off=t.index('\\fn{'+key);start=off+3
 level=0
 for i in range(start,len(t)):
  level+=(t[i]=='{')-(t[i]=='}')
  if not level:break
 note=t[off:i+1]
 return (t[:off]+t[i+1:]).replace(anchor,anchor+note,1)
_base=final
def final(s):
 h={'THE BORN CASE':'The Born case','LONDON CASE':'London case','PIPPARD CASE':'Pippard case'}
 s=re.sub(r'^(?:[A-Z -]{5,})$',lambda m:r'\subsection*{'+h.get(m[0],m[0].capitalize())+'}',s,flags=re.M)
 s=re.sub(r'\\S\{\}\\S\{\}(\d+)-(?=\d)',r'\\S{}\\S{}\1--',s)
 return _base(s)
