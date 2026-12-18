# Nezávislá analytická oponentura A až E

Podkladem pro analýzu modelů byly jejich formální definice a soubory JSON. Zdejší výpočty slouží ke kontrole vztahů, nikoli k certifikaci dlouhých desetinných rozvojů. Kontrola příbuznosti s literaturou se týká matematické struktury, nikoli otázky, zda někdo dříve vypsal přesně stejné tabulky pravidel.

## C má přesně známou Airyho rekurenci

Položme $w=l^TWr$ ve značení specifikace C. Ve všech případech je $v_k$ násobkem $r$. Po dosazení

$$
v_k=b r\left(\frac{w}{bh}\right)^k\Omega_k
$$

do vztahů pro $S_k$ zbudou jen skaláry. První rovnice dá $\Omega_1=1/2$. Další dvě po využití $l^TH[r,r]=h$ dávají

$$
2\Omega_k=(3k-4)k\Omega_{k-1}+
\sum_{j=1}^{k-1}\binom{k}{j}\Omega_j\Omega_{k-j}.
$$

Zavedení $\Omega_0=-1$ zahrne i první rovnici. Jde přesně o rekurenci Airyho konstant v [Jansonově přehledu, rovnice (21) a (22)](https://www2.math.uu.se/~svantejs/papers/sjN1.pdf#page=3). Hodnoty $1/2,5/4,45/4$ jsou uvedeny už v [P. Flajolet a G. Louchard, *Analytic Variations on the Airy Distribution*, Algorithmica 31 (2001), tabulka 1](https://algo.inria.fr/flajolet/Publications/FlLo01.pdf#page=2).

V $A_k$ je navíc faktor $1/t_0$ a bere se složka nula. Tyto faktory i $b$ a mocniny $w/(bh)$ se v poměru přesně vykrátí. Proto $R=\Omega_1\Omega_3/\Omega_2^2=18/5$. Shodují se koeficienty singularity, nikoli přímo normalizované momenty plochy pod Brownovou exkurzí, které obsahují faktory gama. Rovnost pro všechny poruchy je důsledkem jednoduchého kladného kritického směru, nenulové kvadratické nelinearity a aditivní délky. Zrcadlová symetrie ani právě tři typy vrcholů v této redukci nehrají podstatnou roli.

## E jako známá statistika extrémů

Označme $F(u)=\int_u^\infty(1+y^d)^{-1}\,dy$, $I_j=\int_0^\infty F(u)^j\,du$, $K=F(0)=\pi/[d\sin(\pi/d)]$. Koeficient $a$ ze specifikace E vstupuje do $A_j$ jako $a^{-(j+1)/d}$. Tím je přesně zajištěna shoda poměru uvnitř jakékoli rodiny s týmž vedoucím řádem $d$ a stejným způsobem měření.

Hustota $f(y)=1/[K(1+y^d)]$ na kladné poloose je zobecněné rozdělení beta druhého druhu GB2 s parametry $(a,b,p,q)=(d,1,1/d,1-1/d)$ v konvenci [T. Eckernkemper a B. Gribisch, tabulka 1](https://wisostat.uni-koeln.de/sites/statistik/user_upload/Main.pdf#page=18). Parametr $a$ v této čtveřici je parametr statistického rozdělení, nezávislý na výše uvedeném označení rychlosti.

Je-li $Y_i$ nezávislý výběr z této hustoty a $m_j=\mathbb E\min(Y_1,\ldots,Y_j)$, je $m_j=I_j/K^j$. Stačí integrovat pravděpodobnost, že všech $j$ hodnot převýší $u$. Položme $G_j=1-m_j/m_1$. Jde o relativní rozšířené Giniho koeficienty, viz [H. Shalit a S. Yitzhaki, *Mean-Gini, Portfolio Theory, and the Pricing of Risky Assets* (1982), oddíl V, rovnice (25) a vlastnost 2](https://ageconsearch.umn.edu/record/232569/files/hebrewuniv-workingpapers-8204.pdf#page=30), kde je popsán nenormalizovaný koeficient $m_1G_j$. Platí tudíž přesně

$$
R_d=\frac{m_1m_3}{m_2^2}=\frac{1-G_3}{(1-G_2)^2}.
$$

Odkazy dokládají rozdělení i statistické funkcionály. Samotné složení do tohoto poměru je zde odvozeno, v citovaných zdrojích jsem je pro tuto rodinu nedohledal. Vyhledání prvních dvanácti číslic za desetinnou tečkou pro deset vypočtených hodnot ve třech skupinách na veřejném webu nevrátilo shodu. Toto je slabý negativní výsledek, nikoli doklad prvenství.

### Redukce všech integrálů na speciální funkce

Následující odvození je nezávislé na statistické interpretaci. Označme $r=1/d$, $a=2r$, $b=1-r$, $c=3r$ pouze v této části. Píšeme $\psi$ pro digamu a $\psi_1$ pro její derivaci. Potom

$$
I_1=\frac{\pi r}{\sin(2\pi r)},\qquad
I_2=\frac{2\pi r^2}{\sin(3\pi r)}[\psi(1-r)-\psi(2r)].
$$

Při $d=3$ se druhý výraz čte jako $2\psi_1(2/3)/9$. První vztah plyne z Eulerova integrálu beta po výměně pořadí integrace. Pro druhý napišme $I_2/2$ jako integrál $x/[(1+x^d)(1+y^d)]$ na $0<x<y$. Po dosazení $x=uy$ a rozkladu podle $y^d$ vyjde vnější integrál $\int_0^1 u(1-u^{d-3})/(1-u^d)\,du$. Je roven $r[\psi(1-r)-\psi(2r)]$.

Pro $d\ne4$ vychází

$$
I_3=\frac{6\pi r^3}{\sin(4\pi r)}J,\qquad
J=\sum_{n\ge0}\left[
\frac{\psi(n+b)-\psi(n+c)}{n+a}-
\frac{\psi(n+2b)-\psi(n+1+a)}{n+b}
\right].
$$

Důkaz vychází z rozdělení integrálu pro trojici do šesti uspořádání. Na $0<x<y<z$ je čitatel $x$, jmenovatel je součin $1+s^d$ pro $s=x,y,z$. Po substituci $x=uvz$, $y=vz$ je čitatel s jakobiánem $uv^2z^3$. Označme $U=u^d,V=v^d$. Rozklad racionální části v $z^d$ a Eulerův integrál dávají po integraci podle $z$ faktor $\pi r/\sin(4\pi r)$ krát

$$
\frac{uv^2}{1-UV}
\left[\frac{1-v^{d-4}}{1-V}-
U v^{d-4}\frac{1-u^{d-4}}{1-U}\right].
$$

Pro $d=3$ zde nejprve použijeme místo $z^3$ výraz $z^{s-1}$. Rozklad a samostatná integrace platí pro $0<s<d$. Integrál součinu je analytický v pásu $0<\Re s<3d$ pro pevná $u,v\in(0,1)$, takže v součtu lze pokračovat do $s=4$. Po rozvoji $(1-UV)^{-1}$ geometrickou řadou dostaneme výše uvedenou řadu pro $J$. Obě části lze sčítat zvlášť, protože mají po integraci členy řádu $O((n+1)^{-2})$ a před rozvinutím má každá pevné znaménko. Při $d=4$ jde o odstranitelnou singularitu. Diferencování čitatele podle $r$ je oprávněno lokálně stejnoměrným odhadem téhož řádu i pro derivace. Dostaneme

$$
I_3=\frac{6}{64}\sum_{n\ge0}
\left[\frac{\psi_1(n+3/4)}{n+1/2}
-\frac{\psi_1(n+3/2)}{n+3/4}\right].
$$

### Konečná redukce na logaritmy a polylogaritmy

Pro $d\ne4$ lze nekonečnou řadu nahradit konečnou kombinací hodnot dilogaritmu a známých funkcí. Konkrétně

$$
J=\tfrac12[\psi(a)-\psi(b)]^2-\zeta(2)
+d^2\int_0^1\frac{1-z}{1-z^d}\int_0^z\frac{w}{1-w^d}\,dw\,dz.
$$

Pro důkaz položme $H_N(s)=\sum_{n=0}^N(n+s)^{-1}$ a $T_N(s,t)=\sum_{0\le n\le m\le N}[(n+s)(m+t)]^{-1}$. Rozvinutím rozdílů digamy dostaneme

$$
J=\lim_{N\to\infty}\left[T_N(a,c)+T_N(b,2b)-H_N(b)H_{N+1}(a)\right].
$$

Součin vznikne spojením $T_N(a,b)+T_N(b,1+a)$. Zanedbané ocasy v rozdílech jsou $O(\log(N+2)/(N+1))$. Platí $2T_N(s,2s)=H_N(s)^2-\zeta(2)+o(1)$, neboť po položení $m=n+k$ je levá strana součtem $[(n+s)(k+s)]^{-1}$ na trojúhelníku $n+k\le N$. Zbývající roh čtverce konverguje k $\int_0^1-\log(1-x)\,dx/x=\zeta(2)$. Proužky šířky $\varepsilon N$ u os mají součet $O(\varepsilon)$, což zdůvodní přechod k integrálu. Nakonec rozdíl $T_N(a,c)-T_N(a,2a)$ má v limitě integrální vyjádření

$$
\int_0^1\frac{t^{c-a-1}-t^{a-1}}{1-t}\int_0^t\frac{x^{a-1}}{1-x}\,dx\,dt.
$$

Dosazení $t=z^d,x=w^d$ dá tvrzení. Obě racionální části mají jen jednoduché póly v kořenech jednotky. Vnější nemá pól v jedničce. Po parciálních zlomcích zbývají integrály $\int_0^1\log(1-\alpha z)/(1-\beta z)\,dz$, kde $\alpha^d=\beta^d=1$, $\beta\ne1$. Pro $\alpha=\beta$ jde o druhou mocninu logaritmu. Jinak substituce $s=1-\beta z$ dává lineární kombinaci primitivních funkcí $\log s$ a $\operatorname{Li}_2(-\alpha s/(\beta-\alpha))$ s větvemi spojitými na integrační cestě. Tím je redukce konečná.

Výjimka $d=4$ vede z trigamové řady po využití integrálu pro $\psi_1$ ke vzorci

$$
I_3=6\int_0^1\frac{-\log z}{1-z^4}
\left[\int_0^z\frac{w}{1-w^4}\,dw-z^2\int_0^z\frac{w^2}{1-w^4}\,dw\right]dz.
$$

Po vložení $-\log z=\int_z^1 ds/s$ jde o iterované integrály váhy tři s póly v nule a ve čtvrtých odmocninách jednotky. Obecné souvislosti s cyklotomickými mnohonásobnými zeta hodnotami uvádí [K. C. Au, *Iterated Integrals and Multiple Polylogarithm at Algebraic Arguments*](https://arxiv.org/abs/2201.01676). 
I zde existuje konečná redukce na klasické polylogaritmy v algebraických bodech. Po parciálních zlomcích řešíme integrály $\int_0^1\log z\log(1-\alpha z)/(1-\beta z)\,dz$ pro čtvrté odmocniny jednotky $\alpha,\beta$. Při $\alpha=\beta$ integrace po částech dává násobek integrálu $\int_0^1\log^2(1-\alpha z)\,dz/z$. Pro $\alpha\ne\beta$ dosazení $t=1-\beta z$ dává kromě jednodušších členů integrál

$$
\int\log(1-t)\log(1-ct)\frac{dt}{t},\qquad c=\frac{\alpha}{\alpha-\beta}.
$$

Součin dvou logaritmů převedeme na polovinu součtu jejich čtverců minus polovinu čtverce rozdílu. Pro jednotlivé čtverce dosadíme argument příslušného logaritmu za $y$, pro rozdíl položíme $y=(1-t)/(1-ct)$. Pak $dt/t=dy/(y-1)-dy/(y-1/c)$. Stačí tedy elementárně ověřit derivaci

$$
\int\frac{\log^2 y}{y-s}\,dy=
\log^2 y\log(1-y/s)+2\log y\,\operatorname{Li}_2(y/s)-2\operatorname{Li}_3(y/s).
$$

Ve všech těchto substitucích je nutné brát větve spojitě po integrační dráze a krajní případy jako limity. Případné konstanty z větví logaritmů vedou jen na členy nižší váhy.

Číselné hledání PSLQ navíc naznačuje

$$
256 I_3\ \stackrel{?}{=}\ 15\pi^3+12\pi\log^2 2-24\pi^2\log 2
-384\,\Im\operatorname{Li}_3((1+i)/2).
$$

Tento poslední kratší vztah je pouze numerická hypotéza. Závěr o redukci na cyklotomické integrály na něm nezávisí.

### E01 má zvlášť jednoduchou přesnou hodnotu

Pro $d=3$ je $a=b=2/3,c=1$. Z téhož trojúhelníkového součtu získáme

$$
J=\tfrac12[\zeta(2)-\psi_1(2/3)].
$$

Opravdu, pro $h_n=\sum_{k=1}^n1/k$ máme $T_N(a,1)=H_N(a)H_N(1)-\sum_{n=0}^N h_n/(n+a)$. V posledním součtu přičtěme a odečtěme $h_n/(n+1)$. Součet těchto pomocných členů je $[H_N(1)^2-\zeta(2)]/2+o(1)$. Zbývající rozdíl s opačným znaménkem je v limitě roven

$$
\int_0^1 (x^{a-1}-1)\frac{\log(1-x)}{1-x}\,dx
=\tfrac12\{[\psi(a)+\gamma]^2+\zeta(2)-\psi_1(a)\}.
$$

Poslední rovnost je koeficientem u $s$ v rozvoji $B(a,s)-1/s$ v nule. Po spojení s $T_N(a,2a)$ se všechny kvadráty rozdílů digamy vyruší. Pro $P=\psi_1(2/3)$ tedy

$$
I_1=\frac{2\pi}{3\sqrt3},\qquad I_2=\frac{2P}{9},\qquad
I_3=\frac{2\pi}{9\sqrt3}(P-\pi^2/6),\qquad
R_3=\frac{\pi^2(P-\pi^2/6)}{P^2}.
$$

Trigama v tomto bodě je prostý součet $9\sum_{n\ge0}(3n+2)^{-2}$ a dá se tedy vyjádřit pomocí $\zeta(2)$ a Dirichletovy hodnoty $L(2,\chi_{-3})$.

### Co zaručí a co nezaručí symetrie

Při pevném $d$ dává shodu celé otevřené okolí kladných vedoucích koeficientů a hladkých kladných profilů s uvedeným řádem v nule. Změny v E jsou proto skutečnými změnami časů i samostatných amplitud. O věcné síle testu ale rozhoduje, co se smělo měnit.

* Reakce založená na objemu, kladná hustota v centru a nenulová lineární odezva zajišťují mocninu $d$. Volba normy ani krychlová symetrie po přepočtu nehrají roli. Při hustotě mizející kvadraticky nebo při kvadratické odezvě vznikne místo ní $d+2$ či $2d$.
* Ve skalární dynamice s touž symetrií lze přidat třeba $\varepsilon r^m$ pro celé $2<m<d$. Získáme $R_m$ pro jakkoli malé kladné $\varepsilon$. Jde o změnu mimo předepsaný mechanismus, nikoli o selhání některé z vylosovaných regulárních poruch.
* Je-li počáteční hustota $g(x)\sim Cx^\beta$, kde $-1<\beta<d-2$, vznikne místo $I_j$ integrál $\int_0^\infty u^\beta F(u)^j\,du$ a exponent bude $(j+1+\beta)/d-j$. Při $\beta\downarrow-1$ má tento integrál vedoucí člen $K^j/(1+\beta)$, takže poměr konverguje k jedné. Při $\beta\uparrow d-2$ diverguje první integrál, zatímco druhý a třetí mají konečnou limitu. Tedy při zachování dynamiky a změně měření lze získat jakoukoli hodnotu větší než jedna. Pro hladkou hustotu s kladnou hodnotou v nule se naopak původní výsledek zachová. Rovnoměrný výběr bodu v krychli by dal radiální hustotu $d x^{d-1}$, pro niž první předepsaná divergence vůbec nenastane.
* Samotný poměr je přirozený jako jedna plus čtverec variačního koeficientu doby při vážení dobou. Horní a dolní indexy ovšem nejsou vynuceny dynamikou. Analogicky se vykrátí měřítka u kteréhokoli $I_{j-1}I_{j+1}/I_j^2$ pro $j\ge2$. Pro $d\to\infty$ konverguje $F$ k $(1-u)_+$, takže $R_d\to9/8$. Vyplývá to z dominované konvergence s majorantou jádra $1$ před jedničkou a $y^{-3}$ za ní.

Závěrem je E dobře vymezená rodina poměrů pro daný řád a protokol měření. Deset dimenzí představuje deset členů téže funkce exponentu. Už samotné analytické zúžení na známé funkce neprokazuje, že přesná kombinace dříve vyšla tiskem. Stejně tak absence číselné shody neprokazuje novou nezávislou univerzální konstantu.

## B a opakování téhož vedoucího tvaru

Nechť $A_i=\alpha U_i$ a $B_i=\beta V_i$, kde $U_1=V_1=1$. Po změně $y=\alpha z/\beta$ se $H(z)$ změní na $\beta^q\langle(U_i y-V_i)^q\rangle$. Faktor $\beta^q$ se vykrátí v poměru. Zůstává pouze $(N,q,p,U,V)$. Minimální $k$ se může projevit v exponentu relaxace, ale samostatně do poměru nevstupuje. Koeficienty $c,d$ také vymizí.

Porovnání těchto klíčů bylo provedeno v přesné racionální aritmetice. Tabulka uvádí pouze změny se stejným klíčem jako základ, nikoli všechny dvojice variant.

| Rodina | Stejný klíč jako základ |
|---|---|
| B01 | 2, 3, 4 |
| B02, B03, B04, B06 | žádná |
| B05 | 1, 2, 4 |
| B07 | 2, 4, 5 |
| B08 | 1, 3, 4, 5 |
| B09 | 1, 2, 3, 4 |
| B10 | 1, 3 |

Zvlášť průhledná je B09. U poslední varianty se jediná změna redukovaného klíče týká $p$, které se zdvojnásobí. Výsledek proto klesne přesně na polovinu. Žádná šestice B nepřežila všechny poruchy. Při racionálních koeficientech je každá hodnota algebraická stupně nejvýše $q$, neboť patří do $\mathbb Q(z_*)$.

## A a D jako skalární algebraické úlohy

V A pevný bod aktivity vyhovuje polynomu stupně nejvýše $d-2$. Značky do nestabilní hodnoty vůbec nevstupují. V širší třídě rostoucích pravidel stačí přičíst k $P(p)$ výraz $\varepsilon p(1-p)(p-p_*)$. V Bernsteinově bázi stupně $d$ jde o malou změnu vnitřních koeficientů. Při dostatečně malém $|\varepsilon|$ zůstanou všechna ostrá znaménka i monotónnost zachovány. Bod $p_*$ se nepohne, vlastní hodnota se změní o $\varepsilon p_*(1-p_*)$. Tato analytická kontrola širší třídy se nezapočítává jako vylosovaná porucha.

V D je dvouterminálová spolehlivost opět Bernsteinův polynom, jehož koeficienty jsou pravděpodobnosti spojení podmíněné počtem otevřených hran. Nenulový netriviální kořen po odstranění faktorů $p(1-p)$ má stupeň nejvýše $m-2$ a hodnota derivace transformace v tomto kořeni leží v témže číselném tělese. Neizomorfnost grafů sama o sobě nezajišťuje různost polynomů. Shodu je nutné testovat na úrovni polynomu a případně kořene. V obou rodinách je jednotkou právě jeden krok blokování. Složení dvou kroků by při stejném pevném bodě dalo druhou mocninu multiplikátoru.

## Reprodukce

Skript `reduce.py` vyžaduje Python 3 a mpmath. Porovnává klíče B, počítá rekurenci C zlomky a pro E porovnává řadu pro třetí integrál s kvadraturou neúplné funkce beta. Skript `identity.py` nezávisle vyčísluje zkrácený integrál a kontroluje tvar pro $d=3$ a hypotézu pro $d=4$. Výstupy jsou v `overeni.txt` a `identity.txt`. Hlášená numerická shoda se vztahuje k pracovním přesnostem použitých skriptů, nikoli k rigorózním intervalům.
