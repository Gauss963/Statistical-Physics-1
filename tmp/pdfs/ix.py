from config import *
lines=json.loads((root/'lines.json').read_text())
for n in range(558,564):
 out=[]
 for x,y,w,h,t in lines[n-1]:
  t=t.strip()
  if t in ['Index','INDEX',str(n-19)]:continue
  k=round((x-(84 if x<241 else 251))/9)
  if k>=3 or k==2 and not (t.startswith('of e') or t.startswith('of g') or t.startswith('two ')):
   out[-1]=out[-1].replace('¬','').rstrip()+(' ' if not out[-1].endswith(('-','\xad')) else '')+t
   continue
  out.append(k*' '+t)
 (root/f'i{n}').write_text('\n'.join(out)+'\n')
