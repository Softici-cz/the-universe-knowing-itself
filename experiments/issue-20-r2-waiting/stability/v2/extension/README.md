# Konečné buzení a chování při růstu dimenze

Tyto důsledky byly odvozeny až po uzavření výběru a nejsou součástí výběru podle shody. Jejich programem je `python v2/extension/finite.py`, s přesností 850 desetinných míst v Arb.

## F při konečném kladném buzení

Tento odhad překlene rozdíl mezi původními 60 pravidly a matematickou limitou. Jde o konzervativní horní mez chyby. Nedokládá nutnost tak malého buzení ani praktické rozlišení v laboratoři.

Označme λ=(t/a)^(1/d), u=r/λ, čekání škálujme násobením t. Integrujeme přes du, takže oba momenty nesou stejný vyjmutý faktor λ/t². Skutečné časy po výstupu a pro u>1/λ nahrazujeme nulou. Limitní model počítáme na celém u>0 bez nulování a bez zastavení. Jeho funkce podmíněného středního času je g(u)=1/(1+u^d).

Fixujme N, M>1, 0<η<1 s λM2^N≤η. Omezme nejdříve pozornost na u≤M a prvních N čekání. Do této doby v předlimitním modelu nelze dosáhnout poloměru 1. Při r≤η položme

    δ = Σ b_k η^(pk) / [a(1+pk)],   ε = c η^(pℓ),   dNε < 1.

Na každém kroku je v zákoně relativního poloměru souhrnná váha všech neuniformních složek nejvýše δ. Obě dráhy lze spřáhnout stejným náhodným číslem pro uniformní složku. S pravděpodobností alespoň 1−Nδ není potřeba ani jednou použít vyšší složku. Na této události je skutečný škálovaný poloměr v poměru k limitnímu mezi (1−ε)^N a 1. Každý poměr zvětšení se totiž nejvýše zmenší faktorem 1−ε. Zároveň je H(r)/(ar^d) mezi 1 a 1+δ.

Poměr skutečné a limitní škálované rychlosti proto leží mezi 1−dNε a 1+δ. Jelikož g≤1, jsou rozdíly příslušných podmíněných středních čekání nejvýše δ+dNε/(1−dNε). Podmíněné druhé momenty vzniknou násobením dvojice těchto středních hodnot a u diagonály ještě faktorem dva. Při selhání spřažení leží takové momenty vždy v [0,2]. Integrací a součtem přes nejvýše N² dvojic dostaneme pro chybu každého součtu na tomto oboru mez

    B₁ = 2MN² [2(δ+dNε/(1−dNε)) + Nδ].

Pro u>M a první N stupňů je souhrnná mez pro obě verze dohromady

    B₂ = 4N² M^(1−2d)/(2d−1),

protože každá dvojice je ohraničena 2g(u)² a g(u)≤u^(−d). Pro zbytek s alespoň jedním indexem od N výše je podle majoranty ve specifikaci F podstatný faktor E(1+Z/2)^(−1)≤0,85. Platí totiž P(Z≥1/2)≥3/4. Jeho odmocnina je menší než z=0,93. Dále ∫g²≤1+1/(2d−1)≤4/3. Použitím Cauchyovy–Schwarzovy nerovnosti, sečtením dvou geometrických pásů a zahrnutím obou modelů vyjde

    B₃ = (32/3) z^N / (1−z)².

Limitní jmenovatel je alespoň 2∫₀¹g²≥1/2. Skutečný poměr patří do [0,1], takže rozdíl poměrů nepřesáhne 4(B₁+B₂+B₃). Tuto mez uplatňuje skript po jednotlivých pravidlech včetně příslušných b_k, p, a, c a ℓ.

| N | M | η | Podmínka na t | Mez chyby poměru pro všech 60 pravidel |
|---:|---:|---:|---:|---:|
| 1 600 | 10¹⁷ | 10⁻²⁴ | 0 < t ≤ 10^(−530d) | < 10⁻⁴³ |
| 16 000 | 10¹²³ | 10⁻¹³⁰ | 0 < t ≤ 10^(−5100d) | < 10⁻³⁵⁹ |

Skript navíc zkontroluje, že intervaly se započtenou chybou 330místného zápisu nepřekračují ani hranici prefixu ani hranici zaokrouhlení na 30 a 300 platných číslic. Všechny poměry leží mezi 0,1 a 1. Stupně desítky v CSV se vztahují k horním mezím zaokrouhleným směrem ven. Plný důkaz pro limitu nepotřebuje žádnou zvolenou nenulovou hodnotu t.

## Závislost na dimenzi ve F

Pro W_n součin n nezávislých Y=1+U^(1/d) platí

    1/R_d = 1 + Σ_{n≥1} E K_d(W_n),
    K_d(w) = [d/(d−1)] (w^(d−1)−1)/(w^d−1).

Jádro přísně klesá v d i ve w>1. Pro první tvrzení je stačí zapsat jako A(d−1)/A(d) pro A(s)=∫₀^(log w) exp(sv)dv, což je přísně logaritmicky konvexní funkce. Pro druhé stačí původní překryv dvou funkcí g ve specifikaci F. Při stejných losech U součin W_n přísně roste s d. Proto R_d přísně roste. Jednotlivé překryvy jdou k 2^(−n) a součet pro d=2 je sčitatelná majoranta. Dostáváme R_d ↑ 1/2.

Navíc lze určit rychlost konvergence. Pro T=Σ_{k≥0}(L_{dk+1}−L_{dk+d}) z definice F platí L₁−L_d≤T≤L₁ podle monotónnosti L_s. Protože 1+u≥2√u, máme b_d≤2^(1−d) a oba konce se liší o O(2^(−d)). Pro X=−log U a hladkou funkci h(v)=1/(1+exp(−v)) vychází b₁=E h(X/d). Její třetí derivace je omezená na celé nezáporné poloose, h(0)=1/2, h′(0)=1/4 a h″(0)=0. Spolu s EX=1 a EX³=6 to dává

    b₁ = 1/2 + 1/(4d) + O(d^−3),
    L₁ = 1 + 1/d + 1/(2d²) + O(d^−3).

Dosazením do R_d=(1−1/d)/(1−1/d+T) tedy platí

    R_d = 1/2 − 1/(2d) − 1/(8d²) + O(d^−3).

Tabulka `dimension_F.csv` používá pro d=2 až 11 nezávisle ověřené hodnoty a pro větší d interval daný oběma výše uvedenými mezemi pro T. Pro b₁ se užije d∫₀¹u^(d−1)/(1+u)du = (d/2)[ψ((d+1)/2)−ψ(d/2)] z geometrické řady. Poslední sloupec d²[1/2−1/(2d)−R_d] konverguje k 1/8. Tvrzení se týká předem dané geometrie a pravděpodobnostního zákona. Nezjišťovali jsme prioritu samostatné asymptotické věty.
