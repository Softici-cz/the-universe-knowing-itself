# Předem stanovený protokol doplňkového kola F

Tento plán se ukládá před převzetím hodnot. Rodina F má vlastní výběr, oba vstupy, hodnocení a výstupy. Výsledky se nepřidávají k četnostem ani skupinám A–E.

## Veličina a skupiny

V dimenzích $d=2,\ldots,11$ se zkoumá skokové šíření krychle. Skupina F01 odpovídá dimenzi 2 a F10 dimenzi 11. V každé skupině .0 označuje základ a .1 až .5 pět samostatných předem definovaných změn tohoto základu. Jde o deset skupin, 60 stavů a 50 porovnání se základem. Každý stav bude vyčíslen dvěma nezávislými metodami.

Označme $W_i$ čekací doby do okamžiku dosažení zadaného poloměru a $T=\sum_i W_i$ celkovou dobu růstu. Jedinou testovanou veličinou bude poměr kritické amplitudy $\mathbb E[\sum_i W_i^2]$ ke kritické amplitudě $\mathbb E[T^2]$ v tomto pořadí. V obou případech se použijí společná definice konce růstu a tatáž konvence přiblížení ke kritickému bodu podle samostatné specifikace F. Časy, rychlosti, prahy a jednotlivé amplitudy se samy nebodují.

## Věcné podmínky

Každá změna nahradí lokální pravidlo vzniku podnětu a upraví také tvar skoku v konečném měřítku. Všech šest pravidel musí být v téže dimenzi, se stejnou geometrií růstu a se symetrií všech permutací souřadnic a nezávislých změn jejich znamének. Intenzity musí být hladké a v centru kladné. U všech šesti stavů se ze specifikace zkontroluje odlišnost pravidel i zachování stanovených předpokladů. Pouhé přeznačení či změna jednotek nemůže nahradit samostatnou změnu pravidla.

Další kontrola změní geometrii při zachované dimenzi a symetrii. Posuzuje dosah předpokladů hlavního pokusu a musí být vykázána odděleně. Nesmí nahradit žádnou variantu, vstoupit do počtu hlavních zkoušek ani upravit kritéria jejich hodnocení.

## Numerická kritéria

Každá metoda použije přesnou aritmetiku nebo nejméně 800 pracovních desetinných číslic. Oba soubory JSON musí obsahovat po jednom řetězci pro každý klíč od `F01.0` do `F10.5`. Dodává se přesně 330 platných číslic včetně koncových nul u ukončených rozvojů. Exponenciální zápis je přípustný. Přesná nula má vyhrazený zápis `0.` a 330 nul. Chybné nebo neúplné vstupy se odmítnou.

Shoda na k číslicích vyžaduje současně stejná znaménka i řády, nejméně k společných prvních číslic normalizované mantisy bez dalšího zaokrouhlení a rovnost po samostatném zaokrouhlení obou čísel na k platných číslic k nejbližší hodnotě, při přesné půli k sudé číslici. Zaokrouhlení vychází přímo ze všech 330 dodaných číslic. Dvě přesné nuly se považují za shodné, nula a nenulová hodnota za neshodné. Délka prefixu je omezena přesností vstupu.

1. Pro každý stav se ověří shoda obou metod na **50 platných číslicích**. Neúspěch u základu či varianty ponechá dotčené porovnání nerozhodnuté.
2. U každé metody samostatně se porovná změna se základem na **30 platných číslicích**. Dva průchody znamenají numerickou shodu, dvě selhání numerickou neshodu. Rozdílná rozhodnutí zůstanou nerozhodnutá.
3. Celá skupina uspěje, jen pokud prošlo všech pět změn. Jediná potvrzená neshoda zamítá shodu celé šestice. Skupina bez potvrzené neshody s alespoň jedním neuzavřeným porovnáním zůstane nerozhodnutá.
4. Výsledky se uvedou včetně všech neshod a neuzavřených porovnání. Pro závěr o odolnosti jsou navíc nutné kladný věcný audit a doložená nezávislost metod. Shoda vybraných pravidel sama nedokazuje obecnou matematickou rovnost. Po zjištění hodnot se nebudou měnit podmínky testu ani výběr variant.

Příkaz `python3 v2/universality/compare_F.py metoda1_F.json metoda2_F.json` z kořene projektu zapíše vedle skriptu soubory `comparison_F.json` a `comparison_F.csv`. V nich zaznamená identifikaci vstupů v souhrnu JSON, délky prefixů, shody po zaokrouhlení a všechna rozhodnutí. Numerické porovnání používá stejnou logiku jako A–E a načítá pouze samostatné soubory F.
