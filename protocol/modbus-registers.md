# Mapa rejestrów Modbus RTU

Magistrala między sterownikiem YR-E27 a pompą to **Modbus RTU, 9600 bps, 8E1** (8 bitów danych, parzystość EVEN, 1 bit stopu). Pompa to urządzenie **0x11**. Mapa poniżej pochodzi z projektu **PyHaier** (github.com/ktostam/PyHaier, GPL) i została sprawdzona na AU082FYCRA(HW) z pilotem YR-E27 przez porównanie z wyświetlaczem i logami.

> Wartości „mniej pewne” (ciśnienia, Thi/Tho, prąd sprężarki) są w kodzie oznaczone jako takie. Porównaj je z własnym urządzeniem.

Oznaczenia: bajt wysoki = bity 15–8 rejestru, bajt niski = bity 7–0.

## Blok 101–106: stan i nastawy (odczyt i zapis)

| Rejestr | Pole | Dekodowanie |
|---|---|---|
| 101, bajt niski | stan pracy | bit0 ON, bit1 COOL, bit2 HEAT, bit7 TANK (c.w.u.) |
| 102, bajt wysoki | nastawa CO | wartość × 0,5 °C (rozsądny zakres surowy 40–110) |
| 102, bajt niski | kompensacja A03 | (b − 30) / 2 |
| 103, 104, 105 | nie dekodowane | kopiowane przy zapisie (104 maskowany `& 0x0F`) |
| 106, bajt wysoki | nastawa CWU | wartość × 0,5 °C (rozsądny zakres surowy 60–110) |
| 106, bajt niski | kompensacja A0d | (b − 30) / 2 |

## Blok 141–156: temperatury wody, c.w.u., stany (tylko odczyt)

| Rejestr | Pole | Dekodowanie |
|---|---|---|
| 141, bajt niski | kod błędu | wartość liczbowa |
| 141, bit 9 / bit 10 | zawór 3-drogowy | bit 9 = c.w.u., bit 10 = c.o. |
| 141, bit 11 | antyzamarzanie | 1 = aktywne |
| 141, bit 13 | odszranianie | 1 = aktywne |
| 144, bit 9 | pompa obiegowa (wbudowana) | 1 = pracuje |
| 144, bit 8 | grzałka | 1 = włączona |
| 146 + 147 | Twi (wlot wody), Two (wylot wody) | wartości 12-bitowe upakowane w dwóch rejestrach, / 10 |
| 148 + 149 | Thi, Tho | 12-bitowe ze znakiem, / 10 |
| 154 | temperatura zbiornika c.w.u. | / 10 |

## Blok 201: tryb pracy (odczyt i zapis)

| Wartość | Tryb |
|---|---|
| 0 | ECO |
| 1 | QUIET |
| 2 | TURBO |

## Blok 241–262: sprężarka i obieg chłodniczy (tylko odczyt)

| Rejestr | Pole | Dekodowanie |
|---|---|---|
| 243, bajt niski | częstotliwość sprężarki zadana | Hz (zmienia się skokowo) |
| 244, bajt wysoki | częstotliwość sprężarki aktualna | Hz (zmienia się płynnie) |
| 246, bajt wysoki | otwarcie EEV | kroki |
| 246, bajt niski | Pd zadane | × 0,2 bar |
| 247, bajt wysoki | Pd aktualne | × 0,2 bar |
| 249, bajt wysoki / niski | Ps zadane / aktualne | × 0,2 bar |
| 251 + 252 | Td (tłoczenie), Ts (ssanie) | 12-bitowe ze znakiem, / 10 |
| 253 | Tao (temperatura zewnętrzna wg pompy) | 12-bitowe ze znakiem, / 10 |
| 256, bajt wysoki | prąd sprężarki | × 0,2 A |

Uwaga: 12-bitowe ze znakiem oznacza, że wartości powyżej 2047 interpretuje się jako ujemne (`v − 4095`).

## Zapis nastaw

Zapis do rejestrów 101–106 to jedna ramka funkcji `0x10` (6 rejestrów) **zbudowana z aktualnie odczytanych wartości**, ze zmienionym jednym polem. Dzięki temu pozostałe pola zostają bez zmian. Zasada jak w PyHaier (SetCHTemp, SetDHWTemp):

| Zmiana | Co ustawić w ramce |
|---|---|
| Nastawa CO | rejestr 101: bajt wysoki = `0x04`; rejestr 102: bajt wysoki = nowa nastawa × 2 |
| Nastawa CWU | rejestr 105: bajt wysoki = `0x02`; rejestr 106: bajt wysoki = nowa nastawa × 2 |
| Tryb pracy | rejestr 201 = 0/1/2, funkcja `0x10` lub `0x06` (kolejne próby naprzemiennie) |

Szczegóły i zabezpieczenia w [`frames.md`](frames.md). Poprawność zapisu potwierdza odczyt zwrotny: ESP czeka, aż w odczytanym rejestrze pojawi się żądana wartość.
