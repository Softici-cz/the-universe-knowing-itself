# Pořadí bloků a hyperbolický objem

*The Universe Knowing Itself contributors · Výzkumná poznámka 27 · Preprint v1*

[České PDF](../../../research/block-order-cs.pdf) · [English version](../../../research/27-block-order.md) · [Výpočty a data](README.cs.md) · [Diskuse](https://github.com/Softici-cz/the-universe-knowing-itself/issues/17)

**Abstrakt.** Slova `11221122` a `11211222` mají každé čtyři jedničky, čtyři dvojky a čtyři změny délky. Přesto určují různé objemy. Ukážeme, jaké ostré meze pro hyperbolický objem svazku lze odvodit už z těchto tří počtů. Největší průměrnou ztrátu na změnu délky dává opakování $12$, nejmenší opakování $1122$.

Pro nezávislé losování označme $p$ pravděpodobnost dvojky a $D_\ast(p)$ limitní hyperbolický objem na křížení v modelu [issue 17](https://github.com/Softici-cz/the-universe-knowing-itself/issues/17). Při křivosti $-1$ dostáváme numericky

$$
\boxed{D_\ast(1/2)\ \simeq\ 1{,}85778317566894661409216933}.
$$

Dvě extrapolace se shodují na 26 desetinných místech po zaokrouhlení. Celočíselná kontrola bez extrapolace zaručuje po zaokrouhlení 11 desetinných míst, protože

$$
1{,}857783175667<D_\ast(1/2)<1{,}857783175674.
$$

![Křivka hustoty pro nezávislé losování a detail jejího minima](curve.svg)

Modrá oblast ukazuje možné limitní hustoty při pevném složení a libovolném uspořádání. Zelená křivka patří nezávislému losování. Svislá osa v obou grafech udává objem na křížení. Detail vpravo má vlastní měřítko.

**Z objemu nelze vždy poznat zdroj.** Křivka je přísně konvexní. Má jediné minimum při $p\simeq0{,}8901687050$. Směs s $p\simeq0{,}7843534030$ dává přesně stejnou limitní hustotu jako samé dvojky. Její vstupní entropie je asi 0,752 bitu na blok, u samých dvojek je nulová.

*Preprint vznikl s pomocí AI a čeká na nezávislou recenzi. Důkaz využívá výpočetní certifikáty. Aritmetická povaha čísla zůstává otevřená.*

<!--page-->

## 1. Ostré meze z počtu změn

Pro slovo sudé délky $a=(a_1,\ldots,a_k)$, $a_i\in\{1,2\}$, je $T(a)$ objem svazku s vláknem jednou propíchnutého toru a monodromií $L^{a_1}R^{a_2}\cdots L^{a_{k-1}}R^{a_k}$, kde $L=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$ a $R=L^\top$. Počty jedniček a dvojek označíme $n_1,n_2$. Dále $s=n_1+2n_2$ a $S=\#\{i:a_i\ne a_{i+1}\}$ včetně spojení konce se začátkem. Konečná hustota svazkového modelu je $2T/s$.

Položme $A=T(11)/2=v_3$ a $B=T(22)/2=2G$, kde $v_3$ je objem pravidelného ideálního čtyřstěnu a $G$ je Catalanova konstanta. Definujme dvě hodnoty pomocí **konečných** slov,

$$
c_-=\frac{2A+2B-T(1122)}2\simeq0{,}034183669981,\quad
c_+=\frac{A+B-T(12)}2\simeq0{,}090064005658.
$$

**Věta 1.** Pro každé takové slovo platí

$$
\boxed{c_- S\ \le\ n_1 A+n_2 B-T(a)\ \le\ c_+ S.}
$$

Je-li $S>0$, rovnost vlevo nastává právě na cyklických posunech opakování $1122$, vpravo na posunech opakování $12$. Pro čistá slova jsou všechny tři členy nulové. Důkaz je v oddílech 2 a 3. Nerovnost mluví o průměrné ztrátě na změnu. Jednotlivé změny mohou vzájemně působit.

### Všechny dosažitelné limitní hustoty

Má-li podíl dvojek limitu $p$, pišme $C(p)=(1-p)A+pB$. Protože $S\le 2\min(n_1,n_2)$, leží každá limitní hustota $D$ v intervalu

$$
\frac{2[C(p)-2c_+\min(p,1-p)]}{1+p}
\ \le D\le\ \frac{2C(p)}{1+p}.
$$

Oba kraje i každý mezilehlý bod jsou dosažitelné. Horní kraj vznikne dvěma dlouhými čistými úseky. Pro dolní kraj střídáme $12$, dokud se nevyčerpá vzácnější symbol, a připojíme zbytek. Libovolný podíl této střídavé části lze také nahradit čistými úseky. Konečně mnoho švů přispěje po normalizaci nulou podle oddílu 4. Počty zaokrouhlíme na sudé délky. Tvrzení se týká limit slov, nevyžaduje ergodický zdroj.

Pro stejné zastoupení obou symbolů vychází interval od $1{,}777829856$ do $1{,}897915197$. Nezávislé losování dává $1{,}857783176$ a opakování $1122$ dává $1{,}875126083$.

<!--page-->

## 2. Od geometrie k ověřitelnému odhadu

Používáme [Guéritaudovu tabulku 1 a oddíl 6](https://msp.org/gt/2006/10-3/gt-v10-n3-p01-s.pdf). Každý blok začíná vrstvou $H$ na předělu a dvojka obsahuje ještě vrstvu $N$. Uspořádání je cyklické. Parametry tří sousedních vrstev označme $u,v,w\in[0,\pi/2]$. Úhly prostřední vrstvy jsou

$$
x=\begin{cases}u+v-w& (H),\\u+w&(N),\end{cases}
\qquad y=2v-x,\qquad z=\pi-2v.
$$

Záměna $x,y$ objem zachová. Přípustnost znamená nezápornost všech úhlů. Pro $\Lambda(t)=-\int_0^t\log(2\sin r)\,dr$ položme $f=\Lambda(x)+\Lambda(y)+\Lambda(z)$. Pak $T$ je maximum součtu $F=\sum_i f_i$. V čistém slově jedniček je optimální $v_H=\pi/3$. U dvojek je to $v_H=\pi/4,\ v_N=3\pi/8$. Dosazením mizí gradient a z $\Lambda(\pi/4)=G/2$ vyjdou $A$ a $B$.

### Jak zaručit horní mez bez znalosti optima

Pro přípustný vnitřní bod $w$ označme $g=\nabla F(w)$. Jestliže v každé vrstvě $\sin x\sin y>1/3$, platí

$$
0\le T-F(w)\le\tfrac34\|g\|_2^2,\qquad
\|w-w^\ast\|_2\le3\|g\|_2
$$

pro optimum $w^\ast$. Skutečně, záporný hessián vrstvy v souřadnicích $x,y$ má diagonálu $\cot x+\cot z,\cot y+\cot z$ a mimo diagonálu $\cot z$. Je pozitivně definitní s determinantem 1. Při pevném $dx+dy=2\,dv$ je jeho kvadratická forma alespoň

$$
\frac{4(dv)^2}{\cot x+\cot y}
=4\frac{\sin x\sin y}{\sin z}(dv)^2.
$$

Na úsečce od $w$ do $w^\ast$ jsou první dva siny v čase $t$ nejméně $(1-t)$ krát své výchozí hodnoty. Integrální zbytek Taylorova vzorce s vahou $1-t$ po sečtení dává $T-F(w)\le g^\top d-\|d\|_2^2/3$, kde $d=w^\ast-w$. Odtud plynou obě meze. Do krajního bodu přejdeme spojitostí.

Například pro $11211222$ dává samotná věta 1 interval $[1{,}8378725260;\,1{,}8751260832]$. Lokální tabulka a gradient zúží interval na $[1{,}871704987811;\,1{,}871791665139]$. Skript `predict.py` provede jediný průchod slovem bez řešení soustavy pro celý svazek. Pro $11221122$ dostaneme disjunktní interval $[1{,}875126083188; 1{,}875126083189]$. Na všech 4 096 slovech délky 12 spadl přímý numerický výsledek do vypočtených mezí.

<!--page-->

## 3. Proč stačí zkontrolovat 4 096 hran

**Lokální pravidlo.** Pro $H_j$ použijeme bloky $j-h,\ldots,j+h-1$. Pro $N_j$ použijeme $j-h,\ldots,j+h$ bez známého středu. První bit je nejméně významný, nula značí jedničku. Při $h=4$ má každá tabulka 256 položek. Objem bloku $V_j$ a složky gradientu příslušné jeho vrstvám závisejí nejvýše na $m=2h+4=12$ blocích od $j-h-2$ do $j+h+1$. Krátká slova čteme s opakováním.

**Přesné rovnosti.** Na kontextech čistých slov, $12$ a $1122$ dosadíme v myšlené tabulce přesné optimální parametry těchto period. Kontrolní skript pracuje s jejich zaokrouhlením. Různé fáze period používají různé položky. Zbytky gradientu v každé vrstvě jsou pod $10^{-12}$. Podle oddílu 2 se při nejvýše šesti vrstvách liší každý parametr od přesného o méně než $10^{-11}$. U čistých slov lze periodu zdvojit. Jednoznačnost optima plyne z přísné konkávnosti, proto mají opakované periody opakované optimum. Všechna dosazení jsou slučitelná.

Pišme $b_j=A$ nebo $B$ podle bloku, $\delta_j=b_j-V_j$, $s_j=\mathbf{1}_{a_{j-1}\ne a_j}$ a $g_j^2$ pro součet čtverců gradientů přiřazených bloku. Stačí nezápornost obou cyklických součtů hranových vah

$$
q_j^-=\delta_j-c_-s_j-\tfrac34g_j^2,\qquad
q_j^+=c_+s_j-\delta_j.
$$

Každé okno délky 12 je hranou mezi svým jedenáctibitovým začátkem a koncem. Cyklické slovo dává uzavřený sled. Kritické hrany jsou pro každou mez dvě čisté smyčky a příslušný cyklus rovnosti. Na nich součet vah po každém úplném oběhu mizí přesně.

**Celočíselná kontrola.** Skript `short.py` počítá aproximace vah ze stejných aproximací period. Na kritických hranách vynechá gradient, protože přesně mizí. Ostatním hranám odečte rezervu přibližně $10^{-4}$. V jednotkách $1/(4\cdot2^{120})$ ověří pro každou upravenou váhu $\tilde q$ potenciál $d$ s $\tilde q(u,v)+d(u)\ge d(v)$. Stačilo 20 a 13 kol relaxace. Ověření konečných nerovností nezávisí na způsobu nalezení potenciálu.

Chyba původní váhy je pod $10^{-7}$ podle oddílu 6. Kritické cykly jsou vrcholově disjunktní. Po vyjmutí jejich celých oběhů připadají na jednu jinou hranu nejvýše tři kritické hrany. Rezerva tedy převáží chybu všech čtyř. Sečtením potenciálů dostáváme ostrou nerovnost i úplný popis rovností.

<!--page-->

## 4. Od každého slova k limitě

Pro všechna slova současně zvolíme výchozí lokální pravidlo s $h=12$. Kód ověřil všech $2^{28}$ oken. V bodě $w_0$ je $\|g_0\|_\infty<10^{-4}$. Krokem délky $\alpha=1/25$ iterujeme $w_{n+1}=w_n+\alpha g_n$, kde $g_n=\nabla F(w_n)$.

### Stejná kontrola pro každý rozměr

V okolí $\|w-w_0\|_\infty\le0{,}01$ platí $I\preceq-\nabla^2 F\preceq49 I$. Pro kontrolu kód v počátku ověřuje následující otevřené intervaly.

| Vrstva | $x$ | $y$ | $z$ |
|:--|:--|:--|:--|
| $H$ | $(0{,}64;1{,}25)$ | $(0{,}64;1{,}25)$ | $(0{,}89;1{,}85)$ |
| $N$ | $(1{,}46;1{,}94)$ | $(0{,}48;0{,}87)$ | $(0{,}71;0{,}82)$ |

V okolí zvětšíme krajní odchylky o $(0{,}03;0{,}03;0{,}02)$, resp. $(0{,}02;0{,}04;0{,}02)$. Dolní mez pak plyne z kvadratické formy v oddílu 2. Pro horní mez použijeme $\sum_{\theta=x,y,z}\cot\theta\,(d\theta)^2$ a záporné členy vynecháme. Horní meze pro kladné části kotangensů jsou $(1{,}5;1{,}5;0{,}85)$ a $(0{,}2;2{,}2;1{,}3)$. Z $(\sum a_i d_i)^2\le\sum|a_i|\sum|a_i|d_i^2$ přispívá střední proměnná nejvýše $22{,}8$ a každá sousední nejvýše $9{,}2$. Součet je menší než 49.

Gradient se násobí maticí $I+\alpha\int_0^1\nabla^2 F(w_n+t\alpha g_n)\,dt$ s normou nejvýše $\rho=24/25$ a dosahem dvou vrstev. Řádek součinu $n$ takových matic má nejvýše $4n+1$ nenulových položek. Platí tedy

$$
\|g_n\|_\infty\le10^{-4}\sqrt{4n+1}\,\rho^n,\qquad
\sum_{n\ge0}\alpha\|g_n\|_\infty\le 10^{-4}\sqrt{97}<0{,}001.
$$

Druhá nerovnost je Jensenova pro geometrické váhy $\alpha\rho^n$. Indukčně ohraničíme nejprve celý příští krok pomocí již známého $g_n$, až pak použijeme hessián na této úsečce. V užším okolí s poloměrem $0{,}001$ platí stále $\sin x\sin y>1/3$. Iterace konverguje do vnitřního optima.

Každý pevný počet kroků používá konečná okna, chyba objemu na blok mizí stejnoměrně podle oddílu 2. To dokazuje tvrzení o spojování úseků z oddílu 1. U nezávislého zdroje konvergují četnosti oken skoro jistě k součinové míře. Získáme $F_\infty(p)=\lim T/k$ a $D_\ast(p)=2F_\infty(p)/(1+p)$.

<!--page-->

## 5. Důkaz jediného minima

**Věta 2.** Hustota $D_\ast(p)$ je na $[0,1]$ analytická a přísně konvexní. Má jediné minimum. Intervaly uvádíme v oddílu 6.

Nechť $F_0(p)$ je střední výchozí objem na blok a $E(p)$ je horní odhad střední hodnoty $g_j^2$ z celočíselných tabulek. Jde o Bernsteinovy polynomy stupně $m=28$. Koeficient na pozici $j$ je průměr při právě $j$ dvojkách. Největší koeficient $E$ označme $E_{\max}$. Výpočet dává $E_{\max}<1{,}3\cdot10^{-9}$.

**Rozvoj po krocích.** Nechť $P_n$ je střední přírůstek objemu na blok v kroku $n\to n+1$. Stačí okno $M_n=30+4n$. Po prvním kroku používají obě vrstvy jen bloky od $j-h-2$ do $j+h+1$. Vpravo dosáhnou nejvýše k $H_{j+2}$, vrstva $N_{j+2}$ už je příliš daleko. Další krok přidá nejvýše dva bloky na každé straně, vyčíslení objemu ještě jeden. Vezmeme cyklus délky přesně $M_n$ a podmíníme počtem dvojek. Každé okno pak obsahuje každou pozici právě jednou. Průměr po rotacích přemění místní přírůstek na celkový přírůstek dělený délkou.

Krok zvyšuje celkový objem, protože $\alpha<2/49$. Konkávnost a kontrakce dávají pro celý cyklus horní mez $\alpha\rho^{2n}\|g_0\|_2^2$. Každý koeficient $P_n$ je tudíž mezi nulou a $\alpha\rho^{2n}E_{\max}$, neboť podmíněný průměr pro kratší okno je směsí podmíněných průměrů. Bodově $P_n(p)\le\alpha\rho^{2n}E(p)$.

Položme $a_j=\alpha\sum_{n\ge0}\rho^{2n}M_n^j$ a $R=F_\infty-F_0=\sum_n P_n$. Pro komplexní $z$ s $\rho^2(|z|+|1-z|)^4<1$ řada podle binomické věty konverguje lokálně stejnoměrně. Odtud plyne analyticita. První a druhé diference Bernsteinových koeficientů dávají

$$
0\le R\le a_0 E,\quad |R'|\le a_1 E_{\max},\quad
|R''|\le2a_2 E_{\max}<1{,}04\cdot10^{-5}.
$$

Uvnitř lze v mezi pro $|R'|$ nahradit $E_{\max}$ menší z hodnot $E_{\max}$ a $E(p)/\min(p,1-p)$. Stačí derivovat nezáporné Bernsteinovy členy jednotlivě a omezit jejich logaritmickou derivaci.

**Znaménko.** Výpočet ve zlomcích dává $F_\infty''>0{,}194$. Funkce $J=(1+p)F_\infty'-F_\infty$ tedy roste a $J(0)<0<J(1)<0{,}065$. Proto $D_\ast'=2J/(1+p)^2$ mění znaménko právě jednou. Navíc $(1+p)^3D_\ast''/2=(1+p)^2 F_\infty''-2J>0$.

<!--page-->

## 6. Kontrola přesnosti a výsledných intervalů

**Pevná řádová čárka.** Jednotka je $\varepsilon=2^{-60}$. Skript `coefficients.py` uzavírá $\pi$ Machinovým vzorcem s alternujícími řadami. Koeficienty rozvoje $-\log(\sin t/t)=\sum_{j\ge1}C_j y^j$, $y=(t/2)^2$, získává přesně ze vztahu $-S'=S(-\log S)'$ pro $S(y)=\sin(2\sqrt y)/(2\sqrt y)$. Integrace dává

$$
\Lambda(t)=t\left[1-\log(2t)+\sum_{j\ge1}\frac{C_j}{2j+1}y^j\right].
$$

Po odrazu kolem $\pi/2$ leží argument v $[0{,}4;1{,}6]$. Z Eulerova součinu pro sinus je $C_j y^j=\zeta(2j)(t/\pi)^{2j}/j$. Zbytek za 32. členem je nanejvýš $2(0{,}26)^{33}/(33\cdot0{,}74)<\varepsilon$. Pro logaritmus použijeme $\log t=2\operatorname{atanh}((t-1)/(t+1))$ a totéž pro $\log 2$. Absolutní hodnota argumentu je nejvýše $3/7$. Zbytek za mocninou 47 je nejvýše $2(3/7)^{49}/(49(1-9/49))<\varepsilon$.

Každé celočíselné dělení nebo zkrácení součinu ztratí méně než $\varepsilon$. Odraz změní argument nanejvýš o $\varepsilon$, výpočet $y$ a argumentu pro atanh nejvýše o $5\varepsilon$. Pro oba Hornerovy výpočty má násobitel absolutní hodnotu pod $0{,}65$, koeficienty nejvýše 1 a přesné mezihodnoty pod 3. Z rekurence chyby $e_{i+1}\le0{,}65e_i+20\varepsilon$ vyjde méně než $60\varepsilon$ na polynom. I po závěrečném násobení a sčítání používáme rezervu $20\,000\varepsilon$ pro každou $\Lambda$ a každý logaritmus, $60\,000\varepsilon$ pro objem vrstvy a $200\,000\varepsilon$ pro složku gradientu.

U krátkého důkazu z oddílu 3 navíc mění posun parametrů o $10^{-11}$ každý úhel nejvýše o $4\cdot10^{-11}$. Na uvedených intervalech je $|\Lambda'|<1$, absolutní řádkové součty hessiánu jsou pod 49 a $|g_i|<0{,}1$ před posunem. I po zahrnutí referenčních period je chyba váhy pod $10^{-7}$. Podmínka součinu sinů zůstane splněna.

**Výstup kontroly.** Označíme-li minimum bodem $p_0$ a druhý kořen rovnice $D_\ast(p)=D_\ast(1)$ bodem $p_1<1$, dostaneme

$$
\begin{aligned}
0{,}89016870497 &<p_0<0{,}89016870504,\\
1{,}8301357899118 &<D_\ast(p_0)<1{,}8301357899121,\\
0{,}78435340294 &<p_1<0{,}78435340296 .
\end{aligned}
$$

Kořeny uzavírají opačná znaménka na krajích. Dolní mez minima používá tečnu v levém kraji a horní mez hodnotu tamtéž. [Pomocný skript](check_constants.py) ověřuje meze goniometrických funkcí, zbytky řad a rezervu na grafu.

<!--page-->

## 7. Dvě definice bez společného integrálu

**Geometrická definice.** Vytvoříme z nezávislého slova svazek a změříme limitu $2T/s$. Můžeme také použít dvoumůstkové články nebo uzávěry třípramenných copů z issue 17. Vztah k těmto dvěma rodinám popisuje oddíl 9.

**Definice pomocí dynamiky.** Druhý postup začíná dvěma substitucemi ve volné grupě na generátorech $x,y$. Pro $L$ necháme $x$ a nahradíme $y$ slovem $xy$. Pro $R$ necháme $y$ a nahradíme $x$ slovem $xy$. Složíme automorfismus $\varphi$ podle mocnin v našem slově v pořadí maticového součinu. Položme

$$
\Gamma=\langle x,y,t\mid t x t^{-1}=\varphi(x),\ t y t^{-1}=\varphi(y)\rangle,
\qquad M=tI-\left(\partial_j\varphi(i)\right)_{i,j=x,y}.
$$

Zde $\partial_j$ je Foxova derivace s $\partial_j i=\mathbf{1}_{i=j}$ a $\partial_j(uv)=\partial_j u+u\partial_j v$. Na Pontrjaginově duálu modulu $(\mathbb Z\Gamma)^2/(\mathbb Z\Gamma)^2M$ působí grupa $\Gamma$. Označme $h(a)$ topologickou sofickou entropii této akce v přirozených jednotkách. Ta měří růst počtu rozlišitelných přibližných modelů akce na konečných množinách. Tato konstrukce se obejde bez úhlů a Lobačevského integrálu.

### Proč se minima shodují přesně

Vynecháním časového sloupce Foxovy matice relací $t i t^{-1}\varphi(i)^{-1}$ získáme $M$. Substituce na abelianizaci mají matice $L,R$. Grupa $\Gamma$ je fundamentální grupa příslušného svazku. Je reziduálně konečná. Nenulový čas oddělí konečný kvocient $\mathbb Z$. Prvek jádra oddělí charakteristický konečný kvocient volné grupy, získaný průnikem všech podgrup daného konečného indexu. Na něm má $\varphi$ konečný řád. Konečné kvocienty tedy dávají sofickou aproximaci.

Podle [Kitana a Morifujiho, věty 3.3 a 3.4](https://arxiv.org/pdf/0801.4429#page=5), je $T=6\pi\log\det_\Gamma M$. Konečnost stopové řady v jejich vzorci vylučuje nenulové jádro, jehož projekce by způsobila divergenci harmonické řady. Levá a pravá konvence dávají stejné spektrální stopy po adjunkci. Pro čtvercovou matici proto [Hayesova věta 1.1(ii)](https://arxiv.org/pdf/1402.1135#page=3) dává $h(a)=\log\det_\Gamma M$. Tedy

$$
\boxed{D_\ast(p)=12\pi\lim_{k\to\infty}\frac{h(a)}{s(a)}.}
$$

Hodnotu $p_0$ tak také definuje minimalizace entropie akce na jednotku délky. Ani faktor $\pi$ k tomu není potřeba. Vazba platí pro celou funkci. Oba modely sdílejí slovo a grupu, takže zobecnění na nesouvisející systémy zůstává otevřené. Vstupní Shannonova entropie je jiná veličina.

<!--page-->

## 8. Dvě numerické cesty a pokus o identifikaci

**Periodická slova.** Ve svazkovém modelu seskupíme všechna slova délky $n$ do tříd rotací a obrácení. Se správnou násobností vypočteme $2\mathbb E_p T_n/[n(1+p)]$. Při lichém $n$ vezmeme polovinu objemu zdvojeného slova. V tabulce uvádíme pro $p=1/2$ i výsledky [Wynnova algoritmu](https://dlmf.nist.gov/3.9) řádu $r$ na délkách $n-4r,n-4r+2,\ldots,n$.

| Délka $n$ | Řád $r$ | Výsledek |
|--:|--:|:--|
| 20 | 0 | 1,85778317558903196932365121 |
| 24 | 0 | 1,85778317566783029569456673 |
| 22 | 3 | 1,85778317566894661409216992 |
| 24 | 5 | 1,85778317566894661409216933 |
| 25 | 6 | 1,85778317566894661409216933 |

**Vložení do otevřeného řetězce.** Pro pomocný funkcionál $W_b$ sečteme vrstvy mezi dvěma krajními předěly včetně obou. Oba předěly fixujeme na $b$, vnější sousedy na $\pi/3$ a vnitřní parametry maximalizujeme. Pro slova $u,v$ délky $h$ sestavíme matici

$$
M_{uv}=(1-p)W_b(u^{\rm rev}1v)+pW_b(u^{\rm rev}2v)-W_b(u^{\rm rev}v).
$$

Hledáme stacionární hodnotu $\lambda$ z $Mz=\lambda\mathbf{1}$, $\sum z_i=1$. Váhy mohou být záporné. Pokud by střední efekt vložení byl po zprůměrování okolí zcela nezávislý na protější straně, dostali bychom konstantní vektor. Tuto vlastnost aproximujeme v konečné bázi. Od prvního řádku a sloupce odvozujeme centrovaný blok a eliminujeme s úplnou pivotací po práh $10^{-27}$. Odhad je $2\lambda/(1+p)$.

Pro $h=8,9$ a obě volby $b=0{,}84$ a $b\simeq\pi/3$ vyšlo po zaokrouhlení $1{,}85778317566894661409216933$. Oba přístupy používají stejný výpočet objemu vrstev. Ani jeden nedává záruku na chybu extrapolace. Kontrolní meze v oddílu 6 jsou na nich nezávislé.

**Inverzní hledání.** [OEIS](https://oeis.org/search?q=1%2C8%2C5%2C7%2C7%2C8%2C3%2C1%2C7%2C5%2C6%2C6%2C8%2C9%2C4%2C6%2C6%2C1%2C4%2C0%2C9%2C2) pro 22 číslic nevrátila shodu. [RIES](https://github.com/clsn/ries) na úrovni 5 nabídl jako poslední výsledek $\exp[(\pi+(2-1/(2+\pi))/\pi)/6]$. Ten převyšuje numerický odhad asi o $9{,}46\cdot10^{-14}$. Leží uvnitř dokázaného intervalu. Omezený test PSLQ také nenašel vztah. Výsledky nerozhodují o iracionalitě ani prvenství.

<!--page-->

## 9. Rozsah výsledku a kontrola

### Vztah k původním článkům a copům

Pro svazek platí ostrá nerovnost už na konečném slově. Pro původní dva modely [issue 17](https://github.com/Softici-cz/the-universe-knowing-itself/issues/17) používáme až limitu. U dvoumůstkového článku s řetězovým zlomkem $[a_1+1,a_2,\ldots,a_{k-1},a_k+1]$ je počet křížení $s+2$. Podle [Futerova dodatku A](https://msp.org/gt/2006/10-3/gt-v10-n3-p01-s.pdf#page=36) je polovina objemu maximem po řezu v předělu s oběma konci $\pi/2$. Odstraněná vrstva je plochá, tedy toto maximum nepřevyšuje $T$.

Pro opačný odhad normalizujeme parametry dělením $\pi/2$. Vezmeme $q_i=1$ ve švu a uvnitř dvojek, $2/3$ jinde. Optimální $b_i$ změníme na $(1-\lambda_i)b_i+\lambda_i q_i$, kde $\lambda_i=(6/7)^{d(i,0)}$ pro vzdálenost ve vrstvách. Po vytknutí společné váhy $\lambda_i$ v trojici vrstvy $i$ se pomocná hodnota souseda $j$ opraví o $(\lambda_j/\lambda_i-1)(q_j-b_j)$, tedy nejvýše o $1/6$ v absolutní hodnotě. První dva normalizované úhly mají rezervu nejméně $1/3$, třetí sousedé nemění. Konkávnost omezuje celkovou ztrátu na $v_3\sum_i\lambda_i\le13v_3$.

Pro uzávěr $\sigma_1^{a_1}\sigma_2^{-a_2}\cdots\sigma_1^{a_{k-1}}\sigma_2^{-a_k}$ se $s$ kříženími je objem s odstraněnou osou $2T$. Z práce [Futer, Kalfagianni a Purcell](https://arxiv.org/pdf/0808.2716#page=32), oddíly 2.3–2.4 a důkaz věty 5.6, plyne ztráta $O(1/k)$ po vyplnění osy. Rozdíly po dělení počtem křížení tedy v obou případech mizí.

### Co lze ze záznamu zjistit

U nezávislých bloků samotná limitní hustota obecně neurčí $p$. Stačí přidat četnost změn $r$, která má limitu $2p(1-p)$. Z rovnice dostaneme dvě možnosti

$$
p=\frac{1\pm\sqrt{1-2r}}{2}.
$$

Znaménko určí porovnání s $D_\ast(1/2)$. Při vyšší hustotě bereme minus, při nižší plus. V rovnosti platí $p=1/2$. Plyne to z poklesu vlevo od poloviny, přísné konvexity a $D_\ast(1)<D_\ast(1/2)$. Pro konečná data je nutné započítat výběrovou chybu. U korelovaných zdrojů už uvedený vztah pro $r$ obecně neplatí.

Kontrola metodicky souvisí s [optimalizací na de Bruijnových grafech](https://arxiv.org/abs/1501.00961). Novost konkrétních ostrých mezí vyžaduje samostatnou rešerši a nezávislou revizi výpočtu.

<!--page-->

## 10. Reprodukce a literatura

V [návodu k výpočtům](README.cs.md) jsou uvedeny závislosti a formáty souborů. Příkaz `make quick` v adresáři s výpočty ověří krátký důkaz na grafu a racionální závěry z uložené tabulky. Následující skripty vystačí se standardní knihovnou Pythonu 3.12.

| Příkaz | Co ověřuje |
|:--|:--|
| `python3 short.py` | Oba potenciály na 4 096 hranách |
| `python3 predict.py 11211222` | Interval pro slovo z oddílu 2 |
| `python3 check_curve.py 0.5` | Konvexitu, oba kořeny a meze hustoty |

**Úplná kontrola.** Příkaz `make full` znovu navrhne tabulku a celočíselně prověří všech 268 435 456 oken. Příkaz `make numeric` přepočte obě extrapolace. Ověří také 4 096 slov proti mezím, osm period nezávislým řešičem s vysokou přesností a 1 001 bodů křivky proti jejich intervalům. Při opakování zaznamenejte revizi repozitáře.

### Literatura

1. F. Guéritaud, with an appendix by D. Futer. [On canonical triangulations of once-punctured torus bundles and two-bridge link complements](https://msp.org/gt/2006/10-3/gt-v10-n3-p01-s.pdf). *Geometry & Topology* **10** (2006), 1239–1284. Table 1, §6, Appendix A.
2. D. Futer, E. Kalfagianni and J. S. Purcell. [Cusp areas of Farey manifolds and applications to knot theory](https://arxiv.org/abs/0808.2716). arXiv:0808.2716v4. §§2.3–2.4, proof of Theorem 5.6.
3. T. Kitano and T. Morifuji. [$L^2$-torsion invariants and the Magnus representation of the mapping class group](https://arxiv.org/abs/0801.4429). arXiv:0801.4429. Theorems 3.3–3.4.
4. B. Hayes. [Fuglede–Kadison Determinants and Sofic Entropy](https://arxiv.org/abs/1402.1135). *Geometric and Functional Analysis* **26** (2016), 520–606. Theorem 1.1(ii).
5. J. Bochi and Y. Zhang. [Ergodic optimization of prevalent super-continuous functions](https://arxiv.org/abs/1501.00961). arXiv:1501.00961v3.
6. NIST Digital Library of Mathematical Functions. [§3.9, Acceleration of Convergence](https://dlmf.nist.gov/3.9). Wynn’s epsilon algorithm.

### Údaje o publikaci

The Universe Knowing Itself contributors (2026). *Pořadí bloků a hyperbolický objem*. Výzkumná poznámka 27, v1. [Historie verzí](https://github.com/Softici-cz/the-universe-knowing-itself/commits/main/experiments/issue-17-entropy-volume/density/studie.md) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Otázka vznikla v dialogu člověka s ChatGPT. AI pomohla s důkazy, programy, výpočty i textem. Uvítáme nezávislou kontrolu lokálních pravidel, mezí chyb a přenosu výsledků na oba typy článků.
