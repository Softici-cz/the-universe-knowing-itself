# RESEARCH · Praktická využitelnost R₂

Pracovní studie z 18. prosince 2026. Cílem je vyhodnotit užitek konkrétní hodnoty 0,29939202834 v modelu F01 a mimo něj. Vztah k běžné statistice zbývající doby, odvození a bibliografii obsahuje [MATEMATIKA.md](MATEMATIKA.md). Studium priority čísla není předmětem tohoto běhu.

## Rychlá orientace

- [Vyuziti_R2.pdf](Vyuziti_R2.pdf) shrnuje hlavní výsledky na pěti stranách.
- [Kalkulacka_R2.html](Kalkulacka_R2.html) pracuje lokálně v prohlížeči bez připojení. Vstupem je využití obsluhy a průměrná zbývající doba do dalšího zaznamenaného kroku při náhodné kontrole během práce. Můžete vložit také délky kroků v milisekundách po jednotlivých úlohách. Oddělte je mezerami, tabulátory či středníkem. Použijte desetinnou čárku nebo tečku. Každý řádek musí obsahovat jednu celou úlohu včetně posledního kroku. Čas nečinnosti do řádků nepatří. Zkoušejte například předvolby ze SimPy. Záznamy se nikam neodesílají.
- [reference/spec.md](reference/spec.md) a [reference/spec.json](reference/spec.json) zachovávají zadání z předchozí fáze. Šestice F01.0 až F01.5 patří do dimenze dvě. Soubor F_targets.json obsahuje starší kontrolní hodnoty. Nový výpočet v theory.py získává R₂ samostatně z definice, starý řetězec slouží pouze ke kontrole.
- [plan.md](plan.md) zachycuje hlavní plán včetně předem vybraného režimu kamery. [followup.md](followup.md) popisuje doplnění po průzkumu hlavní simulace. [efficiency.md](efficiency.md) odděluje zkoušku přesnosti na nových semenech od původního pozorování. Kontrolní součty ověřují obsah, neposkytují externí časové razítko.

## Provozní doporučení

1. Nejprve si vyžádejte kontrolní soubor s vyznačenými konci obsluh. Měřte jak součet čtverců dílčích časů, tak součet čtverců celých obsluh. Uložte i dobu aktivní práce, dobu nečinnosti a skutečný počet úloh. Nezapočítejte umělé kroky, v nichž se stav nemění. Zkontrolujte ztráty záznamů.
2. Ověřte předpoklady na samostatném období. Porovnejte předpověď s R₂, s 0,30, s vlastním poměrem z prvního období a s přímým výpočtem. Pokud je cílem střední čekání, porovnejte výsledky i se skutečnou frontou. Výpočet neodhaduje percentily ani nejhorší dobu čekání. Použitelnost závisí na požadované přesnosti a ceně chyb.
3. Pokud systém odpovídá modelu a dílčí časy již máte, může stačit průběžně sčítat délky kroků a jejich čtverce. Odhad nevyžaduje zpětně přiřadit každý krok jedné úloze. Záznam musí zahrnovat i závěrečné kroky a vyloučit nečinnost. Při změně režimu zopakujte kontrolní měření. Pevný koeficient pro všechny procesy z této studie neplyne.

## Co jsme počítali

Všechny cesty v tabulce kromě skriptů jsou relativní ke složce results.

| Program | Vstupy a výsledky |
|---|---|
| theory.py | numbers.json, convergence.csv, finite_bounds.csv a loss_curve.csv. Intervalový výpočet, křivka pro známou pravděpodobnost ztráty a konečné meze. |
| synthetic.cpp, synthetic.py | synthetic.csv s 15 režimy × 100 dávek × 10 poddávek po 10 000 cyklech. Čtyři varianty loggeru sdílejí dráhu a zanořené masky ztrát. Vzniklo 150 milionů odlišných simulovaných cyklů. |
| synthetic.cpp, volba clock | clock.csv. 240 kalibračních a 1 200 oddělených zkušebních dávek pro porovnání součtu a maxima intenzit. Obě větve mají stejné rozdělení míst podnětů. Časovou jednotkou je 1/β. |
| independent.py | simpy.csv. Dva časovače v SimPy 4.1.1 a samostatné losy poloh ve dvou souřadnicích. Dvacet nezávislých bloků se stejnou parametrizací jako v testu fronty. |
| queue.cpp | queue.csv. Lindleyho rekurze w' = max(0, w + T − mezera). Mezera je exponenciální s intenzitou odvozenou z přesného M a využití 75 %. Po zahřátí je sledováno 40 milionů obsluh. |
| efficiency.cpp, compare.py | efficiency.csv, efficiency_summary.csv, paired.json. Nový soubor 1 000 nezávislých dávek po 100 000 obsluhách. Každá dvojice metod používá stejnou dávku. Navíc je uvedena korekce známé 10% ztráty. |
| data.py, replay.cpp, replay.py | sources.json, shapes_rotation.csv a shapes_translation.csv. Výběr ze záznamů a jejich přehrání přes vlastní algoritmus včetně kontrol. |
| stats.py | synthetic_summary.csv, clock_summary.csv, replay_summary.csv, transfer.csv a checks.json. |
| calculator.py a report.py | Lokální HTML z šablony a výzkumná zpráva z výsledků. |

V tabulkách T značí součet délek celých úloh, S součet jejich čtverců, D součet čtverců délek dílčích kroků. V tabulkách simpy a efficiency značí M součet čtverců po sloučení intervalů při chybějících záznamech. V odvození v MATEMATIKA.md značí M očekávanou dobu obsluhy. Názvy sum_ns, sum_sq_ns2 a diag_ns2 jsou analogické součty pro kameru v nanosekundách. Hodnota p je pravděpodobnost ztráty vnitřní hranice, alpha je poměr β/a. U kamery nahrazuje a průměrná globální četnost ve výřezu. Model uniform znamená rovnoměrné rozložení bodů a nezměněný skok. Modely max_clock, half_jump, uniform_area a triangular zkoušejí maximum místo součtu, poloviční skok a dvě úpravy rozdělení počátečního poloměru.

## Chyba a nejistota

- Teoretické výpočty používají intervaly Arb při 110, 150 a 185 desetinných místech. Křivka se ukládá zaokrouhlená na 26 míst za desetinnou čárkou. Pro každou hodnotu je interval uvnitř půl jednotky posledního místa. Soubor finite_bounds.csv zaokrouhluje meze ven. U simulací běží generování v aritmetice double, většina součtů v C++ ve formátu long double. Výstupní strojové řetězce umožňují přesné zpětné čtení. Vypovídací přesnost simulací určují rozptyly mezi opakováními, nikoli délka řetězců.
- Hlavní srovnání v compare.py hodnotí odmocninu průměrné čtvercové relativní chyby odhadu střední čekací doby v procentech. Cíl tvoří střed velmi úzkého analytického intervalu pro konečné β/a. Uvádíme také extrémy chyb v celém intervalu. Párový percentilový bootstrap přelosuje 1 000 společných dávek s opakováním 20 000krát. Výsledný 95% interval platí pro tento model a postup. Metody s krokovými časy zpracovaly více dílčích měření než metoda celých úloh. Při dostupnosti přesné intenzity β a a je nejpřímější použít konečné meze.
- Při známé ztrátě 10 % se zhoršení téměř odstraní použitím koeficientu R(p,∞) pro p = 0,10. Výběr chybějících hranic musí být nezávislý na jejich poloze a délce. Ztracený konec úlohy či ořez dlouhých běhů porušuje předpoklady.
- Interval pro frontu používá Studentovo rozdělení přes 40 nezávislých průměrů po zahřátí. Nezahrnuje možný zbytek počátečního přechodu. Samostatná kontrola SimPy má linearizované intervaly poměrů přes 20 bloků. Odchylky efektivních vah a popisné Wilsonovy intervaly detekcí jsou v tabulkách. Směs různých pravidel nemusí mít jednu pravděpodobnost úspěchu.
- V testu změny měřítka se každá dávka dodatečně vynásobí jedním vlastním faktorem, jehož desítkový logaritmus je rovnoměrný na [−1,1]. Tento dodatečný test je algebraicky přesný pro poměr. Srovnávací průměr je záměrně bez informace o faktoru. Při známé jednotce absolutní průměr rozlišil všechny dávky. Jde o vloženou chybu programu. Výsledek nelze vykládat jako obecnou pravděpodobnost detekce vady.
- U kamery jsou počítány popisné průměry po přehráních. Zdrojem jsou pouze dvě měření, každé použité 12krát s různou náhodností algoritmu. Nejde o 24 nezávislých scén. U přenosu kalibrace jsme použili přímý poměr první časové poloviny jako předpovědní koeficient pro druhou a porovnali i převrácený průměr počtu kroků z první poloviny. Hodnotíme absolutní relativní chybu předpovědi w při změřeném v ve druhé polovině. Cyklus přes hranici jsme z tohoto porovnání vynechali. Celková intenzita pomocných podnětů vychází z celého výřezu, nejde o nasazení s neznámou budoucností.

## Kamera a kontrolní vstupy

E. Mueggler, H. Rebecq, G. Gallego, T. Delbruck a D. Scaramuzza, The Event-Camera Dataset and Simulator, International Journal of Robotics Research 36, 2017, str. 142–149. [Zdroj dat a formát](https://rpg.ifi.uzh.ch/davis_data.html). Původní data nejsou v balíku. Kontrolní součty stažených archivů a počty událostí jsou v results/sources.json.

Časy jsou načteny na nanosekundovou mřížku. To neurčuje přesnost hardwaru. Při rovnosti časů zachováváme pořadí v souboru. Obě polarity se používají stejně. Střední výřez má x od 30 do 209, y od 0 do 179. Poloměr je vztažen k polovině strany výřezu, střed leží mezi pixely. Vždy následuje nový cyklus ihned po skončení předchozího. Neúplný poslední cyklus vynecháváme. Časové shody mohou vytvořit i cykly nulové délky. Ty do D ani S nepřispívají. Jejich počet je evidován. Pomocné hodiny mají vlastní nezávislý Poissonův proces.

V režimu real zachováme čas i vzdálenost bodu od středu. V permuted promícháme vzdálenosti vůči časům, což je pro tento radiální algoritmus ekvivalentní permutaci poloh. Režim time_pixel zachová čas a losuje rovnoměrný pixel. Režimy ppp_pixel a ppp_continuous mají Poissonovy časy a rovnoměrná místa na mřížce nebo ve spojitém výřezu. Rozdíl mezi real a permuted svědčí o významu původního přiřazení poloh k časům. Neurčuje, jakou část vlivu má rychlost pohybu, prostorová struktura, shlukování nebo jiné vlastnosti.

## Reprodukce

Na Linuxu jsme použili Python 3.12.16, g++ 14.2 s OpenMP, písma DejaVu a Noto v umístěních ze souboru report.py. Po rozbalení v adresáři s tímto README lze ověřit manifest, přepočítat teorii a souhrny a sestavit HTML z uložených dat.

```bash
python -m pip install -r requirements.txt
python run.py --integrity
```

Plný přepočet sestaví pomocné programy, přepočítá všechny simulace, znovu načte oba archivy kamery, připraví tabulky, zprávu i kalkulačku. Pracujte na kopii, protože výstupní tabulky se obnovují.

```bash
python run.py --full
```

Volby --simulations, --camera a --pdf spouštějí příslušné části zvlášť. Připojení je nutné pouze pro --camera nebo --full, pokud v adresáři cache nejsou originální archivy. Umístění lze změnit volbou --cache. Originály se ověřují pomocí SHA-256 ještě před načtením. Pro kompilátory a knihovny s odlišnou aritmetikou se mohou lišit poslední strojové číslice. Změny v generátoru pseudonáhodných čísel nelze vyhodnocovat porovnáním po bajtech.
