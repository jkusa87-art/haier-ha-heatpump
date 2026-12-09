# Sprzęt

## Pompa i sterowanie (przykład, na którym powstał projekt)

| Element | Model |
|---|---|
| Jednostka (monoblok) | Haier AU082FYCRA(HW) |
| Sterownik przewodowy | YR-E27 |
| Moduł c.w.u. / hydrauliczny | ATW-A01 |
| Pompa obiegowa podłogówki | IBO MAGI 2 25-80/180 (zasilana z elektroniki pompy ciepła) |
| Bufor | 100 l, podłączony szeregowo po stronie c.o. |
| Zawór trójdrogowy c.o./c.w.u. | AFRISO AZV 643, sterowany elektroniką pompy |

## Elementy do odczytu/zapisu

| Część | Uwagi |
|---|---|
| Płytka deweloperska ESP32 38-pin, układ USB CP2102, gniazdo USB-C (ESP-WROOM-32), np. „Płytka deweloperska ESP32 38pin CP2102 USB-C WiFi Bluetooth szeroka 25.4mm”, ok. 27 zł | Zasilanie po USB z zasilacza. Wersja „szeroka” (25,4 mm między rzędami pinów) jest nieco większa od wąskich. Przy pierwszym wgraniu kablem USB może być potrzebny sterownik CP2102 |
| Moduł RS485 (TTL↔RS485) z automatycznym kierunkiem, np. **„IMZ Moduł konwertera TTL na RS485 – interfejs UART do RS485”** (niebieska płytka z zaciskiem śrubowym po stronie RS485 i wtykiem 4-pin po stronie TTL, kabelek w zestawie, ok. 10 zł) | W konfiguracji brak sterowania DE/RE, więc moduł musi sam przełączać kierunek. Opisy pinów TTL na płytce: GND, RXD, TXD, VCC |
| Przewód 2-żyłowy (skrętka) | Do podłączenia do magistrali |

**Połączenie ESP32 ↔ RS485:** RX = GPIO16, TX = GPIO17, UART 9600 bps, parzystość EVEN (8E1). W konfiguracji nie ma sterowania DE/RE, więc użyj modułu RS485 z automatycznym przełączaniem kierunku.

![Schemat połączeń ESP32, modułu RS485 i magistrali](../docs/img/schemat-polaczen.svg)

**Jak wyglądają (rysunki poglądowe):**

![Płytka ESP32](../docs/img/ilustracja-esp32.svg)

![Moduł TTL-RS485](../docs/img/ilustracja-modul-rs485.svg)

**Gdzie kupić (przykłady ofert, to nie reklama):**

- Moduł RS485: [IMZ Moduł konwertera TTL na RS485 – interfejs UART do RS485](https://allegro.pl/oferta/imz-modul-konwertera-ttl-na-rs485-interfejs-uart-do-rs485-17346803118) (niebieska płytka z zaciskiem śrubowym i kabelkiem 4-pin, opisy pinów GND / RXD / TXD / VCC).
- Płytka ESP32: [Płytka deweloperska ESP32 38pin CP2102 USB-C WiFi Bluetooth szeroka 25.4mm](https://allegro.pl/oferta/plytka-deweloperska-esp32-38pin-cp2102-usb-c-wifi-bluetooth-szeroka-25-4mm-17064216056) (czarna płytka z gniazdem USB-C, dwoma przyciskami RST i BOOT oraz modułem ESP-32 z kodem QR).

Oferty z czasem znikają. Szukaj po nazwach: „moduł TTL RS485 UART” i „ESP32 38pin CP2102 USB-C”.

> **Uwaga do połączenia modułu:** pin **RXD modułu łączysz z TX ESP32 (GPIO17)**, a **TXD modułu z RX ESP32 (GPIO16)** (krzyżowo), do tego GND i VCC (zasilanie według opisu modułu). Strona RS485 (zacisk śrubowy A/B) idzie na magistralę.

> **DO UZUPEŁNIENIA przed publikacją:** miejsce wpięcia na magistrali (zaciski A/B w sterowniku lub module), zasilanie i ewentualny rezystor terminujący. Zdjęcia przytnij tak, by nie pokazywały naklejek z numerami seryjnymi.

## Dodatkowe czujniki i sterowanie (opcjonalne)

| Część | Do czego |
|---|---|
| 2× DS18B20 (przewód 2 m) + rezystor 4,7 kΩ (między DATA a VCC) | Temperatura zasilania i powrotu podłogówki za buforem; drugi ESP32 (`podlogowka-temp`) |
| Gniazdka Wi-Fi z Tasmotą (np. Gosund SP111 po przeflashowaniu) | Pomiar mocy pompy obiegowej, cyrkulacja c.w.u. |
| Licznik energii z integracją w HA | Pobór prądu pompy ciepła (do COP) |
| Czujniki temperatury BLE (Xiaomi LYWSD03MMC z firmware ATC/PVVX, BTHome) | Temperatury pomieszczeń dla stref |
| Shelly 2PM / 1PM Gen4 | Sterowanie siłownikami zaworów podłogówki 230 V |
| Shelly 1 Gen4 (styk bezprądowy) | Sygnał startu pompy zamiast zestawu odbiorników radiowych; zworka ograniczenia częstotliwości |

## Uwagi montażowe

- ESP odczytujący magistralę trzymaj blisko pompy/sterownika, a czujniki DS18B20 na krótkich przewodach. Przy rurach zwykle brakuje 5 V, dlatego do czujników sprawdza się osobny ESP32 w innym miejscu.
- Gniazdko mierzące moc pompy obiegowej, zasilanej z elektroniki pompy, **gaśnie i wstaje** przy każdym cyklu obiegu. To normalne zachowanie, nie awaria.
- Siłowniki podłogówki na 230 V: robi je elektryk. Skrzynki rozdzielcze zamykaj, Shelly montuj zgodnie z ich instrukcją.
- Przy sygnale „start pompy” (termostat pompy) najpierw zmierz napięcie/styk na wejściu pompy, a dopiero potem podłącz przekaźnik bezprądowy.
