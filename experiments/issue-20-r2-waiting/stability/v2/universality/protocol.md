# Předem stanovený protokol testu univerzality

Tento plán se ukládá před převzetím hodnot. Tester posuzuje definice modelů ze specifikací a dostává dvě oddělené tabulky výsledků. Nemá k dispozici zdrojové kódy generátorů ani řešičů. Nezávislost výpočetních metod musí být doložena samostatně jejich autory.

## Co se testuje

V každé rodině A–E je deset základních modelů označených 01 až 10. U každého se porovnává pět předem určených lokálních změn (přípony .1 až .5) se společným základem (.0). Celkem jde o 50 skupin, 300 stavů modelů a 250 porovnání se základem. Každý stav bude vyčíslen dvěma nezávislými metodami. Bonus E se ve výsledcích vykáže i odděleně od A–D.

Pro jednu skupinu zůstává stejná definice veličiny, volba větve, veličin v čitateli a jmenovateli i jejich normalizace. Přípustný je kritický exponent, poměr kritických amplitud nebo vlastní číslo linearizace renormalizační transformace v pevném bodě. Každá varianta se posuzuje ve svém příslušném kritickém či pevném bodě. Polohu prahu, hustotu, rychlost růstu ani samotnou amplitudu do hodnocení nezařazujeme.

## Kontrola změn ze specifikací

Před porovnáním hodnot se pro každou skupinu ověří deklarovaná dimenze a symetrie, konkrétní lokální pravidlo a jeho pět změn. Změna musí mít význam pro daný lokální mechanismus. Pouhé přejmenování, změna jednotek, přepsání stejného pravidla nebo opakování téže varianty se nepočítá jako samostatná změna. Ověří se i vzájemná odlišnost všech šesti stavů při přípustném přeznačení. Volný parametr scanovaný pro nalezení kritického bodu se od lokální změny oddělí.

| Rodina | Co se mění a co musí zůstat zachováno |
| --- | --- |
| A | Nelineární hradlo skalárních značek mění lokální tabulku. Zachová se skalární stav, arita a permutační symetrie vstupů. |
| B | Mění se předpis jednorozměrné mapy v okolí neutrálního bodu. Ověří se neutralita, předepsaná symetrie a srovnatelnost měřeného průchodu. |
| C | U vážených stromů se mění pravidla nebo relativní váhy lokálního větvení náhodné gramatiky. Zůstávají tři typy, příslušná dimenze a specifikovaná symetrie. |
| D | Mění se motiv hierarchické sítě. Ověří se počet hran, vzdálenost mezi určenými svorkami, z nich odvozená dimenze a předepsaná symetrie. |
| E | Pro bonusovou rodinu se podle samostatné předem určené specifikace ověří změna lokální dynamiky při zachování dimenze a symetrie a stejná definice poměru kritických amplitud. |

Výsledek věcné kontroly patří do samostatného auditu. Každé porušení podmínek či chybějící údaje musí být dohledatelné u konkrétních identifikátorů. Změna bez ověřených předpokladů nemůže sloužit jako doklad univerzality. Případná oprava specifikace musí být zaznamenána a oddělena od původního testu. Podle získaných čísel nelze měnit výběr variant ani hranice shody.

## Přesnost a test shody

Obě metody mají používat přesnou aritmetiku nebo pracovní přesnost nejméně 800 desetinných číslic. Každý výstup je JSON objekt s totožnými 300 jedinečnými klíči od `A01.0` do `E10.5`. Čísla se přenášejí jako konečné desetinné řetězce s přesně 330 platnými číslicemi, případně v exponenciálním zápisu. U konečných přesných rozvojů se zachovají i koncové nuly. Pro přesnou nulu je vyhrazen zápis `0.` následovaný 330 nulami. Chybný nebo neúplný vstup se odmítne jako celek.

Porovnávač interpretuje dodané desetinné zápisy přesně. Pro shodu na k platných číslicích se vyžadují **obě** podmínky současně.

1. Znaménko a řád první nenulové číslice v normalizovaném desítkovém zápisu se shodují a shoduje se nejméně prvních k číslic mantisy bez dalšího zaokrouhlení. Úvodní nuly se nepočítají. Dvě přesné nuly se považují za shodné, nula a nenulová hodnota za neshodné.
2. Obě dodané hodnoty se samostatně zaokrouhlí na k platných číslic k nejbližší hodnotě, při přesné půli k sudé číslici. Zaokrouhlené hodnoty musejí být totožné. Zaokrouhluje se vždy přímo ze všech 330 dodaných číslic.

Délka společného prefixu je omezena 330 číslicemi. Případná shoda na celou délku dokládá shodu předaných zápisů. U neukončeného rozvoje stále zůstává neznámý další ocas. Při numericky nejistém rozhodnutí na hranici zaokrouhlení je nutné ověřit správnost exportu s dostatkem ochranných číslic.

## Vyhodnocení

1. **Dvě metody.** U každého z 300 stavů musejí obě metody projít testem pro k = 50. Neúspěch vyžaduje kontrolu metod a neumožňuje rozhodnout o univerzalitě dotčeného porovnání.
2. **Lokální změna.** U základu i dané varianty musí projít kontrola metod. Poté se u každé metody samostatně porovná varianta se základem pro k = 30. Dvě kladná rozhodnutí znamenají numerickou shodu, dvě záporná numerickou neshodu. Rozdílná rozhodnutí se vykážou jako nerozhodnutá.
3. **Skupina.** Numerickou shodu celé skupiny lze vykázat, pouze když uspěje všech pět porovnání. Jediná potvrzená neshoda stačí k zamítnutí shody celé testované šestice. Zbývající skupiny s neuzavřenými kontrolami se vykážou jako nerozhodnuté. Všechny dílčí výsledky zůstanou v tabulce.
4. **Interpretace.** Závěr o odolnosti vůči daným změnám vyžaduje navíc kladný věcný audit a doložené metody. Výsledky se uvedou podle rodin a skupin včetně neúspěchů a neuzavřených porovnání. Shoda v tomto konečném souboru sama o sobě nedokazuje matematickou rovnost ani univerzalitu vůči libovolným dalším změnám.

Příkaz `python3 v2/universality/compare.py metoda1.json metoda2.json` z kořene projektu zapíše vedle skriptu soubory `comparison.json` a `comparison.csv`. Skript zpracovává pouze numerickou část. Zaznamená délky prefixů, shody po zaokrouhlení, rozhodnutí a identifikaci obou vstupů. Základ se nezapočítá mezi pět změn.
