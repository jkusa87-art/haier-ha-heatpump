# Encje w Home Assistant

Encje tworzy konfiguracja ESPHome [`esphome/haier-pompa.yaml`](../esphome/haier-pompa.yaml). W HA pojawiają się pod nazwami poniżej (identyfikatory `entity_id` zależą od nazwy urządzenia). Źródło oznacza rejestr Modbus z [`protocol/modbus-registers.md`](../protocol/modbus-registers.md).

## Czujniki temperatury

| Nazwa w HA | Jednostka | Źródło | Uwagi |
|---|---|---|---|
| Haier - Woda wejście (Twi) | °C | 146/147 | powrót |
| Haier - Woda wyjście (Two) | °C | 146/147 | zasilanie; Two − Twi = ΔT |
| Haier - Temperatura CWU | °C | 154 | zbiornik c.w.u. |
| Haier - Temperatura zewnętrzna | °C | 253 (Tao) | **zawyżona**, nie do krzywej |
| Haier - Thi, Tho | °C | 148/149 | diagnostyczne, mniej pewne |
| Haier - Temperatura tłoczenia (Td) | °C | 251/252 | diagnostyczny |
| Haier - Temperatura ssania (Ts) | °C | 251/252 | diagnostyczny |

## Sprężarka i obieg chłodniczy (diagnostyczne)

| Nazwa w HA | Jednostka | Źródło |
|---|---|---|
| Haier - Częstotliwość sprężarki (aktualna) | Hz | 244 |
| Haier - Częstotliwość sprężarki (zadana) | Hz | 243 |
| Haier - Otwarcie EEV | kroki | 246 |
| Haier - Ciśnienie wysokie (Pd) i zadane | bar | 247 / 246 |
| Haier - Ciśnienie niskie (Ps) i zadane | bar | 249 |
| Haier - Prąd sprężarki | A | 256 |
| Haier - Kod błędu | – | 141 |
| Haier - Kompensacja CO (A03), CWU (A0d) | °C | 102 / 106 |

## Stany

| Nazwa w HA | Typ | Źródło |
|---|---|---|
| Haier - Stan pracy | tekst (np. „HEAT ON”, „TANK ON”) | 101 |
| Haier - Tryb (ECO/QUIET/TURBO) | tekst | 201 |
| Haier - Zawór 3-drogowy | tekst („CO” / „CWU”) | 141 |
| Haier - Pompa obiegowa (wbudowana) | binarny | 144 |
| Haier - Grzałka | binarny | 144 |
| Haier - Odszranianie | binarny | 141 |
| Haier - Ochrona przeciwzamarzaniowa | binarny | 141 |

## Sterowanie (zapis)

| Nazwa w HA | Typ / zakres | Rejestr | Uwagi |
|---|---|---|---|
| Haier - Nastawa CO | liczba 20–55 °C, krok 0,5 | 101 + 102 | zmienia temperaturę zadaną widoczną na pilocie |
| Haier - Nastawa CWU | liczba 30–55 °C, krok 0,5 | 105 + 106 | zapis zaimplementowany; wpływ na pilot do potwierdzenia |
| Haier - Ustaw tryb | wybór ECO / QUIET / TURBO | 201 | zapis zaimplementowany, tryb odczytywany zwrotnie |
| Haier - Zrzut rejestrów | przycisk | – | zrzut wszystkich odczytanych rejestrów do logu |

## Diagnostyka urządzenia

Haier - Sygnał Wi-Fi, Haier - Węzeł Wi-Fi (BSSID).

## Encje wyliczane w HA (szablony i pomocnicy)

| Encja | Opis |
|---|---|
| Temperatura zewnętrzna (rzeczywista) | Z internetu (np. IMGW) albo własnego czujnika, **nie** z pompy |
| Nachylenie / przesunięcie krzywej | Suwaki `input_number` |
| Docelowa temperatura zasilania | Wynik krzywej grzewczej |
| Przełącznik „Krzywa grzewcza” | Włącza/wyłącza automatykę |
| Tryb pompy AUTO | Przełącznik: ręczny wybór vs. wybór wg temp. zewnętrznej |
| Moc elektryczna pompy ciepła | Z licznika energii |
| Moc cieplna (szacunek) | Z przepływu i ΔT |
| COP chwilowy / dobowy | Moc cieplna ÷ moc elektryczna |
| Szacowany przepływ | Z poboru pompy obiegowej (zob. `docs/lessons-learned.md`) |

## Podłogówka (opcjonalnie)

Dla każdej strefy: czujnik temperatury (BLE), nastawa temperatury, przełącznik AUTO/ręczny, zawór (kanał Shelly), alarm komfortu. Przycisk AUTO powinien być przy każdej strefie, a ręczne przełączenie zaworu wyłącza AUTO.
