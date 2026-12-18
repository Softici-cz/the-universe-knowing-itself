# Minimální detekovatelný řád korelace

Pracovní matematická poznámka k [issue #17](https://github.com/Softici-cz/the-universe-knowing-itself/issues/17) · 18. prosince 2026

**Závěr.** Pro posuzování vlivu pořadí při pevném rozdělení četností navrhuji definovat první viditelný řád pomocí Walshova rozvoje. Pro všechna slova délky 12 vychází numericky řád 2 v pěti rodinách. Ve stejných rodinách má rozdíl vůči záměně symbolů řád 3. Pro dvoumůstkové články a uzavřené třípramenné copy odvozuji i pracovní meze pro limitní odezvu. Výsledky nejsou recenzované. Netvrdím prvenství.

## 1. Co se měří

Nechť délky $a_i\in\{1,2\}$ kódují znaménka $x_i=2a_i-3$. Pro konečná slova délky $n$ je výchozí mírou $\nu$ rovnoměrné rozdělení všech $2^n$ slov. Všechny pozice jsou očíslovány od nuly. Pro měřenou veličinu $D$ definujme

$$
f_n(x)=\frac{1}{n}\sum_{j=0}^{n-1}D(\sigma^j x),\qquad
h_n=f_n-\mathbb E_\nu[f_n\mid M],\qquad M=\#\{i:x_i=1\}.
$$

Zde $\sigma$ cyklicky posouvá vstup. Průměr odstraňuje privilegované místo začátku. Podmíněné centrování odebere každou závislost vysvětlitelnou pouhým počtem dvojek. Pro každý počet dvojek má nové pozorování nulovou střední hodnotu. Pokud má aplikace fyzikálně významný začátek nebo má detekovat změnu četností, je nutno volbu změnit.

Pro množinu různých pozic $A$ položme $\chi_A(x)=\prod_{i\in A}x_i$ a $\widehat h_n(A)=\mathbb E_\nu[h_n\chi_A]$. Z ortonormality Walshových charakterů dostaneme

$$
\mathcal S_{r,n}=\left(\sum_{|A|=r}\widehat h_n(A)^2\right)^{1/2},
\qquad
r_{\star,n}=\min\{r\ge 1:\mathcal S_{r,n}>0\},\qquad \min\varnothing=\infty.
$$

Závislost na rodině, pozorované veličině, kódování i referenční míře je součástí definice. Standardní složkou je Fourierova váha daného stupně [1]. Aby se v klasifikaci neztratila intenzita, uvádím i podíl $\mathcal S_{r,n}^2/\operatorname{Var}_\nu(h_n)$, pokud je jmenovatel kladný. Součet podílů je 1.

**První řád mizí přesně.** Cyklická invariance dává stejnou hodnotu všech koeficientů stupně 1. Jejich součet je $\mathbb E[h_n(2M-n)]=0$. Bez těchto úprav by první řád mohl měřit četnost symbolu nebo polohu konce slova.

**Proč jde o detekci.** Označme $P_r$ ortogonální projekci do stupně $r$. Permutační průměr $Qf=\mathbb E[f\mid M]$ zachovává stupeň, takže $P_r Q=QP_r$. Je-li $g=P_r h_n\ne0$, pak pro dost malé $t>0$ jsou $1\pm tg$ hustoty pravděpodobnostních měr vůči $\nu$. Zachovávají celé rozdělení $M$ a mění jen momenty řádu $r$. Rozdíl ve středních hodnotách $f_n$ je přesně $2t\|g\|_2^2$. Obráceně, má-li rozdíl dvou takových hustot nulové součinové momenty mimo řád $r$, leží ve stupni $r$ a je kolmý na všechny funkce $M$. Když $\mathcal S_{r,n}=0$, žádný takový rozdíl se ve střední hodnotě neprojeví. Používáme součinové momenty na různých pozicích, nikoli soubor všech kumulantů.

## 2. Experiment na všech slovech délky 12

Nechť $C_d(x)=n^{-1}\sum_i x_i x_{i+d}$ s indexy modulo 12. Zvolme dvě rozdělení

$$
\mu_\pm(x)=2^{-12}\left(1\pm\frac{C_1(x)-C_5(x)}{2}\right).
$$

- Hustoty jsou nezáporné, normované a invariantní vůči posunu. Obě mají pro $M$ stejný binomický zákon, protože pro dané $M$ mají všechny dvojice stejnou střední hodnotu pod $\nu$.
- U sousedů se párový moment mění z $-1/24$ na $+1/24$, při vzdálenosti 5 přesně obráceně. Stejná změna platí pro opačně orientované dvojice. Všechny ostatní součinové momenty na různých pozicích jsou totožné.
- Přeznačení $x_i\mapsto(-1)^i x_i$ převádí jednu míru na druhou. Proto se shodují Shannonovy entropie pro každou podmnožinu pozic včetně všech blokových entropií. Jde o výrok pro konečnou dvanáctici. Při periodickém pokračování se pozice mohou opakovat.
- Další kontrola používá pouze 924 přesně vyvážených slov s $M=6$. Po podmínění na $M$ se stále shodují četnosti, ale čistota jediného Walshova stupně na celé krychli už z tohoto testu neplyne.

Tabulka uvádí $\Delta_2=\mathbb E_+D-\mathbb E_-D$. Poslední sloupec měří podíl stupně 2 na rozptylu po odstranění vlivu složení a fáze. Normalizace G2 je odlišná.

| Rodina | $\Delta_2$ | $\Delta_2$ při $M=6$ | $\mathcal S_{2,12}$ | Podíl stupně 2 |
|---|---:|---:|---:|---:|
| Dvoumůstkové články R | 0,00369723 | 0,00446294 | 0,01295522 | 98,91 % |
| Třípramenné copy B3 | 0,00518815 | 0,00625621 | 0,01747781 | 98,31 % |
| Čtyřpramenné copy B4 | 0,00202459 | 0,00245396 | 0,00877598 | 96,46 % |
| Pětipramenné copy B5 | 0,00226687 | 0,00274036 | 0,00789802 | 97,06 % |
| Pretzelové články P | pod $10^{-14}$ v absolutní hodnotě | pod $10^{-14}$ | pod $10^{-14}$ | neurčeno |
| Uzavřené svazky rodu dva G2 | 0,00156118 | 0,00188498 | 0,00483249 | 99,41 % |

U článků je $D$ objem doplňku ve sféře $S^3$ při křivosti $-1$ na jedno křížení. U R se používá řetězový zlomek $[a_1+1,a_2,\dots,a_n+1]$. U Bp se opakují generátory $1,\ldots,p-1$ se střídáním znamének podle parity generátoru, vždy s příslušnou mocninou $a_i$. U P jsou parametry $1+a_i$. U G2 se střídají mocniny slov `a0*b2*c` a `B1*B3` v programu Twister [5]. Měří se objem dělený počtem jednotlivých Dehnových twistů v daném zápisu, vždy před průměrováním přes fáze. Výsledky v `summary.csv` zahrnují též kontrolu samotného objemu bez dělení. Protokol navazuje na [předchozí experiment](https://github.com/Softici-cz/the-universe-knowing-itself/tree/research/issue-17-entropy-volume/experiments/issue-17-entropy-volume).

Celkem 352 tříd rotací reprezentuje 4 096 slov. Výpočet obsahuje 8 268 záznamů po využití známých rotačních symetrií. U B3, B4, B5 a P mají výsledné triangulace v SnapPy stav 1. R používá Newtonovu metodu pro úhlový funkcionál [2]. U G2 mají výsledné numerické triangulace 93krát stav 1 a 607krát stav 2 se záporně orientovanými čtyřstěny. Kontrolují se dvě shodná řešení v toleranci $10^{-7}$, včetně opakování na cyklických zápisech. Výsledky této tabulky jsou numerické. Nejde o intervalový důkaz pro každou z 8 268 reprezentací.

**Co znamená nula.** Je-li $D$ permutačně invariantní, závisí jen na $M$ a dostaneme $r_{\star,n}=\infty$. U P je největší pozorovaná odchylka mezi slovy stejného složení menší než $5\cdot10^{-15}$. To je slučitelné se zachováním objemu při vhodných Conwayových mutacích [4]. Z konečné přesnosti samotné se přesná nula dokázat nedá.

**Co znamená třetí řád.** Ponecháme stejnou konstrukci a použijeme $D^-(x)=(D(x)-D(-x))/2$. Při globální výměně symbolů se charakter stupně $r$ násobí $(-1)^r$. Centrovaný rozvoj $D^-$ tedy obsahuje právě liché složky původního rozvoje. První je nulová a třetí má numericky nenulovou normu u týchž pěti rodin. Citlivost na trojice jsme zkontrolovali i přímým testem, který ve výše uvedeném vzorci nahrazuje $C_d$ průměrem $x_i x_{i+d}x_{i+2d}$. Změna znamének všech symbolů nyní prohodí obě míry. Pro B5 je rozdíl při tomto testu přibližně $-0{,}00015650$. Dřívější nevýznamný výsledek u B5 pro jinou perturbaci trojic proto neposkytoval důkaz zániku celého třetího stupně.


## 3. Přechod k limitě pro R a B3

Následuje pracovní odvození. Geometrické vstupy vycházejí z [2, 3]. Argument o stupních a chybě derivace je určen k samostatné kontrole.

**Omezená chyba při spojení slov.** Pro sudé délky definujme $T_n$ jako objem svazku s vláknem jednou propíchnutého toru pro střídající se mocniny $L,R$ s exponenty $a_i$. Označme $H_n=4T_n/3$. Faktor je $2/\mathbb E a_i$. Objem po odebrání osy třípramenného copu je $2T_n$ a při vyplnění osy se ztratí $O(1/n)$ [3, důkaz věty 5.6 v arXiv v4]. Dále $P_n=V(R)/2$ má otevřený řetězec vrstev s konci fixovanými na $\pi/2$ [2]. Na cyklu lze v předělu vynutit parametr $\pi/2$ za cenu nejvýše $13v_3$, kde $v_3<1{,}02$ je objem pravidelného ideálního čtyřstěnu. Stejná konstrukce pro dva řezy stojí nejvýše $26v_3$.

Pro úplnost popíšu řez. Po dělení parametrů hodnotou $\pi/2$ nechť $b$ je cyklické optimum. Ve vrstvách švů a uvnitř dvojek nastavíme pomocný parametr $q_i=1$, jinde $q_i=2/3$. Pro množinu švů $J$ zvolíme $\lambda_i=(6/7)^{d(i,J)}$ podle nejkratší vzdálenosti ve vrstvách a nahradíme $b_i$ kombinací $(1-\lambda_i)b_i+\lambda_i q_i$. Při zápisu trojice vrstvy $i$ se společnou vahou $\lambda_i$ se každý pomocný soused koriguje o $(\lambda_j/\lambda_i-1)(q_j-b_j)$, tedy nejvýše o $1/6$ v absolutní hodnotě. V normalizovaných úhlech $x,y$ má pomocná trojice před opravou rezervu alespoň $1/3$. Uvnitř dvojky nemohou oba sousedé být řezy, neboť se řeže na dvě části s kladnými sudými počty bloků. Třetí úhel se korekcí sousedů nemění. Konkávnost objemu vrstvy omezuje ztrátu součtem $\sum_i v_3\lambda_i\le13|J|v_3$.

Na švech je vrstva plochá a řetězce se oddělí. Jak $T_{m+n}$, tak $T_m+T_n$ leží mezi $P_m+P_n$ a $P_m+P_n+26v_3$. Pro libovolné dva sudé úseky tedy

$$
|H_{m+n}-H_m-H_n|\le B,\qquad B=\tfrac43\,26v_3.
$$

**Proč škálovat odmocninou.** Pro pevné $r\ge2$ položme $p_n=\|P_r H_n\|_2$. Ortonormalita a disjunktnost úseků dávají

$$
|p_{m+n}-\sqrt{p_m^2+p_n^2}|\le B.
$$

Proto $p_{2^jn}/\sqrt{2^jn}$ konverguje se součtem chyb nejvýše $B/((\sqrt2-1)\sqrt n)$. Limita nezávisí na výchozím sudém $n$. Pro pevný celočíselný násobek $k$ se při rozkladu na $k$ částí před normalizací nahromadí nejvýše $(k-1)B$ chyby, která po dělení $\sqrt{k2^jn}$ zmizí. Dvě výchozí délky porovnáme přes společný násobek.

Permutační průměr nerozhoduje o této limitě. Jednotkový symetrický vektor ve stupni $r$ je $e_{r,n}=\binom nr^{-1/2}\sum_{|A|=r}\chi_A$. Pro $b_n=\langle H_n,e_{r,n}\rangle$ dostáváme

$$
|b_{m+n}|\le B+\sqrt{\frac{\binom mr}{\binom{m+n}r}}\,|b_m|
+\sqrt{\frac{\binom nr}{\binom{m+n}r}}\,|b_n|.
$$

Pro délku menší než $r$ se příspěvek bere jako nula. Součet obou násobitelů je nejvýše 1, neboť každý je nanejvýš podíl délky příslušné části na celku. Rozštěpení na dvě téměř stejné sudé části dává $b_n=O(\log n)$, tedy $b_n/\sqrt n\to0$.

Nakonec lze přejít z $H_n/n$ ke skutečnému objemu na křížení. Položme $A_n=H_n/n$, $s=\sum_i a_i$ a $u_n=(s+c_0)/(3n/2)$ s $c_0=0$ pro B3 a $c_0=2$ pro R. Po cyklickém průměru máme $f_n=A_n/u_n+O(1/n)$ rovnoměrně ve slovech, protože $T_n$ je cyklicky invariantní. Stejný argument jako pro $p_n$, nyní pro projekci na všechny nekonstantní funkce, dává $\operatorname{Var}(A_n)=O(1/n)$. Z omezenosti $A_n$ plyne $\|A_n-\mathbb E A_n\|_4=O(n^{-1/4})$. Binomické četnosti a dolní mez $u_n\ge2/3$ dávají $\|1/u_n-1\|_4=O(n^{-1/2})$. Součin má tedy normu $L^2$ řádu nejvýše $O(n^{-3/4})$. Zbývající člen $\mathbb E[A_n](1/u_n-1)$ odstraní podmíněné centrování přesně. Tím pro obě rodiny a $r\ge2$ dostaneme společnou, dobře určenou limitu

$$
\boxed{\mathcal S_r^\infty=\lim_{n\to\infty,\ n\ {\rm sudé}}
\sqrt n\,\mathcal S_{r,n}=\lim_{n\to\infty,\ n\ {\rm sudé}}\frac{p_n}{\sqrt n}.}
$$

Pro jiné rodiny není existence této limity v této poznámce dokázána. Vyžadovala by další argument nebo jiné škálování.

## 4. Jak prokázat nenulovou limitní citlivost

Pro pevný vzor $A\subseteq\{0,\dots,d\}$ obsahující $0,d$ a $r=|A|\ge2$ má vstup délky $n>d$ pravděpodobnost

$$
p_t(x)=2^{-n}\prod_{j=0}^{n-d-1}(1+t\chi_{j+A}(x)),\qquad |t|<1.
$$

Prvních $d$ symbolů je rovnoměrných. Každý nový symbol jednoznačně určíme z předchozích a nového nezávislého znaménka se střední hodnotou $t$ pro součin na daném vzoru. Rovnoměrný zákon na $d$ po sobě jdoucích znaménkách se zachovává, protože vzor obsahuje oba konce. Zdroj je stacionární a má entropickou rychlost $H_2((1+t)/2)$. V nule se v prvním řádu mění výhradně momenty tvaru $A$ a jeho posunů. Při konečném $t$ mohou vzniknout i momenty vyšších řádů.

Položme $D_n(t)=\mathbb E_t H_n/n$. Chyba při spojení dokazuje konvergenci $D_n(t)$ přes sudá $n$ stejným dělením jako výše. Při půlení slova je derivace rozdílu $D_{2n}(t)-D_n(t)$ kovariancí normalizované chyby spojení s logaritmickou derivací pravděpodobnosti. Ta je součtem $2n-d$ nezávislých členů se střední hodnotou nula a rozptylem $1/(1-t^2)$. Absolutní hodnota derivace je proto nejvýše $B/\sqrt{2n(1-t^2)}$. Součet přes zdvojnásobování konverguje stejnoměrně na kompaktních podintervalech $(-1,1)$. Derivace limity v nule je tudíž

$$
K_A=D'(0)=\lim_n\frac{1}{n}\mathbb E_\nu[H_n Z_{A,n}],
\qquad Z_{A,n}=\sum_{j=0}^{n-d-1}\chi_{j+A},
\qquad |K_A|\le\mathcal S_r^\infty.
$$

Poslední krok používá $\|Z_{A,n}\|_2=\sqrt{n-d}$. Chyba od délky $N$ k limitě je nejvýše $B/((\sqrt2-1)\sqrt N)$. V nule lze použít i všechna sudá $n$, protože odhad je jednotný ve výchozí délce. Limitní normalizace souhlasí s objemem na křížení, neboť stacionární řetězec s kladnými přechody je ergodický, původní četnosti mají střední délku $3/2$ a objemy jsou lineárně omezené.

### Kontrola lokální aproximace

Podle tabulky 1 v [2] pro sousední parametry $(u,v,w)$ volíme $x=u+v-w$ v předělu a $x=u+w$ uvnitř dvojky. Dále $y=2v-x$ a $z=\pi-2v$. Objem vrstvy je součet tří Lobačevského funkcí $\Lambda(q)=\operatorname{Im}\operatorname{Li}_2(e^{2iq})/2$. Pro lokální volbu parametrů označme $F$ součet objemů a $g$ jeho gradient. Ověřujeme kladnost úhlů a $3\sin x\sin y>1$. Záporný hessián vrstvy má determinant 1, takže kvadratická forma ve změnách úhlů má dolní mez $4\sin x\sin y\,(dv)^2/\sin z$. Na úsečce k optimu v čase $s$ jsou oba siny v čitateli alespoň $(1-s)$ násobkem výchozích hodnot. Taylorův zbytek s vahou $1-s$ proto omezuje ztrátu vůči tečně zdola hodnotou $(dv)^2/3$. Maximalizací této kvadratické horní meze získáme $0\le T-F\le3\sum_i g_i^2/4$.

Pro poloměr 9 tabulky parametrů potřebujeme $m=22$ vstupních bloků na lokální příspěvek. Skript `response.py` ověřuje v aritmetice Arb tabulkové hodnoty na všech $2^{22}$ oknech. Po přenásobení faktorem $4/3$ je chyba omezená součtem nezáporných lokálních členů $e_i$ z druhých mocnin gradientu, jejichž střední hodnota je nejvýše $\epsilon=3{,}252\cdot10^{-9}$. Zaokrouhlení samotného $F$ se ošetřuje zvlášť.

Když podmíníme na okně příslušném $e_i$, zasahuje do něho nejvýše $m+d$ členů $Z_{A,N}$. Zbývající jsou na okně nezávislé a navzájem ortogonální. Podmíněná střední hodnota $|Z_{A,N}|$ je nejvýše $\sqrt N+m+d$. Pro $N>2(m+d)$ je tedy

$$
\left|K_A-(1-d/N)k_A^{\rm loc}\right|
\le \frac{B}{(\sqrt2-1)\sqrt N}
+\epsilon(\sqrt N+m+d)+\delta_{\rm round}.
$$

Zde $k_A^{\rm loc}$ je střední hodnota příspěvku $4F/3$ na blok násobeného součtem charakterů všech posunů $A$ uvnitř okna. Faktor $1-d/N$ přesně odpovídá počtu posunů v otevřené posloupnosti vůči cyklickému funkcionálu. Pro výpočet bereme $N=2^{32}$ jako analytický parametr. Tento počet slov ani délku přímé simulace nepředstavuje. $\delta_{\rm round}<6{,}3\cdot10^{-13}$. Celá mez je zaokrouhlena ven a závisí na správnosti odvození i kódu.

| Vzor | Lokální odhad | Dolní mez $K_A$ | Horní mez $K_A$ |
|---|---:|---:|---:|
| Dvojice (0,1) | +0,05342339 | +0,05190718 | +0,05493960 |
| Dvojice (0,2) | −0,01837860 | −0,01989482 | −0,01686239 |
| Dvojice (0,3) | +0,00632831 | +0,00481209 | +0,00784453 |
| Dvojice (0,4) | −0,00217333 | −0,00368956 | −0,00065711 |
| Trojice (0,1,2) | +0,00583166 | +0,00431544 | +0,00734787 |
| Čtveřice (0,1,2,3) | +0,00075300 | −0,00076321 | +0,00226922 |

Samostatná numerická kontrola přes periodické svazky v SnapPy se pro periodu 20 a všech devět sledovaných vzorů liší od lokálního odhadu o méně než $2\cdot10^{-8}$. Porovnává se cyklický součet místo otevřeného. Tato shoda je kontrola výpočtu, přesnost mezí nezvyšuje.

**Důsledek pro klasifikaci.** Pro $D$ jsou v tomto modelu $r_\star^\infty=2$ a pro $D^-$ je $r_\star^\infty=3$ podle nenulových pracovních dolních mezí a přesně vynucených nul. Nekonečný řád je vyhrazen veličinám necitlivým na pořadí při daném škálování. Samotné minimum neříká, jak velký je účinek a jak závisí na rozestupech. Proto dává smysl uvádět i znaménka a velikosti jednotlivých $K_A$.

## Prameny a souvislosti

1. [Ryan O’Donnell, Analysis of Boolean Functions](https://arxiv.org/abs/2105.10386), kapitola 1. Fourierovy koeficienty na binární krychli, projekce podle stupně a Parsevalova identita.
2. [François Guéritaud s dodatkem Davida Futera, On canonical triangulations of once-punctured torus bundles and two-bridge link complements](https://msp.org/gt/2006/10-3/gt-v10-n3-p01-s.pdf), tabulka 1, oddíl 6 a dodatek A. Úhlový model.
3. [David Futer, Efstratia Kalfagianni a Jessica Purcell, Cusp areas of Farey manifolds and applications to knot theory](https://arxiv.org/abs/0808.2716), oddíly 2.3–2.4 a důkaz věty 5.6 v arXiv v4. Pokrytí a objem při vyplnění osy.
4. [Christian Millichap, Mutations and short geodesics in hyperbolic 3-manifolds](https://arxiv.org/abs/1406.6033), obrázek 6 a věta 5.3. Záměna sousedních částí a podmínky Rubermanovy věty.
5. [Twister](https://markcbell.co.uk/software.html) a [SnapPy](https://snappy.computop.org/manifold.html). Konstrukce svazků, diagramů a numerické objemy.

