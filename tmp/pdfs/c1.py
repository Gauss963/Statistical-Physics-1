from base import *
edit(21,('1, 2, ..., $s$',r'$1,2,\ldots,s$'))
edit(24,('10^{14}','10^{15}'),('g(p, q)',r'\rho(p, q)'))
edit(26,(r'$. $\dd p^{(2)}',r'\cdot\dd p^{(2)}'))
edit(27,(r'\vec{f}^2',r'\overline{f^2}'),(r'\vec{f}',r'\bar{f}'))
edit(28,(r'}{f} \propto',r'}{\bar f} \propto'))
edit(29,('momenua','momenta'))
for n in (30,32):
 edit(n,(r'\gamma',r'\bm{\gamma}'),(r'\delta',r'\bm{\delta}'),(r'\bm{\delta}(E',r'\delta(E')) if n==32 else edit(n,(r'\gamma',r'\bm{\gamma}'),(r'\delta',r'\bm{\delta}'))
edit(33,('mL^3','mL^2'))
edit(36,('\nThe usual coordinate',r'\par The usual coordinate'))
edit(38,('w_{nm}','w_{mn}'))
edit(40,(r'-iE_n',r'-\ii E_n'),(r'i/\hbar',r'\ii/\hbar'))
edit(41,(r'\vec{f}',r'\bar f'),(r'\dd I',r'\dd\Gamma'))
edit(43,('E = E$',r'E = \bar E$'),(r'\[W(E) \Delta',r'\[W(\bar E) \Delta'),(r'\[w(E) \Delta',r'\[w(\bar E) \Delta'),(r'\Gamma(E)}{\dd E}',r'\Gamma(\bar E)}{\dd E}'),('$g$',r'$\rho$'),(r'\[g(E)',r'\[\rho(\bar E)'))
edit(44,(r"\Delta I'",r'\Delta\Gamma'),(r'\Delta I',r'\Delta\Gamma'),('w(E)',r'w(\bar E)'),(r'\beta E\]',r'\beta \bar E\]'))
edit(45,(r'\hbar)^*',r'\hbar)^s'))
edit(47,('mean energy $E_a$',r'mean energy $\bar E_a$'),('S_a = S_a(E_a)',r'S_a = S_a(\bar E_a)'),('really are of $E_a$',r'really are of $\bar E_a$'),('mean values $E_a$',r'mean values $\bar E_a$'),('E_a = E_a',r'E_a = \bar E_a'),('But the $E_a$',r'But the $\bar E_a$'),(r'\Pi \Delta E_a',r'\prod\Delta E_a'))
edit(48,(r'\Delta I',r'\Delta\Gamma'))
for n in [47,48]:edit(n,('e^',r'\e^'))
pages[50]=pages[50].split(' be observed in}')[0]+r''' be observed in such a system, arising from a (very improbable) large fluctuation. Then we can say that it will be, with very high probability, a point of type 1, at which the entropy has reached a minimum, and not one of type 2, at which the entropy will decrease further.
\par\smallskip\noindent\begin{minipage}{\linewidth}
  \centering\input{figures/fig001}
  \captionsetup{type=figure}\caption{}\label{fig:1}
\end{minipage}}\par

'''
save()
