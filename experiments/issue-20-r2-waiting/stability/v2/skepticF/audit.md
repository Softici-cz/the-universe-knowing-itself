# Oponentura F · Co určuje poměr kritických amplitud

**Verdikt.** Odvození poměru pro vymezená pravidla obstálo. Jako důkaz objevu nových univerzálních konstant bych výsledek nepřijal. Všechny varianty v dané dimenzi mají tentýž limitní zákon z konstrukce. Navíc jmenovatel po normalizaci přesně odpovídá již publikovanému vzorci pro logaritmickou derivaci dvourozměrné Bernsteinovy gama funkce. Konkrétní volbu rozdělení skoku a konkrétní číselné hodnoty jsem v prohledaných pracích nedohledal. Jejich priorita zůstává otevřená.

Podkladem byly výhradně oba soubory specifikace F, vlastní výpočet a níže uvedená literatura. Skript [check.py](check.py) ověřuje rozsah dimenzí, počty variant, kladnost parametrů, potřebné meze sytosti, sudost stupňů a rozdílnost parametrů \(a,p,\mathrm{sat}\) uvnitř šestic. Nehodnotím historii návrhu ani losování.

## Přesná shoda se starším vzorcem

Položme \(x=1/d\), \(W_0=1\), \(W_n=\prod_{i=1}^nY_i\), kde \(Y=1+U^{1/d}\) pro rovnoměrné \(U\) na jednotkovém intervalu. Zaveďme složený Poissonův proces \(\xi_s=d\log W_{N_s}\) s nezávislým Poissonovým čítačem jednotkové intenzity. Jeho Laplaceův exponent po přidání nezávislého ukončení s intenzitou \(h\) je \(\kappa(h,z)=h+1-b_{dz}\), kde \(b_v=\mathbb E Y^{-v}\). Pro potenciál procesu dostaneme integrací pravděpodobností počtu skoků

\[
U_h(dy)=\int_0^\infty e^{-hs}\mathbb P(\xi_s\in dy)\,ds
       =\sum_{n\ge0}(1+h)^{-n-1}\mathbb P(d\log W_n\in dy).
\]

[Minchev a Savov, lemma 4.1, rovnice (4.4)](https://arxiv.org/pdf/2308.11363#page=12) uvádějí pro kladné \(h\) přímo vztah

\[
\partial_h\log W_\kappa(h,1+z)=
 \int_{[0,\infty)}\frac{1-e^{-zy}}{e^y-1}\,U_h(dy).
\]

Zde se použije vzestupný faktor s normalizací \(c_+=1\) z jejich rovnice (2.7). Protože proces neklesá, integrace v této rovnici běží přes celé rozdělení a dává právě \(\kappa\) výše. Symbol \(W_\kappa\) značí speciální funkci autorů. Pro \(z=x-1\) má integrand v nule hodnotu \(x-1\). Tento atom dodává přesně diagonální část. Při \(h\downarrow0\) lze přejít k limitě monotónní konvergencí po změně znaménka. Pro \(n\ge1\) dostáváme záporné překryvy \(-(W_n^{d-1}-1)/(W_n^d-1)\). Tedy

\[
\boxed{R_d=\frac{x-1}{\partial_h\log W_\kappa(0+,x)}}.
\]

Shodu lze zkontrolovat i z [Barkera a Savova, poznámka 2.7 a věta 2.8, rovnice (2.11)](https://arxiv.org/pdf/1907.07966#page=6). Jejich součin se pro tento omezený exponent upraví na

\[
W_\kappa(h,x)=(1+h)^{x-1}
\prod_{k\ge0}\frac{1+h-b_{d(k+1)}}{1+h-b_{d(k+x)}}.
\]

Logaritmická derivace v nule je \(x-1+\sum_{k\ge0}(L_{dk+d}-L_{dk+1})\). Derivovat lze člen po členu, neboť \(b_s=O(s^{-d})\) plyne z \(\log(1+z)\ge z/2\) na jednotkovém intervalu a \(d\ge2\). Tím je doložena i existence pravé derivace v uvedeném vzorci.

Toto je konkrétní předchozí výsledek pro celý funkcionál. Samo dosazení zákona \(d\log(1+U^{1/d})\) nedokládá dřívější publikaci těchto jednotlivých hodnot. Ani jedna z obou prací tím automaticky neřeší přechod od původních pravidel F k limitnímu procesu.

## Kontrola původního odvození a interpretace

Integrál příspěvku jednotlivé sudé mocniny na krychli po normalizaci je \(r^{d+pk}/(1+pk)\). Integrační mez \(zr\) dává směs distribučních funkcí \(z^d\) a \(z^{d+pk}\) s nezápornými vahami. Čekací doba při pevné historii nezávisí na poloze dalšího podnětu. Pro libovolnou normu je největší vzdálenost bodu posunuté koule od počátku přesně poloměr plus norma posunu. Rovnost v trojúhelníkové nerovnosti realizuje bod na polopřímce ve směru posunu. Geometrický krok je tedy správný, pokud se po každém kroku skutečně vyplní celá obalová koule.

Při \(t>0\) téměř jistě dojde k výstupu, neboť nezávislé dolní meze násobitelů \(1+U_i^{1/d}/2\) mají kladný střední logaritmus. Počáteční bod \(r=0\) má nulovou pravděpodobnost. V každém konečném počtu kroků při \(r=(t/a)^{1/d}u\) a pevném \(u>0\) mizí vyšší členy profilu i sytost. Výstup se v tomto úseku pro malé \(t\) nemůže projevit, protože každý násobitel je nejvýše dva. Položme \(g(u)=(1+u^d)^{-1}\), \(J(w)=\int_0^\infty g(u)g(wu)\,du\). Pro integrační míru \(du\) je diagonála stupně \(i\) po přeškálování čekání faktorem \(t\) omezena

\[
2J(1)\big[\mathbb E(1+U^{1/d}/2)^{-1}\big]^i.
\]

Pro dvojici stupňů platí geometrický průměr příslušných mezí podle Cauchyovy–Schwarzovy nerovnosti. Součty jsou tedy absolutně konvergentní a limitu lze přenést pod ně. Dvojkový faktor u diagonály pochází z druhého momentu exponenciální veličiny a u smíšených členů z obou pořadí stupňů. Pro rovnoměrné poloměry proto platí

\[
A_D=\frac{2a^{-1/d}J(1)}{1-b_1},\qquad
A_S=\frac{2a^{-1/d}}{1-b_1}\left[J(1)+\sum_{n\ge1}\mathbb E J(W_n)\right].
\]

Obě amplitudy tedy závisejí na \(a\). Zkrácení ve zlomku je oprávněné. Je-li \(T\) doba do výstupu a \(\mathcal P\) posloupnost navštívených poloměrů, pak \(D=2\mathbb E\operatorname{Var}(T\mid\mathcal P)\). Podíl \(D/S\) lze také interpretovat jako pravděpodobnost, že dva náhodné okamžiky spadnou do stejného čekání, pokud se dráhy nejprve váží faktorem \(T^2\). Prostý průměr \(\mathbb E[\sum_i\tau_i^2/T^2]\) je jiná veličina.

Pro každý pevný kladný počáteční poloměr je i při \(t=0\) druhý moment konečný. Rychlost je zdola omezena \(ar_0^d\) a počet kroků je ovládán počtem pokusů do pevného počtu úspěchů \(U_i^{1/d}\ge1/2\). Divergence po průměrování pramení z přípravy u nuly. Pro \(t<0\) rozhoduje o uváznutí již počáteční stav, protože \(H\) přísně roste. Při rovnoměrném poloměru je podíl uvázlých pro malé záporné \(t\) roven \(H^{-1}(-t)\sim(-t/a)^{1/d}\). Samotný poměr zprava tuto zápornou větev vůbec nepoužívá.

## Které změny ponechají poměr stejný

Pro každou omezenou hustotu **poloměru** spojitou v nule s \(\rho(0)>0\) přibude v integrálu faktor \(\rho((t/a)^{1/d}u)\). Majorantu stačí násobit supremem hustoty. V obou amplitudách zůstane stejný faktor \(\rho(0)\). Hladkost není nutná. Totéž platí pro jiný pevný kladný výstupní poloměr s obdobnou dolní mezí zvětšení do výstupu.

Pro libovolnou jednotkovou kouli normy platí \(\operatorname{vol}(zrK)/\operatorname{vol}(rK)=z^d\). Užitečný je dokonce širší závěr. Stačí spojitost prostorové intenzity v počátku, kladné dolní a konečné horní omezení na celé kouli, posun asymptoticky rovný \(x\) v relativní normě a jeho velikost zdola omezená kladným násobkem \(\|x\|\). Pak lze v každém kroku vyčlenit pevnou kladnou váhu rovnoměrného rozdělení. Dolní násobitel se nahradí \(1+cBZ\) s nezávislou Bernoulliho veličinou \(B\) kladné střední hodnoty a \(c>0\). Geometrická majoranta stále funguje. Přesná symetrie profilu ani specifický tvar krychle tedy nejsou nutné. Všech pět vybraných poruch v každé dimenzi mění právě ty členy, které mizí v limitě, a škálu \(a\), jež se zkrátí.

## Protipříklady k širší univerzalitě

**Příprava bodu v objemu.** Nechť \(\rho(r)\sim C r^{q-1}\), kde \(0<q<2d\). Exponent se změní na \(q/d-2\). V obou amplitudách se společný faktor upraví na \(2Ca^{-q/d}/(1-b_q)\) a \(J\) se nahradí \(J_q(w)=\int_0^\infty u^{q-1}g(u)g(wu)\,du\). Důkaz používá stejnou majorantu s exponentem \(-q\). Na úseku odděleném od nuly je druhý moment rovnoměrně omezený. Pro \(w>1\) platí

\[
R_{d,q}^{-1}=1+\sum_{n\ge1}\mathbb E K_{d,q}(W_n),\qquad
K_{d,q}(w)=\frac{J_q(w)}{J_q(1)}
 =\frac{d}{w^d-1}\int_0^{\log w}e^{(d-q)y}\,dy.
\]

K odvození stačí substituce \(v=u^d\) a identita \([(1+v)(1+w^dv)]^{-1}=\int_0^1 [1+(1+s(w^d-1))v]^{-2} ds\). Po přeškálování \(v\) se integrál v čitateli i jmenovateli zkrátí. Vzorec je platný i pro \(q=d\). Jádro je přísně klesající v \(q\), tudíž poměr přísně roste. Rovnoměrný bod v krychli nebo libovolná spojitá prostorová hustota kladná v počátku dává \(q=d\). Výsledný exponent je \(-1\) a poměr přísně přesahuje původní hodnotu pro \(q=1\).

**Citlivost na rychlost při kladném parametru.** Ponechme rozdělení místa, všechny skutečné skoky, přípravu i předpis pro \(t\le0\). Jen celkovou rychlost pro \(t>0\) změňme na \(\max(H(r),t)\). Mezní čekání má střední hodnotu \(g_\infty(u)=\min(1,u^{-d})\le2g(u)\), takže exponent i důkaz konvergence zůstanou v platnosti. Po rozdělení integrálu v bodech \(1/w,1\) vyjde pro normovaný překryv

\[
K_\infty(w)=\frac{(2d-1)w^{-1}-w^{-d}}{2(d-1)}
 < \frac{d(w^{d-1}-1)}{(d-1)(w^d-1)}=K_{d,1}(w).
\]

Nerovnost je po úpravě \(\sum_{j=0}^{2d-2}w^j>(2d-1)w^{d-1}\), tedy ostrá nerovnost aritmetického a geometrického průměru pro \(w>1\). Nový poměr je

\[
\left(1+\frac{(2d-1)L_1-L_d}{2(d-1)}\right)^{-1}>R_d.
\]

Stejná ostrá změna směrem nahoru musí nastat i pro všechna dost velká konečná \(m\) při hladké rychlosti \((H^m+t^m)^{1/m}\) na kladné straně. Plyne to z dominance stejnou funkcí \(2g\). Tento zásah opouští předpoklad dvou nezávislých sčítaných intenzit. Ukazuje, že ani celý proces v kritickém bodě spolu s kritickým exponentem poměr neurčuje.

**Velikost skoku.** Změna vedoucího posunu na \(\lambda x\) pro \(\lambda>0\) dává \(Y=1+\lambda Z\). Každý \(W_n\) pro \(n>0\) při společné realizaci přísně roste s \(\lambda\). Z integrálu \(J\) plyne přísný růst poměru, tedy i pokles pro poloviční posun. Na každém kompaktním intervalu kladných \(\lambda\) zajišťuje majoranta odpovídající levému kraji spojitost. Při \(\lambda\downarrow0\) se každý jednotlivý normovaný překryv blíží jedné, takže poměr jde k nule. Při \(\lambda\to\infty\) se poměr blíží jedné podle dominované konvergence. Při zachování dimenze, symetrie i tvaru tak lze mimo původní třídu získat libovolnou hodnotu v otevřeném jednotkovém intervalu.

**Rozlišování událostí.** Při stávající rychlosti \(Q=t+H(r)\) přidejme virtuální události s rychlostí \(\eta Q\) beze změny stavu. Zákon dráhy poloměru a \(S\) zůstanou stejné. Pokud se každá událost počítá za konec stupně, jedno původní čekání se rozpadne na geometrický počet úseků se středním počtem \(1+\eta\), nezávislý na jejich exponenciálních délkách s parametrem \((1+\eta)Q\). Očekávaný součet čtverců je \(2/[(1+\eta)Q^2]\). Takto měřené \(D\) i \(R\) klesnou na \(1/(1+\eta)\) původní hodnoty. Při měření výlučně mezi skutečnými skoky je výsledek nezměněný. Jde o výhradu k definici pozorování mimo původní třídu.

## Rozlišení dimenzí bez číslic

Pro \(w>1\) položme \(A_w(s)=\int_0^{\log w} e^{sy}dy\). Pak \(K_{d,1}(w)=A_w(d-1)/A_w(d)\). Přísná logaritmická konvexita \(A_w\) z Hölderovy nerovnosti dokazuje přísný pokles jádra v \(d\). Navíc \(W_{n,d}\) při společných rovnoměrných losech přísně roste s dimenzí a pro \(n\ge1\) se blíží \(2^n\). Překryvy klesají také v \(w\), takže původní součet v dimenzi dvě poskytuje sčitatelnou majorantu. Jednotlivé členy konvergují k \(2^{-n}\). Proto jsou hodnoty navzájem různé a \(R_d\uparrow1/2\).

## Omezený test jednoduchých identit

Skript [check.py](check.py) vychází přímo ze specifikace. Pro malé celočíselné \(s\) integruje binomický rozvoj \(d(y-1)^{d-1}y^{-s}\) od jedné do dvou. Pro velká \(s\) prodlouží horní mez do nekonečna. Aproximace \(b_s^*=d!/\prod_{j=1}^d(s-j)\) má chybu nejvýše \(d\,2^{d-s}/(s-d)\). V použité oblasti je \(b_s^*<1/2\), takže chyba \(L_s\) je nejvýše čtyřnásobná. Racionální aproximaci \(L_s^*\) rozloží na jednoduché póly a rozdíly sečte pomocí digamy. Póly jsou jednoduché, protože stacionární body polynomu \(\prod_{j=1}^d(s-j)\) leží mezi jeho sousedními kořeny a na každém intervalu \([m,m+1]\) je absolutní hodnota nejvýše \(m!(d-m)!<d!\).

Pro každou z deseti dimenzí proběhly dva výpočty se sto a dvěma sty desetinnými místy pracovní přesnosti. Rozdíly byly menší než \(10^{-90}\). Při obou přesnostech skončil PSLQ bez nalezené relace pro vektory

- \((1,R,R^2,R^3,R^4,R^5)\),
- \((R,R^2,B)\) a \((1/R,B)\), kde \(B=(1,\pi,\pi^2,\log 2,\log^2 2,\pi\log 2,G,\zeta(3))\) a \(G\) je Catalanova konstanta.

Použité parametry byly `tol=1e-70`, `maxcoeff=10000`, `maxsteps=1500`. Shoda běhů není intervalový důkaz a neúspěch vyhledávacího algoritmu nedokazuje neexistenci žádné z relací. Uvedená identita přes Bernsteinovu gama funkci je přesná a na tomto numerickém testu nezávisí.

## Rozsah rešerše a další zdroje

Vyhledávání pokrylo veřejný web a fulltextové vyhledávání v arXiv v angličtině. Východisky byly výrazy *critical amplitude ratio*, *waiting times*, *sum of squares*, *participation ratio*, *multiplicative renewal*, *Bernoulli sieve*, *shot noise*, *first passage*, *continuum growth model*, *compound Poisson*, *shifted beta*, *incomplete beta*, *Bernstein-gamma*, *potential measures* a *derivatives*. Nejdůležitější přímá shoda je rovnice (4.4) citovaná výše. K posouzení původu jednotlivých částí sloužily také tyto prameny.

- [M. Deijfen, Asymptotic shape in a continuum growth model](https://www.cambridge.org/core/journals/advances-in-applied-probability/article/abs/asymptotic-shape-in-a-continuum-growth-model/D2DF186A03DE37008C5C2B0664274B28) popisuje růst s intenzitou úměrnou objemu a rovnoměrnou polohou události. Sleduje sjednocení koulí náhodných poloměrů. Krok s vyplněním obalové koule a kritický poměr F z tohoto modelu neplynou.
- [Gnedin, Iksanov a Roesler, Small parts in the Bernoulli sieve](https://dmtcs.episciences.org/en/articles/3567) pracují s multiplikativním procesem obnovy. Zde jej představují převrácené součiny \(1/W_n\).
- [Fitzsimmons a Pitman, Kac’s moment formula and the Feynman–Kac formula for additive functionals of a Markov process](https://www.stat.berkeley.edu/~pitman/kac.pdf) dávají obecný momentový rámec pro součty dob pobytu.
- [Rao a Teh, Fast MCMC Sampling for Markov Jump Processes and Extensions](https://jmlr.org/papers/v14/rao13a.html) popisují virtuální události zachovávající zákon dráhy. Faktor změny \(D\) výše je vlastní výpočet pro F.

Rešerše nebyla úplnou kontrolou citací ani placených databází. Neobsahovala hledání podle desetinných rozvojů, přímé prohledání katalogů konstant, domněnky mimo uvedené báze ani kontrolu všech jazykových variant. Výrok o nedohledané konkrétní specializaci má jen tento omezený rozsah.
