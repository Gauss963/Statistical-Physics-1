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
save()
