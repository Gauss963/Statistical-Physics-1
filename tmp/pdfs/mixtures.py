from pathlib import Path
def fig(n,code,t="T",opts=""):
 axes=r'\mixaxes{'+t+'}' if t else ''
 Path('figures/fig%03d.tex'%n).write_text(r'\begin{tikzpicture}[mechanics'+opts+']\n'+axes+'\n'+code.strip()+'\n'+r'\end{tikzpicture}'+'\n')
tp='P,T'
fig(20,r'''
\def\dome{(.86,1.68) .. controls (1.32,3.64) and (3.68,3.64) .. (4.14,1.68)}
\tier{\dome --cycle}
\draw[track] \dome;
\node[above] at (2.5,3.15) {K};
''',tp)
fig(21,r'''
\def\outer{(1,1.7) .. controls (1.53,3.94) and (3.47,3.94) .. (4,1.7)}
\def\inner{(3.43,1.7) .. controls (3.34,3.94) and (1.66,3.94) .. (1.57,1.7)}
\tier{\outer --\inner --cycle}
\draw[track] \outer;
\draw[isotherm] \inner;
\node[above] at (2.5,3.38) {K};
''',tp)
fig(22,r'''
\tier{(.84,1.75)--(0,3.53)--(1.68,1.75)--cycle}
\draw[track] (.84,1.75)--(0,3.53)--(1.68,1.75);
''',tp)
fig(23,r'''
\coordinate (A) at (1.08,2.57);
\coordinate (B) at (2.31,2.57);
\coordinate (C) at (3.73,2.57);
\def\lhs{(.54,3.93) to[bend right=6] (A) to[bend right=6] (.56,1.24)}
\def\rhs{(4.21,1.24) to[bend right=6] (C) -- (4.42,3.93)}
\def\top{(3,3.93)--(B) to[bend left=8] (1.91,3.93)}
\tier{\lhs --\rhs --\top --cycle}
\draw[track] \lhs \rhs \top;
\draw[ForceRed,thick] (A)--(C);
\foreach \x/\v in {.54/12,1.91/12,3/23,4.42/23}
  \node[above] at (\x,3.93) {\v};
\node[below] at (.56,1.24){13}; \node[below] at (4.21,1.24){13};
\node[left] at (A){A}; \node[below=2pt,plotlabel] at (B){B}; \node[right] at (C){C};
\node at (.29,2.57){I};\node at (2.39,3.54){II};\node at (4.61,2.57){III};
''',tp,',scale=1.16')
for n,sty,profile,a,b,x,y in [
(24,'densely dotted','(.8,1.52) .. controls (1.49,2.35) and (2.23,2.65) .. (3.1,2.76)','ab','a-b',1.64,2.71),
(25,'dash dot','(.35,.56) .. controls (1.3,1.33) and (2.48,1.75) .. (3.5,1.99)','a-c','a-b-c',1.58,1.86),
(26,'dashed','(.47,1.19) .. controls (1.14,2.02) and (2.39,2.27) .. (3.45,2.34)','ac','a-b-c',1.82,2.54),
(27,'very thick','(.62,.87) .. controls (1.07,1.52) and (1.76,2.05) .. (2.29,2.36)','b','a-b',1.08,2.04)]:
 fig(n,r'''\phaseaxes{4.05}{3.65}{P}{T}
\draw[track,%s] %s;
\node at (%s,%s) {$%s$};
\node at (%.2f,%.2f) {$%s$};'''%(sty,profile,x,y,a.replace('-','{-}'),x+.74,y-1.03,b.replace('-','{-}')),'')
fig(28,r'''
\tier{(0,1.1)--(0,3.18)--(1.04,1.1)--cycle}
\draw[track] (0,3.18)--(1.04,1.1);
''',tp)
fig(29,r'''
\def\dome{(1.43,1.59) .. controls (1.98,3.18) and (3.02,3.18) .. (3.57,1.59)}
\tier{\dome --cycle}
\draw[track] \dome;
\draw[isotherm] (2.5,1.59)--(2.5,2.7825);
''',tp)
fig(30,r'''
\def\waist{(.67,4.04) to[bend right=5] (1.06,2.69) to[bend right=5] (.67,1.32)
 --(4.21,1.32) to[bend right=5] (3.82,2.69) to[bend right=5] (4.21,4.04)}
\tier{\waist --cycle}
\draw[track] (.67,4.04) to[bend right=5] (1.06,2.69) to[bend right=5] (.67,1.32)
 (4.21,1.32) to[bend right=5] (3.82,2.69) to[bend right=5] (4.21,4.04);
\draw[isotherm] (2.44,4.04)--(2.44,2.69);
\draw[level] (1.06,2.69)--(3.82,2.69);
''',tp)
fig(31,r'''
\coordinate (F) at (0,1.19); \coordinate (G) at (5,4.34);
\def\dew{(F) .. controls (1.34,2.93) and (3.01,3.88) .. (G)}
\def\bubble{(G) .. controls (3.65,2.94) and (1.78,1.52) .. (F)}
\tier{\dew \bubble --cycle}
\draw[track,name path=top] \dew;
\draw[isotherm,name path=bot] \bubble;
\path[name path=vert] (3.09,0)--(3.09,4.6);
\path[name intersections={of=top and vert,by=D},name intersections={of=bot and vert,by=B}];
\path[name path=bc] (0,0|-B)--(B);
\path[name path=de] (D)--(5,0|-D);
\path[name intersections={of=bc and top,by=C},name intersections={of=de and bot,by=E}];
\draw[guide,thick] (3.09,1.35) node[below]{A} -- (D) --(E) (B)--(C);
\foreach \p/\dir in {F/left,G/right,B/below right,C/above left,D/above,E/below right}
  \fill (\p) circle (1.2pt) node[\dir=1pt] {\p};
''','T',',scale=1.35')
fig(32,r'''
\coordinate (K) at (2.52,3.84);
\def\dew{(0,2.37) .. controls (.58,3.28) and (1.65,3.84) .. (K)
 .. controls (3.58,3.84) and (4.5,3.36) .. (5,2.74)}
\def\bubble{(5,2.74) .. controls (4.07,2.93) and (3,3.84) .. (K)
 .. controls (2.06,3.84) and (.94,2.57) .. (0,2.37)}
\tier{\dew \bubble --cycle}
\draw[track] \dew; \draw[isotherm] \bubble;
''')
fig(33,r'''
\coordinate (B) at (1.88,2.91); \coordinate (C) at (1.88,3.83);
\coordinate (K) at (1.48,3.95);
\def\loopline{(0,2.05) .. controls (.39,3.25) and (1,3.95) .. (K)
 .. controls (1.64,3.95) and (1.78,3.92) .. (C)
 .. controls (2.16,3.58) and (2.18,3.09) .. (B) -- (0,2.05)}
\tier{\loopline --cycle}
\draw[track] \loopline;
\draw[ForceRed,dashed] (1.88,1.96) node[right] {A} --(1.88,4.6);
\foreach \p/\dir in {B/below right,C/above right,K/above}
  \fill (\p) circle(1.2pt) node[\dir] {\p};
''')
fig(34,r'''
\def\dome{(1.02,0) .. controls (1.26,1.81) and (1.58,2.56) .. (2.28,2.56)
 .. controls (3.13,2.56) and (3.48,1.77) .. (3.39,0)}
\tier{\dome --cycle}
\draw[track] \dome;
\node[above] at (2.28,2.56){K};
''')
def marked(n,coords,shape,extras='',scale=1):
 names=[];marks=[]
 for m in coords.split():
  k,x,y,d=m.split('/')
  names.append(r'\coordinate (%s) at (%s,%s);'%(k,x,y))
  marks.append(r'\fill (%s) circle (1.15pt) node[%s] {%s};'%(k,d.replace('_',' '),k))
 fig(n,'\n'.join(names+[r'\def\boundary{'+shape+'}',r'\tier{\boundary --cycle}',r'\draw[track] \boundary;',extras]+marks),'T',',scale='+str(scale))
marked(35,'A/0/2.57/left B/2.5/1.77/above C/5/3.68/right D/1.44/1.77/left E/3.73/1.77/right F/.82/0/below G/3.99/0/below',
r'''(F) to[bend left=8] (D) to[bend right=6] (A) to[bend left=10] (B)
 to[bend left=9] (C) to[bend right=8] (E) to[bend left=8] (G)''',r'\draw[isotherm] (D)--(E);')
marked(36,'A/0/1.27/left B/2.86/2.35/below_left D/1.67/2.35/above_left C/5/4.06/right E/3.74/2.35/right F/2.33/0/below G/4.06/0/below',
r'''(F) to[bend left=6] (B) to[bend left=8] (A) to[bend left=6] (D)
 to[bend left=10] (C) to[bend left=7] (E) to[bend left=5] (G)''',r'\draw[isotherm] (D)--(E);')
marked(37,'A/0/1.43/left B/2.44/1.43/below=1pt,plotlabel C/5/1.43/right D/0/2.34/left E/5/2.98/right',
r'''(0,0)--(D) to[bend left=7] (B) to[bend left=6] (E) -- (5,0)''',r'\draw[isotherm] (A)--(C);')
marked(38,'A/0/2.52/left B/1.13/1.34/below=1pt,plotlabel C/0/1.34/left D/2.46/3.24/above E/2.46/1.34/right=2pt,plotlabel G/3.4/2.25/below=1pt,plotlabel',
r'''(0,0)--(A) to[bend left=9] (B) .. controls (1.5,2.64) and (1.91,3.24) .. (D)
 .. controls (2.91,3.24) and (3.15,2.83) .. (G) .. controls (3.76,3.09) and (4.41,3.43) .. (5,3.43)--(5,0)''',
r'\draw[isotherm] (D)--(2.46,0); \draw[FieldTeal] (C)--(E) (2.46,2.25)--(5,2.25);')
marked(39,'A/.63/1.91/above_left=1pt,plotlabel',
r'''(0,0)--(0,2.95) to[bend left=9] (.99,1.91) to[bend left=8] (2.36,1.2)
 to[bend left=9] (5,2.95)--(5,0)''',r'\draw[isotherm] (.63,0)--(A);\draw[level] (0,1.91)--(.99,1.91);')
marked(40,'A/0/1.87/left B/1.12/1.18/above C/2.37/2.6/left D/3.39/2.6/above_right E/5/3.54/right F/5/2.6/right G/5/1.18/right H/0/1.18/left',
r'''(0,0)--(A) to[bend left=10] (B) to[bend left=6] (C)
 to[bend left=4] (1.7,3.89)--(3.04,3.89) to[bend left=8] (D) to[bend left=4] (E)--(5,0)''',
r'\draw[isotherm] (G)--(H) (C)--(F);')
