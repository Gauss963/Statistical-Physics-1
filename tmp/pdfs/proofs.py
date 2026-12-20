from config import *
from collections import defaultdict
import csv
d=fitz.open(root/'verified/main.pdf')
ns=d.resolve_names()
def target(name):return ns[name]['page']+1
def write(table,header,rows):
 with open('proof/'+table+'.tsv','w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(header.split());w.writerows(rows)
toc=d.get_toc()
titles_pdf=[t for level,t,page in toc if level==2]
assert [s.replace('–','-') for s in titles_pdf]==[x.replace(r'\texorpdfstring{$\hbar$}{ℏ}','ℏ') for x in sections]
chstart=[target('original.1')]+[target(f'chapter.{i}') for i in range(1,16)]+[415]
secids=[0]*564
for i,p in enumerate(sp,1):
 for n in range(p,558):secids[n]=i
chapters=[];eq=[];sec=[];fig=[[x.title(),m,'',target('graph.'+x),'figures/'+x+'.tex','publication.tex',j,'TikZ'] for x,m,j in [('imprint',4,50),('bookaid',5,88)]]
am=iter(sorted((int(k[4:]),v) for k,v in ns.items() if k.startswith('AMS.')))
aux=(root/'verified/main.aux').read_text()
figdest={int(i):target(k) for i,k in re.findall(r'\\newlabel\{fig:(\d+)\}.*?\{(figure\.caption\.\d+)\}',aux)}
eqpages=defaultdict(set);tags=defaultdict(list);drawings=defaultdict(list)
body={};s=0;checklogs=[]
def checklog(l):
 txt=l.read_text()
 assert not re.search('Overfull|Underfull|Missing character|Warning:|^!',txt,re.M),l
 checklogs.append(l)
checklog(root/'verified/main.log')
for c in range(1,16):
 file=texfile(c);src=Path(file).read_text()
 start=s+1;ne=len(eq);nf=len(fig)
 parsed=[]
 for j,l in enumerate(src.splitlines(),1):
  if '% Source PDF' in l:
   n=int(l.split()[-1]);parsed.append(n);body[n]=(c,j)
  if l.startswith(r'\section'):
   s+=1
   assert n==sp[s-1],(n,s,sp[s-1])
   sec.append([s,titles_pdf[s-1],c,n,n-19,target(f'section.{c}.{s}'),file,j])
  for t in re.findall(r'\\tag\{([^}]+)\}',l):
   _,a=next(am);p=a['page']+1
   if '.' in t:assert int(t.split('.')[0])==s,(n,s,t)
   eq.append([t,s,n,n-19,p,file,j]);tags[n].append(t);eqpages[n].add(p)
  for stem in re.findall(r'\\qedgraph\{([^}]+)\}|\\input\{figures/([^}]+)\}',l):
   x=''.join(stem)
   if x.startswith('fig'):
    i=int(x[3:]);p=figdest[i];m=figpages[i-1];label='Fig. '+str(i)
    method={4:'Sampled curve',5:'Calculated curve',7:'Calculated curve',8:'Calculated curve',19:'Maxwell construction',50:'Lane–Emden',51:'Interpolated',52:'Interpolated',77:'Tangent forces',78:'Tangent forces'}.get(i,'TikZ')
   else:
    p=target('graph.'+x);m=n;label=x;method='TikZ'
   fig.append([label,m,m-19,p,'figures/'+x+'.tex',file,j,method])
   drawings[m].append([label,p])
 assert parsed==list(range(starts[c],starts[c+1]))
 nch=len(eq)-ne;ng=len(fig)-nf
 apart=''
 if c:
  filepart=root/f'independent/build/part-{c}.pdf'
  checklog(filepart.with_suffix('.log'))
  part=fitz.open(filepart)
  apart=len(part)
  assert [a[1] for a in part.get_toc()]==[titles[c]]+titles_pdf[start-1:s]
  assert {k for k in part.resolve_names() if k.startswith('original.')}=={f'original.{n-19}' for n in parsed}
  assert len([k for k in part.resolve_names() if k.startswith('AMS.')])==nch
  assert sum(len(re.findall(r'Fig\.\s*\d+',p.get_text())) for p in part)>=ng-src.count('figures/urns')-src.count('figures/directions')
  assert f'§{start}.' in part[0].get_text()
 chapters.append([c,titles[c],file,start,s,starts[c],starts[c+1]-1,chstart[c],chstart[c+1]-1,nch,ng,len(re.findall(r'\\solution\b',src)),apart])
write('chapters','chapter title file first_section last_section first_scan last_scan first_pdf last_pdf tags figures solutions standalone_pages',chapters)
write('equations','tag section scan folio pdf file line',eq)
write('sections','section title chapter scan folio pdf file line',sec)
write('figures','label scan folio pdf file parent line method',fig)
front=[('Cover',1,2),('Half title',3,3),('Series',4,4),('Title',5,5),('Copyright',6,6),('Contents',7,7),('Contents',7,8),('Contents',8,9),('Contents',9,10),('Contents of Part 2',11,11),('Contents of Part 2',12,12),('Contents of Part 2',13,13),('Blank',14,14),('Preface III',15,15),('Preface III',15,15),('Previous prefaces',16,16),('Previous prefaces',16,16),('Notation',17,17),('Blank',18,18)]
pages=[]
for n in range(1,564):
 f='';j='';folio='';section='';y=0
 if n<=19:
  title,a,b=front[n-1];k=a
  if n>=2:folio='i ii iii iv v vi vii viii ix x xi xii xiii xiv xv xvi xvii xviii'.split()[n-2]
  f=('cover.tex' if n==1 else 'publication.tex' if n<=5 else 'main.tex' if n<=9 else 'parttwo.tex' if n<=13 else 'preface.tex' if n<=17 else 'notation.tex')
  j=next((j for j,l in enumerate(Path(f).read_text().splitlines(),1) if l=='% Source PDF '+str(n) or (f=='main.tex' and l==r'\tableofcontents')),1)
  if n in (4,5):drawings[n]=[[fig[n-4][0],k]]
 elif n<=557:
  c,j=body[n];f=texfile(c);title=titles[c];folio=n-19
  dest='original.'+str(folio);k=target(dest)
  y=round(d[k-1].rect.height-ns[dest]['to'][1],1)
  b=target('original.'+str(folio+1)) if n+1<starts[c+1] else chstart[c+1]-1
  here=[r[0] for r in sec if r[3]==n]
  section=' '.join(map(str,here or [secids[n]]))
  if n==557:title="Blank";section=""
  if n+1<starts[c+1] and ns['original.'+str(folio+1)]['to'][1]>746 and b>k:b-=1
  a=k
 else:
  title='Index';f='index.tex';folio=n-19;k=a=target(f'indexpage.{n}')
  b=target(f'indexpage.{n+1}') if n<563 else len(d)
  j=next(j for j,l in enumerate(Path(f).read_text().splitlines(),1) if 'indexpage.'+str(n) in l)
 if k:
  q=[a,b]+list(eqpages[n])+[v for _,v in drawings[n]]
  a=min(q);b=max(q)
 pages.append([n,folio,title,section,k or '',a or '',b or '',f,j,','.join(tags[n]),','.join(l for l,p in drawings[n]),y])
write('pages','scan folio title section anchor_pdf first_pdf last_pdf file line tags drawings anchor_y_pt',pages)
print('compiled',len(checklogs),'logs OK')
print('coverage',set(range(1,len(d)+1))-{j for row in pages if row[4] for j in range(row[5],row[6]+1)})
print('equation tags',len(eq),'figures',len(fig),'sections',len(sec))
print('spreads',[(r[0],r[5],r[6]) for r in pages if r[4] and r[6]-r[5]>2])
print('sections',[(s,n,p) for s,t,c,n,f,p,r,l in sec if not pages[n-1][5]<=p<=pages[n-1][6]])
for f in list(Path('.').glob('*.tex'))+list(Path('figures').glob('*.tex'))+[Path('tools/chapter.py')]:
 assert f.read_bytes()==(root/'independent'/f).read_bytes(),f
