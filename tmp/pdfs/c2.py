from base import *
edit(54,('i. e. ', 'i.e.~'))
edit(55,(r'\Delta T,',r'\Delta\Gamma,'),(r'\dd eg.',r'deg.'),('11,606','11{,}606'))
edit(57,(r'\Sigma \mathbf{P}',r'\sum \mathbf{P}'))
edit(59,('\nIn general textbooks',r'\par In general textbooks'))
edit(60,('subscript $t$ to','subscript to'),(r'\overline{\partial E}(p, q; \lambda)',r'\overline{\partial E(p, q; \lambda)}'))
edit(61,(r'\[F =',r'\[\mathbf F ='),(r'\bar{F}',r'\bar{\mathbf F}'),(r'\frac{\partial E(p, q; \mathbf{r})}',r'\frac{\overline{\partial E(p, q; \mathbf{r})}}'),(r'\dd s',r'\dd \mathbf{s}'))
edit(65,(')_v',')_V'),(')_p',')_P'))
edit(67,(')_p',')_P'))
edit(73,(')_p',')_P'))
edit(74,('C_P','C_p'),('C_V','C_v'),(r'{d \log',r'{\dd \log'))
edit(76,(')_w',')_W'))
edit(83,(r'{\partial S^2} \delta S^2',r'{\partial S^2}'))
edit(87,('C_P','C_p'),('C_y','C_p'),('tsatisfical','statistical'))
for i in [93,94]:
 edit(i,(r'\Omega',r'\bm{\Omega}'))
edit(94,(r'\bm{\Omega}^2',r'\Omega^2'))
edit(95,('E_{in}',r'E_{\mathrm{in}}'))
for n in [75,81]:
 m=re.search(r'\n\\begin{figure}.*?\\end{figure}\n',pages[n],re.S)
 t=pages[n].replace(m[0],' ')
 p=t.index('\n\n',m.start())
 pages[n]=t[:p]+'\n'+m[0]+t[p:]

save()
