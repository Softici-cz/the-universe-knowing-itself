"""Generate the Czech research report from the joined data. Run from the archive root."""
from pathlib import Path
import json,csv,math,io
from decimal import Decimal as D, getcontext
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A4
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from html import escape
getcontext().prec=800
def read(p):return json.loads(Path(p).read_text())
ROOT=Path(__file__).resolve().parent
def j(k):return read(ROOT/'results'/(k+'.json'))
def rows(k):
    with open(ROOT/'results'/(k+'.csv')) as f:return list(csv.DictReader(f))
q=j('checks')['queue']; sim=j('checks')['simpy']; n=j('numbers')
eff={i['method']:i for i in rows('efficiency_summary')}
clock={i['method']:i for i in rows('clock_summary')}
cam={(i['sequence'].split('_')[1],i['scenario']):i for i in rows('replay_summary') if float(i['alpha'])==0.001}
ts={(i['sequence'].split('_')[1],i['scenario']):i for i in rows('transfer') if float(i['alpha'])==0.001}
def fmt(z,d=2):return f'{float(z):.{d}f}'.replace('.',',')
def pr(z,d=2):return fmt(z,d)+' %'
def pc(z,d=2):return pr(float(z)*100,d)
root=Path('/usr/share/fonts/truetype')
for tag,filename in [('Body','dejavu/DejaVuSans.ttf'),('Bold','dejavu/DejaVuSans-Bold.ttf'),
                     ('Display','noto/NotoSerifDisplay-Bold.ttf'),('Mono','dejavu/DejaVuSansMono.ttf'),
                     ('Ital','dejavu/DejaVuSans-Oblique.ttf'),('Head','noto/NotoSans-Bold.ttf')]:
    pdfmetrics.registerFont(TTFont(tag,str(root/filename)))
pdfmetrics.registerFontFamily('Body',normal='Body',bold='Bold',italic='Ital',boldItalic='Bold')
W,H=A4;M=40;R=W-M;T=R-M
file=ROOT/'Vyuziti_R2.pdf'
file.parent.mkdir(exist_ok=True,parents=True)
cv=canvas.Canvas(str(file),pagesize=A4,invariant=1)
cv.setTitle('K čemu slouží poměr R₂ v praxi')
cv.setAuthor('RESEARCH')
ink='#142E42';dark='#142A38';teal='#00756D';coral='#AE4728';muted='#4E6575'
line='#CFDCE0';pale='#E9F5F2';cream='#FDF1E8';fog='#F3F6F8'
def col(s):return colors.HexColor(s)
def text(x,y,s,font='Body',size=10,fill=ink,align='l',limit=None):
    s=str(s)
    wid=pdfmetrics.stringWidth(s,font,size)
    if limit is not None and wid>limit+.1:print('OVERWIDE',page,round(y),round(wid-limit,1),s[:95])
    cv.setFont(font,size);cv.setFillColor(col(fill))
    {'l':cv.drawString,'c':cv.drawCentredString,'r':cv.drawRightString}[align](x,H-y,s)
def rect(x,top,w,h,fill):
    cv.setFillColor(col(fill));cv.rect(x,H-top-h,w,h,fill=1,stroke=0)
def ln(x1,y1,x2,y2,f=line,w=.7):
    cv.setLineWidth(w);cv.setStrokeColor(col(f));cv.line(x1,H-y1,x2,H-y2)
def para(y,s,size=10.4,x=M,width=T,fill=ink,leading=None,font='Body',stop=None):
    st=ParagraphStyle('p',fontName=font,textColor=col(fill),fontSize=size,leading=leading or size*1.48,spaceBefore=0,spaceAfter=0,splitLongWords=0)
    p=Paragraph(s,st);w,h=p.wrap(width,1000);p.drawOn(cv,x,H-y-h)
    if stop and y+h>stop: print('OVERTALL',page,y,round(y+h-stop,1),s[:65])
    return y+h
def h2(y,s):text(M,y,s,'Head',14,ink,limit=T)
def tag(y,s,c=teal):text(M,y,s,'Bold',8.4,c)
def box(y,title,s,h=83,alt=False):
    bg,fg=(cream,coral) if alt else (pale,teal)
    rect(M,y,T,h,bg);rect(M,y,3,h,fg)
    text(M+14,y+20,title,'Bold',10.3,fg,limit=T-29)
    para(y+28,s,9.7,M+14,T-27,ink,14.4,stop=y+h-7)
def start(n,sl,title,sub,sz=25):
    global page
    page=n
    cv.bookmarkPage('p'+str(n));cv.addOutlineEntry(sl,'p'+str(n))
    rect(M,26,17,3,teal);text(M+25,31,'RESEARCH     /     EXPERIMENTÁLNÍ MATEMATIKA','Bold',8.1,teal)
    text(R,31,'18. 12. 2026','Body',8.4,muted,'r')
    ln(M,43,R,43)
    text(M,69,str(n).zfill(2)+'    '+sl.upper(),'Bold',8.7,coral,limit=T)
    text(M,105,title,'Display',sz,ink,limit=T)
    para(121,sub,11,fill=muted,leading=16.2,stop=174)
def finish():
    ln(M,799,R,799)
    text(M,817,'Čekání a časování událostí    /    praktický test R₂','Body',8.1,muted)
    text(R,817,f'{page}   /   5','Bold',8.5,teal,'r')
    cv.showPage()
def table(y,heads,rows,widths,height=23,fonts=None,fs=9.0,aligns=None):
    assert abs(sum(widths)-T)<1
    fonts=fonts or ['Body']*len(widths);aligns=aligns or ['l']*len(widths)
    for i,rec in enumerate([heads]+rows):
        top=y+i*height
        rect(M,top,T,height,ink if not i else fog if i%2 else '#FFFFFF')
        x=M
        for j,(s,w) in enumerate(zip(rec,widths)):
            align=aligns[j]
            text(x+7 if align=='l' else x+w-7,top+height/2+(3 if i else 2.8),s,fonts[j] if i else 'Bold',fs if i else 8.3,('#FFFFFF' if not i else teal if j==0 else ink),align,w-13)
            x+=w
    bottom=y+(1+len(rows))*height
    ln(M,bottom,R,bottom)
    return bottom
def urlrow(y,n,title,desc,url):
    text(M,y,n,'Bold',9.4,teal);text(M+26,y,title,'Bold',9.5,ink,limit=T-26)
    text(M+26,y+14,desc,'Body',8.6,muted,limit=T-26)
    cv.linkURL(url,(M,H-y-17,R,H-y+10),relative=0,thickness=0)
def band(y,s):
    rect(M,y,T,35,fog);text(W/2,y+22,s,'Body',11,ink,'c',T-16)
def dot(x,y,c,r=3.0):
    cv.setFillColor(col(c));cv.circle(x,H-y,r,fill=1,stroke=0)
def p1():
    start(1,'Praktický výsledek','Co lze předpovědět z dílčích kroků',
      'V simulované frontě jsme z časů mezi událostmi dokázali odhadnout čekání přesněji než ze souhrnných dob obsluhy. Přínos závisí na mechanismu, který události vytváří.',23.6)
    rr=j('paired')['reduction_rms']
    for ix,(s,v) in enumerate([(pr(eff['total']['rms']),'chyba z celých úloh'),(pr(eff['R2']['rms']),'chyba z dílčích kroků'),(pr(rr['value'],1),'relativní pokles chyby')]):
        x=M+ix*T/3
        if ix:ln(x-8,178,x-8,223)
        text(x,201,s,'Display',25,teal);text(x,219,v,'Body',8.9,muted)
    ln(M,236,R,236)
    h2(264,'Jak se změní odhad po ztrátě záznamů')
    para(276,'Porovnali jsme 1 000 nových dávek po 100 000 obsluhách. V každé dávce používají všechny metody stejné úlohy. Kratší pruh znamená menší chybu.',9.95,stop=317)
    x0=M+189;w=T-246
    for i,(tag,label,c) in enumerate([('total','Celá doba obsluhy',ink),('R2','Dílčí kroky s R₂',teal),('point30','Dílčí kroky s číslem 0,30',teal),('missed10','Výpadek 10 % bez korekce',coral),('corrected10','Výpadek 10 % s korekcí',teal)]):
        y=338+i*31
        v=float(eff[tag]['rms'])
        text(M,y,label,'Body',9.4,ink,limit=184);rect(x0,y-9,w,11,fog);rect(x0,y-9,w*v/10,11,c)
        text(R,y,pr(v),'Bold',9.4,c,'r')
    para(477,'Metrikou je odmocnina průměrné čtvercové relativní chyby. U výpadku předpokládáme známou pravděpodobnost ztráty každé vnitřní události. Dokončení úloh zůstávají zaznamenaná.',8.8,fill=muted,stop=519)
    box(529,'Kde poměr pomohl',
        'Při využití 75 % vychází ve studovaném systému čekání přibližně jednu sekundu. Časy dílčích kroků omezují kolísání odhadu mezi dávkami. V '+str(j('paired')['paired']['wins'])+' z 1 000 dávek poskytly přesnější odhad než časy celých úloh.',91)
    h2(653,'Kolik číslic skutečně potřebujeme')
    para(666,'Hodnota R₂ = '+fmt(n['R'],11)+' dává přesnou limitní předpověď pro zkoumanou třídu. Při této velikosti vzorku stačilo zaokrouhlení na 0,30. Rozdíl chyb obou odhadů byl jen 0,009 procentního bodu. Párový 95% interval od −0,004 do 0,021 zahrnuje nulu.',9.8,stop=731)
    para(737,'<b>Pro nasazení.</b> U dvou záznamů událostní kamery vedl pevný poměr k podhodnocení čekání. Nejdříve ověřte předpoklady na samostatném vzorku vlastních dat.',9.7,stop=788)
    finish()
def p2():
    start(2,'Převod a předpoklady','Od další události k celé úloze',
       'Představte si kontrolu, která přijde v náhodném okamžiku během práce. Dlouhé úseky zastihne častěji než krátké. Proto potřebujeme druhé momenty časů.')
    h2(191,'Co se měří')
    para(204,'Časy kroků označíme τᵢ a celkovou dobu obsluhy T. Střední čekání do dalšího kroku označíme w a zbývající čas do dokončení běžící úlohy v. Ze souvislého záznamu dokončených úloh dostaneme oba průměry přesně [1]. Časy nečinnosti vynecháváme.',9.85,stop=271)
    band(268,'w = Σ τᵢ² / (2 Σ τᵢ)               v = Σ T² / (2 Σ T)               R = w / v')
    para(317,'Každý úsek délky τ přispívá k integrálu zbývajícího času plochou trojúhelníku τ²/2. Součty ve vzorcích zahrnují všechny kroky či úlohy. Průměr poměrů počítaných po jednotlivých úlohách by dával jiný výsledek.',9.75,stop=386)
    h2(397,'Kdy do výpočtu vstupuje R₂')
    para(410,'V modelu F01 roste čtverec s náhodným počátečním poloměrem. Podnět uvnitř čtverce zvětší poloměr o vzdálenost bodu od středu v maximové normě. V homogenní verzi má čekání při poloměru r exponenciální rozdělení s intenzitou β + ar². Úloha končí při dosažení jednotkového poloměru. Při β/a blízkém nule se w/v blíží R₂.',9.8,stop=500)
    para(494,'Pro stabilní frontu s jediným obsluhujícím, nezávislými stejně rozdělenými obsluhami, Poissonovými příchody nezávislými na obsluze a pořadím podle příchodu platí při využití ρ Pollaczekův–Chinčinův vzorec [2].',9.75,stop=563)
    band(556,'E[čekání ve frontě] = ρ v / (1 − ρ)  ≈  ρ w / ((1 − ρ) R₂)')
    box(610,'Příklad s kontrolou po náhodném příchodu',
        'Zbývá-li do dalšího kroku v průměru 100 ms, vychází do dokončení přibližně '+fmt(q['prediction']*1000/3,1)+' ms. Při využití 75 % vychází střední čekání ve frontě '+fmt(q['prediction'],3)+' s. Výsledek nezahrnuje dobu vlastní obsluhy příchozího.',92)
    para(721,'<b>Co musí být známé.</b> Pro výpočet stačí změřit w a využití ρ. Identifikátory úloh lze vynechat, pokud zaznamenáte všechny konce kroků včetně závěrečných a umíte vyloučit prostoje. Před nasazením ověřte na označených úlohách, že w/v skutečně odpovídá R₂.',9.6,stop=786)
    finish()
def p3():
    start(3,'Nezávislé kontroly','Jak přesný je odhad čekání',
      'Ve zkoušce byla intenzita pomocných podnětů β = 5 za sekundu, a = 50 000 za sekundu a využití 75 %. Počáteční poloměr se losoval rovnoměrně mezi nulou a jednou.')
    h2(192,'Samostatná simulace celé fronty')
    para(205,'V každém ze 40 nezávislých proudů jsme po 100 000 úvodních obsluhách vyhodnotili milion dalších. Skutečné čekání jsme počítali rekurzí z délek obsluhy a mezer mezi příchody.',9.8,stop=253)
    tab=[['Meze při β/a = 0,0001','1,00835 až 1,00846 s','Analytický odhad zbytku řady'],
        ['Přímá simulace',fmt(q['test_wait'],4)+' s','95% interval '+fmt(q['ci_lo'],3)+' až '+fmt(q['ci_hi'],3)+' s'],
        ['Z kroků s R₂',fmt(q['prediction_next'],4)+' s','Změřená doba do dalšího kroku'],
        ['Z intenzity β a R₂',fmt(q['prediction'],4)+' s','Předpokládá znalost β'],
        ['Exponenciální obsluha',fmt(q['exp_wait'],4)+' s','Jiný model se stejnou střední dobou']]
    table(256,['Postup','Čekání','Podklad'],tab,[138,137,240],23,['Body','Bold','Body'],8.55)
    para(408,'Obsluha trvala v průměru '+fmt(1000*q['mu'],2)+' ms. Vzácné dlouhé úlohy přesto prodloužily čekání přibližně na sekundu. S exponenciálním rozdělením doby obsluhy téhož průměru by se čekalo jen asi 24 ms.',9.7,stop=470)
    h2(486,'Proč jsme pro úvodní graf použili jiný vzorek')
    para(500,'Přínos odhadu z kroků jsme nejdříve pozorovali při průzkumu. Teprve poté jsme vymezili nový test na 100 milionech obsluh. Jeho cílová hodnota pochází z analytických mezí. Rozdíl mezi krajními volbami cíle mění odhad relativního zlepšení o méně než 0,03 procentního bodu.',9.75,stop=582)
    rr=j('paired')['reduction_rms']
    box(581,'Nejistota a náklady měření',
        'Párový bootstrap s 20 000 výběry dává 95% interval poklesu chyby od '+pr(rr['lo'],1)+' do '+pr(rr['hi'],1)+'. U 100 milionů úloh jsme zpracovali přibližně '+fmt(j('paired')['paired']['events']/1e6,1)+' milionu kroků. Úspora počtu uložených záznamů záleží na tom, zda se součty počítají průběžně.',102)
    para(703,'<b>Samostatný výpočet v SimPy [3].</b> Při simulaci dvou nezávislých časovačů v 1,2 milionu cyklů vyšel poměr '+fmt(sim['R']['est'],4)+' s přibližným 95% intervalem '+fmt(sim['R']['lo'],4)+' až '+fmt(sim['R']['hi'],4)+'. Referenční hodnota R₂ leží uvnitř. Interval zachycuje náhodnost simulace při daném modelu.',9.8,stop=786)
    finish()
def p4():
    start(4,'Kontrola simulátorů','Když počet kroků nestačí',
        'Testovací program záměrně nahradil součet dvou intenzit jejich maximem. Místa skoků vybíral stejným způsobem. Ověřovali jsme, zda chyba zůstane patrná i při změně rychlosti.')
    h2(192,'Jak odhalit chybné slučování intenzit')
    para(205,'Ve dvou testovaných režimech očekáváme poměry '+fmt(n['R'],6)+' a '+fmt(n['Rmax'],6)+'. Rozhodovací hranice '+fmt(n['threshold_clock'],6)+' je jejich střed. Zkoušeli jsme šest pravidel F01 při β/a = 0,001. Každá z 1 200 hodnocených dávek obsahovala 100 000 cyklů.',9.85,stop=271)
    tags=[('analytic','R₂ a druhá teoretická hodnota'),('approx','S číslem 0,30 místo R₂'),('cv','Variační koeficient délek úloh'),('count','Počet kroků na úlohu'),('wait','Průměr délky kroku při stálé rychlosti'),('wait_rescaled','Průměr při proměnlivém měřítku')]
    table(278,['Ukazatel','Falešný poplach','Přehlédnutí','Správně'],
      [[label,clock[k]['FP'],clock[k]['FN'],pc(clock[k]['accuracy'],1)] for k,label in tags],
      [238,107,91,79],23,['Body','Body','Body','Bold'],8.75,['l','r','r','r'])
    para(452,'Každá třída má 600 dávek. U srovnávacích ukazatelů jsme práh odvodili z dalších 240 dávek. Při dodatečné změně jednotného měřítka časů každé dávky náhodným faktorem mezi 0,1 a 10 se poměr nemění. Rozdílné měřítko jednotlivých kroků jsme netestovali.',9.65,stop=525)
    h2(541,'Chybějící záznamy mají podobný účinek')
    para(554,'Pokud se ztratí hranice mezi dvěma čekáními, jejich časy se sečtou. Součet čtverců vzroste. Při známé, nezávislé ztrátě 10 % vnitřních událostí vychází teoreticky '+fmt(n['R10'],6)+'. V hlavním běhu u šesti pravidel vyšlo ze všech dávek dohromady 0,32374.',9.8,stop=629)
    box(634,'Co z odchylky vyvodit nelze',
       'Při rozlišování úplných záznamů od 10% ztráty poměr zachytil 522 ze 600 poškozených dávek a u 63 úplných spustil falešný poplach. Počet kroků v tomto testu rozlišil všechny dávky. Poměr sám nerozpozná příčinu odchylky.',98,True)
    para(749,'Výsledek 99,1 % patří k záměrně vložené chybě časování. Na jiný typ chyby nebo jiný systém jej nelze automaticky přenášet.',8.8,fill=muted,stop=789)
    finish()
def p5():
    start(5,'Přehrání naměřených dat','Co změnil skutečný vstup',
      'Nad dvěma záznamy kamery DAVIS240C [4] jsme spustili vlastní algoritmus zvětšování okna. Zkouška se týká zpracování záznamu. Neslouží k určení vlastnosti kamery.',24.5)
    h2(193,'Průměrný poměr čekání v hlavním režimu')
    labels=[('rotation','real','Rotace'),('rotation','permuted','Rotace po promíchání'),('translation','real','Posun'),('translation','permuted','Posun po promíchání')]
    x0=M+145;x1=R-64
    X=lambda v:x0+(float(v)-.28)/.08*(x1-x0)
    for i in range(5):
        val=.28+i*.02
        ln(X(val),235,X(val),362)
        text(X(val),380,fmt(val),'Body',8.4,muted,'c')
    ref=X(n['R']);ln(ref,226,ref,360,teal,1.3);text(ref,218,'R₂','Bold',9.4,teal,'c')
    for i,(seq,kind,label) in enumerate(labels):
        y=248+i*33;rec=cam[(seq,kind)]
        clr=coral if kind=='real' else teal
        text(M,y+3,label,'Body',9.1,ink,limit=141)
        ln(X(rec['min_R']),y,X(rec['max_R']),y,clr,1.7)
        dot(X(rec['mean_R']),y,clr,4.1)
        text(R,y+3,fmt(rec['mean_R'],4),'Bold',9.8,clr,'r')
    para(396,'Bod značí průměr a úsečka rozpětí dvanácti přehrání stejných dat s odlišnými losy. Při promíchání jsme zachovali časy a soubor poloh, změnili jsme jejich přiřazení. Každé opakování pracuje se stejnou scénou.',9.45,stop=458)
    para(463,'Použili jsme střední výřez 180 × 180 pixelů a pomocné podněty s intenzitou jedné tisíciny četnosti událostí ve výřezu. S pevným R₂ jsme v obou původních záznamech podhodnotili čas do dalšího kroku asi o 11 %. Na druhé časové polovině byla přesnější kalibrace podle první poloviny.',9.55,stop=536)
    table(538,['Absolutní relativní chyba','Pevné R₂','Kalibrace','Podle počtu kroků'],
       [[s,pr(ts[(k,'real')]['theory']),pr(ts[(k,'real')]['calibrated']),pr(ts[(k,'real')]['mean_steps'])] for k,s in [('rotation','Rotace'),('translation','Posun')]],
       [191,90,90,144],21,['Body','Body','Bold','Body'],8.8,['l','r','r','r'])
    h2(631,'Prameny a podklady')
    urlrow(652,'[1]','R. Gallager · Discrete Stochastic Processes, kap. 4','Vztah (4.15) mezi druhým momentem a zbývajícím časem.','https://ocw.mit.edu/courses/6-262-discrete-stochastic-processes-spring-2011/931ffa0940899c27f34b71ad64fd2bb0_MIT6_262S11_chap04.pdf#page=14')
    urlrow(684,'[2]','J. Virtamo · The M/G/1 queue','Pollaczekův–Chinčinův vzorec pro střední čekání.','https://ecs.syr.edu/faculty/fawcett/handouts/CSE681summer/Lecture10/queueNotes/E_lect11.pdf#page=2')
    urlrow(716,'[3]','SimPy 4.1.1 · Basic Concepts','Nezávislé ověření pomocí simulace diskrétních událostí.','https://simpy.readthedocs.io/en/4.1.1/simpy_intro/basic_concepts.html')
    urlrow(748,'[4]','E. Mueggler a kol. · The Event-Camera Dataset and Simulator','IJRR 36, 2017, str. 142–149. Soubory shapes_rotation a shapes_translation.','https://rpg.ifi.uzh.ch/davis_data.html')
    finish()
for page_fn in (p1,p2,p3,p4,p5):page_fn()
cv.save()
