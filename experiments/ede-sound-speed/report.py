"""Generate the five-page Czech technical note from the saved numerical results."""

import layout as L
from layout import *
from figures import chart, history, eta

P = pd.read_csv("profiles.csv").set_index("model")
A = pd.read_csv("act.csv").set_index("model")
Q = pd.read_csv("intervals.csv").set_index(["model", "case", "par"])
U = pd.read_csv("sensitivity.csv").set_index(["model", "case"])
F = pd.read_csv("draws.csv.gz")
V = "v_free"
T = "v_pair"
B = "v_box"
K = "v_high"
v, h, b, t, lc, co, w = [P.loc[k] for k in (V, K, B, T, "l_free", "c_free", "w_pair")]
stats = U.loc[("v", "primary")]
base = U.loc[("l", "primary")]
const = U.loc[("c", "primary")]
chart(F, P)
history(P)
eta(F)
Path("output/pdf").mkdir(exist_ok=True, parents=True)
cv = L.cv = canvas.Canvas(
    "output/pdf/Rychlost_zvuku_H0_S8.pdf", pagesize=A4, pageCompression=1
)
cv.setTitle("Rychlost zvuku v rané temné energii | H0 a S8")
cv.setAuthor("RESEARCH")
repo = "https://github.com/Softici-cz/the-universe-knowing-itself/tree/research/ede-sound-speed/experiments/ede-sound-speed"


def rr(k, n=2):
    return fmt(k, n)


def par(y, end, s, size=11, dy=15, col=dark, font="reg"):
    last = para(y, s, sz=size, dy=dy, col=col, font=font) - dy
    if last > end + 0.5:
        print("over", y, round(last - end, 1), s[:56])


def small(y, end, s):
    par(y, end, s, 9.5, 12.7, slate)


def takeaway(y, s):
    line(X, y, R, y)
    par(y + 19, 782, s, 10.6, 14.4, green, "bold")


def pic(key, y, hh):
    width = CW + 5
    cv.drawImage(
        "tmp/pdf/" + key + ".png",
        X - 2,
        H - y - width * hh / 8,
        width=width,
        height=width * hh / 8,
    )


def p68(key, model="v", case="primary", n=2, r=1.0):
    v = Q.loc[model, case, key]
    return fmt(v.lo68 * r, n) + " až " + fmt(v.hi68 * r, n)


def q50(key, model="v", case="primary", n=2, r=1.0):
    return fmt(Q.loc[(model, case, key), "median"] * r, n)


def signed(x, n=2):
    return ("+" if x > 0 else "") + fmt(x, n)


def row(lbl, u):
    return [
        lbl,
        fmt(u.h0, 2),
        fmt(u.S8, 3),
        fmt(u.rd, 2),
        fmt(u.D, 2),
        signed(u.D - v.D),
    ]


heading(1, "01    /    VÝSLEDEK", "Vysoké H₀ a nízké S₈ současně?")
par(
    119,
    168,
    f"Model rané temné energie X s proměnnou rychlostí zvuku umožňuje dosáhnout H₀ = 73,50 km/s/Mpc i S₈ = 0,790. Při volném výběru parametrů vyšla nejlepší shoda pro hodnoty {fmt(v.h0, 2)} a {fmt(v.S8, 3)}. Vynucení obou cílů zhorší skóre o {fmt(t.D - v.D, 2)} bodu.",
    11.6,
    16.3,
)
pic("joint", 174, 4.0)
small(
    444,
    473,
    "Každý zelený bod je výpočet s proměnnou rychlostí. Větší značky mají vyšší statistickou váhu. Oranžový obdélník vymezuje H₀ od 72,69 do 74,31 a S₈ od 0,778 do 0,802. Tyto cíle do hlavního fitu nevstupují.",
)
sub(503, "Nejlepší nalezené hodnoty při různých podmínkách")
table(
    517,
    ["Model nebo podmínka", "H₀", "S₈", "r_d [Mpc]", "Skóre D", "Rozdíl D"],
    [
        row("Standardní ΛCDM", lc),
        row("X se stálou rychlostí", co),
        row("X s proměnnou rychlostí", v),
        row("Totéž při H₀ = 73,50", h),
        row("Totéž uvnitř pásma", b),
        row("Totéž při obou cílech", t),
    ],
    [9, 226, 288, 363, 430, 498],
    dy=22.3,
    high=(2, 5),
)
small(
    693,
    724,
    "Nižší skóre znamená lepší shodu. Rozdíly jsou vztažené k volnému fitu s proměnnou rychlostí. H₀ je v km/s/Mpc a r_d je akustické měřítko v době uvolnění baryonů. Každý řádek prošel přesnějším přepočtem.",
)
takeaway(
    735,
    f"Pevné H₀ = 73,50 zhorší skóre o {fmt(h.D - v.D, 2)} bodu. Požadavek S₈ = 0,790 přidá dalších {fmt(t.D - h.D, 2)} bodu. Proměnná rychlost zlepší shodu u přesné dvojice oproti stálé rychlosti o {fmt(P.loc['c_pair'].D - t.D, 2)} bodu.",
)
cv.showPage()
heading(2, "02    /    FYZIKA", "Co rychlost zvuku mění")
par(
    120,
    166,
    "Do plochého vesmíru přidávám složku X. V rané fázi má téměř stálou hustotu, později řídne úměrně mocnině škálového faktoru a. Dnes platí a = 1. Dnešní podíl X odečítám od kosmologické konstanty, aby zůstalo H(1) = H₀.",
)
equation(
    r"E^2(a)=E_{\rm std}^2(a)+\Omega_{X0}\,[g(a)-1],\qquad g(a)=\left(\frac{1+a_c^q}{a^q+a_c^q}\right)^{p/q}",
    197,
    16.4,
)
equation(
    r"s(a)=\left(\frac{c_{s,X}}{c}\right)^2=s_1+\frac{s_2-s_1}{1+(a_s/a)^m},\qquad a_s=r\,a_c",
    246,
    16.7,
)
par(
    291,
    337,
    "V první rovnici je E = H/H₀. Druhá určuje tlakovou odezvu X v její klidové soustavě. Složka X ovlivňuje růst fluktuací a gravitační potenciály. Při stejném pozadí změna s(a) zachovává rychlost zvuku v plazmatu fotonů a baryonů i délku akustického měřítka.",
    10.9,
    14.8,
)
pic("evolution", 345, 2.95)
small(
    550,
    568,
    "Čas běží zleva doprava. Svislá tečkovaná čára ukazuje přibližnou epochu posledního rozptylu světla.",
)
table(
    581,
    ["Fit", "p", "q", "z_c", "s₁", "s₂", "r", "m", "F [%]"],
    [
        [
            lab,
            fmt(u.p, 2),
            fmt(u.q, 2),
            f"{u.zc:,.0f}".replace(",", " "),
            fmt(u.cs2, 3),
            fmt(u.s2, 3),
            fmt(u.ratio, 2) if u.cs2 != u.s2 else "-",
            fmt(u.m, 2) if u.cs2 != u.s2 else "-",
            fmt(100 * u.fmax, 2),
        ]
        for lab, u in [("Volný", v), ("Vysoké H₀", h), ("Přesná dvojice", t)]
    ],
    [9, 125, 167, 228, 284, 339, 388, 441, 498],
    dy=22,
    high=(2,),
    size=10.3,
)
small(
    687,
    723,
    "Parametr p určuje pozdní ředění, q šířku změny hustoty a z_c = 1/a_c − 1. F je maximální podíl X. Poměr r určuje čas změny rychlosti a m její strmost. Při shodných s₁ a s₂ nemají r ani m vliv.",
)
takeaway(
    735,
    f"Při přesném cíli klesá rychlost z {fmt(np.sqrt(t.cs2), 2)} c na {fmt(np.sqrt(t.s2), 2)} c. Složka X dosahuje maxima {fmt(t.fmax * 100, 1)} % při z přibližně {round(t.zmax)}. Parametry q a z_c zde narážejí na meze hledání.",
)
cv.showPage()
heading(3, "03    /    POZOROVÁNÍ", "Která data rozhodují")
par(
    119,
    163,
    "Skóre D je součet čtverců odchylek po zohlednění kovariancí a dvou pomocných omezení. Následující tabulka rozkládá rozdíl proti volnému řešení X s proměnnou rychlostí. Kladné číslo znamená horší shodu.",
)
rows = []
for lab, key in [
    ("Planck, teplota a polarizace", "cmb"),
    ("DESI DR2, vzdálenosti BAO", "bao"),
    ("Planck PR4, čočkování", "lens"),
    ("WiggleZ a 6dFGS, růst a geometrie", "growth"),
    ("Reionizace a kalibrace", "pri"),
    ("Celková změna D", "D"),
]:
    rows.append([lab] + [signed(j[key] - v[key]) for j in [h, b, t]])
table(
    179,
    ["Příspěvek", "H₀ = 73,50", "Uvnitř pásma", "Přesný cíl"],
    rows,
    [9, 289, 396, 497],
    23,
    high=(5,),
)
par(
    367,
    417,
    f"Při přechodu z volného řešení na přesný cíl klesá σ₈ z {fmt(v.sig8, 3)} na {fmt(t.sig8, 3)} a podíl hmoty Ω_m z {fmt(v.Om, 3)} na {fmt(t.Om, 3)}. Oba posuny snižují S₈. Samotné měření růstu struktur se přitom mírně zlepší. Převáží zhoršení shody se spektrem Plancku a vzdálenostmi z BAO.",
    10.9,
    14.7,
)
sub(449, "Kontroly se samostatnými daty")
table(
    466,
    ["Proměnná rychlost", "ACT, skóre", "Rozdíl ACT", "Rozdíl D s EE", "Ω_m"],
    [
        [
            lab,
            fmt(A.loc[k].chiACT, 2),
            signed(A.loc[k].chiACT - A.loc[V].chiACT),
            signed(A.loc[k].DwithEE - A.loc[V].DwithEE),
            fmt(P.loc[k].Om, 3),
        ]
        for lab, k in [
            ("Volný fit", V),
            ("H₀ = 73,50", K),
            ("Uvnitř pásma", B),
            ("Přesný cíl", T),
        ]
    ],
    [9, 224, 316, 425, 497],
    dy=22.3,
    high=(3,),
)
small(
    597,
    648,
    "ACT DR6 používá 135 pásem TT, TE a EE. Při pevných kosmologických parametrech se mění dvě kalibrace. Kvůli společné části oblohy ACT k Plancku nepřičítám. Ve sloupci s EE nahrazuje polarizace Planck SimAll při velkých úhlových škálách předpoklad pro optickou hloubku. Jde o přepočet stejných bodů.",
)
des = pd.read_csv("des_moments.csv").set_index("quantity")
par(
    670,
    716,
    f"V publikovaném rozboru DES Y6 v rámci ΛCDM vyšlo S₈ = 0,789 ± 0,012. V samostatné řadě s pevnou hmotností neutrin vycházejí průměry {fmt(des.loc['S8', 'mean'], 3)} a Ω_m = {fmt(des.loc['Om', 'mean'], 3)}. Dosažení samotného S₈ proto ještě nezaručuje stejnou shodu s rozložením galaxií a čočkováním.",
    10.7,
    14.6,
)
takeaway(
    735,
    "Pro spolehlivé srovnání s DES je třeba z modelu X vypočítat korelace galaxií i smyku obrazu a znovu odhadnout parametry kalibrace, rozdělení zdrojů a vlivu baryonů.",
)
cv.showPage()
heading(4, "04    /    STATISTIKA", "Kde leží statistická váha")
par(
    119,
    163,
    "Nejlepší bod může ležet v malé oblasti parametrů. Proto jsem také integroval přes možné průběhy rychlosti zvuku a ostatní parametry. Tabulka uvádí mediány a centrální 68% intervaly. V prvních třech řádcích nejsou vloženy hodnoty H₀ a S₈ z místních měření a DES.",
)
outrows = []
for lab, k, c in [
    ("ΛCDM", "l", "primary"),
    ("X, stálá rychlost", "c", "primary"),
    ("X, proměnná", "v", "primary"),
    ("X a místní H₀", "v", "targeted_local"),
    ("X, místní H₀ a DES", "v", "targeted_both"),
]:
    outrows.append(
        [
            lab,
            q50("h0", k, c),
            p68("h0", k, c),
            q50("S8", k, c, 3),
            p68("S8", k, c, 3),
            fmt(U.loc[(k, c), "ESS"], 0),
        ]
    )
table(
    181,
    ["Výpočet", "H₀", "68 % pro H₀", "S₈", "68 % pro S₈", "ESS"],
    outrows,
    [8, 168, 275, 326, 450, 498],
    23,
    high=(2,),
    size=10.1,
)
small(
    337,
    375,
    "ESS vyjadřuje, kolika stejně váženým vzorkům odpovídají použité váhy. Poslední dva řádky jsou z cíleného vzorkování. Malé ESS omezuje přesnost. V posledním řádku je DES zastoupeno jedinou hodnotou S₈ odvozenou v ΛCDM. Jde o test citlivosti.",
)
pic("prior", 389, 2.4)
small(
    561,
    595,
    "Sloupce zobrazují váhu po zahrnutí dat, přerušovaná čára ukazuje původní rozdělení. U rozdílu dvou nezávislých rovnoměrných parametrů má původní rozdělení trojúhelníkový tvar.",
)
sub(620, "Podporují data změnu rychlosti?")
par(
    644,
    717,
    f"Pro klesající rychlost vychází {fmt(stats.Pfall * 100, 1)} % váhy proti původním 50 %. Medián rozdílu s₂ − s₁ je {q50('delta')} s 68% intervalem {p68('delta')}. Poměr integrovaných věrohodností proměnné a stálé rychlosti je asi {fmt(np.exp(stats.logZ_relative_constant - const.logZ_relative_constant), 2)}. Vzhledem k velikosti výběru a závislosti na zvolených mezích z toho nevychází přesvědčivá preference změny rychlosti.",
    11,
    15,
)
takeaway(
    735,
    f"Medián maximálního podílu X je {q50('fmax', n=1, r=100)} % při 68% intervalu {p68('fmax', n=1, r=100)} %. Pro nejlepší nalezenou shodu při přesné dvojici vychází maximum {fmt(100 * t.fmax, 1)} %.",
)
cv.showPage()
heading(5, "05    /    MEZE VÝSLEDKU", "Co je v závěru spolehlivé")
sub(128, "Rozsahy a počet výpočtů")
par(
    153,
    232,
    "Porovnání vychází z 128 návrhů pro standardní model, 256 pro stálou a 768 pro proměnnou rychlost. Nejvyšší přípustný podíl X byl 18 %, parametr p od 4 do 6, q od 0,6 do 25 a z_c od 1 500 do 20 000. Čtverce rychlostí jsou rovnoměrné od 0 do 1. Poměr r sahá od 0,1 do 10 a m od 0,5 do 12. Pro q, z_c, r a m jsem použil rovnoměrné rozdělení v logaritmu.",
    10.7,
    14.8,
)


def us(key):
    return U.loc[("v", key)]


scans = [us("fit_v_" + str(k) + "_256") for k in (113, 213, 313)]
table(
    236,
    ["Výběr pro proměnnou rychlost", "H₀", "S₈", "ESS"],
    [
        [lab, fmt(u.h0_med, 2), fmt(u.S8_med, 3), fmt(u.ESS, 0)]
        for lab, u in [
            ("Základní výpočet", stats),
            ("Bez numerické korekce spekter", us("raw_precision")),
            ("Širší rozdělení optické hloubky", us("broad_tau")),
            ("Oba čtverce rychlostí alespoň 0,25", us("cs2_above_025")),
            ("Bez čočkování Planck PR4", us("no_lens")),
        ]
    ],
    [9, 315, 404, 497],
    21.5,
    high=(0,),
    size=10.4,
)
par(
    389,
    450,
    f"Tři nezávisle znáhodněné série dávají medián H₀ od {fmt(min(x.h0_med for x in scans), 2)} do {fmt(max(x.h0_med for x in scans), 2)}. Při rozšíření mezí na q od 0,3 a z_c nejvýše 60 000 vychází pro přesný cíl D = {fmt(w.D, 2)}. Oproti původnímu volnému řešení je rozdíl {signed(w.D - v.D)}. Tato zkouška mění jen rozsah hledání přesné dvojice.",
    10.7,
    14.8,
)
sub(475, "Proč neuvádím přesnou pravděpodobnost")
par(
    498,
    564,
    "V cílené sérii leželo v pásmu 38 ze 128 návrhů. Po převážení odpovídají jen 6,4 stejně váženého vzorku, takže přesná pravděpodobnost není spolehlivá. Hledání nemuselo najít globální minimum. Výsledek platí pro hladký přechod bez anizotropního napětí. Rozdíl skóre nepřevádím na počet směrodatných odchylek.",
    10.7,
    14.7,
)
sub(588, "Zdroje a reprodukce")
for j, (lab, url) in enumerate(
    [
        ("Rovnice a data experimentu, zdrojový kód, výsledky a kontrolní testy", repo),
        (
            "Sabla a Caldwell, dynamika poruch rané temné energie",
            "https://arxiv.org/abs/2202.08291",
        ),
        (
            "Planck 2018, spektra Plik-lite a dvě pásma TT pro velké úhlové škály",
            "https://github.com/heatherprince/planck-lite-py",
        ),
        ("DESI DR2, baryonové akustické oscilace", "https://arxiv.org/abs/2503.14738"),
        (
            "Planck PR4, rekonstrukce gravitačního čočkování",
            "https://arxiv.org/abs/2206.07773",
        ),
        ("ACT DR6, spektra a věrohodnosti", "https://arxiv.org/abs/2503.14452"),
        (
            "DES Y6, kosmologické parametry z galaxií a slabého čočkování",
            "https://arxiv.org/abs/2601.14559",
        ),
        (
            "H₀ Distance Network, místní měření rychlosti rozpínání",
            "https://www.cfa.harvard.edu/news/scientists-report-most-precise-measurement-yet-universes-expansion",
        ),
        (
            "WiggleZ, společné měření růstu a geometrie",
            "https://arxiv.org/abs/1204.3674",
        ),
        ("6dFGS, růst struktur při z = 0,067", "https://arxiv.org/abs/1204.4725"),
    ]
):
    src(613 + j * 17.9, "%02d" % (j + 1), lab, url)
cv.showPage()
cv.save()
