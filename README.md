# haier-ha-heatpump

**EN (short):** Home Assistant integration for a Haier monoblock air-to-water heat pump (AU082FYCRA(HW), wired controller YR-E27, hydraulic module ATW-A01). An ESP32 with an RS485 transceiver running ESPHome sits on the controller bus, reads the pump's registers and can write setpoints. On top of that: a weather-compensated heating curve, automatic ECO/QUIET/TURBO mode selection, per-zone underfloor heating control with Shelly Gen4 relays, COP and heat estimation. Documentation is in Polish; the protocol notes and tables are language-neutral.

---

Sterowanie i monitoring pompy ciepła **Haier** z poziomu **Home Assistanta**, bez chmury i bez wymiany sterownika.

> ⚠️ **Uwaga.** Zapis na magistralę pompy może rozregulować urządzenie lub unieważnić gwarancję. Projekt jest udostępniony „tak jak jest”, na własną odpowiedzialność. Zacznij od samego odczytu, zapis włączaj dopiero, gdy rozumiesz, co robi dany kod funkcji.

> 🚀 **Jesteś początkujący?** Zacznij od przewodnika krok po kroku: **[`docs/start-here.md`](docs/start-here.md)**. Tłumaczy prostym językiem, co kupić, jak podłączyć i w jakiej kolejności uruchamiać.

## Co to jest

Pompa Haier ma sterownik przewodowy (YR-E27), ale **nie ma krzywej grzewczej**: temperaturę zasilania ustawia się ręcznie z pilota. Ten projekt:

1. podłącza **ESP32 + moduł RS485** do magistrali Modbus między sterownikiem a pompą (ESP podsłuchuje ruch, a zapisy wysyła w ciszy na magistrali),
2. odczytuje temperatury, częstotliwość sprężarki, tryb pracy, błędy i inne parametry z rejestrów Modbus RTU,
3. pozwala z HA zmieniać nastawy CO i CWU oraz tryb ECO/QUIET/TURBO,
4. realizuje w HA **krzywą grzewczą** zależną od temperatury zewnętrznej,
5. automatycznie dobiera tryb pracy (ECO / QUIET / TURBO),
6. steruje **strefami podłogówki** przez przekaźniki Shelly Gen4,
7. liczy **COP** i szacuje ciepło oddane do podłogówki.

## Dla kogo

Dla osób z pompą z rodziny Haier AU…FYCRA / ATW-A01 (lub pokrewną), które chcą ją zintegrować z HA i znają podstawy ESPHome. Projekt powstał i był testowany na **Haier AU082FYCRA(HW)** ze sterownikiem YR-E27 i modułem ATW-A01. Inne modele mogą mieć inne adresy i kody funkcji. Zobacz [`docs/compatibility.md`](docs/compatibility.md), gdzie oznaczono, co sprawdzono w praktyce, a co pochodzi tylko z dokumentacji.

## Zawartość

| Katalog | Co znajdziesz |
|---|---|
| [`hardware/`](hardware/README.md) | Lista części, schemat połączeń, uwagi montażowe |
| [`protocol/`](protocol/modbus-registers.md) | Mapa rejestrów Modbus RTU, opis ramek i zapisu, kody funkcji menu sterownika (dodatek) |
| [`esphome/`](esphome/README.md) | Pełna konfiguracja ESPHome `haier-pompa.yaml` (z `!secret`, bez danych domowych) |
| [`homeassistant/`](homeassistant/README.md) | Gotowe pakiety YAML (krzywa, tryby, strefy, COP), lista encji i logika |
| [`docs/`](docs/start-here.md) | **Przewodnik dla początkujących**, zgodność modeli, wnioski z testów, pułapki, lista kontrolna prywatności |

## Architektura w skrócie

```
 sterownik YR-E27  ◄──── RS485 ────►  moduł ATW-A01 / jednostka
        ▲                                   ▲
        └────────── ESP32 + RS485 ──────────┘   (odczyt, opcjonalnie zapis)
                         │ Wi-Fi
                         ▼
                 Home Assistant (ESPHome)
                         │
        ┌────────────────┼──────────────────┐
        ▼                ▼                  ▼
  krzywa grzewcza   tryby ECO/QUIET/   strefy podłogówki
  (temp. zewn.)     TURBO (AUTO)       (Shelly Gen4, czujniki BLE)
```

## Podobne projekty

Ten projekt powstał z inspiracją innymi pracami nad pompami Haier. Zajrzyj też do nich: **PyHaier**, **haier-modbus**, **HaierPi**. Mapa rejestrów i zasada budowy ramek zapisu pochodzą z PyHaier (GPL). Różnica tutaj: natywne ESPHome + HA, krzywa grzewcza w HA, sterowanie strefami i raportowanie COP.

## Pochodzenie i podziękowania

Ten projekt opiera się na pracy innych osób i wyraźnie to zaznaczam:

- **PyHaier** (github.com/ktostam/PyHaier, GPL): z tego projektu pochodzi **mapa rejestrów Modbus** pompy oraz **zasada budowy ramek zapisu** (SetCHTemp / SetDHWTemp). To on rozpracował rejestry. Bez niego ten projekt by nie powstał.
- Dokumentacja sterownika YR-E27 (producent): źródło tabeli kodów funkcji menu, przepisanej tu we własnym układzie.
- Inne projekty, z których warto skorzystać: **haier-modbus**, **HaierPi**.

**Co jest nowe w tym repozytorium (praca autora):**

- implementacja w ESPHome: parser ramek na ESP32 (synchronizacja, kontrola CRC, łączenie zapytań z odpowiedziami), zapis w ciszy na magistrali z ponawianiem i potwierdzaniem odczytem, watchdog,
- integracja z Home Assistantem (encje, zakresy nastaw, zrzut rejestrów),
- krzywa grzewcza w HA, automatyczny tryb ECO/QUIET/TURBO, sterowanie strefami podłogówki, COP i szacunek ciepła,
- weryfikacja na modelu AU082FYCRA(HW) ze sterownikiem YR-E27 oraz wnioski z testów.

## Licencja

Całość repozytorium: **GNU GPL v3.0** (plik `LICENSE`), zgodnie z licencją PyHaier, z którego pochodzi mapa rejestrów. Oryginalnych PDF-ów producenta nie ma w repozytorium.
