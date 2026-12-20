from base import *
edit(440,('C_2^x','C_2^y'),(r'\tau',r'\bm{\tau}'))
pages[440]+=r'''
\begin{center}
\emph{Table 2}\par\smallskip
\begingroup\footnotesize
\def\aaone{\mathbf a_1}\def\bt{\bm{\tau}}
\def\doubleclass#1#2#3{\begin{array}{@{}c@{}}(#1|#2)\\ (#1|#3)\end{array}}
\setlength{\arraycolsep}{2.7pt}
\renewcommand{\arraystretch}{1.28}
$\begin{array}{@{}l*{10}{c}@{}}
\toprule
 &(E|0)&(E|\aaone)&(C_2^x|0)&(C_2^x|\aaone)&
 \doubleclass{C_2^y}{0}{\aaone}&\doubleclass{C_2^z}{0}{\aaone}&
 \doubleclass{I}{\bt}{\bt+\aaone}&
 \doubleclass{\sigma_x}{\bt}{\bt+\aaone}&
 \doubleclass{\sigma_y}{\bt}{\bt+\aaone}&
 \doubleclass{\sigma_z}{\bt}{\bt+\aaone}\\
\midrule
\Gamma_1&2&-2&2&-2&0&0&0&0&0&0\\
\Gamma_2&2&-2&-2&2&0&0&0&0&0&0\\
\bottomrule
\end{array}$
\endgroup
\end{center}

From the numbers of elements and classes in the group we find that it has eight one-dimensional and two two-dimensional irreducible representations ($8\cdot1^2+2\cdot2^2=16$). All the one-dimensional representations are obtained from representations of the point group $D_{2h}$, the translation $(E|\mathbf a_1)$ being assigned the character 1. These representations, however, occur here as ``spurious'' representations and must be rejected. They do not solve the problem in question: their base functions are invariant under all translations, whereas the functions $\e^{\ii\mathbf{k}\cdot\mathbf{r}}$ with given $\mathbf{k}$ are certainly not invariant with respect to the translation $(E|\mathbf a_1)$. Thus there remain only two irreducible
'''
p=pages[441]
pages[441]=p[:p.index(r'\emph{Table 3}')]+r'''\begin{center}
\emph{Table 3}\par\smallskip
\begingroup\small
\def\aaone{\mathbf a_1}\def\bt{\bm{\tau}}
\renewcommand{\arraystretch}{1.25}
$\begin{array}{ccccc}
\toprule
&& (C_2^z|0)&(\sigma_x|\bt)&(\sigma_y|\bt)\\
(E|0)&(E|\aaone)&(C_2^z|\aaone)&(\sigma_x|\bt+\aaone)&(\sigma_y|\bt+\aaone)\\
\midrule
2&-2&0&0&0\\
\bottomrule
\end{array}$
\endgroup
\end{center}

'''+p[p.index(r'\section'):]
edit(441,('0, x',r'0, \varkappa'),('0, -x',r'0, -\varkappa'),('$x$ is an arbitrary',r'$\varkappa$ is an arbitrary'),(r'\pi i k_z',r'\pi\ii\varkappa z'))
line(623,lambda s:s+r'\fn{The notation for the irreducible representations of point groups is as in \emph{Quantum Mechanics}, \S{}95.}')
line(624,lambda s:s.replace('F_2^2','F_1^2',1))
line(629,lambda s:s+r'''\fn{The symmetry elements that appear in the point group $T_d$ are put first, followed by the elements obtained on multiplication of these by the inversion $I$. The elements $3C_2$ are rotations through $\pi$ about axes along the edges of the cubic cell; $6C_2'$ are rotations through $\pi$ about the diagonals of the faces; $6\sigma'$ are reflections in planes through opposite edges; $3\sigma$ are reflections in the planes of the faces.}''')
line(630,r'''\[\begin{array}{c*{10}{c}}
 & E & 8C_3 & 3C_2 & 6\sigma' & 6S_4 & I & 8S_6 & 3\sigma & 6C_2' & 6C_4\\
 F_{2g} & 3 & 0 & -1 & 1 & -1 & 3 & 0 & -1 & 1 & -1
\end{array}\]
Let us now see how this frequency is split when we leave the point $\mathbf{k}=0$.

A displacement along the spatial diagonal of the cubic cell gives the vector $\mathbf{k}$ the proper symmetry $C_{3v}$. For this group the representation given by the same three vibrational coordinates is reducible:
\[\begin{array}{cccl}
 E & 2C_3 & 3\sigma' &\\
 3 & 0 & 1 & {}=E+A_1,
\end{array}\]''')
save()
