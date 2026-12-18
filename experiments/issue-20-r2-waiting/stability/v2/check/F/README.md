# Nezávislé ověření rodiny F

Vstupem jsou pouze `v2/spec/F/spec.md` a `v2/spec/F/spec.json`. Skript čte JSON. Příkaz z kořene projektu pro Python s balíčkem python-flint 0.9.0 je

```sh
export PYTHONPATH=$PWD/work/vendor
python -B v2/check/F/verify.py
```

Výpočet používá reálné intervaly Arb. Konečnou část řady určuje rekurence z integrace per partes, nekonečnou část celočíselné dělení mocninných řad a Hurwitzova zeta funkce. Není zapotřebí hledat kořeny mnohočlenů ani vyhodnocovat funkci digama.

## Ověření předpokladů a obou amplitud

Skript kontroluje identifikátory a dimenze všech 60 zadání, kladnost celých čísel a, k, b_k, l, sudost p > 2, rozsah 0 < sat ≤ 16 a odlišnost p, a a sat uvnitř každé šestice. Z nich plyne pro každou variantu s q = min(pk)

    H(r) = a r^d [1 + O(r^q)],
    r'/r = 1 + z + O(r^(pl)),     z = ||x||∞/r.

Druhý odhad je stejnoměrný pro z ∈ [0,1]. Rozdělení z je směsí mocninných rozdělení s distribučními funkcemi z^d a z^(d+pk), protože integrál každého homogenního členu přes menší krychli škáluje právě příslušnou mocninou. Celková váha vyšších mocnin je O(r^q) i po přidání t > 0. V měřítku r = (t/a)^(1/d) u tedy v každém pevném kroku dostáváme násobitel Y = 1 + Z, kde P(Z ≤ z) = z^d. Přepočtené čekací doby tτ mají v tomto měřítku limitní první a druhý podmíněný moment g(u) a 2g(u)^2 pro g(u) = 1/(1+u^d).

Pro kontrolu limitního přechodu lze ze stejných nezávislých rovnoměrných kvantilů sestrojit z_i ≥ Z_i. Před výstupem je r'/r ≥ 1 + Z_i/2, neboť sat/16 ≤ 1. Po výstupu jsou další časy nulové. Integrál druhého momentu přepočtené doby v kroku i, počínaje nulou, je nejvýše

    2 ∫g² · [E(1+Z/2)^(-1)]^i.

To plyne ze změny proměnné v integrálu po u součinem dolních mezí růstu. Pro dvojici kroků stačí geometrický průměr obou mezí podle Cauchyovy–Schwarzovy nerovnosti. Součet přes všechny dvojice konverguje a pro pevný pár dominuje v integrálu 2g². Tím lze přejít k limitě pod integrálem i pod součtem.

Označme b_s = E(Y^(-s)), B = b_1, L_s = b_s/(1−b_s). Integrace po u pro stejný krok dává J = ∫g² = (1−1/d) I, kde I = ∫g = π/[d sin(π/d)] podle Eulerova beta integrálu. Při vzdálenosti n ≥ 1 je podmíněný příspěvek po vydělení I roven

    (w^(d−1)−1)/(w^d−1) = Σ_{k≥0} ( w^(−dk−1) − w^(−dk−d) ),

kde w je součin n nezávislých Y. Každá závorka je nezáporná. Po středování a sečtení přes n vznikne řada T níže. Změna měřítka podle prvního kroku dvojice dodá faktor B^i, jehož součet je 1/(1−B). Faktor 2 pochází z exponenciálního druhého momentu u diagonály a z obou pořadí u různých kroků. Výpočet nejprve sestaví obě amplitudy pro konkrétní a, teprve poté vypočte podíl.

    T   = Σ_{k≥0} (L_{dk+1} − L_{dk+d})
    A_D = 2 a^(−1/d) J / (1−B)
    A_S = 2 a^(−1/d) (J + I T) / (1−B)
    R   = A_D / A_S

Mezi variantami stejné dimenze lze sdílet B, I, J a T. Každá z obou amplitud se při změně a násobí stejným faktorem.

## Konečná část pro 0 ≤ k < N

Definujme J(m,r) = ∫₀¹ z^(m−1) (1+z)^(−r) dz. Platí b_s = d J(d,s). Integrace per partes pro m,r > 1 a vyčíslení hraničních případů dávají

    J(m,r) = [(m−1) J(m−1,r−1) − 2^(1−r)] / (r−1)
    J(1,r) = [1−2^(1−r)] / (r−1)              pro r > 1
    J(m,1) = 1/(m−1) − J(m−1,1)                 pro m > 1
    J(1,1) = log 2.

Příspěvkem páru momentů b a c je přímo (b−c)/[(1−b)(1−c)]. Skript kontroluje 0 < c < b < 1.

## Zbytek pro k ≥ N

Pro s = dk + j, j ∈ {1,d}, prodlužme integrál momentu do nekonečna. Beta integrál dává h_s = d! / ∏_{i=1}^d (s−i). Chyba prodloužení je omezena náhradou z^(d−1) výrazem (1+z)^(d−1) na z ≥ 1.

    0 ≤ h_s − b_s ≤ d 2^(d−s)/(s−d).

Pro N ≥ 4 a d ≥ 2 platí h_s ≤ [d/(s−d)]^d ≤ 1/2. Derivace x/(1−x) je na [0,1/2] nejvýše 4. Součet chyb obou posloupností je tedy nejvýše

    E_z = 8d 2^(d−dN−1) / [(dN+1−d)(1−2^(−d))].

Položme x = 1/(dk). Rozvoj zlomku pro prodloužený moment má tvar

    h_s/(1−h_s) = d! x^d / [∏_{i=1}^d (1+(j−i)x) − d! x^d]
                = Σ_{m≥d} C_{j,m} x^m.

Jmenovatel má konstantní člen 1, proto lze koeficienty určit přesně nad celými čísly. Na komplexním disku |x| ≤ 1/(2d) má součin absolutní hodnotu alespoň 2^(−d). Čitatel má absolutní hodnotu nejvýše 2^(−d) d!/d^d ≤ 2^(−d−1). Zlomek je tedy na disku holomorfní s absolutní hodnotou nejvýše 1. Cauchyův odhad dává |C_{j,m}| ≤ (2d)^m. K součtu pro k < N proto připočteme

    Σ_{m=d}^M (C_{1,m} − C_{d,m}) ζ(m,N) / d^m.

Následující členy pro jedno k jsou v absolutní hodnotě nejvýše 2(2/k)^(M+1)/(1−2/N). Součet přes k ≥ N odhadneme prvním členem a integrálem od N do nekonečna. Celková chyba uříznutí rozvoje je nejvýše

    E_M = 2 (2/N)^(M+1) (1+N/M) / (1−2/N).

K výsledku pro T přidáme symetrický interval s poloměrem alespoň E_z + E_M. Zaokrouhlení včetně vyčíslení ζ(m,N) již zahrnuje samotná intervalová aritmetika.

## Kontroly a výstupy

Tabulka uvádí přísné horní meze pro všech 60 variant. Poloměry patří interním intervalům před převodem na text. Každá mocnina deseti byla ověřena přímým porovnáním.

| Pracovní desetinná místa | N | M | E_z | E_M | Poloměr A_D | Poloměr A_S | Poloměr R |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 820 | 608 | 157 | 1e-367 | 1e-391 | 1e-818 | 1e-366 | 1e-368 |
| 860 | 1024 | 230 | 1e-618 | 1e-624 | 1e-858 | 1e-617 | 1e-618 |
| 920 | 1536 | 316 | 1e-926 | 1e-913 | 1e-918 | 1e-912 | 1e-914 |

Pro každý interval program zkontroluje, že po přepočtu na jednotky poslední tištěné číslice je vzdálenost celého intervalu od zvoleného celého čísla ostře menší než 1/2. Tím ověřuje zaokrouhlení na 330 platných číslic včetně koncových nul. Pro každou trojici se kontroluje i překryv intervalů sousedních běhů a shoda zaokrouhlených hodnot všech běhů.

- `values.json` obsahuje 60 poměrů podle úplných identifikátorů.
- `amplitudes.csv` uvádí obě amplitudy a jejich poměr z nejjemnějšího běhu. Sloupce `min_pk` a `pl` uvádějí kladné řády obou lokálních korekcí.
- `convergence.csv` obsahuje 180 řádků. Sloupce `err_z_lt` a `err_series_lt` omezují E_z a E_M. Sloupec `rad_T_arith_lt` omezuje poloměr T před přidáním analytických mezí. Další tři sloupce s koncovkou `_lt` omezují výsledné poloměry se zahrnutím obou chyb. Uložené desetinné řetězce mají vlastní chybu menší než polovina jednotky na posledním vytištěném místě.

## Doplňkové kontroly

Hladká počáteční hustota ρ na [0,1] s ρ(0) > 0 se po substituci projeví faktorem ρ((t/a)^(1/d)u). Je omezená a bodově konverguje k ρ(0). Dosavadní majorantu stačí vynásobit maximem hustoty. Obě amplitudy se tedy násobí ρ(0) a poměr se zachová.

Při polovičním posunu lze použít stejná Z. Každý součin w pro n ≥ 1 pak téměř jistě přísně klesne. Funkce g je na kladné poloose přísně klesající, proto každý smíšený integrál ∫g(u)g(wu)du přísně vzroste. Po odečtení společného vlivu faktoru 1/(1−B) se tak R přísně sníží. Tato změna nepatří do 60 tabulkových řádků.
