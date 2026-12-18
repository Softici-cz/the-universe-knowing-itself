# RESEARCH · Univerzalita při změně lokálního pravidla

Výzkumná zpráva ze 17. prosince 2026 a nezávislé výpočty pro opravený bod 4. První běh podle starší otázky do výsledků nevstupuje. Počet kol nebyl určen. Po hlavní sadě pěti rodin jsme zvolili jeden doplňkový průzkum F zaměřený na skoky místo spojitého šíření. Základní jednotkou hodnocení je jedna šestice v pevné dimenzi, se společnou symetrií a stejným měřením. Každá z pěti změn se porovnává přímo se základem. Kritický bod může být u každého pravidla jiný.

## Jak číst výsledek

| Část | Veličina | Jednotlivé shody | Celé úspěšné šestice | Závěr |
|---|---|---:|---:|---|
| A | Nestabilní vlastní číslo blokové transformace | 0 z 50 | 0 z 10 | Závisí na tabulce aktivity. |
| B | Poměr kritických amplitud dob relaxace | 19 z 50 | 0 z 10 | Některé změny ponechaly stejný hlavní člen. |
| C | Poměr tří amplitud momentů délek cest | 50 z 50 | 10 z 10 | Přesně 18/5 podle Airyho rekurence. |
| D | Vlastní číslo linearizace přenosu spojení | 0 z 50 | 0 z 10 | Závisí na místním propojení. |
| E | Poměr amplitud momentů doby plynulého růstu | 50 z 50 | 10 z 10 | Přesný převod na známé statistické veličiny a speciální funkce. |
| **Hlavní výběr A–E** | | **119 z 250** | **20 z 50** | Jedenáct různých stabilních poměrů. |
| **Samostatný doplněk F** | Poměr amplitud druhých momentů čekacích dob | **50 z 50** | **10 z 10** | Deset různých hodnot známého obecného funkcionálu. |

Čísla vyhovující bodu 4 jsou ve `v2/data/stabilni.txt`. U žádného zatím nehlásíme objev. U C máme jednoduchou přesnou identifikaci. U E i F jsme získali analytickou vazbu na dříve studované funkce. Otázka, zda již někdo vyčíslil jednotlivé speciální hodnoty, zůstává otevřená. Ani úplná numerická shoda přesně v těchto šesticích nezaručuje stejný výsledek pro všechny stejně symetrické modely.

Nejpřínosnější je F. Různá pravidla vedou v malém měřítku ke stejnému pravděpodobnostnímu zákonu relativního zvětšení. To vysvětluje vykrácení obou měnících se amplitud. Oponentura ukazuje, že změna velikosti vedoucího posunu dovoluje získat libovolnou hodnotu v otevřeném intervalu (0,1). I při totožné dynamice přímo v kritickém bodě lze změnit poměr tím, jak se k němu přibližujeme. Tyto kontroly mimo výběr nepatří mezi původních pět poruch. Pro další průzkum je slibné předem povolit změny rozdělení relativního skoku i způsobu přidávání malé intenzity a sledovat, zda se některá veličina při opakovaném škálování vrací ke společné hodnotě.

## Co je v archivu

* `output/pdf/Univerzalita_za_poruch.pdf` obsahuje výsledky, graf, závěry a odkazy na prameny. `Registr_poruch.csv` má 360 řádků s pravidly, čísly, metodami a mezemi chyb. Při načítání používejte UTF-8 a středník. Desetinné řetězce načtěte jako text, jinak je tabulkový procesor zkrátí. ID končící na .0 je základ, .1 až .5 jsou jeho poruchy. Sloupce s databázovými nálezy se vztahují k uvedenému základu.
* `calibration/` obsahuje původní slepou kalibraci, oddělené programy, tabulky konvergence a rozhodnutí `gate.json`. Před použitím byly ověřeny oba výstupy a identifikace δ. Shoda 60 číslic je numerická, odhad chyby nekonečné limitní úlohy má předpoklady popsané u obou metod. Nové spuštění již pochopitelně neobnovuje informační slepotu autorů.
* `v2/spec/` obsahuje procedurální generátory, matematické definice a přesná pravidla. U F platí `spec.md` s pevnou krychlí. Původní návrh s obecnou normou zůstává jako `proposal.md`. Před výpočty F jsme sjednotili tvar s protokolem. Řetězce použité k inicializaci generátorů jsou identifikátory. Případná data v nich nedokládají čas generování.
* `v2/universality/` obsahuje předem dané protokoly, kontroly symetrie a dimenze, programy pro porovnání a všechna rozhodnutí. `v2/preregistration.sha256` a `v2/F.sha256` obsahují kontrolní součty příslušných vstupů a protokolů. Lze jimi zjistit změnu souboru. Nejde o nezávislé časové razítko.
* `v2/ledger/` eviduje 805 úplných návrhů včetně opakování. Podrobnosti jsou v místním README. Soubor `rejected.csv` zahrnuje 405 odmítnutých pravidel, 40 odložených po naplnění kvóty, čtyři neúplné tabulky a jeden odmítnutý los. `registry.json` obsahuje parametry všech přijatých pravidel.
* `v2/solve/` a `v2/check/` obsahují tři dvojice odděleně napsaných programů. Ověřovatelé dostali specifikace bez kódu či hodnot prvního řešitele. Obě strany sdílejí matematické zadání, u některých úloh i redukci uvedenou ve specifikaci a knihovnu Arb. Součástí je proto i samostatná kontrola matematické redukce. Pro každou metodu jsou v příslušném adresáři README, `values.json` a `convergence.csv`. U přesného ověření C stačí jediný řádek na pravidlo.
* `v2/data/` obsahuje čísla, seznam ztotožněných základů, `groups.json` a souhrn `stats.json`. U všech 360 hodnot se obě metody shodly po zaokrouhlení na 330 platných číslic. Požadováno bylo alespoň 50. U poruch se kontroluje současně shodný začátek i stejné zaokrouhlení na 30 platných číslic v obou metodách. Přesnost hlavních výpočtů činila 800 až 1 040 desetinných míst nebo šlo o přesnou aritmetiku. Chyba zápisu je omezena polovinou jednotky posledního uvedeného místa. Intervaly a zbytky řad jsou uvedeny u metod, delší interní řetězce mají diagnostický účel.
* `v2/filter/MEZE.md` uvádí rozsah 204 volání algdep a 170 884 mřížkových zadání pro 51 různých základních hodnot. U E a F jsou zahrnuty všechny polynomy celkového stupně do čtyř ve zkoumané proměnné a nejvýše dvou konstantách z báze do výšky 10⁶, s vynecháním identit platných pro každou hodnotu. Obecné součty přes různé bloky monomů zůstávají otevřené. V `exact.json` jsou i minimální polynomy všech 240 hodnot A až D.
* `v2/skeptic/rozbor.md` a `v2/skepticF/audit.md` obsahují odvození, námitky a zdroje. Krátká formule s trilogaritmem u E02 je numerická domněnka. Obecný převod E na speciální funkce ji nepotřebuje. `v2/extension/README.md` dokládá monotonii a asymptotiku F i chybu při malém kladném buzení. Tyto závěry vznikly po výběru. `recheck.py` v témže adresáři ověřuje i alternativní intenzity, krátké formule a falešnou stopu A07.

## Reprodukce

Z kořene rozbaleného archivu v čistém prostředí Pythonu 3.12 na Linuxu spusťte požadované příkazy. Pracujte na kopii, protože přepočet obnovuje příslušné tabulky. Ponechte zapnuté kontroly assert. Pro rychlou kontrolu stačí standardní knihovna a python-flint. Pro plný běh jsou verze v `requirements.txt`. K přesnému vytvoření PDF je potřeba systémové písmo DejaVu Sans, DejaVu Sans Mono, Noto Sans Bold a Noto Serif Display Bold v umístěních ze souboru `v2/report.py`.

```bash
python -m pip install -r requirements.txt
python v2/run.py --integrity
python v2/run.py --calibration --solvers
python v2/run.py --filters
python v2/run.py --oeis
python v2/run.py --pdf
```

První kontrola ověří manifest `SHA256SUMS`, přegeneruje evidenci, zkontroluje uložené výpočty a znovu provede eliminaci, kontroly konečného buzení a sestavení výsledků. Volba `--calibration --solvers` navíc zopakuje kalibraci, generování a všechny hlavní výpočty i oponentní skripty. Volba `--filters` přepočte mřížkové meze, algdep a lokální kalkulačky. Proměnná prostředí `NCPU` může omezit počet paralelních pracovních procesů filtru. Celý běh lze vyžádat najednou příkazem `python v2/run.py --integrity --full`.

Pouze volba `--oeis` nebo `--full` vyžaduje síť, pokud již není místní kopie `work/stripped.gz`. Výpis OEIS není přibalen. Změní-li se jeho kontrolní součet, nový výsledek se uloží do `work/` odděleně od archivovaného průzkumu. Rešerše publikací a posouzení důkazů jsou zdokumentované v textu, automatický skript je neopakuje.
