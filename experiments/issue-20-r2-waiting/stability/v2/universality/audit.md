# Audit lokálních změn

**Všech 250 změn splnilo strukturální podmínky protokolu.** V každé šestici se liší všech šest místních pravidel. Dimenze a symetrie se posuzují vůči vlastnímu základu skupiny. U dvojice E10.2 a E10.5 je jedna část pravidla úměrná, celé dynamiky však úměrné nejsou.

| Základy | Ověřené změny | Zachovaná dimenze a symetrie | Rozlišující vlastnost |
| --- | ---: | --- | --- |
| A01–A10 | 50 z 50 | Jednorozměrná řada, skalární stav, stejná arita d a všechny permutace d vstupů | Jiná tabulka aktivity i jiný předpis značek |
| B01–B10 | 50 z 50 | Jedna stavová souřadnice, reflexe kolem nuly | Jiný místní předpis i po změně měřítka souřadnice |
| C01–C10 | 50 z 50 | Tři typy, jedna stromová metrika, zrcadlení pořadí dětí | Jiný polynom větvení i po přeznačení a změně měřítka |
| D01–D10 | 50 z 50 | Stejný počet hran a vzdálenost svorek, grupa symetrií se dvěma prvky | Jiný motiv i jiné počty jednoduchých cest podle délky |
| E01–E10 | 50 z 50 | Stejné d, jeden poloměr, permutace os a nezávislé změny znamének | Jiný profil podnětů, převod na rychlost a vedoucí člen rychlosti |

Každý řádek zahrnuje přípony .1 až .5 u všech deseti základů .0. Nevyřadil jsem žádnou variantu. V rodině C odpovídají označení B, P1 až P5 příponám .0 až .5. U B určuje přípony pořadí pěti změn za základem. Vedlejší pokusy mimo regulární třídu E do těchto počtů nevstupují.

## Jak se odlišnost ověřila

### A. Blokové hradlo

U všech šesti tabulek ve skupině jsou pro stejnou aritu odlišná místa přechodu mezi záporným a kladným znaménkem rozdílu $q_k-k/d$. Zásah se tudíž týká i pravděpodobnosti aktivity, která ovládá nestabilní směr. Tabulky navíc nejsou navzájem duální při záměně aktivity a neaktivity. Kladné výstupy zůstávají uvnitř povoleného intervalu, neboť pro každé $k>0$ platí $1<c_k+kr_k<c_k+2kr_k<2$. Počet aktivních vstupů a jejich součet jsou invariantní vzhledem ke všem permutacím.

### B. Neutrální bod

Mocniny stavové proměnné v $D$ jsou sudé. Mapa je lichá, při nulovém buzení má $D(0,0)=0$ a $F'_0(0)=1$. Vnitřní součet přes index $i$ nevyžaduje další stav. Všechny změny nahrazují všech osm koeficientů. Ke kontrole faktické odlišnosti stačí už řez $D(x,0)$. Označme jeho krajní nenulové členy $u x^m$ a $w x^n$, kde $m<n$, a položme $g=\gcd(m,n)$. Trojice

$$
\left(m,n,\frac{u^{n/g}}{w^{m/g}}\right)
$$

se při změně $x\mapsto s x$ pro nenulové $s$ nemění. V každé skupině má šest různých hodnot. Přeskupení sčítanců ani změna jednotek stavu či řídicího parametru proto nemohou vysvětlit odlišnost map. Toto ověření připouští možnost, že různé mapy budou mít stejné vedoucí kritické chování.

### C. Třítypové stromy

U každého rodiče zůstává list, vazba na každý typ jedináčka, binární větev vlastního typu i ternární produkce. Délky jsou kladné. Každé přípustné slovo má zrcadlový protějšek stejné váhy. Ze šesti permutací ternárních pozic zachovávají celé pravidlo právě identita a obrácení. Odlišné váhy listů odlišují typy. Zkontrolovány byly přesné rozdíly produkcí P1 až P5 včetně změny délky přechodu u P5.

Pro další kontrolu jsem sečetl váhy do koeficientů $W_{i,v}$, kde $v$ je vektor počtu dětí jednotlivých typů. Je-li $S$ součtem vah tří unárních smyček, pak koeficienty

$$
\frac{W_{i,v}}{W_{i,0}}\prod_j \left(\frac{W_{j,0}}{S}\right)^{v_j}
$$

jsou invariantní při substituci $W_{i,v}\mapsto a W_{i,v}\prod_j b_j^{v_j}/b_i$ s kladnými měřítky. I po výběru kanonického zápisu přes všech šest přeznačení typů je v každé skupině šest různých soustav. Dimenzí se zde rozumí počet typů a struktura popisu podle specifikace. Stromy nemají přidělený eukleidovský prostor.

### D. Hierarchické motivy

Každá změna nahradí dvě příčné hrany jinou dvojicí a zachová tři základní cesty. Z hran jsem ověřil počet vrcholů, počet hran $m$ a průchodem do šířky vzdálenost svorek $a$. Tím zůstává stejná hierarchická dimenze $\log m/\log a$.

Pro ověření symetrie stačí u svorek v pevném pořadí permutovat vrcholy se stejnou trojicí stupně a vzdáleností od obou svorek. Vyčerpávající výčet dal u každého motivu jediný automorfismus fixující jednotlivé svorky. Ověřené zrcadlení svorky zaměňuje, takže grupa zachovávající jejich množinu má přesně dva prvky. Kanonické zápisy grafů se v každé šestici liší. Navíc se liší i vektory počtů jednoduchých cest mezi svorkami podle délky. Tyto cesty jsou právě minimálními množinami otevřených hran zajišťujícími spojení. Odlišné počty tedy vylučují i pouhé přeznačení hran ve funkci spojení.

### E. Lokální dynamika v krychli

Počet vybraných os je vždy mezi 1 a $d$. Sudé mocniny hustot a rovnoměrný výběr podmnožiny os zaručují předepsanou symetrii. Po sečtení shodných exponentů a normalizaci vah je v každé skupině šest různých profilů $P(r)$, šest různých seznamů koeficientů převodu a šest různých kladných vedoucích koeficientů $a=c_1w_0/Z$. Všechny členy mají kladné váhy. Podmínka $V(r)\geq a r^d$ i asymptotika $V(r)\sim a r^d$ proto plynou z pravidel pro každý stav.

Samotné převody E10.2 a E10.5 mají koeficienty $(4,2)$ a $(2,1)$. Rozdělení podnětů jsou však jiná. V každé šestici se u všech variant navzájem liší dvojice tvořená stupněm polynomu $V$ a podílem $a/V(1)$. Obě složky této dvojice jsou při násobení celého $V$ kladnou konstantou invariantní. Tím je odlišena i zmíněná dvojice. Hlavní pokus zachovává kladnou hustotu v centru a kladný sklon odezvy v nule. Závěr z něj musí tyto předpoklady uvádět spolu s dimenzí a symetrií.

## Rozsah a reprodukce

Zdrojem jsou výhradně definice a data v souborech `v2/spec/{A,B,C,D,E}/spec.md` a `spec.json`. Kontrolu lze zopakovat příkazem `python3 v2/universality/audit.py` z kořene projektu. Skript provádí kontroly jednotlivých skupin přímo na specifikacích, pro zlomky používá přesnou aritmetiku. Výpis obsahuje SHA-256 zkontrolovaných souborů JSON.

| Rodina | SHA-256 specifikace JSON |
| --- | --- |
| A | `3e0d54f1caca405568b34071d5533691835bd0ab8ef97069f05c24a76c3b488b` |
| B | `147c5a05b36c041d7e6d77d25a2c9c591db3ed3fe6e780cef66e127153168d06` |
| C | `31402a9ee7794e34446aaa9b39cc57372f8b6c53ca6b120e76b16119c360132c` |
| D | `d5c5986a376be32d9cfa72f361dde6e89b4db56ad43a9c977871c035de53248c` |
| E | `9f11c2b70f7cf024f954239e0c720471e0c4142dc33825cdbede31f1b6bbee4a` |

Audit pokrývá pravidla a jejich symetrie. Neověřuje původ losování ani nezávislost výpočetních metod. Nevyčísluje žádný kritický poměr ani vlastní číslo. O numerické shodě rozhodne samostatné porovnání.
