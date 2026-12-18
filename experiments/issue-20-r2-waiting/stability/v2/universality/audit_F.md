# Audit doplňkového kola F

**Strukturálními kontrolami prošlo všech 50 změn.** Každá šestice obsahuje šest odlišných pravidel. Pro každou z deseti skupin F01 až F10 se ověřily všechny přípony .0 až .5, bez výjimek a bez náhrad. V rámci skupiny je stejná dimenze, pevná krychle a skupina permutací os a nezávislých změn znamének.

Závaznými podklady byly `protocol_F.md` a soubory `spec.md` a `spec.json` rodiny F. Hlavní test používá po sjednocení návrhu pevnou krychli $K=[-1,1]^d$ a maximovou normu. Parametr $p$ mění mocniny v předpisu intenzity a posunu. Tvar tělesa se v hlavním testu nemění. Zobecnění pro jinou normu a kontrola s polovičním posunem jsou mimo 50 hodnocených změn.

## Co se zachovává

Ve skupině s pořadovým číslem $j$ je $d=j+1$. Všechny mocniny $pk$ v intenzitě jsou kladné a sudé. Součet stejných mocnin všech souřadnic je invariantní vůči uvedeným symetriím a profil $f$ je hladký polynom s $f(0)=a>0$. Kladnost vah navíc dává $f(x)\geq a$. Pro rovnoměrnou souřadnici na $[-r,r]$ je střední hodnota její mocniny $pk$ rovna $r^{pk}/(1+pk)$. Integrace přes krychli tedy dává právě předepsaný výraz pro $H(r)$ a dolní mez $H(r)\ge a r^d$.

Posun je násobkem vektoru podnětu s koeficientem závislým pouze na maximové normě. Při permutaci nebo změně znamének se tak vektor posunu transformuje stejně jako podnět. Požadavek hladkosti se týká intenzity. Maximová norma může mít při shodě více maxim nespojitě se měnící směr gradientu.

Pro všechny varianty zůstává stejné rovnoměrné rozdělení počátečního poloměru, zastavení při prvním dosažení nebo překročení poloměru 1 a přiblížení $t\downarrow0$ z kladné strany. Pořadí čitatele a jmenovatele souhlasí s protokolem. V čitateli se sčítají druhé mocniny jednotlivých dob čekání, ve jmenovateli se umocní jejich součet. Očekávání v obou případech zahrnuje i počáteční poloměr.

## Co se mění

Ve všech šesticích je po šesti různých hodnotách $p$, $a$ i parametru `sat`. Navíc se po dvojicích liší i množiny skutečných mocnin $\{pk\}$ v profilu. Proto se intenzity liší jako funkce. Přejmenování os, přenásobení intenzity nebo změna jednotky délky by seznam mocnin zachovaly.

Pišme $s=\lVert x\rVert_\infty$, $m=p\ell$ a $c=\mathrm{sat}/16$. Přírůstek poloměru je $J(s)=s/(1+c s^m)$. Pro všechna pravidla platí $0<c\le1$ a $m>0$. Podíl $J(s)/s$ konverguje v nule k jedné a při přiblížení k jednotkovému poloměru k $1/(1+c)$. Různá $c$ tedy mění tvar přírůstku v konečném měřítku i při společném vedoucím chování. Shodný exponent $m$ mají pouze dvojice F05.0 a F05.4, F07.0 a F07.4, F08.3 a F08.5. V každé se koeficienty $c$ liší.

## Rozsah závěru a vedlejší kontroly

Z podmínek $f(0)>0$ a $J(s)/s\to1$ plyne společné lokální chování blízko středu. Samotné zachování dimenze a symetrie ho nezaručuje. Při polovičním posunu se zachovají obě, ale mezní násobitel se změní z $1+Z$ na $1+Z/2$. Pro $n\ge1$ a stejné realizace $Z$ je součin $W_n$ téměř jistě menší. Protože $g(u)=1/(1+u^d)$ je pro kladná $u$ přísně klesající, integrál $\int_0^\infty g(u)g(W_nu)\,du$ přísně vzroste. Po vykrácení společného faktoru se zvětší jmenovatel při stejném čitateli. Poměr se tedy přísně sníží. Sčitatelnost lze pro tuto kontrolu odvodit stejným postupem s dolní mezí násobitele $1+Z/4$.

Při nahrazení rovnoměrné počáteční hustoty pevnou hladkou hustotou $h$ na $[0,1]$ s $h(0)>0$ přibude po změně měřítka do integrálů faktor $h((t/a)^{1/d}u)$. Pro pevné $u$ se blíží $h(0)$. Omezenost $h$ na uzavřeném intervalu zachovává integrabilní i sčitatelné majoranty ze specifikace až na společnou konstantu. Obě vedoucí amplitudy se proto násobí stejným kladným faktorem $h(0)$ a jejich poměr se zachová. Pro hustoty mizející v nule toto zdůvodnění nestačí.

## Reprodukce

Spuštěním `python3 v2/universality/audit_F.py` z kořene projektu se ověří identifikátory, dimenze, podmínky koeficientů, různá zastoupení mocnin i odlišnost skoků. Otisk SHA-256 kontrolovaného souboru `spec.json` je `0aae82b283ca2bfd6f99d1a7a6bb30ba3256775944a1d03f76c85b4a816f6fed`.

Audit nevyčísluje amplitudy ani jejich poměr. Ověření numerické shody, původu losování a nezávislosti metod stojí mimo tuto kontrolu.
