# Kolik objemu stojí změna délky bloku

[Výzkumná poznámka 27](../../../research/27-block-order.md) · [České PDF](../../../research/block-order-cs.pdf) · 18. prosince 2026 · [issue 17](https://github.com/Softici-cz/the-universe-knowing-itself/issues/17). [Odvození a meze](studie.md) · [Křivka v 1 001 bodech](curve.csv) · [Výsledky](results.txt).

Pro svazky s exponenty 1 a 2 lze z počtu přechodů mezi různými délkami omezit objem dvěma ostrými konstantami. Obojí platí pro libovolnou sudou délku slova. V limitě nezávislého losování má objem na křížení jediné minimum. Dva postupy se shodují v numerickém odhadu na 26 desetinných místech. Zaručená přesnost v polovině je 11 desetinných míst po zaokrouhlení.

![Křivka a okolí minima](curve.svg)

## Rychlá kontrola

Příkazy spouštějte z této složky. Pro krátký důkaz stačí standardní Python 3.12. Kontroly používají `assert`, ponechte je zapnuté.

```sh
python3 check_constants.py
python3 short.py
python3 predict.py 11211222
python3 check_curve.py 0.5
```

- `check_constants.py` ověří pomocné nerovnosti pro goniometrické funkce, řady a rezervu v grafu.
- `short.py` prochází všech 4 096 hran a ověřuje oba potenciály v celých číslech. Tabulka `rule4.txt` má 512 hodnot v jednotkách 2⁻⁴². Pro přesné vzory se přepíší jen vyjmenované pozice podle oddílu 3. Úspěšný výstup obsahuje 20 a 13 kol relaxace a oba odhady ceny přechodu.
- `predict.py` vrátí interval pro dvojnásobek objemu svazku dělený součtem délek. Používá cyklické slovo sudé délky. Pro dlouhé slovo je vstupem i standardní vstup. První interval používá jen počty. Druhý jej protíná s odhadem z lokálních úhlů. Krajní hodnoty zaokrouhluje ven.
- `check_curve.py` ověřuje ze souhrnů v `bounds.txt` konvexitu, intervaly obou kořenů, hodnotu minima a případně meze pro zadané p. Tímto krokem se nepřepočítávají výchozí lokální součty. Dělá to úplný běh níže.

## Úplná celočíselná kontrola

Na Linuxu s GNU Make, G++ v režimu GNU++20 a OpenMP použijte `make full`. Ověřeno na x86-64, Python 3.12.16, GCC 14. Vhodné jsou 4 GB volné paměti a 0,6 GB volného místa. Počet vláken lze omezit proměnnou `OMP_NUM_THREADS`.

1. `refine.cpp` na základě průměrných gradientů navrhne tabulku o poloměru 12. Číselná přesnost návrhu není předpokladem důkazu. Velká dočasná tabulka se generuje ze zdrojů.
2. `coefficients.py` vytvoří racionálně ověřené koeficienty. `certificate.cpp` zkontroluje meze úhlů, normu gradientu a všechny lokální součty přes 268 435 456 oken. Volba `-ftrapv` hlídá přetečení při podepsaných aritmetických operacích. Kód vyžaduje aritmetický posun doprava pro záporná celá čísla.
3. V `bounds.txt` je na řádku pro j dvojek počet oken, počet vrstev, součet objemů v jednotkách 2⁻⁶⁰ a horní součet čtverců gradientů v jednotkách 2⁻¹²⁰. Skript pro objem připočítá chybu 60 000 jednotek na vrstvu v obou směrech.
4. `check_curve.py` vyhodnotí právě znovu spočtené součty i při odchylce posledních bitů tabulky mezi platformami. Všechny rozhodovací nerovnosti po návrhu tabulky používají celá čísla nebo přesné zlomky. Referenční SHA-256 pro `rule12.tmp` je `37cc562bbd6c411565cc9dbf41108f586e7f44815944ea6a0fd5deeb36503f4a`.

## Nezávislé numerické kontroly

Kromě GCC s libquadmath vyžadují mpmath 1.3.0. Kompletní sadu spustí `make numeric`. Pro rychlou kontrolu stačí příkazy níže.

```sh
make small
python3 numeric.py
python3 inverse.py
```

- `make small` řeší samostatně osm malých slov se zvýšenou přesností v mpmath. Kontroluje i polohu přímého numerického výsledku všech 4 096 slov délky 12 v předpovězených intervalech. Viz `small.txt`.
- `volumes.cpp` maximalizuje úhlový funkcionál Newtonovou metodou. Polohy počítá v double, objem v přesnosti binary128. V režimu `cycle` sdružuje rotace a obrácení. Soubor `cycles.txt` má pro každou délku a počet dvojek součet objemů se všemi násobnostmi. Pro liché délky platí konvence z oddílu 8.
- `numeric.py` provádí Wynnův algoritmus na uložených součtech, hledá oba body a generuje `curve.csv` s odhadem a kontrolovanými mezemi. Na všech 1 001 bodech kontroluje polohu odhadu v intervalu. Při `make numeric` použije nově spočítané součty. Volitelný `plot.py` vyžaduje NumPy a Matplotlib.
- `insertion.py` sestaví otevřené řetězce bez použití výsledků pro periodická slova. `pencil.cpp` používá úplnou pivotaci. Kontrolní běh je v `insertion.txt`. Rozdílné extrapolace sdílejí numerické jádro pro výpočet objemu. Shoda za mezemi certifikátu nedokazuje další číslice.
- `inverse.py` opakuje omezené PSLQ s tolerancí 10⁻²¹ a mezí pro koeficienty 500. Ověří také odchylku posledního výrazu RIES. Výsledky pro kandidáta jsou negativní, u kontroly s dvojnásobkem Catalanovy konstanty se vztah obnoví.

## Inverzní hledání

[Přímý dotaz na OEIS](https://oeis.org/search?q=1%2C8%2C5%2C7%2C7%2C8%2C3%2C1%2C7%2C5%2C6%2C6%2C8%2C9%2C4%2C6%2C6%2C1%2C4%2C0%2C9%2C2) pro 22 číslic neměl dne 18. prosince 2026 shodu. Pro RIES byl použit [zdrojový soubor](https://github.com/clsn/ries/blob/master/ries.c) s identifikátorem Git blob `b49c86ac4cb80c8471acf0c426531fbdeac84479`. Cizí zdrojový kód zde nešíříme. Příkazy po získání příslušného souboru jsou

```sh
git hash-object ries.c
gcc -O3 -DRIES_WANT_LDBL -o ries ries.c -lm
./ries -l5 1.85778317566894661409216933469
```

RIES zobrazil cíl 1,85778317566894661. Na tomto stroji zkoušel podle závěrečné statistiky 21 512 381 526 174 rovnic. Poslední odchylka byla přibližně +9,4584 × 10⁻¹⁴. Nejde o hledání ve všech výrazech s 26místnou přesností. Výsledek RIES není vyloučen samotným intervalem z důkazu.

## Sazba poznámky

Příkaz `make paper` vytvoří oba grafy a z obou zdrojových textů sestaví české i anglické PDF. Používá NumPy, Matplotlib, Pandoc, XeLaTeX a písma Noto Sans, Noto Serif a DejaVu Sans Mono. Spouštějte ho z této složky v úplné kopii repozitáře.
