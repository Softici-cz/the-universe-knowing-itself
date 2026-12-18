# Doplňkové zkoušky

Po přehrání dvou proudů a hlavním syntetickém experimentu jsme viděli, že výpadky u původních šesti modelů nejlépe rozliší prostý počet událostí, ale u chybného časování se počet nemění. Dále proto zkoušíme přenos na čerstvé, nezávislé dávky. Toto rozhodnutí vzniklo se znalostí výsledků hlavního běhu.

## Časování

Zkoušíme sjednocenou intenzitu β+H proti simulované chybě max(β,H). Místa skoků se v obou případech řídí původním zákonem. V každé třídě se generuje 100 nových dávek po 100 000 trajektoriích pro každý z modelů F01.0 až F01.5. Všechny mají β/a = 0,001. Před měřením používáme jednoduchou hranici v polovině mezi oběma teoretickými poměry. Porovnáme s 0,30 místo R₂, se stejnou hranicí při použití zaokrouhleného skóre, s počtem kroků a s prostým testem podle průměrné doby mezi kroky. U počtu kroků i doby dovolíme kalibraci hranice na samostatných 20 dávkách po 100 000 cyklů pro každý druh časování a model. Také uvedeme plochu pod ROC, která od zvolené hranice nezávisí. Chybná verze je záměrně konstruovaná, neodvozujeme z toho četnost skutečných chyb v softwaru.

## Čekání ve frontě

Předpokládáme homogenní pravidlo, β=5 za sekundu, a=50 000 za sekundu, první příchozí je obsloužen první, nezávislé exponenciální mezery mezi příchody, jeden obsluhující a využití 75 %. Vyhodnotíme 40 nezávislých proudů po 1 000 000 měřených obsluhách a po 100 000 úvodních obsluhách v každém proudu. Srovnáme konečné analytické meze pro průměr čekání, asymptotiku s R₂ a s 0,30, i klasický výsledek pro exponenciální dobu služby stejného průměru. Příklady mají doložit podmíněnou využitelnost pro systémy s uvedenou dobou obsluhy. Nejde o předpověď pro libovolnou frontu.
