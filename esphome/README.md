# ESPHome

Katalog zawiera konfigurację ESP32 (`haier-pompa`) czytającego magistralę pompy.

> **Do dodania po oczyszczeniu:** `haier-pompa.yaml` (pełny plik) oraz opcjonalnie `podlogowka-temp.yaml` (czujniki DS18B20).

## Zasady

- Hasła, klucze API/OTA i dane Wi-Fi wyłącznie przez `!secret` (zob. `secrets.example.yaml`).
- Brak stałych adresów IP z własnej sieci. Użyj DHCP z rezerwacją lub atrapy `192.168.x.x`.
- Nie publikuj plików `.esphome/` ani `secrets.yaml` (są w `.gitignore`).

## Uruchomienie

1. Skopiuj `secrets.example.yaml` do `secrets.yaml` i uzupełnij własnymi danymi.
2. Wgraj konfigurację przez ESPHome Builder w HA.
3. Zacznij od odczytów. Zapis (nastawy) włączaj dopiero po sprawdzeniu, że odczyty zgadzają się ze sterownikiem.

## Bezpieczeństwo zapisu

Przy encjach zapisywalnych ustaw sensowne `min_value` / `max_value` zgodne z zakresami z dokumentacji (np. c.o. 25–55 °C, c.w.u. 25–75 °C), żeby błąd w automatyzacji nie wysłał pompie wartości spoza zakresu.
