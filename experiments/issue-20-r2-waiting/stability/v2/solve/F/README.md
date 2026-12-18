# F · Kritické časy skokového šíření

Z kořene projektu s připravenou instalací Pythonu a balíku `python-flint` (ověřeno s 0.9.0) spusťte

```bash
export PYTHONPATH=$PWD/work/vendor
python v2/solve/F/solve.py
```

Skript načte `v2/spec/F/spec.json`. Číselné výstupy zapisuje do svého adresáře. Používá celočíselnou a racionální aritmetiku, reálné intervaly Arb a komplexní intervaly Acb. Kontroly vyžadují běh bez přepínače `-O`.

## Ověření jednotlivých pravidel

V každé šestici se ověřuje odlišnost hodnot každého z parametrů $a,p,\mathrm{sat}$. Skript pro každý řádek zvlášť kontroluje $a>0$, sudé $p>2$, kladné celočíselné exponenty $k,l$, kladné koeficienty $b_k$ a $0<c=\mathrm{sat}/16\le1$. Pro $q=\min pk$ a $C=\sum_k b_k/[a(1+pk)]$ dostaneme na $0<r\le1$

$$
0\le H(r)/(ar^d)-1\le C r^q.
$$

Z integrace profilu přes soustředné krychle plyne, že rozdělení relativního poloměru je směsí zákonů s distribučními funkcemi $z^d$ a $z^{d+pk}$. Celková váha vyšších mocnin je nejvýše $Cr^q$. Sytící člen mění relativní přírůstek nejvýše o $cr^{pl}$. Po dosazení $r=(t/a)^{1/d}u$ tedy při pevném $u>0$ vychází mezní násobitel $Y=1+Z$, kde $P(Z\le z)=z^d$ na $[0,1]$. Střední čekací doba vynásobená $t$ konverguje ke $g(u)=1/(1+u^d)$ a její druhý moment po vynásobení $t^2$ ke $2g(u)^2$.

Vazba společnými kvantily zaručuje do zastavení růst alespoň o faktor $1+Z/2$. Integrál druhého momentu škálované doby v kroku $i$ (od nuly) je tak nejvýše $2\rho^i\int_0^\infty g^2$, kde $\rho=E[(1+Z/2)^{-1}]<1$. Po výstupu jsou doby nulové. Cauchyova–Schwarzova nerovnost dá pro dvojice sčitatelnou majorantu s faktorem $\rho^{(i+j)/2}$. Pro pevné indexy v integrálu postačí $2g^2$, takže lze přejít k limitě pod integrálem i v součtech.

## Od limitního procesu k amplitudám

Zde $b_s$ značí moment $E[Y^{-s}]$, zatímco $b_k$ v profilu výše označuje vstupní koeficient. Položme $B=b_1$, $h=1-1/d$, $I=\int_0^\infty g=\pi/[d\sin(\pi/d)]$. Poslední integrál plyne z Eulerova beta integrálu. Dále $\int g^2=hI$ integrací per partes. Pro dvojici kroků vzdálených o $n>0$ vyjmeme změnou proměnné součin prvních $i$ násobitelů. Jeho převrácená hodnota má střední hodnotu $B^i$. Zbývající součin $W_n$ je nezávislý a pro $w>1$ platí

$$
\frac{1}{I}\int_0^\infty g(u)g(wu)\,du
=\frac{w^{d-1}-1}{w^d-1}
=\sum_{k=0}^\infty (w^{-dk-1}-w^{-dk-d}).
$$

Sčítance jsou kladné. Dosazení $W_n$, středování a sečtení přes $n\ge1$ dávají $T=\sum_{k\ge0}(L_{dk+1}-L_{dk+d})$ s $L_s=b_s/(1-b_s)$. Kód sdílí v rámci dimenze výpočet $B,I,h,T$. U každé varianty nejprve dosadí skutečné $a$ a vyčíslí obě amplitudy

$$
A_D=\frac{2Ih}{a^{1/d}(1-B)},\qquad
A_S=\frac{2I(h+T)}{a^{1/d}(1-B)}.
$$

Teprve poté vypočte $R=A_D/A_S$ z intervalů obou amplitud. Ostatní parametry ovlivňují meze před limitním přechodem. Všechny jejich hodnoty i přesné $q,C,pl,c$ jsou v tabulce amplitud.

## Nekonečný součet a zaručená chyba

Pro $k<K$ dosadíme $y=1+z$ do integrálu definujícího $b_s$. Binomická věta dává

$$
b_s=d\sum_{j=0}^{d-1}(-1)^{d-1-j}\binom{d-1}{j}J(j+1-s),
\quad J(e)=(2^e-1)/e\ (e\ne0),\quad J(0)=\log 2.
$$

Mocniny dvou se zadávají přímo jako binární čísla. Pro $s\ge m=dK+1>d$ nahraďme horní mez integrálu jedničku nekonečnem. Beta integrál dává $\widehat b_s=d!/\prod_{j=1}^d(s-j)$, tedy $\widehat L_s=d!/P(s)$ s $P(s)=\prod_{j=1}^d(s-j)-d!$. Přesný výpočet $\gcd(P,P')=1$ ověřuje jednoduchost všech kořenů. Skript izoluje všech $d$ kořenů, ověří vzájemnou disjunktnost intervalů a nenulovost derivací. Rozklad na jednoduché zlomky a řada pro rozdíl funkcí digamma dávají pro část od $K$ včetně

$$
\widehat T_K=\sum_{P(\alpha)=0}
\frac{d!}{dP'(\alpha)}
\left[
\psi\left(K+\frac{d-\alpha}{d}\right)
-\psi\left(K+\frac{1-\alpha}{d}\right)
\right].
$$

Rozdíly se sčítají v párech. Interval imaginární části musí obsahovat nulu. Chybu prodloužení integrálu omezíme pomocí $z^{d-1}\le(1+z)^{d-1}$ pro $z\ge1$,

$$
0\le\widehat b_s-b_s\le \frac{d\,2^{d-s}}{s-d}.
$$

Kód ověřuje $\widehat b_m<1/2$. Jelikož $\widehat b_s$ klesá, oba faktory ve jmenovateli $(1-b_s)(1-\widehat b_s)$ přesahují $1/2$. Chyba $L_s$ je tak nejvýše čtyřnásobkem uvedené meze. Obě posloupnosti exponentů v rozdílech jsou disjunktní. Součet absolutních chyb přes všechny celé exponenty od $m$ proto dává bezpečnou mez

$$
|T_K-\widehat T_K|\le \frac{8d\,2^{d-m}}{m-d}.
$$

O tento poloměr se interval rozšíří před výpočtem amplitud.

## Výsledky a kontrola

Horní meze maxim přes všech 60 variant při jednotlivých rozlišeních jsou uvedeny v tabulce. Poloměr $R$ zahrnuje jak chybu prodloužení, tak aritmetické chyby.

| Pracovní desetinné číslice | Nejmenší požadované $dK$ | Chyba prodloužení v $T$ | Poloměr $A_D$ | Poloměr $A_S$ | Poloměr $R$ |
|---:|---:|---:|---:|---:|---:|
| 800 | 1280 | 1,55 × 10⁻³⁸⁴ | 1,27 × 10⁻⁷⁹⁵ | 6,19 × 10⁻³⁸⁴ | 3,47 × 10⁻³⁸⁵ |
| 850 | 1920 | 2,26 × 10⁻⁵⁷⁷ | 1,32 × 10⁻⁸⁴⁵ | 9,02 × 10⁻⁵⁷⁷ | 5,06 × 10⁻⁵⁷⁸ |
| 900 | 2560 | 3,71 × 10⁻⁷⁷⁰ | 1,34 × 10⁻⁸⁹⁵ | 1,48 × 10⁻⁷⁶⁹ | 8,31 × 10⁻⁷⁷¹ |

- `values.json` obsahuje 60 poměrů se 330 platnými číslicemi. Jednoznačnost zaokrouhlení prokazuje ostrá mez $|10^{330}R-n|<1/2$ pro každou uloženou celočíselnou mantisu $n$.
- `amplitudes.csv` uvádí 60 dvojic amplitud s příslušnými parametry, 330 platnými číslicemi a plnými intervaly posledního běhu.
- `convergence.csv` má 180 řádků. Sloupce s příponou `_max` udávají horní meze příslušných chyb nebo interních poloměrů. Sloupce `_ball` obsahují desetinné intervaly s případným rozšířením při převodu. Skript kontroluje překryv intervalů sousedních rozlišení, pokles poloměrů a stejné zaokrouhlení všech tří hodnot každé varianty.

## Citlivost mimo šestici

Pro hladkou počáteční hustotu $w$ na $[0,1]$ s $w(0)>0$ přibude po změně měřítka váha $w((t/a)^{1/d}u)$. Je omezená a bodově konverguje k $w(0)$, takže obě amplitudy se násobí stejným faktorem $w(0)$. Poměr zůstává stejný. Při polovičním posunu se naopak každý $W_n$ pro $n>0$ téměř jistě přísně zmenší. Funkce $g$ přísně klesá, příspěvky do $T$ proto vzrostou. Společný faktor obou amplitud se vykrátí a $R$ přísně klesne.
