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

line(186,lambda s:s.replace('equilibrium condition',r'equilibrium\hspace{0pt plus 0.5em} condition'))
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


edit(499,('value $\\tilde{\\eta}$',r'value $\bar{\eta}$'))
for n in [499,501]:
 page(n,lambda s:s.replace('_k',r'_{\mathbf{k}}').replace('_{-k}',r'_{-\mathbf{k}}').replace('$k$-space',r'$\mathbf{k}$-space'))
edit(500,(r'\infty \exp',r'\propto \exp'),(r'\mathbf{k} < \mathbf{k}_0','k < k_0'),(r'g \mathbf{k}^2','gk^2'))
edit(504,(r'\theta',r'\delta'))
edit(505,(r'1/\beta',r'1/\delta'),(r'\rangle_\nu',r'\rangle_V'))
edit(506,(r'\kappa',r'\nu'),('h_i','h_t'))
edit(507,(r'\theta 0',r'\beta\delta'),(r'\theta',r'\beta'),(r'\epsilon',r'\zeta'),('rr^*',r'rt^\nu'),('rt^*',r'rt^\nu'))
fn=raw.splitlines()[722].split('} ')[1].split('} Substituting')[0]
line(723,'} Substituting in the condition')
line(727,lambda s:s.replace(r'\textsuperscript{||}',r'\fn{'+fn+'}'))
edit(508,('vd',r'\nu d'),(r'$\eta^2 \sim',r'$\bar\eta^2 \sim'),(r'V \sim \eta^2',r'V \sim \bar\eta^2'))
line(737,lambda s:s.replace(r'\mathbf{r}','r').replace('t^{-r}',r't^{-\nu}').replace('h^{-r}',r'h^{-\mu}'))
edit(509,('Delta_r','Delta_t'))
edit(510,('tu^{d_1}',r'tu^{\Delta_t}'),('hu^{d_1}',r'hu^{\Delta_h}'),(r'd_\mu',r'd\mu'),(r'\theta',r'\delta'),(r'\sigma',r'\varepsilon'))
edit(511,(r'h^{\mu/t}',r'h^{\mu/\nu}/t'),('{rd}',r'{\nu d}'),(r'r/\mu',r'\nu/\mu'),(r'\dd \mu',r'd\mu'),(r'\propto r^d',r'\propto t^{\nu d}'),(r'\eta = \eta h',r'\eta = \chi h'),(r'\epsilon',r'\zeta'))
edit(512,(r'2\dd \eta',r'2\Delta_\eta'),('\n'.join(raw.splitlines()[787:819]),r'''\[\begin{array}{cccccccc}
\alpha & \beta & \gamma & \delta & \varepsilon & \mu & \nu & \zeta\\[2pt]\hline
0&\tfrac13&\tfrac43&5&0&\tfrac25&\tfrac23&0\\
0.08&0.33&1.26&4.8&0.05&0.40&0.64&0.04
\end{array}\tag{149.12}\]'''))
for n in pages:
 page(n,lambda s:re.sub(r'\b([Tr])_e\b',r'\1_c',s).replace("Pokrovskil","Pokrovskiĭ").replace("Patashinskil","Patashinskiĭ").replace("skiï","skiĭ").replace("éksperimentalnof i teoreticheskof","éksperimental'noĭ i teoreticheskoĭ"))


edit(513,(r'\eta^8',r'\eta^6'))
line(856,lambda s:s.replace('(0)',r'(\mathrm{II})'))
line(868,lambda s:s.replace('(0)',r'(\mathrm{I})'))
for n in (513,514):page(n,lambda s:s.replace('_{cr}',r'_{\mathrm{cr}}'))
edit(515,('tran-\n\nsitions','transitions'))
edit(516,('C_u',r'C_\alpha'),('BD separating','$BD$ separating'))
block='\n'.join(raw.splitlines()[885:889])
edit(515,(block,''),('The region I', '\n'+block.replace('[htbp]','[H]')+'\nThe region I'))
edit(521,(r'\e^{it\phi}',r'\e^{\frac12\ii\phi}'),('say, as follows:',r'say, as follows:'+'\n'+r'\[\input{figures/directions}\]'))


edit(522,('e^{-kln}',r'\e^{-\frac14\ii\pi}'),('e^{kln}',r'\e^{\frac14\ii\pi}'),(r'e^{kl\theta}',r'\e^{\frac12\ii\phi}'),('v_0',r'\nu_0'),('r_0',r'\nu_0'))
line(1001,lambda s:s.replace('v',r'\nu '))
edit(523,(r'\e^{it_N}',r'\e^{\frac14\ii\pi}'),(r'e^{-2\pi i',r'\e^{-2\pi\ii '),(r'e^{2\pi i',r'\e^{2\pi\ii '),('l=1}^4','i=1}^4'),('lambda_l','lambda_i'))
edit(524,(r'\sqrt{2-1}',r'\sqrt{2}-1'))
edit(528,(r'\eta)_p',r'\eta)_t'),('F - F',r'F - \bar F'),('and $F$ its mean',r'and $\bar F$ its mean'))
edit(529,(r'\partial r}',r'\partial \mathbf{r}}'))
edit(531,(r'\theta',r'\beta'))
edit(532,(r'\theta',r'\delta'))
edit(533,(r'x \propto t^{1/',r'x \propto t/t^{1/'),(r'c_3x^{-2',r'c_3x^{-3'),(r'\propto r[',r'\propto t^\gamma['),(r'= \gamma h',r'= \chi h'),(r'r^\gamma',r't^\gamma'),(r'r^{\gamma',r't^{\gamma'))
edit(534,(r'\dd v',r'd\nu'),(r'\mu/v',r'\mu/\nu'))
edit(535,(r'\eta^2 t$ would',r'\eta^3 t$ would'))

for i in (510,511):
 page(i,lambda s:s.replace(r'h^{d\mu}',r'h^{{d}\mu}'))
save()
