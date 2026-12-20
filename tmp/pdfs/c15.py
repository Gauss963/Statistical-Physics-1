from base import *

area=r'\mathfrak{S}'
edit(536,(r'\delta',area))
for n in pages:
 page(n,lambda s:s.replace(r'\bar{s}',area).replace(r'\beta',area).replace(r'R_{\text{min}}',r'R_{\min}'))
edit(539,('T_e','T_c'),('r_e','r_c'))
edit(541,(r'q^2)/\lambda}',r'q^2)}/\lambda'))
edit(542,('P_1 = 2','P_l = 2'),('P_2 = 2v_1','P_g = 2v_l'))
edit(545,('e^{-w_a T}',r'\e^{-w_a/T}'),(r'\frac{\partial c_a}{\partial T}',r'\frac{\mathfrak{S}c_a}{vT}'),(r'\partial \dd \alpha',r'\mathfrak{S}\dd \alpha'))
edit(547,(r'\right)_p',r'\right)_P'),('C_m','C_{nv}'))
edit(549,('theretically','thoretically'))
edit(551,(r'\leq','<'))
line(285,lambda s:s.replace(r'\alpha',r'\bm{\alpha}'))
edit(553,('4\\pi r^3$',r'4\pi r^3/3$'))
edit(556,('r_{cr}',r'r_{\mathrm{cr}}'),('R_{min}',r'R_{\min}'),(r'+ m\psi',r'+ n\psi'),('n/eL',r'n/\e L'))
pages[557]=r'''% Source PDF 557
\clearpage\thispagestyle{empty}\origpage{538}\null\vfill
\centerline{\itshape This page intentionally left blank}\vfill\null\clearpage
'''

save()
