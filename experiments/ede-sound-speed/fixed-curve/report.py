"""Generate a Czech research note directly from the tracked tables."""

import sys

sys.path.insert(0, "..")
import layout as L
from layout import *
from matplotlib.ticker import FuncFormatter
from scipy.interpolate import PchipInterpolator

dest = Path("output/pdf/Profil_amplitudy_alfa.pdf")
dest.parent.mkdir(parents=True, exist_ok=True)
cv = L.cv = canvas.Canvas(str(dest), pagesize=A4, pageCompression=1, invariant=1)
cv.setTitle("Raná temná energie | Lze změřit pokles rychlosti zvuku?")
cv.setAuthor("RESEARCH")
a = pd.read_csv("alpha.csv")
df = pd.read_csv("results.csv")
u = df[~df.plus].set_index("model")
v = df[df.plus].set_index("model")
checks = pd.read_csv("joint.csv")
ll = pd.read_csv("levels.csv")
ref = pd.read_csv("inputs.csv").set_index("tag")
fro = pd.read_csv("frozen.csv")
rep = pd.read_csv("replay.csv")
cam = pd.read_csv("camb_check.csv").set_index("tag")
aud = json.loads(Path("audit.json").read_text())
q = pd.concat(
    [pd.read_csv("target.csv"), pd.read_csv("confirm.csv")], ignore_index=True
)
c0, c1, c2 = [aud["replay"][i] for i in range(3)]
labels = {
    "LCDM": "ΛCDM",
    "constant": "Konstantní  (α = 0)",
    "curve": "Zadaná  (α = 1)",
    "free": "Volná amplituda",
}
models = list(labels)
aL, aR = a.alpha.min(), a.alpha.max()
scenarios = [(False, green, "Bez SH0ES"), (True, red, "Se SH0ES")]


def sign(n, d=2):
    return ("+" if n > 0 else "−" if n < 0 else "") + fmt(abs(n), d)


def figpic(fig, y, width=CW):
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=194, facecolor="white")
    buf.seek(0)
    im = Image.open(buf)
    h = im.height * width / im.width
    cv.drawImage(ImageReader(im), W / 2 - width / 2, H - y - h, width, h)
    plt.close(fig)
    return y + h


def box(y, s, h=61, sz=10.9):
    rect(X, y, CW, h, light)
    rect(X, y, 3, h, green)
    end = para(y + 18, s, x=X + 13, width=CW - 25, sz=sz, dy=14.9, col=navy)
    if end - 10 > y + h:
        print("BOX", y, end, s[:33])


def prose(y, s, limit, sz=10.7, dy=14.4):
    end = para(y, s, sz=sz, dy=dy)
    if end - dy > limit:
        print("LONG", y, end - dy, limit, s[:40])


def fmt_tick(x, _):
    return f"{x:g}".replace(".", ",").replace("-", "−")


def axstyle(ax):
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.spines["bottom"].set_color(gray)
    ax.grid(axis="y", color="#dfe6ea", linewidth=0.65)
    ax.tick_params(length=0, pad=6, labelsize=9.4)
    for axis in (ax.xaxis, ax.yaxis):
        axis.set_major_formatter(FuncFormatter(fmt_tick))
    ax.set_axisbelow(True)
    ax.set_xlim(aL - 0.035, aR + 0.035)
    ax.set_xticks([-1, -0.5, 0, 0.5, 1, 1.3])
    for mark in [0, 1]:
        ax.axvline(mark, color="#b8c5cc", ls=":", lw=1)


def linefit(ax, col, multiply=1, pointsize=4):
    axstyle(ax)
    for b, c, label in scenarios:
        t = a[a.plus == b].sort_values("alpha")
        x = t.alpha.values
        y = t[col].values * multiply
        xx = np.linspace(aL, aR, 350)
        ax.plot(xx, PchipInterpolator(x, y)(xx), lw=2.2, color=c, label=label)
        ax.plot(
            x,
            y,
            "o",
            ms=pointsize,
            color=c,
            markeredgecolor="white",
            markeredgewidth=0.6,
        )


def first():
    fig, ax = plt.subplots(figsize=(7.85, 3.54))
    fig.subplots_adjust(left=0.068, right=0.976, bottom=0.22, top=0.86)
    linefit(ax, "delta", pointsize=5.1)
    ax.set_ylim(-0.19, 6.65)
    ax.set_yticks([0, 1, 2, 3, 4, 5, 6])
    ax.set_xlabel(r"Amplituda $\alpha$", fontsize=10.6, labelpad=6)
    ax.text(
        0,
        1.1,
        r"Rozdíl vůči minimu  $\Delta\chi^2$",
        fontsize=10.6,
        fontweight="bold",
        transform=ax.transAxes,
    )
    ax.legend(
        loc="upper right",
        bbox_to_anchor=(1.03, 1.26),
        ncol=2,
        frameon=False,
        fontsize=9.7,
    )
    for level in [1, 3.84]:
        x0 = ll[ll.plus & (ll.dchi == level)].lo.iloc[0]
        ax.axhline(level, color=slate, ls=(0, (3, 4)), lw=0.85, zorder=1)
        ax.plot(x0, level, "o", ms=6.2, mfc="white", mec=red, mew=1.6)
        ax.text(
            1.295,
            level + 0.17,
            fmt(level, 0 if level == 1 else 2),
            ha="right",
            color=slate,
            fontsize=8.6,
        )
    ax.annotate(
        "Konstantní rychlost",
        xy=(0, 3.22),
        xytext=(0.12, 5.25),
        fontsize=9.0,
        arrowprops=dict(arrowstyle="-", lw=0.8, color=slate),
        color=navy,
    )
    ax.text(1.02, 2.1, "Zadaná\nkřivka", fontsize=9, color=navy)
    figpic(fig, 191)


def second():
    fig, ax = plt.subplots(1, 2, figsize=(8, 3.24))
    fig.subplots_adjust(left=0.066, right=0.977, bottom=0.208, top=0.836, wspace=0.26)
    for k, col, m, text1 in [
        (0, "Fmax", 100, "Nejlepší podíl X  (%)"),
        (1, "H0", 1, r"Hubbleova konstanta  $H_0$"),
    ]:
        linefit(ax[k], col, m, 4.6)
        ax[k].text(
            0, 1.085, text1, fontsize=10.3, transform=ax[k].transAxes, fontweight="bold"
        )
        ax[k].set_xlabel(r"Amplituda $\alpha$", fontsize=10.1)
    ax[0].set_ylim(1.35, 6.2)
    ax[0].set_yticks(range(2, 7))
    ax[1].set_ylim(69, 71.25)
    ax[1].set_yticks([69, 69.5, 70, 70.5, 71])
    figpic(fig, 250)


def legend(y):
    for x, (_, c, lab) in zip([X, X + 123], scenarios):
        line(x, y - 3, x + 21, y - 3, c, 2.2)
        tx(x + 28, y, lab, 9.5, "bold", c)


# 1 | Main result
heading(1, "VÝSLEDEK    /    PLANCK A DESI", "Lze změřit pokles rychlosti zvuku?", 23.2)
box(
    111,
    f"Bez lokálního měření dovolují data růst, konstantní průběh i pokles rychlosti poruch složky X. Přes celý zkoumaný rozsah se nejlepší χ² změní jen o {fmt(a[~a.plus].delta.max(), 2)}. Samotnou zadanou křivku z těchto dat nerozlišíme.",
    61,
)
first()
prose(
    433,
    "Každý plný bod představuje nové přizpůsobení osmi parametrů pro pevné α. Čáry spojují přímé výpočty. Prázdné kruhy ukazují odhad průsečíků s hladinami 1 a 3,84 po přidání SH0ES.",
    461,
    9.7,
    12.7,
)
sub(487, "Co vychází při stejném nastavení výpočtu")
rows = []
for k in models:
    d, p = u.loc[k], v.loc[k]
    rows.append(
        [
            labels[k],
            fmt(d.H0, 2),
            fmt(p.H0, 2),
            fmt(d.score, 2),
            fmt(p.score, 2),
            fmt(d["T"], 2),
        ]
    )
table(
    502,
    ["Model", "H₀ bez", "H₀ s", "χ² bez", "χ² s", "T"],
    rows,
    [9, 200, 267, 360, 439, 495],
    dy=23,
    high=(3,),
    size=10.5,
)
prose(
    638,
    "Sloupce „bez“ a „s“ rozlišují použití lokálního měření SH0ES z roku 2022. Jednotka H₀ je km/s/Mpc. V obou případech se mění i množství složky X. V ΛCDM tato složka chybí.",
    671,
    10.2,
    13.8,
)
prose(
    691,
    f"Nejlepší nalezené α leží u horní meze {fmt(aR, 3)}. V rané limitě tam poruchy dosahují rychlosti světla. Poloha minima závisí na zvolené fyzikální hranici a sama o sobě neurčuje přesnou hodnotu α.",
    733,
)
prose(
    752,
    "T je odmocnina rozdílu minim χ² po přidání lokálního měření. Popisuje vzájemnou slučitelnost dat v daném modelu. Jeho pokles neprokazuje existenci X.",
    782,
)
cv.showPage()

# 2 | Relation to the peak fraction
heading(
    2, "FYZIKA    /    SPOLEČNÝ PROFIL", "Kolik rané energie připouštějí data?", 22.3
)
equation(
    r"S(a)=\frac{1}{1+(0.000116/a)^{4.20}},\qquad \frac{c_s^2}{c^2}=0.444+0.427\,\alpha\,[1-S(a)]",
    133,
    16.3,
)
prose(
    174,
    "Rychlost poruch X při záporném α roste a při kladném klesá. Podmínka 0 ≤ c_s²/c² ≤ 1 dává interval od −1,040 do 1,302. Pozdní limita je pro všechny křivky 0,444. Střed přechodu je a_t = 0,000116. Mění se rychlost šíření poruch v klidové soustavě X. Rychlost světla zůstává stejná.",
    213,
)
legend(235)
second()
prose(
    476,
    "Při každé hodnotě α se hledá nejlepší množství X. Vyšší α dovolí při tomto přizpůsobení větší podíl X, kratší akustický horizont a vyšší H₀. Při nulovém podílu X mají všechny hodnoty α totožné předpovědi.",
    516,
    10.4,
    14,
)
sub(536, "Jak široké je minimum v množství energie?")
rows = []
for b, t in [(False, u), (True, v)]:
    for m in ["constant", "curve", "free"]:
        d = t.loc[m]
        sl = checks[(checks.plus == b) & np.isclose(checks.alpha, d.alpha)]
        left, right = [sl[sl.test == str(i)].iloc[0] for i in (-1, 1)]
        rows.append(
            [
                ("Se SH0ES" if b else "Bez SH0ES"),
                fmt(d.alpha, 3),
                fmt(d.Fmax * 100, 2) + " %",
                fmt(left.Fmax * 100, 2) + " %",
                fmt(left.versus_fixed, 2),
                fmt(right.Fmax * 100, 2) + " %",
                fmt(right.versus_fixed, 2),
            ]
        )
table(
    551,
    ["Data", "α", "Maximum X", "Nižší X", "Δχ²", "Vyšší X", "Δχ²"],
    rows,
    [8, 137, 231, 304, 352, 435, 494],
    dy=21.4,
    high=(2, 5),
    size=10,
)
prose(
    724,
    "Každý řádek ukazuje nejlepší maximální podíl X a dva kontrolní výpočty při stejném α. Normalizaci X jsme posunuli o jednu lokálně odhadnutou směrodatnou odchylku a znovu přizpůsobili zbylých sedm parametrů. Δχ² se vztahuje k minimu v daném řádku. Body ukazují šířku minima bez předpokladu symetrického intervalu.",
    783,
    10.3,
    13.6,
)
cv.showPage()
# 3 | Audit
heading(
    3, "OPAKOVATELNOST    /    CLASS A CAMB", "Kontrola čtyř bodů původní studie", 22.6
)
prose(
    120,
    "Zdrojový archiv původní studie nebyl přiložen. Pro kontrolu jsme nezávisle upravili CLASS 3.4.5.0 a použili zaokrouhlené vstupy z její přílohy. Tabulka ukazuje χ² při stejných hodnotách parametrů, před novou optimalizací.",
    159,
)
rows = []
for i, lab in zip(ref.index, ["ΛCDM bez", "ΛCDM s", "X bez", "X s"]):
    orig = ref.loc[i]
    vals = rep[rep.tag == i].set_index("prec")
    rows.append(
        [
            lab,
            fmt(orig.H0, 3),
            fmt(orig.Dref, 3),
            fmt(vals.score[0], 3),
            sign(vals.score[0] - orig.Dref, 3),
            fmt(vals.score[1], 3),
            fmt(cam.loc[i].score, 3),
        ]
    )
table(
    175,
    ["Bod", "H₀", "Studie", "CLASS", "Rozdíl", "Jemněji", "CAMB"],
    rows,
    [8, 118, 190, 268, 332, 415, 497],
    dy=22.8,
    high=(2, 3),
    size=10.4,
)
prose(
    309,
    "Rozdíl porovnává výchozí CLASS se studií. Sloupec „Jemněji“ používá přesnější čočkování a hustší vzorkování spekter. CAMB 2.0.5 slouží jako druhý řešič. Absolutní χ² mezi těmito sloupci závisí i na numerice a použitých výchozích nastaveních.",
    353,
    10.3,
    13.7,
)
sub(380, "Co se podařilo zopakovat")
prose(
    403,
    "Akustický horizont r_d se ve čtyřech bodech v CLASS liší od vstupní tabulky o méně než 0,0001 Mpc. Maximum podílu X souhlasí na méně než 0,000001 celku. V CAMB se r_d liší o méně než 0,006 Mpc. Kontrolní spektrum Planck reprodukuje obě referenční hodnoty logaritmu věrohodnosti.",
    459,
)
prose(
    480,
    f"Změny jednotlivých parametrů v mezích zaokrouhlení posunuly v testu χ² až o {fmt(c0['max_jitter'], 3)}. Při jemnějším nastavení činil největší posun {fmt(c1['max_jitter'], 4)}. Z toho nelze určit, jakou část rozdílu proti původní studii způsobilo zaokrouhlení.",
    526,
)
sub(555, "Jak se změní skóre při nahrazení křivky konstantou")
rows = []
for i, label in [
    (0, "Výchozí CLASS"),
    (1, "Jemnější CLASS"),
    (2, "Jemnější + Halofit"),
]:
    f = fro[(fro.model == "constant") & (fro.prec == i)].set_index("plus")
    rows.append(
        [
            label,
            fmt(aud["replay"][i]["dchi_constant"], 3),
            fmt(f.loc[False].dscore_curve, 3),
            fmt(f.loc[True].dscore_curve, 3),
            fmt(f.loc[False].cmbdist, 3),
        ]
    )
table(
    571,
    ["Nastavení", "Beze změn", "Po úpravě bez", "Po úpravě s", "Vzdálenost d"],
    rows,
    [8, 210, 302, 386, 496],
    dy=22.5,
    high=(1,),
    size=10.0,
)
prose(
    684,
    "První číslo je Δχ² při přepnutí rychlosti v původním bodě X bez SH0ES. Další dvě porovnávají samostatně přizpůsobenou konstantu s původním tvarem. Parametry byly optimalizovány při jemnějším nastavení a v ostatních řádcích zůstaly pevné.",
    730,
    10.4,
    14,
)
prose(
    752,
    "Vzdálenost d je norma rozdílu spekter v jednotkách kovariance Planck bez SH0ES. Po přizpůsobení klesla přibližně z 2,17 na 0,50. Zbývající rozdíl je malý.",
    783,
    10.4,
    14,
)
cv.showPage()

# 4 | Targets
heading(
    4,
    "KOSMOLOGICKÉ CÍLE    /    RŮST STRUKTUR",
    "Dosáhne model obou cílových hodnot?",
    21.7,
)
free = u.loc["free"]
plus = v.loc["free"]
box(
    110,
    f"V nejlepším bodě bez SH0ES vyšlo H₀ = {fmt(free.H0, 2)} a S₈ = {fmt(free.S8, 3)}. Lokální měření posouvá H₀ na {fmt(plus.H0, 2)}, zatímco S₈ roste na {fmt(plus.S8, 3)}. Žádné z obou minim nedosahuje současně 73,5 a 0,790.",
    62,
)
rows = []
for k in models:
    d, p = u.loc[k], v.loc[k]
    rows.append(
        [
            labels[k],
            fmt(d.rd, 2),
            fmt(p.rd, 2),
            fmt(d.S8, 4),
            fmt(p.S8, 4),
            fmt(d.Om, 4),
        ]
    )
table(
    189,
    ["Model", "r_d bez", "r_d s", "S₈ bez", "S₈ s", "Ω_m bez"],
    rows,
    [8, 205, 272, 348, 416, 495],
    dy=22,
    high=(3,),
    size=10.4,
)
prose(
    317,
    "Akustický horizont r_d je v Mpc. S₈ = σ₈ √(Ω_m / 0,3) je zde předpověď z lineárního spektra hmoty. Žádné samostatné měření růstu struktur se do přizpůsobení nezapočítává.",
    349,
    10.1,
    13.6,
)
sub(373, "Co stojí vynucení cíle na kosmologických datech")
one = q[~q.free].sort_values("score").iloc[0]
hi = q[q.free & ~q.lock].sort_values("score").iloc[0]
pair = q[q.free & q.lock].sort_values("score").iloc[0]
rows = []
for d, name in [
    (one, "Pevné H₀, α = 1"),
    (hi, "Pevné H₀, volné α"),
    (pair, "Pevné H₀ a S₈"),
]:
    rows.append(
        [
            name,
            fmt(d.H0, 2),
            fmt(d.S8, 4),
            fmt(d.alpha, 3),
            fmt(100 * d.Fmax, 2) + " %",
            fmt(d.score, 2),
            sign(d.delta, 2),
        ]
    )
table(
    389,
    ["Omezení", "H₀", "S₈", "α", "Max. X", "χ²", "Δχ²"],
    rows,
    [8, 173, 237, 287, 367, 433, 496],
    dy=23,
    high=(2,),
    size=10.2,
)
prose(
    504,
    f"Testy vynechávají SH0ES. První řádek porovnáváme s minimem při α = 1, další dva s minimem při volném α. V posledním řádku připadá na spektra Planck zhoršení o {fmt(pair.cmb-free.cmb,2)}, na vzdálenosti DESI o {fmt(pair.bao-free.bao,2)} a na pomocné podmínky o {fmt(pair.pri-free.pri,2)}. Všechna minima pocházejí z lokálního hledání.",
    552,
    10.4,
    14.1,
)
sub(579, "Proč se po přidání SH0ES mění preference křivky?")
gain = v.loc["constant"].score - plus.score
dg = v.loc["constant"].local - plus.local
prose(
    604,
    f"Mezi konstantní a volnou rychlostí se celkové χ² snížilo o {fmt(gain, 2)}. Samotný příspěvek lokálního měření klesl o {fmt(dg, 2)}. Na součet ostatních příspěvků tak zbývá {fmt(gain - dg, 2)}. Toto rozdělení porovnává dva body optimalizované se SH0ES.",
    651,
)
limits = ll[ll.plus].sort_values("dchi").lo.to_numpy()
probes = checks[checks.test == "level"].sort_values("delta").delta.to_numpy()
prose(
    679,
    f"Po přidání SH0ES začíná oblast Δχ² ≤ 1 u α ≈ {fmt(limits[0], 3)} a oblast Δχ² ≤ 3,84 u α ≈ {fmt(limits[1], 3)}. Přímé kontroly v bodech získaných interpolací dávají {fmt(probes[0], 3)} a {fmt(probes[1], 3)}. Obě oblasti končí na horní fyzikální mezi.",
    724,
)
prose(
    752,
    "Tyto hodnoty popisují profil. Při nulovém podílu X nelze α vůbec určit. Hranice parametrů a výběr křivky zkoušené na podobných datech omezují výklad běžných hladin spolehlivosti.",
    782,
    10.1,
    13.8,
)
cv.showPage()
# 5 | Physics and reuse
heading(5, "PŘEDPOKLADY    /    ZDROJE", "Co model předpokládá a co z něj plyne", 21.6)
sub(124, "Dvě různé stavové rovnice")
prose(
    146,
    "Pokud je X samostatná barotropní tekutina s tlakem určeným hustotou a s = dp/dρ, platí dw/d ln a = 3(1 + w)(w − s). Při α = 1 na větvi s kladnou entalpií roste směrem do minulosti poměr její hustoty k záření podle mocninného zákona s exponentem −1,613. Pro významnou ranou složku je taková extrapolace problematická.",
    204,
    10.45,
    14,
)
prose(
    219,
    "Výpočty spekter používají samostatně zvolenou neadiabatickou tekutinu, nulové smykové napětí a nezávislou kosmologickou konstantu. Ze zachování energie plyne druhý vztah.",
    254,
    10.45,
    14,
)
equation(
    r"w_X=-1+1.444\,S(a),\qquad \rho_X=\rho_{X,i}\left[1+(a/a_t)^{4.20}\right]^{-4.332/4.20}",
    278,
    15.3,
)
prose(
    312,
    "Adiabatická derivace p′/ρ′ = w − 1,4(1 − S) se od s liší. Změna α při pevné hustotě neovlivní přímo akustický horizont. V jeho integrálu vystupuje rychlost zvuku ve fotonovém a baryonovém plazmatu.",
    348,
    10.45,
    14,
)
sub(371, "Důsledek pro skalární pole")
prose(
    394,
    "Pro hladké pole s lagrangiánem K(Z) − V(φ) označme Z kinetickou proměnnou a Y = ρ + p = 2Z K′. Na jedné stabilní větvi s K′ > 0 a s > 0 platí dY/dZ = K′(1 + 1/s) > 0. Stejnému Y tedy odpovídá stejné s.",
    438,
    10.45,
    14,
)
prose(
    451,
    f"Pro a/a_t = 0,5 a {fmt(aud['a_over_at'][1], 6)} je Y stejné, ale rychlosti na druhou se liší o {fmt(aud['ds_per_alpha'], 5)} α. V této rodině proto podmínkou projde jen α = 0. Pak vyhoví mocninná funkce K(Z) s exponentem {fmt(aud['K_power_for_constant'], 5)}. Obecnější lagrangián P(φ,Z) tím vyloučen není.",
    503,
    10.45,
    14,
)
sub(527, "Původ čísel a meze závěru")
prose(
    550,
    "Všechny čtyři koeficienty se po zaokrouhlení shodují s hodnotami v dřívějším výpočtu v tomto repozitáři. Tam byly vynuceny hodnoty H₀ = 73,5 a S₈ = 0,790 při jiném průběhu hustoty. Shoda dokládá předchozí výskyt čísel. Opětovné použití dat Planck a DESI omezuje nezávislost testu.",
    603,
    10.35,
    13.7,
)
prose(
    616,
    "Použili jsme zkrácenou věrohodnost Planck, dvě pásma nízkých multipólů teploty, τ = 0,054 ± 0,007, kalibraci 1 ± 0,0025 a 13 měření BAO z DESI DR2. Přídavná podmínka SH0ES je 73,04 ± 1,04. Chybí úplná polarizace na velkých úhlových škálách, samostatná rekonstrukce čočkování a průzkum posterioru.",
    675,
    10.35,
    13.7,
)
line(X, 679, R, 679)
src(
    698,
    "01",
    "Planck 2018  /  Kosmologické parametry a spektra",
    "https://arxiv.org/abs/1807.06209",
)
src(
    714,
    "02",
    "DESI DR2  /  Baryonové akustické oscilace",
    "https://arxiv.org/abs/2503.14738",
)
src(
    730,
    "03",
    "Riess a kol.  /  Lokální měření SH0ES, rovnice 10",
    "https://arxiv.org/pdf/2112.04510",
)
src(
    746,
    "04",
    "Lin a kol.  /  Akustická temná energie",
    "https://arxiv.org/abs/1905.12618",
)
src(
    762,
    "05",
    "Garriga a Mukhanov  /  Poruchy skalárního pole",
    "https://arxiv.org/abs/hep-th/9904176",
)
src(
    778,
    "06",
    "Kód, datové zdroje, tabulky a postup opakování výpočtu na GitHubu",
    "https://github.com/Softici-cz/the-universe-knowing-itself/tree/research/ede-sound-speed/experiments/ede-sound-speed/fixed-curve",
)
cv.showPage()
cv.save()
print(dest)
