# Kody funkcji sterownika YR-E27 (menu)

> **Uwaga.** To kody funkcji z **menu sterownika** (do odczytu i ustawiania na wyświetlaczu pilota), opisane w dokumentacji producenta. **Nie są** adresami rejestrów Modbus używanymi przez ESP (te są w [`modbus-registers.md`](modbus-registers.md)). Numeracja i zakres wartości mogą się różnić.

Źródło: ogólnodostępna dokumentacja sterownika YR-E27 (rozdz. 19–22), tabele przepisane i uporządkowane na nowo. Nazwy w nawiasach to oryginalne pojęcia z dokumentacji. Kody podane szesnastkowo.

**Dostęp na sterowniku:** kody `00–3F` można zmieniać, `40–FF` są tylko do odczytu (wejście w tryb kodów: podświetlenie włączone + naciśnięcie dwóch klawiszy przez 5 s).

Oznaczenia: **R** odczyt, **W** zapis.

## Kategoria A. Moduł hydrauliczny (ATW-A01)

| Kod | Znaczenie | Dostęp |
|---|---|---|
| 00 | ON/OFF | R/W |
| 01 | Tryb pracy | R/W |
| 02 | Temperatura zadana | R/W |
| 03 | Kompensacja temperatury | R/W |
| 04 | Grzałka elektryczna | R/W |
| 05 | Pompa | R/W |
| 07 | Ochrona przed rdzą | R/W |
| 08 | Suszenie podłogi (floor dry) | R |
| 40 | Typ wymiennika | R |
| 41 | Tryb pracy (stan) | R |
| 42 | Antyzamarzanie | R |
| 44 | Odszranianie (defrost) | R |
| 45 | Bieżący błąd | R |
| 49 | Moc | R |
| 4A | Stan grzałki | R |
| 4B | Stan pompy | R |
| 4C | Mikroprzełącznik | R |
| 4D | Przełącznik różnicy ciśnień | R |
| 4E | Zawór 2-drogowy | R |
| 4F | Niskie napięcie | R |
| 50 | Cel przegrzania | R |
| 51 | Otwarcie PMV | R |
| 52 | Tz (antyzamarzanie wymiennika) | R |
| 53 | Twi (temperatura wlotu wody) | R |
| 54 | Two (temperatura wylotu wody) | R |
| 55 | Thi (ciecz) | R |
| 56 | Tho (gaz) | R |
| 57 | Czas pracy łączny | R |
| 58 | Czas pracy ciągły | R |
| 59 | Wersja programu | R |
| 5A | Wersja E2 | R |
| 5B–5D | Historia błędów 1–3 | R |

## Kategoria B. Jednostka zewnętrzna (tylko odczyt)

| Kod | Znaczenie |
|---|---|
| 40 | Tryb pracy |
| 41 | Tryb cichy (quiet) |
| 42 | Odszranianie |
| 43 | Kod błędu |
| 44 | Typ jednostki |
| 45 | Typ zasilania |
| 46 | Częstotliwość sieci |
| 47 | Moc (HP) |
| 48 | Docelowa częstotliwość sprężarki |
| 49 | Rzeczywista częstotliwość sprężarki |
| 4A / 4B | Obroty wentylatora 1 / 2 |
| 4C | Otwarcie EEV |
| 4D / 4E | Pd: cel / rzeczywiste |
| 4F / 50 | Temperatura nasycenia Pd: cel / rzeczywista |
| 51 / 52 | Ps: cel / rzeczywiste |
| 53 / 54 | Temperatura nasycenia Ps: cel / rzeczywista |
| 55 | Td (tłoczenie) |
| 56 | Ts (ssanie) |
| 57 | Tao (powietrze zewnętrzne) |
| 58 | Tdef (odszranianie) |
| 59 | Toil (olej) |
| 5A | Temperatura modułu sprężarki |
| 5B | Prąd sprężarki |
| 5C | Napięcie DC |
| 5D | Czas łączny |
| 5E | Czas ciągły |
| 5F | Wersja programu |
| 60 | Wersja E2 |
| 61–63 | Historia błędów jednostki zewnętrznej 1–3 |

> **Uwaga o temperaturze zewnętrznej:** czujnik powietrza pompy (Tao) w praktyce **zawyża** wartość (grzeje go jednostka), więc do krzywej grzewczej i COP lepiej użyć prawdziwej pogody (np. dane IMGW lub własny czujnik).

## Tryby pracy sprężarki (ze sterownika)

ECO (domyślny) / QUIET / TURBO. Na sterowniku wybiera się je klawiszem SET. Przez Modbus tryb odczytuje się i zapisuje w rejestrze 201 (zob. `modbus-registers.md`).

## Zakresy nastaw (z dokumentacji sterownika)

| Parametr | Zakres | Domyślnie |
|---|---|---|
| C.W.U. | 25–75 °C | 42 °C |
| Grzanie (c.o.) | 25–55 °C | 40 °C |

## Przełączniki DIP SW1 sterownika (nie płyty jednostki zewnętrznej)

| DIP | Funkcja |
|---|---|
| 2 | Ukrycie temperatury wylotu |
| 3 | Demo |
| 4 | Tylko chłodzenie |
| 5 | Tylko grzanie |
| 6 | Wersja uproszczona |

## Wybrane kody błędów

| Kod | Opis |
|---|---|
| 10 | Zbyt mały przepływ (po 3 razach na godzinę blokada) |
| 15 | Antyzamarzanie |
| 16 | Zbyt wysoka temperatura wody |
| 34 / 43 | Zbyt wysoka temperatura tłoczenia Td |
| 38 / 40 | Niskie / wysokie ciśnienie Pd |
| 75 | Zbyt mała różnica ciśnień |
| 82 | Prąd sprężarki |
| 111 | Sprężarka poza synchronizmem |

Stany stand-by: `555.1` (Ta > 27 °C przy grzaniu), `555.4` (temperatura oleju nie spełnia warunków startu).

## Czujniki NTC (z dokumentacji, model AU082FRCRA(HW); sprawdź własny model)

Czujniki Tao, Te1, Ts, Thi, Tho, Twi, Two: NTC R25 = 10 kΩ.

| Temp. | Rezystancja NTC 10 kΩ |
|---|---|
| −20 °C | 83 kΩ |
| −10 °C | 49,4 kΩ |
| 0 °C | 30 kΩ |
| 10 °C | 18,9 kΩ |
| 25 °C | 10 kΩ |
| 40 °C | 5,56 kΩ |
| 50 °C | 3,83 kΩ |
| 80 °C | 1,40 kΩ |
| 100 °C | 0,78 kΩ |

Czujnik tłoczenia Td: NTC, R80 = 50 kΩ ±3 %, B25/80 = 4450 K (0 °C: 1922 kΩ, 25 °C: 511 kΩ, 50 °C: 163,7 kΩ, 80 °C: 50 kΩ, 100 °C: 24,8 kΩ).
