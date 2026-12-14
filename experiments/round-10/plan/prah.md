# Doplňková předpověď před samostatným během filtru

Role 05 a 16 už vyhodnotily nulový práh. Po jejich oponentuře koordinátor doplňuje jiný, běžný způsob stanovení prahu. V téže kaskádě při pásmu 0 až f0 nastavíme práh na jednu směrodatnou odchylku výstupního procesu po oříznutí. V gaussovském modelu jde o jednu efektivní hodnotu. Určujeme ji z předpokládané variance v diskrétním modelu, nezávisle na konkrétním záznamu. Zobrazíme i dvě směrodatné odchylky bez změny filtru.

Při J=π/(4√2)+(13−8D)/30 má být ve spojitém modelu relativní počet vzestupných průchodů za čas 1/f0 při jednom RMS roven odmocnině z (C−J)/[e(2C−π/2+π/(2√2)−J)]. Prověřit přímým počítáním průchodů. Na novém proudu použít 32 záznamů, zvlášť uvést předpověď pro konečné vzorkování. Kontrolní tolerance hlavního srovnání je pět směrodatných chyb vůči diskrétní předpovědi. Výpočty s nulovým prahem nelze vydávat za nový objev. Druhý práh má ověřit tvar křivky.

Záporná kontrola. Na každém záznamu použít rostoucí transformaci x ↦ x³. Nulové přechody se musejí zachovat. Práh jedné nové směrodatné odchylky odpovídá původnímu prahu 15^(1/6) směrodatné odchylky díky šestému momentu normálního rozdělení. Kontrola odliší gaussovský předpoklad od čistě algebraického přepočtu. Výsledky pouze pro model signálu. Tato volba vznikla po odvození a před novou simulací.
