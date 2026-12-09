# Ramki magistrali (sterownik ↔ pompa)

> **Do uzupełnienia z własnych logów.** Poniżej szkielet dokumentu i metoda zbierania danych. Konkretne ramki dopisz dopiero po sprawdzeniu ich na swoim urządzeniu. Nie zgaduj formatu.

## Jak zebrać własny zapis

1. W ESPHome włącz `logger` na poziomie `DEBUG` i `uart` z `debug:` (kierunek, ciąg bajtów w hex).
2. Podłącz ESP **tylko do odczytu** (bez zapisu) równolegle do magistrali i zapisz kilka minut ruchu.
3. Zmień jedną nastawę na sterowniku (np. temperaturę CO) i zapisz, które bajty się zmieniły.
4. Powtórz dla trybu pracy, ON/OFF i CWU.

## Co opisać w tym pliku

| Element | Do ustalenia |
|---|---|
| Parametry UART | prędkość, bity danych, parzystość, bity stopu |
| Struktura ramki | adres, kod funkcji, dane, suma kontrolna |
| Zapytanie ↔ odpowiedź | kto pyta, kto odpowiada, odstępy czasowe |
| Zapis | czy zapis wymaga osobnej ramki i potwierdzenia |
| Znane niespodzianki | np. zmiana „Nastawy CWU” z HA nie zmienia wartości widocznej na pilocie, a zmiana „Nastawy CO” zmienia |

## Czyszczenie przykładów przed publikacją

Przed wklejeniem ramek usuń z nich numery seryjne i identyfikatory urządzenia, jeśli występują w danych.
