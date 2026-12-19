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
| `ota_password` | Unikalne hasło aktualizacji firmware OTA |
| `ap_password` | Hasło awaryjnego hotspotu |

Skopiuj `secrets.example.yaml` do `secrets.yaml` i uzupełnij. Linia `bssid:` jest zakomentowana. Odkomentuj ją tylko, jeśli chcesz przypiąć ESP do konkretnego węzła sieci mesh.

## Uruchomienie

1. Zapisz kopię dotychczasowej konfiguracji i firmware. Zweryfikuj konfigurację offline w ESPHome Builder; nie wgrywaj automatycznie do pracującej pompy.
2. Zacznij od odczytów i porównaj je z wyświetlaczem pilota (przycisk „Zrzut rejestrów”).
3. Zapis jest domyślnie wyłączony (`allow_register_writes: "false"`). Zmiana na `"true"` przywraca dotychczasową funkcję zapisu; wymaga świadomego wdrożenia po testach magistrali, z wyłączonymi automatyzacjami HA. Nie jest to aktualizacja bezobsługowa firmware.

## Bezpieczeństwo zapisu

Encje zapisywalne mają ograniczone zakresy (CO 20–55 °C, CWU 30–55 °C), a ramki zapisu są budowane z aktualnych odczytów i wysyłane tylko w ciszy na magistrali. Mimo to błędna automatyzacja może często zmieniać nastawy, więc zapisuj tylko przy zmianie wartości.

Nowa konfiguracja włącza hasło OTA przez istniejący sekret `ota_password`. Przy migracji zachowaj dostęp przez USB i stosuj [oficjalną instrukcję ESPHome](https://esphome.io/components/ota/esphome/#updating-the-password). Nie wystawiaj portów OTA i API do internetu.

**Ograniczenia:** brak fizycznych testów tej zmiany; poprzednia implementacja aktywnych zapisów nadal wymaga walidacji świeżości całych bloków rejestrów i odrzucania opóźnionych odpowiedzi. Nie uruchamiaj automatyzacji aktywnego sterowania do czasu sprawdzenia tych przypadków. Zabezpieczenia producenta i ręczne sterowanie pozostają nadrzędne.
