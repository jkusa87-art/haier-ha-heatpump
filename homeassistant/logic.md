# Logika sterowania

Wartości liczbowe to **przykłady z jednej instalacji** (dom ok. 1990 r., ocieplony, podłogówka, ok. 260 m²). Dobierz własne po obserwacji.

## 1. Krzywa grzewcza

Pompa sama nie ma krzywej grzewczej. HA liczy docelową temperaturę zasilania z temperatury zewnętrznej i zapisuje ją jako „Nastawę CO” (rejestr 102).

- Wejście: **rzeczywista** temperatura zewnętrzna (nie z czujnika pompy).
- Parametry: nachylenie, przesunięcie równoległe (K), ograniczenia min/max.
- Wyjście: nastawa CO, zaokrąglona do rozdzielczości pompy i zapisywana tylko przy zmianie (żeby nie zalewać magistrali).
- Przełącznik „Krzywa grzewcza” wyłącza automatykę i zostawia ostatnią nastawę.

Obserwacje z testów: przesunięcie z −1 K na −2 K nie pogorszyło komfortu. Test −3 K nie dał widocznej oszczędności i wrócono do −2 K. Przy silnym mrozie podniesiono nachylenie tylko w zimnym zakresie.

## 2. Automatyczny tryb ECO / QUIET / TURBO

Tryb pracy jest rejestrem 201 i HA może go zapisać przez encję „Haier - Ustaw tryb”. W trybie AUTO HA dobiera go według temperatury zewnętrznej. Przykładowe progi (do strojenia):

| Temp. zewn. | Tryb |
|---|---|
| powyżej około −1 °C | QUIET |
| od −1 do −10 °C | ECO |
| poniżej −10 °C | TURBO (tylko gdy sprężarka jest na limicie, a zasilanie za zimne) |

Zasada: zmiana trybu ręcznie (z pilota albo w HA) wyłącza AUTO. Dodaj zabezpieczenie przed przypadkowym kliknięciem na dashboardzie (potwierdzenie albo osobny przełącznik).

## 3. Strefy podłogówki

- Zawór strefy otwiera się poniżej nastawy, a zamyka po jej osiągnięciu (histereza rzędu ±0,3 K).
- Temperatury z czujników BLE, średnia z kilku czujników w otwartych przestrzeniach.
- Przekaźniki: Shelly Gen4 (1PM/2PM) do siłowników 230 V.
- Sygnał „start pompy”: jeden przekaźnik bezprądowy (Shelly 1 Gen4) zwierany, gdy otwarta jest **dowolna** strefa.
- Tryb AUTO per strefa. Przed pierwszym uruchomieniem zrób **test otwierania pętli po kolei**, żeby sprawdzić, która pętla rozdzielacza obsługuje który pokój. Opisy mają tendencję do mylenia się.
- Nastawy obniżone dla pomieszczeń, w których nikt nie przebywa. Nie wyłączaj ich całkowicie.

## 4. Zworka ograniczenia częstotliwości (opcjonalnie)

Styk bezprądowy (Shelly 1 Gen4) zwiera zworkę ograniczenia częstotliwości w module ATW-A01. Ma działać tylko przy grzaniu c.o.; przy c.w.u. i defroście zworka ma być zdjęta. Zostawiać na stałe tylko wtedy, gdy test pokaże mniejszy pobór prądu przy zachowanym komforcie.

## 5. Dezynfekcja c.w.u.

Jeśli w zbiorniku jest grzałka niepołączona ze sterownikiem pompy, można ją załączać z HA przez gniazdko Wi-Fi raz na około 2 tygodnie do 60 °C. Sprawdź też, czy pompa nie ma własnej funkcji dezynfekcji w menu sterownika.

## 6. COP i ciepło

- COP = moc cieplna ÷ moc elektryczna pompy ciepła.
- Moc cieplna ≈ przepływ × ciepło właściwe × ΔT (Two−Twi). Bez przepływomierza przepływ da się **oszacować** z poboru pompy obiegowej w stałym trybie pracy (np. LCP). To przybliżenie, nie pomiar. Szczegóły i kalibracja: [`../docs/cop.md`](../docs/cop.md).
- Porównuj COP w tych samych przedziałach temperatury zewnętrznej, osobno dla każdego trybu.
