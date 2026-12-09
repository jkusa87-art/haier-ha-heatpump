# Wnioski i pułapki

Obserwacje z jednej instalacji. Traktuj je jako wskazówki, nie reguły.

## Pompa i magistrala

- Czujnik powietrza pompy zawyża temperaturę zewnętrzną. Do krzywej i COP użyj prawdziwej pogody.
- Nastawa CO zapisana z HA zmienia temperaturę zadaną na pilocie. Zmiana nastawy CWU w tej samej konfiguracji nie zmieniała jej na pilocie (do wyjaśnienia).
- Tryb pracy (ECO/QUIET/TURBO) jest rejestrem 201 i da się go zapisać z HA.
- Zapisy są niezawodne tylko przy parzystości EVEN (8E1). Bez niej pompa może je odrzucać.
- Zapis jest wysyłany dopiero w ciszy na magistrali i ponawiany do potwierdzenia odczytem, więc zmiana nie jest natychmiastowa.
- Kody menu sterownika (`00–FF`) to inna numeracja niż rejestry Modbus. Nie myl ich.

## Pompa obiegowa

- Jeśli pompa obiegowa jest zasilana z elektroniki pompy ciepła, gniazdko mierzące jej moc gaśnie i wstaje przy każdym cyklu obiegu. To normalne.
- Przejście z trybu HCP na AUTO obniżyło pobór pompy obiegowej z około 36 W do 13 W. Pomiar mocy w trybie stałym (LCP) pozwala szacować przepływ.

## Tryby pracy

- Przy mrozie rzędu −8 °C tryb QUIET był za słaby. Najwyższa kondygnacja wychłodziła się o około 2 K poniżej celu, więc wrócono do ECO.
- Zamiast przechodzić na TURBO, najpierw podnieś krzywą w zimnym zakresie. TURBO zostaw na przypadki, gdy sprężarka stoi na limicie, a woda zasilania nadal jest za zimna.

## Krzywa i komfort

- Krzywa niższa i spokojniejsza praca sprężarki to mniej taktowania i mniej prądu, ale tylko jeśli strefy dobijają do celu.
- Porównania rób na tych samych przedziałach temperatury zewnętrznej, najlepiej przez co najmniej kilka dni. Pojedyncza noc jest za krótka.

## Strefy podłogówki

- Rozpiska pętli rozdzielacza potrafi być błędna. Zrób test otwierania pętli po kolei, zanim zaufasz opisom.
- Niezależny regulator z własnym zasilaniem (np. radiowy) może zostać jako awaryjny, gdy HA nie działa. Jeśli zastępujesz go Shelly, zaplanuj tryb awaryjny.
- Ręczna zmiana zaworu powinna wyłączać tryb AUTO strefy.

## Kopie zapasowe

Robiąc kopie HA na zewnętrzny dysk w chmurze, użyj osobnego konta, nie prywatnego.
