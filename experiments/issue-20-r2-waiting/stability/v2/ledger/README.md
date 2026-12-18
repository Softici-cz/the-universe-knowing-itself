# Registr místních pravidel

Hlavní výběr A–E zahrnuje 50 základů a 250 jejich obměn. Doplněk F přidává 10 základů a 50 obměn. Celkem je evidováno **360 přijatých pravidel v 60 šesticích**. Každé má vlastní otisk. Odlišné otisky samy o sobě nedokládají odlišnost měřených veličin, nezávislost pozorování ani novost modelu.

Identifikátor jako `C04.2` označuje rodinu C, čtvrtý základ a jeho druhou obměnu. Přípona `.0` patří základu, přípony `.1` až `.5` vždy vycházejí přímo z něj. V rodině C tak odpovídají značkám B a P1 až P5. V doplňku F určuje geometrii `spec/F/spec.md`. Všech šest pravidel v dané dimenzi používá stejnou krychli a maximovou normu. Parametr p mění mocniny v profilu a posunu. Zobecnění na koule ℓₚ ani kontrolní zásahy u E a F do registru nevstupují.

## Kontrola počtů

| Rodina | Úplné návrhy | Přijato | Zamítnuto | Mimo kvótu | Další evidence |
|---|---:|---:|---:|---:|---|
| A | 60 | 60 | 0 | 0 | 3 777 slov po 16 bitech, z toho 1 odmítnuté slovo. Dále 4 odmítnuté tabulky aktivity. |
| B | 60 | 60 | 0 | 0 | 1 378 voleb včetně 700 masek změn. |
| C | 60 | 60 | 0 | 0 | 660 slov po 64 bitech bez odmítnutí. |
| D | 475 | 60 | 375 | 40 | Jeden návrh odpovídá jedné dvojici orbit v pořadí podle SHA-256. |
| E | 90 | 60 | 30 | 0 | Každá položka deníku obsahuje celé pravidlo. |
| **Hlavní běh** | **745** | **300** | **405** | **40** | |
| F | 60 | 60 | 0 | 0 | Zapsána jsou přijatá pravidla a prázdný seznam odmítnutí. |
| **Celkem** | **805** | **360** | **405** | **40** | |

Počítáme každý výskyt návrhu. Mezi 805 úplnými návrhy je podle níže uvedené normalizace 707 různých otisků. U D se 24 nepřijatých návrhů shoduje s některým přijatým motivem. Pět má přímo zaznamenán důvod „izomorfní“, dalších 19 vyřadilo už kritérium dvou změn. Zachováváme důvod z původního deníku.

- **A** vyřadila čtyři tabulky kvůli shodě krajní větve s dřívější variantou. V této fázi ještě chybějí koeficienty značky. Na pozici 558 připadlo slovo 65 523 mimo přípustné rozmezí pro rovnoměrný výběr z 59 možností. Každý takový los je již zahrnut v počtu přečtených slov.
- **D** vyřadila 182 návrhů pro výměnu obou orbit proti základu, 174 pro vazby jen mezi dvěma cestami, 14 pro nejednoznačné obarvení vrcholů a 5 pro izomorfismus. Dalších 40 návrhů zůstalo po naplnění kvóty.
- **E** vyřadila 26 návrhů kvůli opakované radiální mocnině, 3 pro shodu vedoucí odezvy a 1 pro chybějící mocninu alespoň čtvrtého stupně.

## Co se u pravidel měří

| Rodina | Místní systém | Jediná sledovaná veličina |
|---|---|---|
| A | Nezávislé bloky skalárů s náhodnou aktivací a afinní značkou. | Nestabilní vlastní číslo pro jedno sloučení při vnitřní pevné aktivitě. |
| B | Lichá diskrétní mapa jedné reálné souřadnice poblíž bifurkace. | Limitní poměr relaxačních dob na kladné a záporné straně. |
| C | Stromy se třemi typy, váhami produkcí a délkami hran. | A₁A₃/A₂² z amplitud prvních tří momentů součtu vzdáleností od kořene. |
| D | Hierarchická náhrada hran grafem se dvěma terminály. | Derivace pravděpodobnosti spojení ve vnitřním pevném bodě. |
| E | Plynulý růst poloměru krychle od náhodného počátečního poloměru. | A₁A₃/A₂² z amplitud prvních tří momentů doby průchodu. |
| F | Skokový růst krychle s exponenciálními dobami čekání. | Poměr amplitud očekávaného součtu čtverců čekání a očekávaného čtverce jejich součtu. |

## Záznamy a reprodukce

Z kořene pracovního prostoru spusťte `python3 v2/ledger/build.py`. Při práci přímo ve složce `v2` stačí `python3 ledger/build.py`. Používá se standardní knihovna Pythonu 3 a výchozí režim se zapnutými kontrolami `assert`. Skript čte pouze soubory `spec.json` a `spec.md` šesti rodin. Přepisuje tři datové soubory v adresáři skriptu. Žádné měřené veličiny nevyčísluje.

- `registry.json` obsahuje pro každý klíč popis `definition_cs`, měření `invariant_cs`, zásah `change_cs`, původní parametry doplněné o sdílené údaje `parameters`, počáteční hodnotu generátoru `seed`, otisk `sha256`, cestu k záznamu `source` a umístění losů `draw`. Odkaz za znakem # je JSON Pointer. U A, E a F je dimenze či velikost bloku ve zdroji u celé šestice.
- `rejected.csv` má 450 datových řádků. Druh `rule` označuje 405 zamítnutých pravidel, `unused` dalších 40 mimo kvótu, `table` čtyři dílčí tabulky a `word` jediné surové slovo. Sloupec `target` u A určuje později obsazenou pozici. Pole `draw` a `parameters` jsou JSON. Úplná pravidla nesou otisk, případnou shodu s přijatým pravidlem udává `matches_accepted`. U dílčích losů je otisk prázdný.
- `summary.json` obsahuje počty, důvody, počáteční hodnoty generátorů a SHA-256 přesných bajtů všech dvanácti zdrojových souborů.

Indexování začíná nulou. Dvojice mezí označuje úsek včetně dolní a bez horní meze. U A skript znovu přečte 16bitová slova z počátku SHA-256 textu `seed/i` a přehraje výběr rozměrů, prahů, tabulek i značek. Porovná i odmítnutí. U B zopakuje losy funkcí `random.Random(seed).randrange` a ověří jejich indexy i přijaté parametry. Počet voleb v B zahrnuje masky, počet interních slov generátoru se zde neeviduje. U C ověří pro každý čítač prvních 64 bitů SHA-256 textu `seed|i`, rozsah a vybranou hodnotu. U D rekonstruuje pořadí všech dvojic podle SHA-256 textu `seed/Dxx/i/j` a z cest a orbit sestaví hrany. Rozhodnutí přebírá z deníku. U E prověří soulad přijatých návrhů s deníkem, u F přebírá zapsané předpisy. U E a F nejsou v těchto podkladech samostatné losy koeficientů. Počáteční hodnoty jednotlivých rodin jsou v registru zachovány jako čísla či řetězce podle originálu.

## Srovnávání s dalšími běhy

Otisk určuje funkce `fp(g,p)` v souboru `build.py`, kde g je písmeno rodiny a p obsah pole `parameters`. SHA-256 se počítá z UTF-8 zápisu pole `["local-rule-v1",g,normalize(g,p)]` ve formátu JSON bez mezer, s klíči v seřazeném pořadí a bez převodu Unicode na únikové sekvence. Identifikátor, seed, pořadí losování, vysvětlující texty a výsledky do otisku nevstupují. Při změně významu parametrů nebo předpisu normalizace změňte verzi schématu. Pro zamezení opakování porovnejte nový otisk s registrem i s neprázdnými otisky tabulky vyřazení.

| Rodina | Co normalizace zachovává |
|---|---|
| A | Pro každé kladné k v pořadí tabulky trojici zkrácených zlomků pro pravděpodobnost a oba koeficienty značky. |
| B | N, q, c, d a dvě seřazené skupiny členů. Koeficienty stejných dvojic exponentů se v každé skupině sečtou. |
| C | Matici délek a produkce sloučené podle rodiče a zrcadlového zástupce slova. Použije se lexikografické minimum přes obě označení nekořenových typů. |
| D | Hrany v kanonickém očíslování při pevných terminálech. Barvy vrcholů se zpřesňují podle barev sousedů. Při shodě se vyzkouší rozlišení jednotlivých vrcholů a vezme se lexikografické minimum. Zrcadlení umožňuje i výměnu terminálů. |
| E | Dimenzi, seřazené dvojice h,k s normalizovanými vahami celé směsi a uspořádané rychlostní koeficienty. |
| F | Krychli, dimenzi, intenzitu v centru, profil seskupený podle skutečných exponentů pk a zlomkový koeficient a exponent p·l v posunu. |

Otisky rozpoznávají shodu v této přesně vymezené reprezentaci. Obecné změny souřadnic ani ekvivalenci napříč rodinami nezkoumají.
