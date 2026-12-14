# Kolo 10 · Plán číselných kontrol koordinátora

Uzávěrka pro kontrolní výpočty po návrzích agentů a před níže definovanou simulací. Jde o místní záznam bez ověřeného časového razítka. Teoretické cíle už známe. Roli 08, roli 19 a průzkumnou simulaci role 05 nepovažujeme za slepé potvrzení.

## Původní hra a napodobenina

Použij dva miliony nových nezávislých startů, 100 dávek po 20 000 hrách. Vygeneruj rovnoměrné u, porovnávej čtyři nezávislá čísla s u jako v kole 09. Po úspěchu zachovej p a losuj kořen z podmíněného rozdělení. Druhá větev experimentu má stejné délky, první a druhé čtení i další čerstvé losy. Od třetího čtení však v polovině případů použije větev před dvěma kroky. U každé větve vyhodnoť záznam K, příznak změny Z mezi prvním a druhým čtením (nula při K=1) a zvlášť příznak změny mezi prvním a třetím čtením při K≥3. Proti teorii uveď výběrové odchylky se směrodatnými chybami počítanými z nezávislých dávek.

1. Porovnej C, D, 2/15, nepodmíněnou četnost změn, π z délky a bitu, variantu s kontrolní proměnnou a rozdíl mezi náhodným přechodem a první dvojicí. Uveď i intervaly. U obou modelů musí být záznamy K a Z shodné po jednotlivých bězích.
2. Primární rozlišení poskytne četnost rozdílu mezi prvním a třetím čtením při K≥3. Předpovědi jsou D11 a D11/2. Požadujeme odchylky do pěti směrodatných chyb a rozdíl přes 0,20. Jde o toleranci kontrolního běhu. Chybná implementace ani nevyhovující čísla se nesmějí utajit.
3. Doplň sedm kategorií (K=1, dále K=2,3,≥4 s bitem Z). Předem vyber Pearsonovu statistiku a kalibraci 50 000 multinomickými vzorky. Modely mají pro tyto kategorie vždy stejné skóre.
4. Výstupy ze 100 dávek a dostatečné četnosti zaznamenej. Ověř vnořený charakter vzácných událostí. Nepočítej přechody jedné hry jako nezávislé hry.

## Další numerické kontroly

- Porovnej přesnou integraci v původní proměnné a z odvozených momentů. Při řezání řad na 5, 10 a 19 členů porovnej skutečnou chybu s mezí. Limity pro π a e kontroluj škálovanými integrály, včetně změny výchozí hustoty na 2y.
- Zkontroluj výběr bez přenosu, s dílčím a s úplným přenosem proměnné y. Zvlášť zkus hodnotu r=1−1/C. Měla by dávat stacionární hustotu odpovídající časovému výběru ze staré hry. Číselně ověř předpověď, že poměr q(2n)/q(n) umocněný na 4n vede v původní hře k e a při pevné nenulové pravděpodobnosti resetu k jedničce.
- Koeficienty lineárních vztahů testovala role 08. Ověř racionálními intervaly i plně určený prostor všech polynomů ve čtyřech proměnných celkového stupně nejvýše dva, patnáct koeficientů od −2 do 2, bez nulového polynomu. Porovnej s vysokopřesnostním během role 19.
- Zopakuj simulaci filtrů role 05 a vedle ní spusť nový nezávislý náhodný proud. U každého použij 32 záznamů délky 2^18 při 64 vzorcích na periodu, započti spoj periody. Ověř alespoň jednu nezávislou aplikaci také na datech získaných jinak než z uzavřených vzorců. Odliš modelové výpočty od fyzických měření.

Pořadí proudů NumPy SeedSequence je hra, kalibrace Pearsonovy statistiky, nová kontrola filtru. Uváděj i nevyhovující případy a hranice přenosu výsledků mimo model.
