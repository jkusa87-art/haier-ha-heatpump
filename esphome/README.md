# ESPHome

Plik [`haier-pompa.yaml`](haier-pompa.yaml) to pełna konfiguracja ESP32 czytającego (i opcjonalnie zapisującego) rejestry pompy po Modbus RTU. Logika odbioru ramek jest w sekcji `esphome: on_loop:` jako lambda C++, a encje definiują sekcje `sensor`, `text_sensor`, `binary_sensor`, `number`, `select` i `button`.

> **Pochodzenie.** Mapa rejestrów i sposób budowania ramek zapisu pochodzą z projektu **PyHaier** (github.com/ktostam/PyHaier, GPL). Implementacja w ESPHome jest autorska. Całe repo jest na licencji GPL-3.0. Zob. [`../protocol/modbus-registers.md`](../protocol/modbus-registers.md).

## Co jest w pliku

| Element | Opis |
|---|---|
| UART | GPIO16 (RX) / GPIO17 (TX), 9600 bps, parzystość EVEN |
| Odbiór ramek | Synchronizacja, kontrola CRC, łączenie zapytań z odpowiedziami |
| Dekodowanie | Bloki 101–106, 141–156, 201, 241–262 |
| Zapis | Nastawa CO, nastawa CWU, tryb pracy (z potwierdzeniem odczytem) |
| Watchdog | Restart ESP po 2 min bez danych z pompy |
| Platforma | ESP32, framework `esp-idf` |

## Sekrety

Plik nie zawiera haseł ani kluczy. Zamiast nich używa `!secret`:

| Klucz | Użycie |
|---|---|
| `wifi_ssid`, `wifi_password` | Sieć Wi-Fi |
| `api_encryption_key` | Szyfrowanie API ESPHome (wygeneruj w ESPHome Builder) |
| `ap_password` | Hasło awaryjnego hotspotu |

Skopiuj `secrets.example.yaml` do `secrets.yaml` i uzupełnij. Linia `bssid:` jest zakomentowana. Odkomentuj ją tylko, jeśli chcesz przypiąć ESP do konkretnego węzła sieci mesh.

## Uruchomienie

1. Wgraj konfigurację przez ESPHome Builder w HA.
2. Zacznij od odczytów i porównaj je z wyświetlaczem pilota (przycisk „Zrzut rejestrów”).
3. Zapis (nastawy, tryb) testuj dopiero po potwierdzeniu odczytów.

## Bezpieczeństwo zapisu

Encje zapisywalne mają ograniczone zakresy (CO 20–55 °C, CWU 30–55 °C), a ramki zapisu są budowane z aktualnych odczytów i wysyłane tylko w ciszy na magistrali. Mimo to błędna automatyzacja może często zmieniać nastawy, więc zapisuj tylko przy zmianie wartości.
