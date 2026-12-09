# Home Assistant: pakiety

Gotowe pakiety YAML dla integracji pompy Haier. Wszystkie encje zewnętrzne (powiadomienia, strefy, liczniki) to **atrapy lub przykłady**. Zamień je na własne.

## Instalacja

1. W `configuration.yaml` włącz pakiety:
   ```yaml
   homeassistant:
     packages: !include_dir_named packages
   ```
2. Skopiuj wybrane pliki z `homeassistant/packages/` do katalogu `packages/` w konfiguracji HA.
3. Utwórz pomocniki z tabeli poniżej (Ustawienia, Urządzenia i usługi, Pomocnicy).
4. W plikach zamień `notify.mobile_app_TWOJ_TELEFON` na swoją usługę powiadomień.
5. Sprawdź konfigurację i uruchom HA ponownie.

## Pakiety

| Plik | Zawartość |
|---|---|
| `heatpump_template.yaml` | COP, moc cieplna, liczniki godzin, ciepło i prąd, temperatura zewnętrzna z IMGW, szacunek przepływu |
| `heatpump_utility_meter.yaml` | Liczniki dobowe, miesięczne i roczne (propozycja) |
| `heatpump_curve.yaml` | Krzywa grzewcza (zapis nastawy CO), automatyczne nachylenie, dzienne podbicie |
| `heatpump_mode_auto.yaml` | Automatyczny wybór ECO / QUIET / TURBO wg temperatury zewnętrznej |
| `heatpump_alerts.yaml` | Alert kodu błędu pompy z opisem kodów |
| `heatpump_zones_example.yaml` | **Przykład** sterowania strefami podłogówki, sygnał startu pompy, ręczne wyłączenie AUTO, alarm komfortu |

## Wymagane pomocniki

Pomocniki tworzy się w interfejsie HA (nie leżą w plikach).

| Pomocnik | Typ | Rola |
|---|---|---|
| `input_boolean.krzywa_grzewcza_wlaczona` | przełącznik | Włącza automatyczny zapis nastawy CO wg krzywej |
| `input_boolean.krzywa_auto_nachylenie` | przełącznik | Włącza automatyczną korektę nachylenia |
| `input_number.krzywa_nachylenie` | liczba | Nachylenie krzywej (automatyka zmienia je o 0,02 w zakresie 0,30–0,50) |
| `input_number.krzywa_przesuniecie_rownolegle` | liczba, K | Przesunięcie równoległe krzywej |
| `input_boolean.krzywa_podbicie_dzienne` | przełącznik | Włącza dzienne podbicie krzywej |
| `input_number.krzywa_podbicie_dzienne_wartosc` | liczba, K | Maksymalne podbicie |
| `input_boolean.krzywa_podbicie_dzienne_aktywne` | przełącznik | Znacznik wewnętrzny (podbicie jest włączone) |
| `input_number.krzywa_podbicie_dzienne_zastosowane` | liczba, K | Wartość wewnętrzna (ile dodano, aby potem cofnąć) |
| `input_select.haier_tryb_zadany` | lista | Opcje: `ECO`, `QUIET`, `TURBO` |
| `input_boolean.haier_tryb_auto` | przełącznik | Włącza automatyczny wybór trybu |
| `input_number.haier_auto_quiet_powyzej` | liczba, °C | Od tej temperatury w górę tryb QUIET (przykład: około −1) |
| `input_number.haier_auto_turbo_ponizej` | liczba, °C | Poniżej tej temperatury tryb TURBO (przykład: około −10) |
| `input_number.przeplyw_c_o_l_min` | liczba, l/min | Przepływ obiegu c.o. do szacowania mocy cieplnej |

Dla stref (pakiet przykładowy): dla każdej strefy `input_number.*_temperatura_docelowa` i `input_boolean.*_auto`, czujnik temperatury i przekaźnik zaworu.

## Encje spoza tego repozytorium

| Encja | Do czego |
|---|---|
| `sensor.krzywa_zadana_temperatura_zasilania` | Docelowa temperatura zasilania z krzywej (wejście dla automatyzacji `krzywa_grzewcza_haier`) |

> Definicja tego czujnika jest w `packages/heatpump_curve_sensor.yaml`. Wymaga jeszcze `sensor.temperatura_zewnetrzna_skorygowana` (średnia z dwóch stacji IMGW, definicja w `heatpump_template.yaml`), `sensor.krzywa_temperatura_odniesienia` (definicja w `packages/heatpump_curve_reference.yaml`: najwyższa temperatura docelowa spośród stref z otwartym zaworem; lista stref do dostosowania) oraz `input_number.krzywa_temperatura_zadana_w_pomieszczeniach`.
| `weather.forecast_home` | Prognoza (dla podbicia dziennego) |
| `sensor.imgw_stacja_1_temperatura`, `sensor.imgw_stacja_2_temperatura` | Dwie najbliższe stacje IMGW; definicja w `packages/heatpump_imgw.yaml` (wpisz nazwy swoich stacji) |
| Licznik energii pompy (moc i energia) | Do COP |
| Gniazdko z pomiarem mocy pompy obiegowej | Do szacowania przepływu |

## Dobór wartości

Progi w automatyzacjach (0,3 K histereza, 0,02 kroku nachylenia, 76 Hz, 24 h pomiędzy korektami, minimalne czasy przełączeń) pochodzą z jednej instalacji. Dostosuj je do swojego domu i pompy oraz obserwuj kilka dni.

Opis działania: [`logic.md`](logic.md). Lista encji ESPHome: [`entities.md`](entities.md).
