from base import *
edit(132,(r'\rho_k',r'\Omega_k'))
edit(134,(' := ',' = '),(r'\cosh^2 t',r'\cosh t'),(r'The number $\dd v_z$',r'The number $\dd \nu_{\mathbf v}$'))
edit(135,(r'\dd v_v',r'\dd \nu_{\mathbf v}'),('the absolute magnitude of the velocity','the absolute magnitude $v$ of the velocity'))
edit(136,(r"\[v' =",r"\[\nu' ="),("$v'N",r"$\nu'N"),(r'\dd v_v',r'\dd \nu_v'),(r'\dd v_\theta',r'\dd \nu_\theta'),(r'\[v = 16',r'\[\nu = 16'))
edit(137,(r'\sum (N_j',r'\sum_j (N_j'))
edit(140,('-E_N T','-E_n/T'),('-e_N T',r'-\varepsilon_k/T'),('-e(p, q)',r'-\varepsilon(p, q)'))
edit(141,('e^V','eV'),('-s_k/T',r"-\varepsilon'_k/T"))
edit(142,('T)_p','T)_P'),('T)_v','T)_V'))
page(145,lambda t:movenote(t,r'\log(T_1 T_2)$.','We everywhere'))
line(334,lambda l:l.replace('Nc_p','Nc_v'))
line(344,lambda l:l.replace('$S_2$, $T_1$, $P_1$','$S_2$, $T_1$; $S_1$, $T_1$, $P_1$'))
for n,seq in [(350,'P_1,T_1; P_1,T_2; P_2,T_2; P_2,T_1; P_1,T_1'),(354,'P_1,S_1,T_1; P_1,S_2; P_2,S_2,T_2; P_2,S_1; P_1,S_1,T_1'),(361,'V_1,S_1,T_1; V_1,S_2; V_2,S_2,T_2; V_2,S_1; V_1,S_1,T_1')]:
 line(n,lambda l:l.split('being')[0]+'being $'+seq.replace('; ','$; $')+'$.')
edit(149,('r_{vib}',r'r_{\mathrm{vib}}'),('epsilon_0 T','epsilon_0/T'),('T^{1/2}','T^{l/2}'))
edit(150,('epsilon_0 T','epsilon_0/T'),('^{1/2}','^{l/2}'),('H-1','l/2-1'))
line(435,r'\[\dd w_\varepsilon = \frac{1}{T^{l/2}\Gamma(\frac12 l)}e^{-\varepsilon/T}\varepsilon^{l/2-1}\dd\varepsilon.\tag{44.3}\]')
line(449,lambda l:l.replace('_k/T',"_k'/T"))
edit(151,('c_p = 3','c_v = 3'))
edit(152,(r'\dot{s}',r'\zeta'),(r'\omega/T',r'\varepsilon_0/T'),('between the electrons}', 'between the electrons '+raw.splitlines()[483]+'}'))
line(484,'')
pages[153]=pages[153].rstrip()+'\n'
edit(155,('e^V','eV'))
edit(157,('/2T}', '/2TI}'),('(v+1)/T',r'(v+\tfrac12)/T'),(r'c_{\text{v}}','c_v'))
edit(158,('2kT','2kI'),(r'o_\xi',r'o_\zeta'))
edit(159,('^2/2T','^2/IT'))
edit(161,(r'0, \frac{1}{2}',r'0,2'),(r'1, \frac{1}{2}',r'1,3'),('-h^2',r'-\hbar^2'))
for i in [161,162]:
 for a in 'HD':edit(i,(a+'_2',r'\mathrm{'+a+'}_2'))
edit(162,(r'3e^{-\hbar^2/2IT}',r'3e^{-\hbar^2/IT}'),('_{vib}',r'_{\mathrm{vib}}'))
line(664,r'corresponding to a constant specific heat $c_{\text{vib}} = 1$\fn{Again in accordance with the classical results of \S{}44.} and a chemical constant')
pages[163]=pages[163].rstrip()+'\n'
edit(164,('vib}}T}', 'vib}}/T}'))
edit(165,('/Tr^2}', '/T} r^2'))
edit(166,('$A$ their',r'$\Delta$ their'),('-A/T',r'-\Delta/T'),('_{e1}',r'_{\mathrm{el}}'),('$A',r'$\Lambda'),('_A',r'_\Lambda'),('A-doubling',r'$\Lambda$-doubling'),('$O_2$',r'$\mathrm{O}_2$'))
edit(167,('_{el}',r'_{\mathrm{el}}'),('$O_2$',r'$\mathrm{O}_2$'))
edit(156,('$A = 0',r'$\Lambda = 0'))
edit(167,('F_{1,',r'F_{{}^1'),('_{tr}',r'_{\mathrm{tr}}'),('CH_4',r'\mathrm{CH}_4'),(r'^\circ K',r'^\circ\mathrm{K}'))
edit(169,(r'\sum_{\mathbf{z}}',r'\sum_\alpha'))
t=pages[170]
pages[170]=t[:t.index('Nuclear spin')]+r"""\begin{center}
\renewcommand{\arraystretch}{1.13}
\setlength{\tabcolsep}{13pt}
\begin{tabular}{cccc}
\hline
Nuclear spin & 0 & 1 & 2\\ \hline
$J=0$ & --- & --- & 1\\
$1$ & --- & 1 & ---\\
$2$ & 2 & 1 & ---\\
$3$ & --- & 2 & 1\\
$4$ & 2 & 2 & 1\\ \hline
\end{tabular}
\end{center}
"""+t[t.index('The value of the sum'):]
edit(171,('$m$ which',r'$\mathfrak M$ which'),(r'$m = N\bar{m}',r'$\mathfrak M = N\overline{\mathfrak m}'),(r'\bar{m}',r'\overline{\mathfrak m}'),(r'\[m =',r'\[\mathfrak M ='),(r'T, \nu, N','T,V,N'),(r'\mathbf{l}',r'\mathbf{L}'))
line(830,lambda l:l.replace(r'\hat{m}',r'\hat{\mathfrak M}').replace('m(q,',r'\mathfrak M(q,'))
edit(171,(r'\hat{m}',r'\hat{\mathfrak m}'))
line(840,r"\[B_k = 2 \sum_{k'}' \frac{|(m_z)_{kk'}|^2}{\epsilon_{k'}^{(0)} - \epsilon_k^{(0)}} - \frac{e^2}{4mc^2} \sum_a (x_a^2 + y_a^2)_{kk},\tag{52.5}\]")
edit(172,('along $H$',r'along $\mathbf H$'),('respect to $H$',r'respect to $\mathbf H$'),('moment $m$',r'moment $\mathfrak m$'),(r'm = N_\gamma H',r'\mathfrak M = N\chi\mathbf H'),(r'\gamma =',r'\chi ='),(r'\bar{A}^2',r'\overline{A^2}'))
edit(174,('-ek^0/T',r'-\varepsilon_k^{(0)}/T'),(r'= \overline{M_S M_L}',r'= \overline{M_S}\,\overline{M_L}'))
edit(175,(r'\vec{B}',r'\bar{B}'),(r'\varepsilon^{(0)} - \varepsilon^{(0)}',r"\varepsilon_{J'}^{(0)} - \varepsilon_J^{(0)}"),("M_{J'}","M'_J"),('m_x','m_z'),('n_x','n_z'),('| m |',r'| \mathfrak m |'),(r'\beta n(',r'\beta\mathbf n('),('$n$',r'$\mathbf n$'),(r'\bar{n}_z^2',r'\overline{n_z^2}'),(r'spacing $\Lambda$',r'spacing $\Delta$'))
for i in [172,174,175]:edit(i,('m_z',r'\mathfrak{m}_z'))
edit(176,(r'\bar{A}^2',r'\overline{A^2}'),(r'\frac{1}{3}\sigma',r'\frac{1}{2}\bm{\sigma}'),(r'$\sigma$ represents',r'$\bm{\sigma}$ represents'),(r'\sigma_t',r'\sigma_\zeta'),(r'\[B =',r'\[\bar B ='))
save()
