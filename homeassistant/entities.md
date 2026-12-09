# Encje w Home Assistant

> Identyfikatory encji (`entity_id`) zależą od nazw w Twoim YAML-u ESPHome. W kolumnie „Źródło” podano kod funkcji z [`protocol/function-codes.md`](../protocol/function-codes.md). Przed publikacją dopasuj nazwy do własnego pliku.

## Odczyty z pompy

| Encja (nazwa robocza) | Jednostka | Źródło | Uwagi |
|---|---|---|---|
| Temperatura wlotu wody (Twi, powrót) | °C | A-53 | |
| Temperatura wylotu wody (Two, zasilanie) | °C | A-54 | Różnica Two−Twi = ΔT |
| Temperatura cieczy (Thi) | °C | A-55 | |
| Temperatura gazu (Tho) | °C | A-56 | |
| Temperatura powietrza zewn. (Tao) | °C | B-57 | **zawyżona**, nie do krzywej |
| Temperatura tłoczenia (Td) | °C | B-55 | |
| Temperatura ssania (Ts) | °C | B-56 | |
| Częstotliwość sprężarki (rzecz.) | Hz | B-49 | |
| Częstotliwość sprężarki (docelowa) | Hz | B-48 | |
| Prąd sprężarki | A | B-5B | |
| Napięcie DC | V | B-5C | |
| Obroty wentylatorów 1/2 | obr/min | B-4A/4B | |
| Otwarcie EEV / PMV | kroki | B-4C / A-51 | |
| Odszranianie (defrost) | on/off | A-44 / B-42 | |
| Kod błędu | – | A-45 / B-43 | |
| Tryb pracy (ECO/QUIET/TURBO) | – | B-40/41 | tylko odczyt |
| Czas pracy łączny / ciągły | h | A-57/58 | |

## Nastawy (zapis)

| Encja | Zakres | Źródło | Status |
|---|---|---|---|
| Nastawa CO | 25–55 °C | A-02 | działa, zmienia wartość widoczną na pilocie |
| Nastawa CWU | 25–75 °C | – | zmiana z HA nie zmienia nastawy na pilocie, do wyjaśnienia |
| ON/OFF | – | A-00 | |

## Encje wyliczane (szablony i pomocnicy w HA)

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
