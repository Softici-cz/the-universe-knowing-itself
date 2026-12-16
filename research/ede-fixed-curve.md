# Dokážou Planck a DESI rozlišit pokles rychlosti zvuku rané složky?

Pracovní studie z 16. prosince 2026. [Pětistránková zpráva s grafy](../experiments/ede-sound-speed/fixed-curve/output/pdf/Profil_amplitudy_alfa.pdf) · [Kód a postup reprodukce](../experiments/ede-sound-speed/fixed-curve/README.md) · [Výsledky](../experiments/ede-sound-speed/fixed-curve/results.csv) · [Profil α](../experiments/ede-sound-speed/fixed-curve/alpha.csv)

**Bez lokálního měření se ze zkoumaných dat nedá přesvědčivě určit ani směr změny rychlosti.** Rozpětí nejlepších χ² přes celý povolený interval α je 0,59. Většinu změny pozorovatelných veličin při změně rychlosti lze vyrovnat úpravou množství X a dalších parametrů. Při nulovém podílu X je α zcela neurčitelné.

## Co jsme testovali

Měřítkový faktor a je dnes roven jedné. Zadané čtyři koeficienty zůstaly pevné. Pro spojitý test jsme použili

$$
S(a)=[1+(0.000116/a)^{4.20}]^{-1}, \qquad s_\alpha(a)=\frac{c_s^2}{c^2}=0.444+0.427\alpha(1-S).
$$

Podmínka $0\leq s_\alpha\leq1$ dává $-1.039813\lesssim\alpha\lesssim1.302108$. Záporné hodnoty znamenají růst rychlosti. Nula je konstantní kontrola a jednička zadaná křivka. Horní mez odpovídá rané limitě $c_s=c$. Rychlost světla se nemění.

Barotropní tekutina s $s=dp/d\rho$ musí splňovat $dw/d\ln a=3(1+w)(w-s)$. Na větvi s kladnou entalpií pro původní křivku pak v rané limitě $\rho_X/\rho_r\propto a^{-1.613}$. Pro numerický test jsme přijali samostatnou hypotézu neadiabatické tekutiny s nulovým smykovým napětím podle dodané studie.

$$
w_X=-1+1.444S,\qquad
\rho_X=\rho_{X,i}[1+(a/a_t)^{4.20}]^{-4.332/4.20},\qquad
\frac{p'_X}{\rho'_X}=w_X-1.4(1-S).
$$

Tento model má samostatnou kosmologickou konstantu. Při pevném pozadí změna α nemění horizont zvuku fotonů a baryonů. Ovlivňuje tlakové poruchy X a spektra CMB. Zvlášť jsme již testovali [závislost na vlnovém čísle a smykové napětí](../experiments/ede-sound-speed/scale-stress/). Tuto širší parametrizaci zde nepoužíváme.

## Kontrola vstupů a konstantní rychlosti

Původní archiv studie nebyl přiložen. Nová implementace v CLASS 3.4.5.0 využívá původní veřejné soubory Planck a DESI s kontrolou otisků a čtyři zaokrouhlené vektory parametrů. Hodnoty χ² jsou pro pevné body. Sloupec CLASS používá výchozí numeriku.

| Bod | Dodaná studie | CLASS | Rozdíl | CAMB |
|---|---:|---:|---:|---:|
| ΛCDM bez SH0ES | 603,733 | 603,863 | +0,130 | 604,049 |
| ΛCDM se SH0ES | 621,894 | 621,772 | −0,122 | 622,059 |
| X bez SH0ES | 600,473 | 600,604 | +0,131 | 600,689 |
| X se SH0ES | 606,825 | 606,979 | +0,154 | 607,087 |

Výchozí CLASS reprodukuje všechny čtyři hodnoty horizontu $r_d$ s rozdílem do 0,0001 Mpc. V čistém adresáři jsme zopakovali sestavení a všech pět kontrol včetně konstantní rychlosti. Výsledné vektory reziduí souhlasily přesně. CAMB 2.0.5 ověřil šest pevných bodů s jiným řešičem a společnými daty. Rozdíly uvnitř zaokrouhlení jednotlivých vstupů vyvolaly při výchozím nastavení změnu χ² až o 0,130. S přesnějším čočkováním a hustším vzorkováním bylo maximum ve stejném testu 0,00153. Další profily používají jemnější nastavení.

Při výchozím nastavení a prosté záměně rychlosti za konstantu v dodaném bodě X bez SH0ES se χ² zhorší o 4,723 oproti udaným 4,75. Po novém přizpůsobení při jemné numerice je rozdíl jen 0,180. Vyhodnocení týchž nových bodů s výchozí numerikou dává 0,284 a se zapnutým Halofit 0,182. Při jemném nastavení klesne vzdálenost mezi CMB předpověďmi v jednotkách kovariance z 2,172 na 0,498.

## Nová lokální minima

D zahrnuje 613 pásem Planck Plik-lite v22, dvě pásma TT na nízkých multipólech, 13 vzdáleností DESI DR2 BAO a gaussovské podmínky na optickou hloubku a kalibraci. D+ přidává SH0ES z roku 2022 s hodnotou 73,04 ± 1,04 km/s/Mpc. S₈ je předpověď z lineárního spektra. Samostatná data růstu do D nevstoupila.

| Model | H₀ z D | H₀ z D+ | Maximum X z D | Maximum X z D+ | χ² pro D | χ² pro D+ | T |
|---|---:|---:|---:|---:|---:|---:|---:|
| ΛCDM | 68,44 | 68,80 | 0 % | 0 % | 604,44 | 622,53 | 4,25 |
| α = 0 | 69,43 | 70,43 | 2,41 % | 4,21 % | 601,20 | 609,86 | 2,94 |
| α = 1 | 69,78 | 70,94 | 3,29 % | 5,54 % | 601,02 | 607,31 | 2,51 |
| Volné α | 69,88 | 71,08 | 3,54 % | 5,90 % | 600,95 | 606,64 | 2,39 |

Pro každou datovou kombinaci se optimalizovalo na 13 hodnotách α a poté spojitě ze tří počátečních hodnot. Nejlepší nalezené body leží na horní hranici. Pokud se α omezí na původní úsek 0 až 1, je z vyhodnocených bodů nejlepší α = 1. Jeho výhoda oproti α = 0 činí 0,18 bez SH0ES a 2,55 se SH0ES. Uvolnění α nad jedničku přidá jen 0,07 a 0,67.

Pro D+ snižuje volné α vůči konstantě χ² o 3,219. Z toho 2,738 připadá na lokální člen, tedy přibližně 85 % rozdílu mezi těmito dvěma přizpůsobenými body. [Přímé řezy](../experiments/ede-sound-speed/fixed-curve/joint.csv) potvrzují u α = 0,858 a −0,218 rozdíly χ² 0,999 a 3,837. U D se celý přípustný interval vejde do Δχ² = 1. Statistika $T=\sqrt{\min\chi^2_{D+}-\min\chi^2_D}$ popisuje napětí mezi daty. Pokles T nelze vykládat jako důkaz nové složky.

## Lze současně získat H₀ = 73,5 a S₈ = 0,790?

Volné minimum D má S₈ = 0,8194. Po započtení SH0ES je to 0,8244. Níže jsou nová lokální minima při vynucení cílových hodnot na samotném D. Všechny rozdíly se vztahují k volnému minimu na D.

| Omezení | S₈ | Maximum X | Δχ² Planck | Δχ² DESI | Δχ² pomocné | Δχ² celkem |
|---|---:|---:|---:|---:|---:|---:|
| H₀ = 73,5 | 0,8340 | 10,30 % | 19,23 | 0,31 | 0,12 | 19,66 |
| H₀ = 73,5 a S₈ = 0,790 | 0,7900 | 8,33 % | 23,64 | 12,27 | 0,08 | 35,99 |

Při vysokém H₀ samotném vzniká ztráta převážně ve spektrech Planck. Když současně vyžadujeme menší S₈, vzroste zejména nesoulad se vzdálenostmi DESI. DESI zde měří BAO a na S₈ reaguje nepřímo přes ostatní parametry. [Druhý lokální výpočet](../experiments/ede-sound-speed/fixed-curve/confirm.csv) s novými derivacemi dal pro společný cíl Δχ² = 35,991. Pro srovnání s dodanou studií vyšla při α = 1 a H₀ = 73,04 ztráta 17,76 proti vlastnímu minimu tohoto tvaru.

## Souvislost se skalárním polem

Pro hladké $P=K(Z)-V(\phi)$ a kinetickou proměnnou $Z=\dot\phi^2/2$ platí $Y=\rho_X+p_X=2ZK_{,Z}$ a $dY/dZ=K_{,Z}(1+1/s)>0$ na souvislé stabilní větvi. Stejné Y tedy vyžaduje stejné s. V našem pozadí je Y stejné při $a/a_t=0.5$ a $1.953274621$. Rozdíl s je $0.380762451\alpha$. Argument vylučuje každé nenulové α v této omezené třídě polí. Pro α = 0 vyhoví $K(Z)\propto Z^{(1+1/0.444)/2}$ na větvi s kladným Z. Rekonstrukce obecnějšího pole ani jeho globální stabilita se zde netestovaly.

## Nezávislost a další testy

V [předchozím profilu](../experiments/ede-sound-speed/profiles.csv) má řádek `v_pair` počáteční hodnotu 0,870615878, rozdíl 0,426616431, měřítko 2,321230449 / 20001 = 0,00011605572 a exponent 4,197260728. Po zaokrouhlení souhlasí všechny čtyři koeficienty. Tehdy byly vynuceny H₀ a S₈ a použil se jiný průběh hustoty. Shoda dokládá výskyt těchto čísel v dřívějším výpočtu. Jejich původ v samostatné studii tím není prokázán.

Výsledky jsou průzkumné. Věrohodnost je komprimovaná, nízké multipóly polarizace nahrazuje podmínka na τ a oba výzkumy používají překrývající se data. Neproběhlo plné vzorkování posterioru, kompletní vyhodnocení CMB ani nové přizpůsobení s nezávislými spektry. Pro následný test má smysl předem určit srovnávané tvary a ověřit jejich předpovědi na dosud nepoužitých datech s ošetřením společné oblohy.

[Planck 2018](https://arxiv.org/abs/1807.06209) · [DESI DR2](https://arxiv.org/abs/2503.14738) · [SH0ES 2022, rovnice 10](https://arxiv.org/pdf/2112.04510) · [Akustická temná energie](https://arxiv.org/abs/1905.12618) · [Poruchy pole](https://arxiv.org/abs/hep-th/9904176) · [Statistiky napětí](https://arxiv.org/abs/2107.10291)
