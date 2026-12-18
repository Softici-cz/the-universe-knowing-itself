# F · Kritické časy skokového šíření

Doplňková samostatná rodina po uzavření výběru A–E. V každé dimenzi d=2,…,11 je předem zadána jedna šestice odlišných pravidel. Následující specifikace a tabulky jsou vstupem, před jejich uložením nesmí být počítán invariant.

## Lokální model a poruchy

V hlavním testu je K stále krychle [−1,1]^d, normou je maximum absolutních souřadnic. Před vyčíslením jsme sjednotili návrh s předem zapsaným protokolem, jehož podmínkou je pevný tvar krychle. Varianty s proměnnou normou z původního návrhu uvádíme níže jako dodatečný důsledek. Losy jsou totožné. Počáteční poloměr je rovnoměrný na [0,1]. Měření končí po prvním dosažení nebo překročení poloměru 1. Při daném r přicházejí náhodné podněty v bodech x uvnitř rK podle intenzity

    f(x) dx / vol(K),   f(x)=a+Σ b_k (Σ_{i=1}^d x_i^(p k))/d.

Pole terms v JSON obsahuje dvojice [k,b_k]. Navíc při t>0 přichází nezávislý podnět s celkovou intenzitou t a rovnoměrnou polohou v rK. Ekvivalentně se čeká exponenciální čas s parametrem t+H(r), kde

    H(r)=r^d (a+Σ b_k /(1+pk) r^(pk)).

Místo podnětu se poté nezávisle na době čekání vybere z normalizované výsledné intenzity. Každý krok má čerstvou náhodnost. Pro t<0 položme celkovou intenzitu max{0,H(r)+t} a při nenulové hodnotě vyberme místo podle f. Toto prodloužení určuje i fázi s trvale uvázlou kladnou částí souboru.

Při podnětu se přiloží kopie dosavadního okolí se středem posunutým o vektor x/(1+c||x||_∞^(p l)). Vezmeme nejmenší kouli se středem v počátku obsahující obě kopie, tedy

    r' = r + ||x||_∞ / (1+c||x||_∞^(p l)),   c=sat/16.

Základ nese příponu .0 a všech pět nezávislých změn .1 až .5 vždy zachovává dimenzi a celou skupinu permutací souřadnic a změn znamének. Každá změna nahradí stupně v profilu, profil vstupní intenzity včetně hodnoty v centru i sytící mechanismus posunu. Všechny p jsou sudé, větší než dvě. Losujeme bez vracení p, a a sat uvnitř jedné šestice. Zbytek přesně popisuje generate.py s pevným seedem, všechny losy jsou přijaty bez číselných testů. Konkrétní modely nebyly při návrhu rozpoznány.

## Testovaná veličina

Nechť τ_i jsou jednotlivé čekací doby až do zastavení. D(t)=E Σ_i τ_i² měří část druhého momentu celkové doby připadající na dvojice okamžiků téhož stupně. S(t)=E(Σ_i τ_i)² zahrnuje i různé stupně. Obě očekávání zahrnují i los počátečního poloměru. Při t→0+ mají vedoucí členy D(t)~A_D t^(1/d−2) a S(t)~A_S t^(1/d−2). Jedinou testovanou veličinou je poměr kritických amplitud R=A_D/A_S. Závislost jednotlivých amplitud na pravidle se nesmí před porovnáním zanedbat bez důkazu.

## Mezní redukce pro nezávislé výpočty

Položme r=(t/a)^(1/d)u. Pro pevné u>0 konverguje intenzita dělená t k 1+u^d. Podmíněné rozdělení ||x||_∞/r konverguje k hustotě d z^(d−1) na [0,1]. Poměr zvětšení tedy v limitě má zákon Y=1+Z s touto Z. U libovolného konečného počtu kroků konvergují přechody k nezávislým násobitelům Y. Po vynásobení čekacích dob t konvergují jejich podmíněné první a druhé momenty k g(u)=1/(1+u^d) a 2g(u)^2.

Zde je zdůvodnění přechodu k nekonečné trajektorii. Intenzita je alespoň t+a r^d. Za kladného t je rozdělení relativního poloměru směsí mocninných zákonů s exponenty d a d+pk (integrace přes menší krychli). Lze je proto zdola svázat nezávislými Z_i z výše uvedeného zákona pomocí společných rovnoměrných kvantilů. Každý poměr zvětšení je do výstupu alespoň 1+Z_i/2. Po výstupu nulujeme další časy. Pro příspěvek stupně i číslovaného od nuly k integrálu druhého momentu po změně měřítka je horní mez 2∫g² · [E(1+Z/2)^(−1)]^i. Dostaneme ji integrací po u a záměnou proměnné za u násobené součinem dolních mezí. Pro dvojici i,j použijeme Cauchyovu–Schwarzovu nerovnost. Výsledná geometrická majoranta je sčitatelná. Pro pevné indexy v integrálu postačí majoranta 2g(u)². Tím je odůvodněn limitní přechod i konečnost druhého momentu za kladného t. V kritickém bodě diverguje již druhý moment první čekací doby.

Pro W_n součin n nezávislých násobitelů Y a B=E(1/Y) můžeme po integraci přes počátek vyjmout ze součtů společný faktor 2 a^(−1/d)/(1−B). Zbude pro A_D integrál ∫g² a pro A_S stejný integrál plus Σ_{n≥1} E ∫g(u)g(W_n u)du. Všechny integrály běží od nuly do nekonečna. Označíme I=∫g. Pak ∫g²/I=1−1/d podle integrace per partes a ∫g(u)g(wu)du/I=(w^(d−1)−1)/(w^d−1) pro w>1 rozkladem na zlomky. Definujeme b_s=E Y^(−s), L_s=b_s/(1−b_s). Kladná geometrická expanze a Tonelliho věta dávají

    R=(1−1/d) / (1−1/d + Σ_{k≥0} ( L_{dk+1} − L_{dk+d} )).

Nejde o konečnou kombinaci prvních několika momentů skoku. Výpočet musí zahrnout celý zbytek. Nezávislé ověření má použít jiný způsob součtu.

## Kontrola hranic předem vymezené třídy

Jako dodatečný zásah zachovávající dimenzi a symetrii uvažujeme poloviční posun celého vektoru. Jde o geometrickou změnu, při níž se kopie v malém měřítku nepřiloží až k místu podnětu. Pro tuto kontrolu stačí rozhodnout o rovnosti analyticky, bez hledání dalších konstant. Vznikne Y=1+Z/2. U každé pevné realizace W_n se integrál ∫g(u)g(W_n u)du při zmenšení posunu přísně zvýší. Po zkrácení společného faktoru se proto R přísně sníží. Dodatečný zásah není mezi pěti předem deklarovanými poruchami. Pro kontrolu citlivosti na přípravu má oponent navíc posoudit nezávislost na hladké počáteční hustotě kladné v nule.


## Zobecnění mimo hlavní počet

Stejný výpočet platí, pokud K je jednotková koule ℓ_p z původního návrhu proposal.md a místo průměru souřadnicových mocnin použijeme normu v mocnině pk v příslušném profilu. Pro tuto verzi platí H(r)=r^d(a+Σ b_k d/(d+pk) r^(pk)). Její hlavní řád je stejný. Změna normy tedy není nutnou součástí žádné z pěti počítaných poruch. Výsledky zobecnění nevstupují do počtu vyhodnocených změn.
