# haier-ha-heatpump

**EN (short):** Home Assistant integration for a Haier monoblock air-to-water heat pump (AU082FYCRA(HW), wired controller YR-E27, hydraulic module ATW-A01). An ESP32 with an RS485 transceiver running ESPHome sits on the controller bus, reads the pump's registers and can write setpoints. On top of that: a weather-compensated heating curve, automatic ECO/QUIET/TURBO mode selection, per-zone underfloor heating control with Shelly Gen4 relays, COP and heat estimation. Documentation is in Polish; the protocol notes and tables are language-neutral.

---

Sterowanie i monitoring pompy ciepła **Haier** z poziomu **Home Assistanta**, bez chmury i bez wymiany sterownika.

> ⚠️ **Uwaga.** Zapis na magistralę pompy może rozregulować urządzenie lub unieważnić gwarancję. Projekt jest udostępniony „tak jak jest”, na własną odpowiedzialność. Zacznij od samego odczytu, zapis włączaj dopiero, gdy rozumiesz, co robi dany kod funkcji.

## Co to jest

Pompa Haier ma sterownik przewodowy (YR-E27), ale **nie ma krzywej grzewczej**: temperaturę zasilania ustawia się ręcznie z pilota. Ten projekt:

1. podłącza **ESP32 + moduł RS485** do magistrali między sterownikiem a modułem hydraulicznym,
2. odczytuje temperatury, częstotliwość sprężarki, tryb pracy, błędy i inne parametry,
3. pozwala z HA zmieniać nastawy (np. „Nastawa CO”),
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
| [`protocol/`](protocol/function-codes.md) | Kody funkcji (kategorie A i B), uwagi o ramkach, sposób zbierania własnych logów |
| [`esphome/`](esphome/README.md) | Konfiguracja ESPHome (z `!secret`, bez danych domowych) |
| [`homeassistant/`](homeassistant/entities.md) | Lista encji, logika: krzywa, tryby, strefy, COP |
| [`docs/`](docs/lessons-learned.md) | Zgodność modeli, wnioski z testów, pułapki, lista kontrolna prywatności |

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

Ten projekt powstał z inspiracją innymi pracami nad pompami Haier. Zajrzyj też do nich: **PyHaier**, **haier-modbus**, **HaierPi**. Różnica tutaj: natywne ESPHome + HA, krzywa grzewcza w HA, sterowanie strefami i raportowanie COP.

## Licencja

Kod: MIT (plik `LICENSE`). Dokumentacja: CC BY-SA 4.0. Tabele kodów funkcji pochodzą z ogólnodostępnej dokumentacji producenta i zostały przepisane we własnym układzie. Oryginalnych PDF-ów nie ma w repozytorium.
