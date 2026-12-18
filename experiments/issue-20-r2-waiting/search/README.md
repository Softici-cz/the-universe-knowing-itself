# Hledání nové matematické konstanty

**Výsledek dvou kol ze 16. prosince 2026 je záporný.** Všech 120 vybraných definic dalo různé hodnoty. U každé jednotlivé definice se dvě samostatné implementace shodly po zaokrouhlení na 340 platných číslic. Zvolený počet kol byl dvě, protože zadání neurčilo N.

Pro větší konečnou množinu 11 974 196 sad parametrů včetně různých označení téhož systému platí silnější výsledek. Každá trojice z různých rodin má rozpětí větší než 2,36 × 10⁻¹⁰. Důkaz používá společné meze celých tříd a individuální intervaly tam, kde se třídy překrývají. Pro F2 stačí, že tvoří jen jednu z dvanácti rodin. Není třeba dopočítat všech jejích 11 868 192 hodnot. Důkaz nestanoví obecnou mez pro trojice uvnitř jedné rodiny, pro jiné rozsahy parametrů ani pro jiné definice.

## Jak číst výsledky

- Přehled se nachází v `output/pdf/Hledani_konstanty.pdf`. Úplný registr `Registr_struktur.csv` má 234 řádků dat. Z nich bylo 108 při generování odmítnuto, šest zůstalo po naplnění kvóty D2 a 120 prošlo výpočtem. Důvod je uveden u každého řádku.
- CSV používá středník a UTF-8 s BOM. Desetinné hodnoty a parametry importujte jako **text**, jinak může tabulkový procesor ztratit přesnost. Původní čísla jsou vždy uložena jako řetězce i v JSON.
- ID tvoří písmeno oblasti, číslo kola a dvouciferné pořadí. Například C207 znamená sedmý vybraný systém C2. V souboru `analysis/results.json` najdete u daného ID hodnotu, meze chyb, nejbližší hodnotu z jiné rodiny, oponentní test a výsledek klasifikace.
- Vstupem výpočtů jsou pouze definice a vybrané sady parametrů v `specifications/<rodina>/spec.json`. Text `spec.md` obsahuje matematický popis. Program `generate.py` reprodukuje losování, vstupní testy a výběr. Použili jsme dvanáct šablon. Procedurálně se vybíraly konkrétní předpisy, tabulky, váhy a parametry v jejich mezích. Deset variant jedné šablony se pro univerzalitu počítá jako jediná rodina.
- Archivář v `ledger/` kontroluje historii losování, duplicity, normalizace a otisky. Při generování nebyl rozpoznán žádný konkrétní dříve pojmenovaný systém. Po výpočtu oponentura identifikovala známé typy integrálů a řad. Z absence rozpoznání neplyne původnost.
- U každého výpočtu jsou tři úrovně aproximace v `research/<řešič>/convergence.csv`. U posledního řádku pro dané ID se sloupec `printed_error_upper` vztahuje k absolutní chybě zapsaných 340 platných číslic v `values.json`. Rozlišení, pracovní přesnost a analytický zbytek popisuje README u konkrétního programu. U ukázek na 30 platných číslic se do chyby registru připočítává i nové zaokrouhlení.
- Oddělené programy pracovaly ze stejné specifikace a bez vzájemného předání hodnot či kódu. Obě metody mohou sdílet matematické předpoklady i knihovnu Arb. Odlišné realizace a kontrolu významu definic proto doplňuje samostatná oponentura. Změny pravidel, další odhady a rozpoznané vztahy jsou v `skeptic/r1/audit.md` a `skeptic/r2/audit.md`.
- Ve F2 původní doplňková kontrola zaměnila pravděpodobnosti pokračování a zastavení. Správné pravidlo pokračuje při losu 1 s pravděpodobností 1/b. Po opravě se změnilo devět kontrolních řádků, oba hlavní výpočty zůstaly stejné. Všech 120 aktuálních kontrolních intervalů obsahuje hodnotu příslušného řešiče.

## Mapa prohledaného prostoru

| Rodina | Co určuje číslo | První výpočet | Druhý výpočet |
|---|---|---|---|
| A1 | Hodnota celé funkce s vnořeným škálováním | Koeficienty řady | Vnořená substituce |
| B1 | Buzení pro omezenou dráhu | Dopředná střelba | Zpětný výpočet přes inverze kubik |
| C1 | Růst počtu binárních slov | Newtonova metoda | Ohraničení pólu změnou znaménka |
| D1 | Největší vlastní číslo nekonečné matice | Mocniny matice | Charakteristický polynom |
| E1 | Konečný rozdíl dvou hmotností | Sledování obou hmotností | Rekurze rozdílu a rezervy |
| F1 | Plocha pod algebraickou křivkou | Taylorovy řady na částech intervalu | Komplexní intervalová kvadratura |
| A2 | Pravděpodobnost větší levé větve | Součet podle velikosti | Polynomy podle výšky |
| B2 | Práh přežití populace | Dopředné matice | Zpětný rozklad po věkových třídách |
| C2 | Podíl listů pevných při každé symetrii | Momenty pravděpodobností tříd | Polynomy velikostí stabilizátoru |
| D2 | Pravděpodobnost průchodu danou hranou | Řetězový zlomek a reziduum | Derivace determinantu |
| E2 | Limitní podíl značek v katalogu | Kořen součtové rovnice | Dopředné počítání podílů |
| F2 | Pravděpodobnost průchodu měnícím se otvorem | Úhly po krocích | Liché mocniny směrnic |

První kolo ukázalo slabý překryv rozsahů. Ve druhém jsme proto volili definice s přirozenými podíly a pravděpodobnostmi. Škály jednotlivých výsledků jsme poté nepřizpůsobovali. Kandidáty jsme posuzovali podle všech dvanácti rodin a znovu podle šesti širších oblastí. V obou děleních se hledaly shody bez požadavku na předem známou souvislost systémů.

## Kalibrace a meze výroků

1. Zadání v `calibration/spec.md` neobsahuje cílovou hodnotu. Nezávislé programy v podadresářích `first` a `second` vyčíslily rozšiřující vlastní číslo téhož renormalizačního operátoru odlišnými aproximacemi. Až po zápisu obou čísel je identifikační filtr porovnal se 17 položkami. Výsledek `gate.json` zaznamenává shodu na 60 platných číslic a jednoznačnou identifikaci δ před zahájením obou kol. Přímé iterace ve třech kalibračních rodinách ověřují trend. Přechod od konečných aproximací k nekonečnému operátoru má podmíněný odhad chyby. Zopakování přiložených skriptů ověřuje výpočet, slepotu původního zadání nelze z výsledných souborů zpětně dokázat.
2. Celý rozsah mřížkových testů je v `analysis/MEZE.md`. Pro c, ln(c), exp(c) a c² byly použity PARI algdep do stupně 30 a LLL s výškou 10⁶ při 760 desetinných místech. Vedle jednorozměrných mocnin byly testovány dvojice s každou ze známých konstant do celkového stupně 4, lineární kombinace báze a 773 bloků smíšených monomů. **Obecné kombinace monomů z různých bloků nejsou vyloučeny.** Závěry o δ a α jsou podmíněny správností přiložených referenčních tabulek.
3. Pro kontrolu databází se prohledal výpis OEIS ze 16. prosince 2026 a dvě lokální inverzní kalkulačky. Rozsah výpisu, licence, přesnost a postup ověření návrhů jsou v `analysis/MEZE.md`. Krátké aproximace A102 a B106 byly vyvráceny. U E202, E205 a E206 jsou vztahy pro c a c² pravé. Oddělená argumentace v oponentuře dává transcendenci deseti hodnot F1 a hodnot E203, E208 a E209. Zbývajících 104 hodnot tímto způsobem klasifikováno nebylo.
4. Výčet všech přímých porovnání shrnuje `universality/all_rounds.md`. Pro širší meze čtěte postupně `universality/README.md`, `universality/SECOND.md` a nezávislou kontrolu osmi překrývajících se rodin v `universality/audit/box_gaps.md`. Příloha C′ má vlastní rozsah a do součtu dvanácti rodin se nepřičítá.

## Spuštění

Referenční prostředí bylo CPython 3.12.16 na Linuxu, FLINT 3.6.0 a PARI 2.15.4 prostřednictvím balíku cypari. Verze balíků jsou uvedeny v `requirements.txt`. Python spouštějte se zapnutými příkazy assert, bez příznaku `-O`. Pracujte v rozbalené kopii. Opakované výpočty přepisují jejich vlastní výstupy.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python reproduce.py --integrity
```

Poslední příkaz nejprve porovná rozbalené soubory s `SHA256SUMS`. Poté bez síťového přístupu provede rychlou kontrolu uložených dat, odpovědí filtru, tabulek mezí a přímých porovnání a znovu sestaví registr. Pro tuto rychlou kontrolu postačují knihovny python-flint a SymPy. Kontrolní součty vždy porovnávejte s čerstvě rozbalenou verzí.

| Příkaz | Co se přepočte před závěrečnou kontrolou |
|---|---|
| `python reproduce.py` | Rychlá kontrola bez kontroly otisků |
| `python reproduce.py --calibration --solvers` | Oba kalibrační programy, přímé dráhy, generování, dva výpočty každé hodnoty, archivář a oponentura |
| `python reproduce.py --filters` | Pozitivní kontroly, PARI, LLL a obě inverzní kalkulačky |
| `python reproduce.py --domains` | Rozšířené domény a nezávislé přepočítání osmi rodin |
| `python reproduce.py --oeis` | Lokální průchod souborem `work/stripped.gz`. Pokud chybí, stáhne se aktuální vydání z OEIS. |
| `python reproduce.py --pdf` | Vygenerování zprávy. Vyžaduje písma DejaVu Sans, DejaVu Sans Mono, Noto Sans a Noto Serif Display na cestách v `analysis/report.py`. |
| `python reproduce.py --full` | Všechny výše uvedené výpočty včetně OEIS a zprávy |

Přepínače se dají kombinovat. Počet pracovních procesů pro mřížkové testy a inverzní kalkulačky upravíte nastavením proměnné prostředí `NCPU`. Programy nezávislých řešitelů lze spustit i jednotlivě podle jejich vlastních návodů.

Výpis databáze OEIS ani knihovny třetích stran nejsou v balíku obsaženy. SHA-256 použitého výpisu je v `analysis/oeis1.json`. Liší-li se otisk, nové výsledky se zapíší do `work/oeis_*.json` odděleně od původní studie. Novější výpis může obsahovat jiné posloupnosti. Zpráva referuje o původním výpisu a původním běhu.
