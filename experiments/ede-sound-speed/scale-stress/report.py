"""Generate the five-page Czech report from the audited tables, without CAMB."""

import sys

sys.path.insert(0, "..")
import layout as L
from layout import *
from matplotlib.ticker import FuncFormatter, NullLocator
from matplotlib.patches import Rectangle

dest = Path("output/pdf/Rychlost_zvuku_a_napeti.pdf")
dest.parent.mkdir(parents=True, exist_ok=True)
cv = L.cv = canvas.Canvas(str(dest), pagesize=A4, pageCompression=1, invariant=1)
cv.setTitle("Hubbleova konstanta, S8 a anizotropní napětí")
cv.setAuthor("RESEARCH")
a = pd.read_csv("profiles.csv").set_index(["family", "mode"])
b = a.loc["both"]
u, j, g, t = [b.loc[m] for m in ["free", "high", "box", "pair"]]
c = pd.read_csv("comparison.csv").set_index("model")
p = pd.read_csv("sensitivity.csv").set_index("case")
ind = pd.read_csv("intervals.csv")
q = ind[ind.case == "primary"].set_index("par")
f = pd.read_csv("first_pass.csv").set_index("kind").loc["both"]
w = pd.read_csv("wide.csv").iloc[0]
s = pd.read_csv("matter.csv").set_index("name")
m = pd.read_csv("draws.csv.gz")
e = pd.read_csv("evidence.csv").set_index("model")
v = p.loc["primary"]
metrics = json.loads(Path("audit.json").read_text())
d = (
    pd.read_csv("deltas.csv")
    .set_index(["family", "trial", "reference"])
    .loc["both", "pair", "free"]
)
old = pd.read_csv("../profiles.csv").set_index("model")
families = [
    ("time", "Pouze čas"),
    ("stress", "Čas a napětí"),
    ("scale", "Čas a měřítko"),
    ("both", "Čas, měřítko a napětí"),
]


def figure(fig, y, width=CW):
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=195, facecolor="white")
    buf.seek(0)
    im = Image.open(buf)
    h = im.height * width / im.width
    cv.drawImage(ImageReader(im), W / 2 - width / 2, H - y - h, width, h)
    plt.close(fig)
    return y + h


def msg(y, txt, h=62, sz=11):
    rect(X, y, CW, h, light)
    rect(X, y, 3, h, green)
    end = para(
        y + 18, txt, x=X + 13, width=CW - 25, sz=sz, dy=14.9, font="reg", col=navy
    )
    if end - 10 > y + h:
        print("HEIGHT", txt[:30])


def band(name, n=3):
    r = q.loc[name]
    return fmt(r["median"], n) + "  [" + fmt(r.lo68, n) + "–" + fmt(r.hi68, n) + "]"


def sign(x, n=2):
    return ("+" if x > 0 else "") + fmt(x, n).replace("-", "−")


def subline(y, title, txt):
    sub(y, title)
    return para(y + 22, txt)


def chart_blocks():
    names = [
        "Planck • TT, TE, EE",
        "DESI • BAO",
        "Čočkování CMB",
        "Růst a geometrie",
        "τ a kalibrace",
    ]
    vals = d[["cmb", "bao", "lens", "growth", "pri"]].values.astype(float)
    fig, ax = plt.subplots(figsize=(7.1, 1.77))
    fig.subplots_adjust(left=0.245, right=0.925, bottom=0.07, top=0.96)
    ax.axvline(0, color=slate, linewidth=0.7)
    ax.barh(range(5), vals, height=0.49, color=[red if i > 0 else green for i in vals])
    ax.set_yticks(range(5), labels=names, fontsize=9.8)
    ax.set_xticks([])
    ax.tick_params(length=0)
    ax.spines[:].set_visible(False)
    ax.set_xlim(min(-3.3, vals.min() - 2.7), vals.max() + 1.65)
    ax.invert_yaxis()
    for i, x in enumerate(vals):
        ax.text(
            x + (0.15 if x >= 0 else -0.15),
            i,
            sign(x),
            ha="left" if x >= 0 else "right",
            va="center",
            color=navy,
            fontsize=9.6,
            fontweight="bold",
        )
    figure(fig, 432)


heading(1, "VÝSLEDEK   /   SPOLEČNÝ CÍL", "Jsou H₀ = 73,5 a S₈ = 0,790 slučitelné?", 22)
msg(
    111,
    f"Model dokáže splnit oba cíle současně. Volný model dává H₀ = {fmt(u.h0, 2)} a S₈ = {fmt(u.S8, 3)}. Při přesném cíli se shoda s daty zhorší o {fmt(t.gap, 2)} bodu. Největší část rozdílu připadá na spektra reliktního záření.",
    64,
)
sub(205, "Co se stane, když omezíme jeden či oba parametry")
rows = [
    [label, fmt(z.h0, 2), fmt(z.S8, 4), fmt(z.D, 2), fmt(z.gap, 2)]
    for label, z in [
        ("Volný model", u),
        ("H₀ pevně na 73,50", j),
        ("Nejlepší bod v toleranci", g),
        ("Obě hodnoty přesně", t),
    ]
]
table(
    219,
    ["Podmínka", "H₀", "S₈", "D", "ΔD"],
    rows,
    [9, 257, 334, 424, 495],
    dy=24,
    high=[0, 3],
)
para(
    358,
    "H₀ je v km/s/Mpc. Tolerance zahrnuje H₀ od 72,69 do 74,31 a S₈ od 0,778 do 0,802. Nižší D znamená lepší shodu. Rozdíl ΔD měříme proti volnému řešení stejného modelu.",
    sz=10.4,
    dy=14.5,
    col=slate,
)
sub(417, "Která data zhoršují shodu při přesném cíli")
chart_blocks()
para(
    578,
    "Příspěvky k ΔD pro přesnou dvojici vůči volnému řešení. Záporné hodnoty znamenají zlepšení.",
    sz=9.7,
    col=slate,
)
subline(
    620,
    "Nejtěžší je snížit S₈ při vysokém H₀",
    f"Při pevném H₀ = 73,5 vychází S₈ na {fmt(j.S8, 4)}. Jeho snížení na 0,790 stojí dalších {fmt(t.D - j.D, 2)} bodu. Pro oba cíle je tedy shoda s daty stále podstatně horší.",
)
msg(
    706,
    f"Proti původnímu časovému modelu se skóre přesného cíle zlepšilo o {fmt(old.loc['v_pair', 'D'] - t.D, 2)} bodu. Volný model se zlepšil o {fmt(old.loc['v_free', 'D'] - u.D, 2)} bodu. Rozdíl vůči vlastnímu optimu tak vzrostl z 15,95 na {fmt(t.gap, 2)}.",
    66,
)
cv.showPage()


def coefficient_plot():
    z = np.geomspace(200, 1.0e5, 400)
    T = 1 / (1 + (f.ratio * (1 + z) / (1 + f.zc)) ** f.m)
    lo = f.cs2 + (f.s2 - f.cs2) * T
    hi = f.s3 + (f.s4 - f.s3) * T
    fig, axes = plt.subplots(1, 2, figsize=(7.1, 2.4))
    fig.subplots_adjust(left=0.075, right=0.975, bottom=0.24, top=0.81, wspace=0.31)
    for k, color in zip([0.005, 0.02, 0.20], [green, navy, red]):
        speed = lo + (hi - lo) * k**2 / (k**2 + f.kt**2)
        for ax, x in zip(axes, [speed, f.eps * speed * (1 - speed)]):
            ax.plot(z, x, color=color, lw=2.2, label=fmt(k, 3))
    for ax, title in zip(axes, [r"$s=(c_s/c)^2$", r"$A=\epsilon s(1-s)$"]):
        ax.axvline(f.zmax, color=slate, linestyle=":", lw=0.9)
        ax.set_xscale("log")
        ax.set_xticks([1.0e5, 1.0e4, 1.0e3, 200], ["100 000", "10 000", "1 000", "200"])
        ax.set_xlim(1e5, 200)
        ax.xaxis.set_minor_locator(NullLocator())
        ax.set_xlabel("Rudý posuv z", fontsize=9)
        ax.tick_params(labelsize=8.5, length=2)
        ax.yaxis.set_major_formatter(FuncFormatter(lambda x, pos: fmt(x, 2)))
        ax.spines[["right", "top"]].set_visible(False)
        ax.spines[["bottom", "left"]].set_color(gray)
        ax.grid(axis="y", color=gray, lw=0.55)
        ax.set_title(title, fontsize=13, pad=8)
    figure(fig, 407)
    for i, (label, col) in enumerate(
        zip(["k = 0,005", "k = 0,020", "k = 0,200"], [green, navy, red])
    ):
        base = X + 35 + 105 * i
        line(base, 592, base + 15, 592, col, 2)
        tx(base + 21, 595, label, 9.3, "reg", navy)
    tx(R - 16, 595, "k v Mpc⁻¹", 10, "reg", slate, "r")


heading(2, "FYZIKA   /   PORUCHY", "Jak se ve složce X šíří poruchy")
para(
    121,
    "Složka X přispívá k rozpínání hlavně v raném vesmíru. Její hustota určuje, jak se mění H(a). Rychlost zvuku a anizotropní napětí ovlivňují vývoj poruch a přes gravitaci i strukturu reliktního záření. Rychlost zvuku ve směsi fotonů a baryonů zůstává standardní.",
    sz=11,
)
equation(r"T=\frac{1}{1+(a_s/a)^m},\quad K=\frac{k^2}{k^2+k_t^2}", 205, 17)
equation(r"s(a,k)=(1-K)[(1-T)s_1+Ts_2]+K[(1-T)s_3+Ts_4]", 251, 15)
para(
    286,
    "Škálový faktor a roste s časem. Větší k označuje kratší vlny. Čtyři krajní hodnoty s leží mezi 0 a 1. Přechod mezi dlouhými a krátkými vlnami nastává kolem k_t. Pro napětí používám dynamickou rovnici podle Sably a Caldwella s proměnným zdrojem A.",
    sz=10.9,
)
equation(
    r"\sigma'+3\mathcal{H}(s-c_a^2)\sigma=-A(\theta+k^2\alpha),\qquad A=\epsilon\,s(1-s)",
    357,
    15,
)
sub(399, "Příklad řešení s nenulovým napětím")
coefficient_plot()
para(
    627,
    f"První řešení přesné dvojice má ε = {fmt(f.eps, 3)}, k_t = {fmt(f.kt, 4)} Mpc⁻¹ a D = {fmt(f.D, 2)}. Tečkovaná čára označuje maximum podílu X. Pravý graf ukazuje zdroj napětí σ. V rovnici je θ divergence rychlosti, α popisuje poruchu metriky a c_a je adiabatická rychlost zvuku.",
    sz=10.6,
    dy=14.4,
)
msg(
    704,
    "Volba A omezuje směrové koeficienty s − A a s + A/2 na interval od 0 do 1. Jde o předpoklad efektivního modelu. K důkazu stability a kauzality by bylo nutné znát jeho mikroskopický původ.",
    68,
)
cv.showPage()

heading(3, "POROVNÁNÍ   /   KONTROLY", "Co přidává samotné napětí?")
para(
    121,
    "Všechny čtyři varianty mají stejnou historii rozpínání při stejných parametrech pozadí. Každé jsem dovolil znovu nastavit kosmologické parametry. Plný model zahrnuje i případy s nulovým napětím nebo shodnými rychlostmi na všech měřítkách.",
    sz=11,
)
rows = []
for k, label in families:
    z = a.loc[k]
    r = z.loc["pair"]
    rows.append(
        [
            label,
            fmt(z.loc["free", "D"], 2),
            fmt(r.D, 2),
            fmt(r.gap, 2),
            sign(r.chiACT - z.loc["free", "chiACT"]),
        ]
    )
table(
    177,
    ["Varianta", "D volné", "D cíl", "ΔD", "ΔD ACT"],
    rows,
    [9, 250, 326, 400, 494],
    dy=24,
    high=[3],
)
para(
    317,
    "Poslední sloupec srovnává cílové a volné řešení jen na datech ACT DR6. Kosmologické parametry zůstávají pevné, dvě kalibrace jsou volné. ACT se do hlavního D nepřičítá.",
    sz=10.4,
    dy=14.1,
    col=slate,
)
sub(370, "Různé parametry dokážou vysvětlit stejná data")
sc = a.loc["scale", "pair"]
para(
    393,
    f"Při přesném cíli přidání napětí zlepšuje skóre o {fmt(sc.D - t.D, 3)} bodu. První řešení mělo ε = {fmt(f.eps, 3)}, nejlepší má ε = {fmt(t.eps, 4)}. Ve volném řešení je ε = {fmt(u.eps, 3)}, ale p, q i strmost časového přechodu m leží na hranici povoleného rozsahu.",
    sz=10.9,
)
sub(469, "Kde leží hranice zvoleného modelu")
para(
    492,
    f"V základním rozsahu vychází při přesném cíli q = {fmt(t.q, 3)} a z_c = {t.zc:,.0f}. Při rozšíření na q ≥ 0,3 a z_c ≤ 60 000 kleslo D na {fmt(w.D, 2)}. Nové q = {fmt(w.q, 3)} leží u dolní hranice. Na ACT vychází {fmt(w.chiACT, 2)}. Tento dodatečný test do hlavního porovnání nezapočítávám.".replace(
        f"{t.zc:,.0f}", f"{t.zc:,.0f}".replace(",", " ")
    ),
    sz=10.9,
)
sub(566, "Jak se změní rozložení hmoty")
equation(
    r"S_8=\sigma_8\sqrt{\Omega_m/0.3},\qquad \sigma_R^2=\int d\ln k\;\frac{k^3P_m(k)}{2\pi^2}W^2(kR)",
    603,
    15,
)
para(
    645,
    f"Při přechodu z volného řešení k cíli se Ω_m mění z {fmt(u.Om, 4)} na {fmt(t.Om, 4)} a σ₈ z {fmt(u.sig8, 4)} na {fmt(t.sig8, 4)}. R je 8 h⁻¹ Mpc, proto záleží i na změně H₀. Integraci jsem ověřil proti přímému výstupu CAMB.",
    sz=10.9,
)
msg(
    704,
    f"Po vypnutí samotného napětí při jinak pevných parametrech se ve volném řešení změní S₈ o {sign(s.loc['free_zero_shear', 'S8'] - s.loc['free', 'S8'], 5)}. Při přesném cíli je změna {sign(s.loc['pair_zero_shear', 'S8'] - s.loc['pair', 'S8'], 5)}. Tento test zachovává akustické měřítko r_d.",
    68,
)
cv.showPage()


def posterior_plot():
    data = m[m.weight > 0].sort_values("weight")
    fig, ax = plt.subplots(figsize=(7.1, 2.88))
    fig.subplots_adjust(left=0.127, right=0.973, bottom=0.22, top=0.947)
    ax.axvspan(72.69, 74.31, color=red, alpha=0.045)
    ax.add_patch(Rectangle((72.69, 0.778), 1.62, 0.024, color=red, alpha=0.13))
    ax.add_patch(
        Rectangle((72.69, 0.778), 1.62, 0.024, edgecolor=red, linewidth=0.9, fill=False)
    )
    ax.scatter(
        data.h0,
        data.S8,
        s=2.8 + 98 * np.sqrt(data.weight / data.weight.max()),
        alpha=0.49,
        edgecolors="none",
        color=green,
    )
    ax.scatter(
        [u.h0], [u.S8], marker="D", s=46, edgecolors="white", linewidth=0.9, color=navy
    )
    ax.scatter([73.5], [0.79], marker="+", s=114, lw=2.2, color=red)
    ax.text(73.5, 0.774, "společný cíl", ha="center", va="top", color=red, fontsize=9.4)
    ax.annotate(
        "volné řešení",
        xy=(u.h0, u.S8),
        xytext=(72.15, 0.85),
        fontsize=9.6,
        color=navy,
        arrowprops=dict(arrowstyle="-", lw=0.85, color=navy),
    )
    ax.set_xlim(65.8, 75.2)
    ax.set_ylim(0.759, 0.87)
    ax.set_axisbelow(True)
    ax.grid(color=gray, linewidth=0.5)
    ax.set_xlabel(r"$H_0$   [km/s/Mpc]", fontsize=10)
    ax.set_ylabel(r"$S_8$", fontsize=11, labelpad=10, rotation=0)
    ax.tick_params(length=0, pad=5, labelsize=9.3)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda x, pos: fmt(x, 2)))
    ax.spines[:].set_visible(False)
    figure(fig, 167)


heading(4, "STATISTIKA   /   NEJISTOTY", "Kam míří data bez vynucení cíle")
para(
    121,
    f"Nejlepší jednotlivý bod se liší od oblasti, kde se soustředí většina pravděpodobnosti. Po započtení nejistoty ostatních parametrů vychází medián H₀ = {fmt(v.h0_med, 2)} a S₈ = {fmt(v.S8_med, 3)}.",
    sz=11,
)
posterior_plot()
para(
    388,
    "Velikost zelených bodů roste s vahou výpočtu. Kosočtverec označuje nejlepší volné řešení. Obdélník vyznačuje toleranci kolem cíle. Body jsou vážené návrhy, nikoli nezávislé realizace vesmíru.",
    sz=10.1,
    dy=13.7,
    col=slate,
)
sub(446, "Mediány a centrální intervaly pravděpodobnosti")


def qr(label, k, n):
    r = q.loc[k]

    def rng(d):
        return f"{fmt(r['lo' + d], n)} až {fmt(r['hi' + d], n)}"

    return [label, fmt(r["median"], n), rng("68"), rng("95")]


table(
    461,
    ["Parametr", "Medián", "68 %", "95 %"],
    [
        qr(*args)
        for args in [
            ("H₀", "h0", 2),
            ("S₈", "S8", 3),
            ("Max. podíl X", "fmax", 3),
            ("Napětí ε", "eps", 2),
            ("Přechod k_t v Mpc⁻¹", "kt", 3),
        ]
    ],
    [9, 209, 352, 495],
    dy=22.5,
    high=[0, 1],
    size=10.35,
)
para(
    619,
    f"Dvě nezávisle randomizované série obsahují {int(v.N)} návrhů. Efektivní počet podle vah je {fmt(v.ESS, 0)}. Pro H₀ nad 72 je k dispozici jen {int(((m.jac > 0) & (m.h0 > 72)).sum())} platných návrhů. Váha oblasti s vysokým H₀ je proto nejistá. Kladné ε má {fmt(100 * v.P_eps_pos, 0)} % celkové váhy.",
    sz=10.7,
)
lz = e.loc["both", "dlogZ_vs_time"]
msg(
    702,
    f"Logaritmus poměru evidencí vůči časovému modelu vychází {sign(lz)}. Mezi oběma sériemi se logaritmus evidence liší o {fmt(metrics['split_logZ_spread'], 2)}. Jde o orientační odhad citlivý na zvolené rozsahy a pokrytí málo pravděpodobných oblastí.",
    70,
    10.8,
)
cv.showPage()

heading(5, "OVĚŘENÍ   /   ZDROJE", "Jak číst sílu výsledku")
subline(
    129,
    "Co vstupuje do hlavního skóre",
    "D je součet čtverců reziduí po zohlednění kovariancí. Používám 615 údajů Planck TT, TE a EE, 13 vzdálenostních údajů DESI DR2, 9 pásem čočkování Planck PR4 a 7 údajů o růstu a geometrii z WiggleZ a 6dFGS. Připočítávám omezení optické hloubky a kalibrace.",
)
sub(230, "Kontrolní výpočty a jejich omezení")
subtexts = [
    (
        "Polarizace",
        f"Při nahrazení podmínky na optickou hloubku měřením SimAll EE vychází ΔD = {fmt(t.DwithEE - u.DwithEE, 2)}. Parametry jsem v tomto testu ponechal pevné.",
    ),
    (
        "ACT DR6",
        f"V 135 pásmech ACT roste skóre z {fmt(u.chiACT, 2)} na {fmt(t.chiACT, 2)}. Kvůli částečnému překryvu oblohy s Planckem je tato kontrola oddělená.",
    ),
    (
        "Lokální H₀ a DES",
        f"Lokální měření 73,50 ± 0,81 a souhrn DES Y6 0,789 ± 0,012 používám pouze v doplňkových testech. Výsledek DES předpokládá ΛCDM. Úplná nová analýza galaxií a čočkování DES by vyžadovala další modelování.",
    ),
    (
        "Obě měření",
        f"Po přidání obou souhrnných měření vycházejí mediány H₀ = {fmt(p.loc['targeted_joint', 'h0_med'], 2)} a S₈ = {fmt(p.loc['targeted_joint', 'S8_med'], 3)}. Efektivní počet {fmt(p.loc['targeted_joint', 'ESS'], 0)} je nízký, výsledek je orientační.",
    ),
    (
        "Numerika",
        f"Změna rozlišení u výsledných bodů posunula S₈ nejvýše o {fmt(metrics['max_abs_S8_6500_vs_fine'], 5)}. Relativní odchylka numerické derivace Weylova potenciálu byla ve všech 30 kontrolách pod 0,08 %.",
    ),
]
yy = 258
for name, txt in subtexts:
    tx(X, yy, name, 10.7, "bold", green)
    yy = para(yy, txt, x=X + 106, width=CW - 106, sz=10.35, dy=13.55)
    line(X, yy - 3, R, yy - 3)
    yy += 16
if yy > 513:
    print("HEIGHT controls", yy)
msg(
    520,
    "Hledání minima je lokální. Přenos nelineárního modelu čočkování na novou složku a oddělení kovariancí mezi průzkumy jsou aproximace. Z rozdílu D proto neodvozuji počet směrodatných odchylek ani důkaz nové fyziky.",
    70,
    10.8,
)
sub(625, "Podklady k reprodukci")
urls = [
    (
        "Sabla a Caldwell • dynamická rovnice pro napětí, rovnice 10–12",
        "https://arxiv.org/abs/2202.08291",
    ),
    ("DESI DR2 • baryonové akustické oscilace", "https://arxiv.org/abs/2503.14738"),
    (
        "ACT DR6 • kontrola spekter reliktního záření",
        "https://arxiv.org/abs/2503.14452",
    ),
    (
        "DES Y6 • galaxie a slabé gravitační čočkování",
        "https://arxiv.org/abs/2601.14559",
    ),
    (
        "H₀ Distance Network • lokální měření expanze",
        "https://www.cfa.harvard.edu/news/scientists-report-most-precise-measurement-yet-universes-expansion",
    ),
    (
        "GitHub • rovnice, zdroje dat, kód, tabulky, kontrola výsledků",
        "https://github.com/Softici-cz/the-universe-knowing-itself/tree/research/ede-sound-speed/experiments/ede-sound-speed/scale-stress",
    ),
]
for i, (title, url) in enumerate(urls):
    src(651 + 22 * i, "%02d" % (i + 1), title, url)
cv.showPage()
cv.save()
print(dest, dest.stat().st_size)
