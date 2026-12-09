# Ramki i sposób pracy ESP na magistrali

## Parametry

| Parametr | Wartość |
|---|---|
| Protokół | Modbus RTU |
| UART | 9600 bps, 8 bitów, parzystość EVEN, 1 bit stopu (8E1) |
| Piny ESP32 | RX = GPIO16, TX = GPIO17 (przez moduł RS485) |
| Urządzenie (pompa) | 0x11 |
| Używane funkcje | 0x03 (odczyt), 0x06 i 0x10 (zapis) |
| Suma kontrolna | CRC-16 Modbus (wielomian 0xA001, bajt niski pierwszy) |

Parzystość jest ważna: bez niej pompa może odrzucać zapisy.

## ESP nie jest masterem

ESP **podsłuchuje** ruch między pilotem a pompą. Pilot odpytuje pompę (funkcja 0x03: adres, od którego rejestru, ile rejestrów), a pompa odpowiada. ESP łączy zapytanie z odpowiedzią i zapamiętuje wartości rejestrów urządzenia 0x11. Gdy odczyta ostatni rejestr bloku (106, 156, 262), dekoduje pola złożone i publikuje je w HA.

Kolejne etapy odbioru:

1. **Synchronizacja.** Pierwszy bajt ramki musi być adresem 0x10 lub 0x11, drugi funkcją 0x03, 0x06 lub 0x10. Inne bajty są odrzucane.
2. **Ramka 8-bajtowa** z poprawnym CRC to zapytanie 0x03, zapis 0x06 albo odpowiedź na zapis 0x10.
3. **Odpowiedź na odczyt (0x03):** adres, 03, liczba bajtów, dane, CRC. Jest dopasowywana do ostatniego zapytania.
4. **Zapis wielu rejestrów (0x10):** adres, 10, rejestr (2 B), liczba rejestrów (2 B), liczba bajtów, dane, CRC.
5. Jeśli bajtów jest już tyle, ile może mieć ramka, a CRC się nie zgadza, odrzucany jest jeden bajt i synchronizacja zaczyna się od nowa.

## Wysyłanie nastaw

ESP wysyła ramkę zapisu **tylko wtedy**, gdy:

- właśnie odebrał pełną odpowiedź pompy i magistrala jest cicha (bufor pusty, nic nie nadchodzi),
- minęło co najmniej 2,5 s od poprzedniej próby,
- ma już odczytane rejestry 101 i 106 (potrzebne do zbudowania ramki),
- w przypadku nastawy CO rejestr 102 zawiera wartość z rozsądnego zakresu (zabezpieczenie przed zapisem, gdy pompa nie jest w trybie grzania).

Ponawia do skutku, potwierdzeniem jest odczytana wartość równa zadanej. Przy zmianie trybu liczba prób jest ograniczona (40), a nieparzyste próby używają funkcji 0x06, parzyste 0x10.

## Zabezpieczenia w kodzie

| Mechanizm | Działanie |
|---|---|
| Zakresy w HA | Nastawa CO 20–55 °C, nastawa CWU 30–55 °C, krok 0,5 °C |
| Watchdog | Brak świeżych odczytów przez 2 minuty: restart ESP |
| Zrzut rejestrów | Co 60 s oraz na przycisk „Zrzut rejestrów” do logu (przydatne przy porównywaniu z wyświetlaczem pilota) |
| Wyciszanie logów | Rejestr zmieniający się często jest logowany tylko 10 razy |

## Jak zbadać własny model

1. Włącz logi `WARN` i obserwuj komunikaty `NOWE ZAPYTANIE` (jakie bloki rejestrów odpytuje pilot).
2. Naciśnij „Zrzut rejestrów” w chwili, gdy fotografujesz wyświetlacz pilota, i porównaj wartości.
3. Zmień jedną nastawę na pilocie i zobacz w logu `REG ...: stara -> nowa`.
4. Zapis włączaj dopiero po potwierdzeniu odczytów.
