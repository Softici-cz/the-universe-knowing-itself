# R₂ a zbývající doba do konce úlohy

[Issue #20](https://github.com/Softici-cz/the-universe-knowing-itself/issues/20) · Pracovní výsledek z 18. prosince 2026

**Kdy lze z času do dalšího kroku odhadnout čekání ve frontě?** Pro dvourozměrný model skokového růstu vychází limitní poměr $R_2 \approx 0{,}2993920283400994$. Při zkoušce na dvou reálných záznamech bylo přesnější odhadnout poměr z první části záznamu. Tvrzení o dosud neznámé univerzální konstantě zůstává otevřené.

## Jak zkontrolovat číslo

Z kořene repozitáře spusťte v Pythonu 3.10 nebo novějším

~~~sh
python experiments/issue-20-r2-waiting/r2_reference.py
python experiments/issue-20-r2-waiting/r2_reference.py --digits 330
~~~

[Samostatný skript](r2_reference.py) pracuje s přesnými zlomky. Nepotřebuje instalovat balíčky ani načítat dřívější výsledky. Výchozí zaokrouhlení obou limit na 30 platných číslic má chybu nejvýše $5\cdot10^{-31}$.

| Intenzita při poloměru $r$ | Limitní poměr |
|---|---|
| $\beta+ar^2$ | 0,299392028340099406923857639590 |
| $\max(\beta,ar^2)$ | 0,325910574849532919727147237271 |

Čtverec začíná s rovnoměrným poloměrem na $(0,1)$. Po každém exponenciálním čekání se zvětší o vzdálenost rovnoměrného bodu uvnitř čtverce od středu v maximové normě. První dosažení nebo překročení poloměru 1 ukončí úlohu. Označíme doby mezi skutečnými skoky $\tau_i$ a $T=\sum_i\tau_i$. Pro intenzitu danou součtem definujeme

$$
R_2=\lim_{\beta/a\to0^+}
\frac{\mathbb E\sum_i\tau_i^2}{\mathbb E T^2}.
$$

Obě pravidla mají stejnou dynamiku při $\beta=0$. Odlišné výsledky ukazují, proč je důležitý také způsob přiblížení ke kritickému bodu.

## Jak ověřit součet řady

Při jednom skoku se poloměr násobí $Y=1+\sqrt U$, kde $U$ má rovnoměrné rozdělení na jednotkovém intervalu. Nechť $W_n$ je součin $n$ nezávislých kopií $Y$ a $b_s=\mathbb E Y^{-s}$. Po integraci přes rovnoměrný počátek a změně měřítka $u=r\sqrt{a/\beta}$ má střední doba kroku v jednotkách $1/\beta$ tvar $g(u)=1/(1+u^2)$. Příspěvek dvojice kroků vzdálených $n$ hranic obsahuje překryv

$$
\int_0^\infty g(u)g(zu)\,du=\frac{\pi}{2(1+z)}.
$$

Stejný krok přispěje dvojnásobkem čtverce střední doby. Pro různé kroky se obě pořadí počítají také dvakrát. Společný faktor ze součtu přes počáteční krok je $\sum_{i\ge0}b_1^i$. Po vykrácení a rozvoji v nezáporných dvojicích získáme pro $L_s=b_s/(1-b_s)$

$$
R_2^{-1}=1+2\sum_{n\ge1}\mathbb E\frac{1}{1+W_n}
=1+2\sum_{k\ge0}(L_{2k+1}-L_{2k+2}).
$$

Pro druhé pravidlo platí $g(u)=\min(1,u^{-2})$ a překryv je $2/z-2/(3z^2)$ pro $z\ge1$. Převrácený poměr je $1+(3L_1-L_2)/2$.

Kontrolní výpočet používá $b_1=2(1-\ln2)$, $b_2=2\ln2-1$ a pro $s\ge3$ přesně $b_s=2(1-s\,2^{1-s})/[(s-1)(s-2)]$. Od lichého indexu $m$ nahradíme $L_s$ racionální funkcí $2/[s(s-3)]$. Rozklad na dva zlomky převádí zbytek na střídavé harmonické řady. Chyba v součtu rozdílů před násobením dvěma je nejvýše $2^{6-m}/(m-2)$. Plyne z vynechané části integrálu pro $b_s$, omezené $2^{3-s}/(s-2)$, a z meze 4 pro derivaci $b/(1-b)$ na tomto ocasu. Skript ohraničí $\ln2$ geometrickým odhadem zbytku řady pro $2\,\mathrm{atanh}(1/3)$ a vyžaduje shodné zaokrouhlení obou konců intervalu.

## Co měříme v praxi

Při náhodné kontrole během aktivní práce je průměr do další události $w=\sum\tau_i^2/(2\sum\tau_i)$ a do konce probíhající úlohy $v=\sum T^2/(2\sum T)$. Každý úsek přispívá plochou trojúhelníku pod křivkou zbývajícího času. Záznam musí obsahovat poslední krok každé úlohy, prostoje se vynechávají. Průměr poměrů po úlohách má jiný význam.

Pro stabilní frontu M/G/1 s Poissonovými příchody, jedním obsluhujícím, nezávislými stejně rozdělenými obsluhami nezávislými na příchodech a obsluhou v pořadí příchodu je při známém využití $\rho$ střední čekání před zahájením obsluhy

$$
\mathbb E W_q=\frac{\rho}{1-\rho}\,v
\simeq \frac{\rho}{1-\rho}\,\frac{w}{R_2}.
$$

Poslední aproximace závisí na modelu. Jestliže do dalšího kroku zbývá v průměru 100 ms a využití je 75 %, vychází čekání přibližně 1,002 s.

| Zkouška | Výsledek | Omezení |
|---|---|---|
| První průzkum | 120 různých výsledků | Pracoval s původním kritériem shody mezi různými systémy. |
| Opravené kritérium | Pět poruch zvládlo 20 z 50 základů a samostatně 10 z 10 v doplňku F. Celkem 21 různých stabilních hodnot. | Shoda je podmíněna třídou poruch. |
| Odhad čekání | Na 1 000 nových dávkách po 100 000 obsluhách klesla odmocnina průměrné čtvercové relativní chyby z 5,11 % na 3,45 %. | S hodnotou 0,30 vyšlo 3,44 %. Vyšší přesnost čísla zde nepřinesla prokazatelnou výhodu. |
| Změna časování | Poměr rozlišil součet a maximum intenzit v 1 189 z 1 200 dávek. | Při známém časovém měřítku stačil průměr délky kroku. |
| Skutečné vstupy | U dvou záznamů s vlastním rostoucím oknem vycházely průměry 0,3370 a 0,3379. | Po 12 opakováních na scénu zůstávají k dispozici jen dvě scény. |

## Reprodukční podklady

Všechny tři archivy obsahují původní výpočty, dokumentaci, výstupy a vnitřní seznam SHA-256. Pro přímé čtení jsme z nich vedle archivů vybrali zprávy, registry, zdrojové soubory a kontrolní tabulky. Vnitřní cesty v jednotlivých návodech se vztahují k rozbaleným archivům.

| Fáze | Zpráva | Data a kontrola | Úplný archiv |
|---|---|---|---|
| První dvě kola | [Hledani_konstanty.pdf](search/output/pdf/Hledani_konstanty.pdf) | [120 definic](search/Registr_struktur.csv) · [oddělení tříd](search/universality/audit/box_gaps.md) | [Reprodukce_vyzkumu.zip](search/Reprodukce_vyzkumu.zip) |
| Nové kritérium | [Univerzalita_za_poruch.pdf](stability/output/pdf/Univerzalita_za_poruch.pdf) | [360 pravidel](stability/Registr_poruch.csv) · [vyřazené návrhy](stability/v2/ledger/rejected.csv) · [330 číslic](stability/v2/data/stabilni.txt) | [Reprodukce_poruch.zip](stability/Reprodukce_poruch.zip) |
| Aplikace | [Vyuziti_R2.pdf](applications/Vyuziti_R2.pdf) | [Odvození](applications/MATEMATIKA.md) · [kalkulačka](applications/Kalkulacka_R2.html) · [kód testu](applications/efficiency.cpp) | [Reprodukce_R2.zip](applications/Reprodukce_R2.zip) |

**Kalkulačka.** Uložte HTML soubor a otevřete ho v prohlížeči. Funguje offline. Přijímá i délky kroků v milisekundách po jednotlivých úlohách. Výsledek závisí na předpokladech uvedených v kalkulačce.

**Rychlá kontrola.** Následující příkazy z kořene repozitáře vyžadují pouze standardní knihovnu Pythonu. První kontroluje oba stupně kontrolních součtů, souhlas přiložených kopií s archivy, původní i nové porovnání a z dílčích dat znovu spočítá chyby, rozlišení časování a výsledky obou kamerových záznamů. Druhý navíc obnoví všechny tři úplné projekty v nové složce. Zvolte dosud neexistující cestu.

```sh
python experiments/issue-20-r2-waiting/verify.py
python experiments/issue-20-r2-waiting/verify.py --extract ../r2-reproduction
```

**Přepočet experimentů.** V samostatných prostředích s příslušnými požadavky zvolte v rozbalené složce požadovanou fázi. Příkazy níže jsou určeny ke spuštění vždy ze složky dané fáze. Výpočet obnovuje soubory, pracujte na kopii. Výchozí kontrola používá již archivované výsledky. Úplný přepočet má volbu `--full` a může vyžadovat stažení externích dat.

| Složka | Kontrola | Podrobnosti |
|---|---|---|
| `search` | `python reproduce.py --integrity` | [První průzkum](search/README.md) |
| `stability` | `python v2/run.py --integrity` | [Pět poruch](stability/README.md) |
| `applications` | `python run.py --integrity` | [Použití R₂](applications/README.md) |

V archivu zůstávají i velké mezivýsledky, například tabulka `applications/results/synthetic.csv`. Původní datové soubory kamery a úplný výpis OEIS nejsou součástí repozitáře. Ukládáme postup získání, kontrolní součty a výsledky. Podklady obsahují pouze studii a její reprodukční soubory.

### Co si přečíst před replikací

- [Opravený protokol](stability/v2/universality/protocol.md) a [doplněk F](stability/v2/universality/protocol_F.md) odlišují shodu nezávislých metod na 50 číslicích od shody každé poruchy se základem na 30 číslicích.
- [Definice F](stability/v2/spec/F/spec.md), [první řešitel](stability/v2/solve/F/solve.py), [nezávislá metoda](stability/v2/check/F/verify.py), [konečné meze a asymptotika](stability/v2/extension/README.md) a [oponentura](stability/v2/skepticF/audit.md) dokumentují matematické předpoklady.
- [Rozsah filtru](stability/v2/filter/MEZE.md) zachycuje přesné meze testů i otevřené kombinace. Absence zásahu nedokazuje algebraickou nezávislost.
- [Plán](applications/plan.md), [doplňkové zkoušky](applications/followup.md) a [ověření na nových semenech](applications/efficiency.md) rozlišují průzkum a následné hodnocení. Výsledky zahrnují [chybu odhadů](applications/results/efficiency_summary.csv), [párový bootstrap](applications/results/paired.json), [diagnostiku časování](applications/results/clock_summary.csv) a [přenos kalibrace](applications/results/transfer.csv).

## Zdroje a otevřená kontrola

- [Gallager, kap. 4, rovnice (4.15)](https://ocw.mit.edu/courses/6-262-discrete-stochastic-processes-spring-2011/931ffa0940899c27f34b71ad64fd2bb0_MIT6_262S11_chap04.pdf#page=14) a [Virtamo, M/G/1](https://ecs.syr.edu/faculty/fawcett/handouts/CSE681summer/Lecture10/queueNotes/E_lect11.pdf#page=2) popisují obecné vztahy pro zbývající dobu a čekání.
- [Minchev a Savov, rovnice (4.4)](https://arxiv.org/pdf/2308.11363#page=12) poskytují obecný funkcionál, jehož specializací je poměr F. Z toho neplyne dřívější publikace konkrétní hodnoty.
- [Mueggler a kol., The Event-Camera Dataset and Simulator](https://rpg.ifi.uzh.ch/davis_data.html) jsou zdrojem měření DAVIS240C. Pravidlo rostoucího okna jsme aplikovali nad staženými událostmi.
