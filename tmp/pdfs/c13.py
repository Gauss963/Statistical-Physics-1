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
edit(420,('j(x,',r'\mathbf j(x,'))
for j,l in enumerate([85,89,97,99,101,103,105],1):
 line(l,lambda s:s.replace(r'\problem ',r'\par\smallskip\noindent\textbf{%d.}~'%j))
edit(425,(r'\Gamma_r$',r'\Gamma_t$'))
edit(426,(r'base-centred lattice $(\Gamma_b^b',r'base-centred lattice $(\Gamma_o^b'),('Gamma_b^b','Gamma_o^v'),('Gamma_f^f','Gamma_o^f'),('Gamma_q^b','Gamma_q^v'),('Gamma_c^b)$ and','Gamma_c^v)$ and'),('Gamma_c^b','Gamma_c^f'),('Gamma_{rh}',r'Gamma_{\mathrm{rh}}'))
edit(427,('Gamma_c^V','Gamma_c^f'),('Gamma_c^b','Gamma_c^v'),('v_b = 2v$,','v_v = 2v$,'))
together(427,57,58)
edit(428,('group $C_1$', 'group $C_i$'))
edit(429,('class $C_1$', 'class $C_i$'))
pages[429]=pages[429].split('\nSystem\n')[0]+r'''
\begin{center}
\small
\renewcommand{\arraystretch}{1.15}
\begin{tabular}{@{}l*{7}{c}@{}}
\toprule
System & \multicolumn{7}{c}{Classes}\\
\midrule
Triclinic & $C_1$ & $C_i$\\
Monoclinic & $C_s$ & $C_2$ & $C_{2h}$\\
'''
pages[430]=pages[430].split('System\n')[0]+r'''Orthorhombic & $C_{2v}$ & $D_2$ & $D_{2h}$\\
Tetragonal & $S_4$ & $D_{2d}$ & $C_4$ & $C_{4h}$ & $C_{4v}$ & $D_4$ & $D_{4h}$\\
Rhombohedral & $C_3$ & $S_6$ & $C_{3v}$ & $D_3$ & $D_{3d}$\\
Hexagonal & $C_{3h}$ & $D_{3h}$ & $C_6$ & $C_{6h}$ & $C_{6v}$ & $D_6$ & $D_{6h}$\\
Cubic & $T$ & $T_h$ & $T_d$ & $O$ & $O_h$\\
\bottomrule
\end{tabular}
\end{center}

In each of these sets'''+pages[430].split('In each of these sets')[1].replace('tetratohedral','tetartohedral')
pages[431]=pages[431].split('\nClass\n')[0]+r'''
\begin{center}
\emph{Table 1}\par\smallskip
\small
\renewcommand{\arraystretch}{1.07}
\begin{tabular}{@{}lc@{\qquad\qquad}lc@{}}
\toprule
Class & Number of groups & Class & Number of groups\\
\midrule
$C_1$ & 1 & $S_6$ & 2\\
$C_i$ & 1 & $C_{3v}$ & 6\\
$C_s$ & 4 & $D_3$ & 7\\
$C_2$ & 3 & $D_{3d}$ & 6\\
$C_{2h}$ & 6 & $C_{3h}$ & 1\\
$C_{2v}$ & 22 & $C_6$ & 6\\
$D_2$ & 9 & $C_{6h}$ & 2\\
$D_{2h}$ & 28 & $D_{3h}$ & 4\\
$S_4$ & 2 & $C_{6v}$ & 4\\
$C_4$ & 6 & $D_6$ & 6\\
$C_{4h}$ & 6 & $D_{6h}$ & 4\\
$D_{2d}$ & 12 & $T$ & 5\\
$C_{4v}$ & 12 & $T_h$ & 7\\
$D_4$ & 10 & $T_d$ & 6\\
$D_{4h}$ & 20 & $O$ & 8\\
$C_3$ & 4 & $O_h$ & 10\\
\bottomrule
\end{tabular}
\end{center}

'''
assert sum(map(int,re.findall(r'& (\d+)',pages[431])))==230
for n in [431,440,441]:
 edit(n,(r'\emph{Table ',r'\begin{minipage}{\linewidth}\centering\emph{Table '),(r'\end{center}',r'\end{minipage}\end{center}'))
edit(434,('8/v_b','8/v_v'),(r'e^{\mathbf{b}',r'\e^{\ii \mathbf{b}'))
for j in (422,423,424,425,426):
 line(j,lambda s:re.sub(r"(?<![a-z\\])([tr])(?=\W)",r"\\mathbf{\1}",s))
line(433,r'\[\phi_{\mathbf k\alpha}=u_{\mathbf k\alpha}\e^{\ii\mathbf k\cdot\mathbf r},\tag{134.3}\]')
for n in (436,437,439):
 page(n,lambda s:re.sub(r'(?<!\\bm\{)\\tau',r'\\bm{\\tau}',s))
edit(438,(r'e^{\mathbf{k}',r'\e^{\ii \mathbf{k}'))
edit(439,('prystallographic','crystallographic'),('boluprovodnikakh','poluprovodnikakh'),(r'}_\alpha}',r'}\alpha}'),(r"}'_\alpha}",r"}'\alpha}"))
edit(438,(r'will be multiplied by $\e^{\ii \mathbf{k}\cdot\mathbf{r}}',r'will be multiplied by $\e^{\ii \mathbf{k}\cdot\bm{\tau}}'))
edit(442,(r'\mathbf{C}_2','C_2'))
edit(443,('{ccc} E &','{ccc} & E &'),(r'2\pi i \kappa z',r'2\pi\ii \varkappa z'),(r'2 \cos 2\pi x',r'2 \cos 2\pi \varkappa'))
edit(444,(r'\sum_{\sigma} \chi',r'\sum_{G} \chi'),(r'in\pi',r'\ii \pi z'),(r'2\pi i(',r'2\pi\ii('))
for n in (444,445):
 edit(n,(r'\tau',r'\bm{\tau}'))
a,b=pages[448].split('\n'+r'\textsuperscript{||} ')
b,d=b.split('} The diamond lattice')
pages[448]=a+'} The diamond lattice'+d.replace(r'\textsuperscript{||}',r'\fn{'+b+'}').replace('T_a','T_d')
edit(449,('O_h^2','O_h^7'),('C_l','C_i'),(r'\hat{\hat{V}}',r'\hat{\mathbf V}'),(r'\tau_j',r'\tau'),(r'\tau',r'\bm{\tau}'))
for n in range(447,450):pages[n]=pages[n].replace('_{vib}',r'_{\mathrm{vib}}')
line(651,lambda s:s.replace('u_{',r'\mathbf{u}_{'))
edit(452,('F_i','F_t'),('$u(x',r'$\mathbf u(x'),(r'u_{\mathbf{k}} u_{\mathbf{k}',r'u_{i\mathbf{k}} u_{l\mathbf{k}'),(r'A_{il}(\mathbf{u})',r'A_{il}(\mathbf{n})'),('giving 2 re $(' ,r'giving $2\operatorname{Re}('))
line(668,lambda s:s.replace('A_{il}','A_{ii}'))
edit(453,('u_i u_j','u_i u_l'),('F_i','F_t'),('u_{xk}',r'u_{x\mathbf k}'),(r'\sum_k',r'\sum_{\mathbf k}'))
edit(454,('u_i u_i','u_i u_l'),('A_{ii}','A_{il}'))
line(720,r'\[\begin{aligned} \chi_{il}(\mathbf r) &= \langle (u_{i1} - u_{i2}) (u_{l1} - u_{l2}) \rangle \\ &= 2\langle u_i u_l \rangle - \langle u_{i1} u_{l2} \rangle - \langle u_{i2} u_{l1} \rangle \end{aligned}\]')
line(721,r"($\mathbf r = \mathbf r_1 - \mathbf r_2$). It remains to substitute $\mathbf u_1$ and $\mathbf u_2$ as the expansions (137.1). Noting that the mean values $\langle u_{i\mathbf k}u_{l\mathbf k'}\rangle$ are zero when $\mathbf k'\neq-\mathbf k$, and are given by (137.11) when $\mathbf k'=-\mathbf k$, we find")
edit(456,('b_1 b_2','b_i b_l'),(r'\chi_{ii}',r'\chi_{il}'),(r'\chi_{il}(r)',r'\chi_{il}(\mathbf r)'),('A_{ii}(u)',r'A_{il}(\mathbf n)'),('A_{ii}','A_{il}'),(r'\cos k \cdot r',r'\cos \mathbf k \cdot \mathbf r'),(r'\rho_b \rho_b'+"'",r"\rho_{\mathbf b} \rho_{\mathbf b'}"),(r'\rho_b',r'\rho_{\mathbf b}'),('ib \\cdot',r'\ii\mathbf b \cdot'),("b' ",r"\mathbf b' "),('-b$',r'-\mathbf b$'),('u(r',r'\mathbf u(\mathbf r'),('r_1 - r_2',r'\mathbf r_1 - \mathbf r_2'),('u_1 - u_2',r'\mathbf u_1 - \mathbf u_2'),('= u_',r'= \mathbf u_'))
edit(457,('158.6','138.6'),(r'r^2 \alpha_b',r'r^{T\alpha_b}'),('b_i b_i','b_i b_l'),(r'\alpha_b',r'\alpha_{\mathbf b}'))
edit(458,(r'\mathbf{C}', 'C'),(r'\mathbf{D}', 'D'),(r'\infty,h',r'\infty h'),(r'\infty,p',r'\infty v'))
edit(459,('F_i','F_t'),(r'\partial \mathbf{n}_k',r'\partial n_k'),(r'n_i}{\partial x_m}',r'n_l}{\partial x_m}'))
edit(461,(r'\nabla  \mathbf{n})',r'\nabla)\mathbf{n}'),('rho_{18}','rho_{12}'),(r'\angle ',r'\Delta '),(r'\nu_a',r'\nu_\alpha'),(r'\nu_b',r'\nu_\beta'))
edit(462,('a_8','a_3'),(r'\nu_{x',r'\nu_{z'),(r'(\nabla\times _x \nu)',r'(\nabla\times \nu)_x'),(r'\nu)_x^2',r'\nu)_x^2'),('F_i','F_t'))
line(834,r'\[\langle \nu_\alpha(\mathbf r_1)\nu_\beta(\mathbf r_2)\rangle=\int\e^{\ii\mathbf k\cdot\mathbf r}\langle\nu_{\alpha\mathbf k}\nu_{\beta\mathbf k}^*\rangle V\,\dd^3k/(2\pi)^3;\tag{141.7}\]')
edit(463,(r'\nu_k',r'\nu_{\mathbf k}'))
for n in (461,462,463):pages[n]=re.sub(r'\\nu(?!_(?:\\(?:alpha|beta)|\{[zy\\]?(?:alpha|beta|\\beta|\\alpha|\\mathbf\{k\}))|\^2)',r'\\bm{\\nu}',pages[n])
edit(464,(r'\mathbf{u} = \mathbf{n}_0',r'\mathbf{n} = \mathbf{n}_0'),(r'\mathbf{v}',r'\bm{\nu}'),('F_r','F_t'),(r'v_k^2',r'\nu_{\mathbf k}^2'),(r' v^2',r' \nu^2'),(r'-i\kappa',r'-\ii\bm{\kappa}'),('}_k','}_{\\mathbf k}'))
edit(462,(r'\nu_{\mathbf{k}}',r'\bm{\nu}_{\mathbf{k}}'))
save()
