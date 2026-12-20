from base import *
line(10,'')
edit(465,(r'\text{BaTiO}_2',r'\mathrm{BaTiO}_3'))
line(938,r'''\[\begin{aligned}
\text{(a)}\quad & x^2\sigma_{kl}\sigma_{k+1,l}^2\sigma_{k+1,l-1},\\
\text{(b)}\quad & x^8\sigma_{kl}^2\sigma_{k+1,l}^2\sigma_{k+1,l-1}^2\sigma_{k,l-1}^4
 \sigma_{k,l-2}^2\sigma_{k-1,l-1}^2\sigma_{k-1,l-2}^2,\\
\text{(c)}\quad & x^{10}\sigma_{kl}^2\sigma_{k+1,l}^2\sigma_{k+1,l-1}^2\sigma_{k,l-1}^2
 \sigma_{k-2,l-1}^2\sigma_{k-1,l-1}^2\\
 &\qquad{}\times\sigma_{k-1,l-2}^2\sigma_{k-1,l-3}^2\sigma_{k-2,l-3}^2\sigma_{k-2,l-2}^2.
\end{aligned}\]''')
for j in (939,940,941):line(j,'')
edit(520,('e^{ill}',r'\e^{\frac12\ii\phi}'),(r'\nu+s','n+s'),(r'$s = \sum \nu',r'$n = \sum \nu'))
line(1025,lambda s:s.replace(r'\[\Phi =',r'\[\begin{aligned}\Phi &=').replace(r' - \frac{NT}',r'\\ &\quad{}- \frac{NT}').replace(r'\tag',r'\end{aligned}\tag'))

edit(468,('w_{Cu}',r'w_{\mathrm{Cu}}'),('w_{Zn}',r'w_{\mathrm{Zn}}'))
edit(475,(r'H_h = -\eta h',r'\hat H_h = -\hat\eta h'),(r'operator $\eta',r'operator $\hat\eta'),(r'\right)_\eta \frac{\partial \eta}',r'\right)_h \frac{\partial \eta}'))
edit(477,('h_r','h_t'),(r'4B\eta^2)',r'4B\eta^3)'))
edit(478,('^{1/8}','^{1/3}'))
line(248,lambda s:s.replace("_i'","_i"))
line(293,lambda s:s.replace(r'\eta^4',r'\eta^3',1))
edit(482,('_a',r'_\alpha'))
edit(483,(r'\bullet',r'\alpha'))
line(1019,lambda s:s.replace(r'\quad (151.11) \end{aligned}',r'\end{aligned}\tag{151.11}'))

line(186,lambda s:s.replace('equilibrium condition',r'equilibrium condition\hspace{0pt plus 0.8em}'))
edit(487,('O_h^2','O_h^9'))
line(357,r'''\[\left.\begin{array}{clllc}
\text{(a)}&(000)&&&O_h\\
\text{(b)}&(\tfrac12\,\tfrac12\,\tfrac12)&&&O_h\\
\text{(c)}&(\tfrac14\,\tfrac14\,\tfrac14),&(-\tfrac14\;{-}\tfrac14\;{-}\tfrac14)&&T_d\\
\text{(d)}&(0\,\tfrac14\,\tfrac14),&(\tfrac14\,0\,\tfrac14),&(\tfrac14\,\tfrac14\,0),&\\
 &(0\,\tfrac14\;{-}\tfrac14),&(-\tfrac14\,0\,\tfrac14),&(\tfrac14\;{-}\tfrac14\,0)&D_{2h}
\end{array}\right\}\tag{145.13}\]''')
edit(488,('u_e',r'u_\alpha'),(r'e^{2\pi i',r'\e^{2\pi\ii '))
for group in ((380,382,384),(393,395)):
 a=[]
 for j in group:
  s=raw.splitlines()[j-1].replace('$','')
  a.append(r'\mathrm{'+s[:2]+'}&'+s[3:].replace('), (','),&(').replace(r' \& cyclic',r'\ \text{\& cyclic}').replace('cyclic}, (','cyclic},&('))
 for j in group[1:]:line(j,'')
 line(group[0],r'\[\begin{array}{@{}rllll@{}}'+'\\\\\n'.join(a)+r'\end{array}\]')
edit(489,('ABC_2',r'\mathrm{ABC}_2'),('AB_3',r'\mathrm{AB}_3'),('[htbp]','[H]'))
edit(492,('Omega_i','Omega_t'))
line(462,'')
edit(493,('Omega_r','Omega_t'),(r'\partial r',r'\partial \mathbf{r}'),(r'$\Omega_t$ is',r'$\Omega_t$ is\fn{'+raw.splitlines()[461]+'}'))
edit(495,(r'\langle \Delta\eta \rangle_V^2',r'\langle (\Delta\eta)^2 \rangle_V'))
edit(497,(r'&= \Omega +',r'&= \bar\Omega +'),(r'\partial r',r'\partial \mathbf{r}'),(r'd\Gamma',r'\dd\Gamma'))
line(534,r'''\[\begin{aligned}
\Omega[\eta(\mathbf r)] &=-T\log\sum_N \e^{\mu N/T}\int\exp\left(-\frac{E_N(p,q)}{T}\right)\\
&\quad{}\times\prod_{\mathbf k}\delta(\eta'_{\mathbf k}-\eta'_{\mathbf k}(p,q;N))\,
\delta(\eta''_{\mathbf k}-\eta''_{\mathbf k}(p,q;N))\,\dd\Gamma_N,
\end{aligned}\tag{147.2}\]''')
edit(498,("eta_k' =","eta_k ="),('_k',r'_{\mathbf{k}}'),(r'\e^{ik',r'\e^{\ii\mathbf{k}'))
edit(499,(r'\bar{\eta}',r'\tilde{\eta}'))

save()
