from base import *
edit(100,('E = E$',r'E = \bar E$'),('_'+'{c1}',r'_{\mathrm{cl}}'))
edit(102,('w_{r_z}','w_{v_x}'),('mv_z^2','mv_x^2'))
edit(103,('v_x^2 + v_y^2','v_z^2 + v_r^2'))
edit(104,(r'\bar{v}_x^2',r'\overline{v_x^2}'),(r'\bar{v}^n',r'\overline{v^n}'),('PROBLEM. 1.',r'\problem'))
h,t=pages[104].split('For reference')
pages[104]=h.replace('ponent\n','ponent\\fn{For reference'+t.strip()+'}\n')
edit(105,(r'v^{\bar{2}r}',r'\overline{v^{2r}}'),(r'\bar{\varepsilon}^2',r'\overline{\varepsilon^2}'))
edit(106,('Q^2',r'\Omega^2'))
for i in [107,108,109]:edit(i,(r'\epsilon_n T',r'\epsilon_n/T'))
edit(107,(r'\hbar d/',r'\hbar \dd /'),(r'}, n\psi',r',n}\psi'))
edit(108,(r'2\alpha\omega',r'2a\omega'),(r'\[\rho_q = a',r'\[q\rho_q = a'),(r') \rho_q,',r') q\rho_q,'))
edit(109,('q_{n+1}','q_{n,n+1}'))
line(469,lambda s:s.replace(r'\[\dd w_p =',r'\[\begin{aligned}\dd w_p &=').replace(r'\left[ 1',r'\\ &\quad{}\times\left[ 1').replace(r'\]',r'\end{aligned}\]'))

edit(110,('+ E/T',r'+ \bar E/T'),('E - TS',r'\bar E - TS'),('mean energy $E$',r'mean energy $\bar E$'))
edit(111,(r'\hbar)^4',r'\hbar)^s'),('\nFrom the purely',r'\par From the purely'))
edit(112,(r"\dd I'(s",r"\dd \Gamma$ ($s"),(r"\dd I'",r'\dd \Gamma'),(r'\dd I.',r'\dd \Gamma.'))
for n in [114,115,116]:edit(n,(r'\mathcal{V}',r'\bar V'))
edit(115,(r"\sum' ",r"\sum_m' "))
for n in (117,118):edit(n,(r'(i/\hbar',r'(\ii/\hbar'))
def avg(t):return r'\overline{'+t+'}'
for j in (447,449,455,483,485):
 a=r'\left( \frac{\partial U}{\partial q_i} \right)^2'
 line(j,lambda s:s.replace(a,avg(a)))
for j in (447,449):
 a=r'\frac{\partial^2 U}{\partial q_i^2}'
 pages[121]=pages[121].replace(a,avg(a),1) if j==447 else pages[121].replace(r'\['+a,r'\['+avg(a))
for t in (r'\frac{\partial^2 U}{\partial q_i \partial q_k}',r'\frac{\partial U}{\partial q_i} \frac{\partial U}{\partial q_k}'):
 edit(122,(t,avg(t)))
edit(122,(r'\sum_k \sum_k',r'\sum \sum_k'))
for n in (124,125):
 edit(n,(r'\Omega',r'\bm{\Omega}'),(r'\Sigma ',r'\sum '))
edit(124,("$v'$",r"$\mathbf{v}'$"))
edit(125,('v_{1,','v_{1'))
edit(126,(r'\frac{E}{T}',r'\frac{\bar E}{T}'),('E - TS',r'\bar E - TS'))
edit(127,(r'\e^{i\Omega + \mu N - E_N(p, q)/T}',r'e^{[\Omega + \mu N - E_N(p, q)]/T}'))
edit(129,(r'\partial \bar{E}_n',r'\overline{\partial E_n}'))

for n in (120,121):edit(n,('F_{cl}',r'F_{\mathrm{cl}}'))
save()
