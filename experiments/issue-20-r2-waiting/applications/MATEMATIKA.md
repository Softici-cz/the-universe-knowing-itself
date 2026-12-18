# Proč lze z dílčích časů odhadnout čekání

## Dvě různé úrovně pozorování

Úloha obsahuje po sobě jdoucí úseky s délkami τᵢ. Její doba obsluhy je T = Στᵢ. Označme M = E T, D = E Στᵢ² a S = E T². V kontrolách příchodem v náhodném okamžiku během práce jsou střední doby do příštího kroku a do dokončení právě obsluhované úlohy

    w = D/(2M),     v = S/(2M).

Plocha pod zbývající dobou v úseku délky τ je τ²/2. Proto fungují stejné vzorce se součty přes úplný záznam, při rovnoměrném výběru okamžiku z doby práce. Nečinnost se vynechává. Není zapotřebí nezávislost dílčích časů. Pro převod na populační průměry stačí například nezávislé identicky rozdělené cykly s konečným druhým momentem a M > 0. Jde o výpočet přes zbytkovou dobu [1].

Poměr R = w/v je také pravděpodobnost, že dva náhodné okamžiky téže úlohy připadnou na jeden krok, pokud úlohu vybíráme s vahou T². Průměr poměrů po úlohách má jiný význam.

Pro stabilní frontu typu M/G/1 s obsluhou v pořadí příchodu, nezávislou na Poissonových příchodech s intenzitou λ, platí [2]

    ρ = λ M < 1,      E Wq = λ S / (2(1−ρ)) = [ρ/(1−ρ)] v.

Z toho plyne praktický odhad

    E Wq ≈ [ρ/(1−ρ)] w / R₂.

Zahrnuje všechny příchozí včetně těch, kteří na obsluhu nečekají. Nezahrnuje vlastní obsluhu příchozího. Využití ρ považujeme za známé, časy jsou měřeny v konzistentních jednotkách. Chybu při nejistém využití jsme v testu přesnosti nezahrnuli. Těsně před saturací ji faktor ρ/(1−ρ) může silně zvětšit. U priorit, více serverů, závislých obsluh, přerušování či nenáhodných příchodů nemusí použitý vzorec platit.

Zbytková doba a vzorec pro frontu jsou známé. Vlastní částí této studie je dosazení čísla R₂ pro pravidla F01, kvantifikace konečné odchylky, ztrát záznamů a experimentální testy. Neuplatňujeme nárok na prioritu těchto aplikací.

## Referenční homogenní model

Čtverec začíná s poloměrem vybraným rovnoměrně na (0,1). Dostává podněty v intenzitě β+ar² při poloměru r. Místo podnětu je rovnoměrné na čtverci. K poloměru se přičte vzdálenost podnětu od středu v maximové normě. Nový poloměr je tedy rY pro Y = 1+√U a rovnoměrné U na (0,1). Po prvním dosažení nebo překročení poloměru jedna úloha končí. Všechny podmíněné doby jsou exponenciální. Každý krok je čerstvý los. Tato varianta má stejné limitní chování jako původní šestice F01. V souboru reference/spec.md se β značí t. Přesná konečná formule níže platí pro homogenní verzi, zatímco u šesti nehomogenních pravidel zůstává stejná limita.

Položme W₀=1, Wₙ=Y₁⋯Yₙ, B=E(1/Y)=2(1−ln 2), C=1/(1−B), L=√(a/β), g(u)=1/(1+u²). Po integraci přes počáteční poloměr má obsazení před i-tým skokem na (0,1) hustotu Bⁱ pro i počítané od nuly. Podmíněně při daném Wᵢ je totiž r = r₀Wᵢ a pro r<1 ještě určitě nenastal výstup. Záměna proměnné přinese faktor 1/Wᵢ. Součet hustot je C. Dostaneme E N = C pro počet kroků a

    M = C arctan(L) / (βL).

Nezávisle ztratíme každou vnitřní hranici mezi kroky s pravděpodobností p. Hranice mezi úlohami jsou vždy zaznamenány. Při sloučení úseků přibudou smíšené členy dvojnásobku součinu časů. Dva kroky vzdálené n hranic přispějí společně s pravděpodobností pⁿ. V průměru přes exponenciální čekání má čtverec jednoho času dvojnásobek čtverce jeho střední hodnoty. U různých kroků vstupuje po podmínění na prostorovou dráhu součin středních hodnot. Pro Dₚ počítané po sloučení dostáváme

    Qₚ(L) = ∫₀ᴸ g(u)² du + Σₙ≥₁ pⁿ E ∫₀^(L/Wₙ) g(u) g(Wₙu) du,
    Dₚ = 2 C Qₚ(L) / (β²L),       S = D₁,        D = D₀,
    R(p,L) = Qₚ(L) / Q₁(L),        v = Q₁(L) / (β arctan L).

V posledním kroku p=1 všechna vnitřní dělení zmizí. Pro p=0 je přesně Q₀(L) = (arctan L + L/(1+L²))/2. Z předchozích rovnic vyplývá také w ~ 1/(2β), v ~ 1/(2βR₂) a při známém modelu lze z pouhých celkových délek odhadnout β ≈ ΣT/(R₂ ΣT²). Při β/a = 0,0001 měla poslední metoda u 600 dávek po 100 000 obsluhách šesti původních pravidel průměrnou absolutní relativní chybu 3,95 %. Pouhá změna přípravy či mechanismu může tento odhad znehodnotit. Máte-li přímo w, jeho převod na β samotné R₂ nepotřebuje.

## Analytická kontrola konečné intenzity

Na celé kladné poloose je integrál g(u)g(zu) roven π/[2(1+z)] pro z≥1. Protažení horní meze do nekonečna v členu n má chybu nejvýše

    min(E Wₙ/(3L³), E(1/Wₙ)/L) = min((5/3)ⁿ/(3L³), Bⁿ/L).

První mez vzniká integrací 1/(Wₙ²u⁴), druhá integrací 1/(Wₙ²u²), vždy od L/Wₙ. Toto zahrnuje i n=0. Vybereme první N s (5/3)ᴺ/(3L³) ≥ Bᴺ/L a sečteme geometrické řady

    εₚ = Σ_{0≤n<N} (5p/3)ⁿ/(3L³) + (pB)ᴺ/[L(1−pB)].

Pak Qₚ(∞)−εₚ ≤ Qₚ(L) ≤ Qₚ(∞). U p=0 používáme přímo Q₀(L). Dolní a horní mez dělíme příslušnou opačnou mezí jmenovatele. Pro L=100 dostáváme

    0,29939190128942 ≤ R(0,100) ≤ 0,29942131742674.

Kdyby bylo přesně známo w, chyba použití R₂ místo skutečného poměru ve výpočtu fronty by byla relativně menší než 0,01 %. Vzorkovací chyby w a nejistota modelu jsou samostatné otázky. Při β=5 za sekundu a využití 75 % vychází odhad skutečného očekávání v intervalu mezi 1,00835 a 1,00846 sekundy. Proto při experimentu nepoužíváme jako cílovou hodnotu samotnou asymptotiku s R₂.

## Výpočet R₂ a křivky při výpadcích

Pro bₛ=E Y^(−s) a Fₚ(b)=pb/(1−pb) lze seskupit geometrickou řadu pro 1/(1+Wₙ) do nezáporných dvojic. Po záměně součtů dostaneme

    H(p) = 1 + 2 Σₖ≥₀ [ Fₚ(b₂ₖ₊₁) − Fₚ(b₂ₖ₊₂) ],
    Qₚ(∞) = π H(p) / 4,
    R₂ = 1/H(1),             R(p,∞) = H(p)/H(1).

H je přísně rostoucí, což je vidět přímo z kladných překryvů v Qₚ. Při ztrátách se používá R(p,∞) jen za předpokladu známého p a nezávislého výpadku každé vnitřní hranice. Diagnostikovat z poměru sám důvod změny nelze.

Program theory.py integruje bₛ = 2∫₁²(y−1)y^(−s)dy pro prvních K dvojic. Za touto mezí nahradí horní mez integrálu nekonečnem, takže b*ₛ=2/[(s−1)(s−2)]. Rozdíl je nejvýše 2^(3−s)/(s−2). Derivace Fₚ je v tomto ocasu menší než 4. Pro m=2K+1 má proto chyba samotného součtu dvojic horní mez 2^(6−m)/(m−2). Dvojice racionálních aproximací se dají přesně sečíst přes rozdíly funkce digama po rozkladu podle pólů (3 ± √(1+8p))/2. Při p=0 je H=1. Kód pracuje s intervaly Arb, včetně ověření zaokrouhlení.

Pro záměnu intenzity za maximum β a ar² má model g(u)=min(1,u⁻²). Integrál g(u)g(zu) pro z≥1 je 2/z−2/(3z²), což plyne rozdělením integrálu v bodech 1/z a 1. Poměr je 1/[1+(3F₁(b₁)−F₁(b₂))/2]. Tím vznikla druhá teoretická hodnota pro zkoušku časování.

## Zdroje

1. R. Gallager, [Discrete Stochastic Processes, kap. 4, rovnice (4.15)](https://ocw.mit.edu/courses/6-262-discrete-stochastic-processes-spring-2011/931ffa0940899c27f34b71ad64fd2bb0_MIT6_262S11_chap04.pdf#page=14).
2. J. Virtamo, [The M/G/1 Queue, str. 2–5](https://ecs.syr.edu/faculty/fawcett/handouts/CSE681summer/Lecture10/queueNotes/E_lect11.pdf#page=2).
3. T. W. Evans, C. S. Gillespie, D. J. Wilkinson, [The SBML discrete stochastic models test suite](https://pubmed.ncbi.nlm.nih.gov/18025005/), Bioinformatics 24, 2008. Příklad využití analytických referencí pro testování stochastických simulátorů. Tento článek neuvádí R₂.
4. [SimPy 4.1.1, Basic Concepts](https://simpy.readthedocs.io/en/4.1.1/simpy_intro/basic_concepts.html).
5. E. Mueggler, H. Rebecq, G. Gallego, T. Delbruck a D. Scaramuzza, [The Event-Camera Dataset and Simulator. Event-based Data for Pose Estimation, Visual Odometry, and SLAM](https://rpg.ifi.uzh.ch/davis_data.html), International Journal of Robotics Research 36, 2017, str. 142–149. Použity byly dva uvedené záznamy, vlastní algoritmus okna publikace nehodnotí.
