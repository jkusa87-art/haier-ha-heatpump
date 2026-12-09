# Zacznij tutaj: przewodnik krok po kroku (dla początkujących)

🇵🇱 **Polski** | 🇬🇧 [English](start-here.en.md)

Ten przewodnik tłumaczy prostym językiem, **co ten projekt robi, czego potrzebujesz i w jakiej kolejności to uruchomić**. Nie musisz od razu robić wszystkiego. Projekt jest podzielony na etapy, a każdy działa sam i daje własną korzyść.

> ⚠️ **Najpierw bezpieczeństwo.** Podłączasz się do wnętrza pompy ciepła. Jeśli nie czujesz się pewnie z elektryką lub hydrauliką, poproś o pomoc fachowca. Pracę przy zasilaniu 230 V (siłowniki podłogówki, Shelly) powinien robić elektryk. Etap 1 (tylko odczyt) jest najbezpieczniejszy: niczego nie zmienia w pompie. Zapis włączaj dopiero, gdy odczyty się zgadzają. Projekt jest udostępniony „tak jak jest”, na Twoją odpowiedzialność, a ingerencja może wpłynąć na gwarancję.

## 1. Co to właściwie jest?

Pompa ciepła Haier ma własny sterownik na ścianie (pilot przewodowy). Można na nim ustawić temperaturę wody grzewczej, ale **nie ma automatycznej „krzywej grzewczej”**, czyli takiej, która sama podnosi temperaturę wody, gdy na dworze jest zimniej, i obniża ją, gdy jest cieplej. Nie da się jej też podpiąć do domowej automatyki.

Ten projekt dodaje małe urządzenie (**ESP32** z modułem **RS485**), które **podsłuchuje rozmowę** między pilotem a pompą, a potem przekazuje dane do **Home Assistanta** (HA, domowy system automatyki). Dzięki temu:

- widzisz w HA temperatury, pracę sprężarki, błędy, tryb pracy,
- możesz z HA zmienić nastawy (opcjonalnie),
- HA sam dobiera temperaturę wody do pogody (**krzywa grzewcza**),
- HA sam przełącza tryb ciszy/mocy (**ECO / QUIET / TURBO**),
- możesz sterować osobno pokojami w podłogówce,
- widzisz **COP** (ile ciepła dostajesz z 1 kWh prądu).

## 2. Czego potrzebujesz

**Wiedza i sprzęt na starcie**

| Potrzebujesz | Po co |
|---|---|
| Pompa ciepła **Haier AU082FYCRA(HW)** z pilotem **YR-E27** (inne modele: zob. [`compatibility.md`](compatibility.md)) | Na tym modelu projekt był testowany |
| Działający **Home Assistant** (najlepiej z dodatkiem **ESPHome**) | Tu trafiają dane i działają automatyzacje |
| **ESP32 DevKit** + **moduł RS485** z automatycznym kierunkiem + kawałek skrętki | Czyta dane z pompy. Szczegóły: [`hardware/README.md`](../hardware/README.md) |
| Lutownica / kable połączeniowe, zasilacz USB | Do podłączenia ESP32 |

**Dodatkowo, tylko dla wybranych etapów**

- Etap 4 (strefy podłogówki): przekaźniki **Shelly**, czujniki temperatury w pokojach.
- Etap 3 (krzywa): dostęp do temperatury zewnętrznej (w projekcie z publicznego serwisu IMGW).

## 3. Etapy: rób po kolei, zatrzymaj się, gdzie chcesz

| Etap | Co dostajesz | Ryzyko dla pompy |
|---|---|---|
| **1. Tylko odczyt** | Dane z pompy w HA | Brak (nic nie zapisujesz) |
| **2. Zapis nastaw** | Zmiana temperatury CO i trybu z HA | Średnie, zapis testuj ostrożnie |
| **3. Krzywa grzewcza** | Temperatura wody wg pogody | Średnie |
| **4. Tryb AUTO i strefy** | Automatyczny tryb i podłogówka strefowa | Zależy od Twojej instalacji |
| **5. COP i statystyki** | Sprawność i zużycie | Brak |

## 4. Etap 1: podłącz i odczytuj

### 4.1 Podłączenie sprzętu

1. **Wyłącz zasilanie pompy** bezpiecznikiem, zanim cokolwiek podłączysz do jej magistrali.
2. Połącz ESP32 z modułem RS485 (w projekcie użyto taniego modułu „TTL na RS485” z automatycznym kierunkiem, opis w [`hardware/README.md`](../hardware/README.md)). Piny łączysz **krzyżowo**: **RXD modułu z TX ESP32 (GPIO17)**, **TXD modułu z RX ESP32 (GPIO16)**, do tego GND i zasilanie VCC zgodnie z opisem modułu. Ustawienia transmisji to 9600 bps, parzystość EVEN, ale wpisane są już w konfigurację.
   ![Schemat połączeń](img/schemat-polaczen.svg)

3. Podłącz linie **A i B** modułu do magistrali RS485 między pilotem a pompą (te same zaciski co pilot). Dokładne miejsce zależy od instalacji, zob. uwagi w [`hardware/README.md`](../hardware/README.md).
4. Zasil ESP32 przez USB, włącz pompę.

### 4.2 Wgranie oprogramowania ESP32 (ESPHome)

1. W HA otwórz dodatek **ESPHome** (Ustawienia, Dodatki; jeśli go nie ma, zainstaluj ze sklepu z dodatkami).
2. Skopiuj [`esphome/secrets.example.yaml`](../esphome/secrets.example.yaml) do pliku **`secrets.yaml`** w katalogu ESPHome i wpisz własne dane Wi-Fi oraz hasła. Klucz `api_encryption_key` wygeneruje ESPHome Builder (nowy klucz przy dodawaniu urządzenia). **Nigdy nie publikuj `secrets.yaml`.**
3. Utwórz nowe urządzenie w ESPHome, wklej zawartość [`esphome/haier-pompa.yaml`](../esphome/haier-pompa.yaml) i kliknij **Install**. Pierwsze wgranie zwykle kablem USB, kolejne bezprzewodowo.
4. W HA pojawi się nowe urządzenie `haier-pompa`. Zatwierdź jego dodanie (Ustawienia, Urządzenia i usługi).

### 4.3 Sprawdź, czy dane są prawdziwe

1. Porównaj z wyświetlaczem pilota: temperatura wody wyjście/wejście, tryb, kod błędu.
2. Wciśnij w HA przycisk **„Zrzut rejestrów”**, aby zobaczyć surowe wartości w logach.
3. Jeśli liczby się zgadzają, etap 1 jest gotowy. Wszystko dalej opiera się na tych odczytach.

> Nic nie odczytuje się lub wartości są „głupie”? Zobacz rozdział **Rozwiązywanie problemów** poniżej.

## 5. Etap 2: zapis nastaw (opcjonalnie)

Konfiguracja ESPHome zawiera encje do **zmiany nastawy CO** (20–55 °C), **nastawy CWU** (30–55 °C) i **trybu** ECO/QUIET/TURBO. ESP wysyła zapis tylko w chwili ciszy na magistrali i **sprawdza odczytem**, czy pompa przyjęła wartość.

- Zmień nastawę z HA o 1 °C i obserwuj, czy pompa i pilot ją pokazują.
- Zapisuj tylko przy faktycznej zmianie. Automatyzacja zmieniająca nastawę co kilka sekund jest błędem.
- Zasada działania zapisu: [`protocol/frames.md`](../protocol/frames.md).

## 6. Etap 3: krzywa grzewcza

Krzywa liczy **docelową temperaturę wody** z temperatury zewnętrznej i temperatury, którą chcesz mieć w domu. Wzór i wszystkie pakiety są gotowe w [`homeassistant/packages/`](../homeassistant/packages/).

### 6.1 Włącz pakiety w HA

1. W `configuration.yaml` dodaj (jeśli jeszcze nie masz):
   ```yaml
   homeassistant:
     packages: !include_dir_named packages
   ```
2. Utwórz katalog `packages` obok `configuration.yaml` i skopiuj do niego pliki z [`homeassistant/packages/`](../homeassistant/packages/). Do krzywej potrzebujesz:

   | Plik | Po co |
   |---|---|
   | `heatpump_imgw.yaml` | Odczyt temperatury z dwóch stacji IMGW. **Wpisz nazwy swoich najbliższych stacji** zamiast `TWOJA_STACJA_1/2` |
   | `heatpump_template.yaml` | Średnia temperatura zewnętrzna, COP, moc cieplna |
   | `heatpump_curve_reference.yaml` | Temperatura odniesienia. **Dostosuj listę stref** do swoich zaworów lub zostaw jedną nastawę |
   | `heatpump_curve_sensor.yaml` | Wzór krzywej, wylicza docelową temperaturę zasilania |
   | `heatpump_curve.yaml` | Automatyzacje: zapis nastawy do pompy wg krzywej |

3. Utwórz **pomocniki** (suwaki i przełączniki w interfejsie): Ustawienia, Urządzenia i usługi, **Pomocnicy**, Utwórz pomocnika. Pełna lista z nazwami i zakresami jest w [`homeassistant/README.md`](../homeassistant/README.md). Najważniejsze to:
   - `input_number.krzywa_nachylenie` (np. start 0,40),
   - `input_number.krzywa_przesuniecie_rownolegle` (start 0),
   - `input_number.krzywa_temperatura_zadana_w_pomieszczeniach` (np. 21–23 °C),
   - `input_boolean.krzywa_grzewcza_wlaczona` (włącznik automatyki).
4. Zamień `notify.mobile_app_TWOJ_TELEFON` w plikach na swoją usługę powiadomień.
5. **Narzędzia deweloperskie, Sprawdź konfigurację**, a potem uruchom HA ponownie.

### 6.2 Jak działa i jak to stroić

**Tak to wygląda w Home Assistancie** (panel zbudowany z tych pakietów). Po lewej przyciski trybów (QUIET / ECO / TURBO / AUTO), włącznik krzywej i nastawy. Po prawej wykres krzywej: niebieska linia to docelowa temperatura wody dla danej temperatury na zewnątrz, a czerwona kropka pokazuje, gdzie jesteś teraz.

![Panel krzywej grzewczej i trybów](img/panel-krzywa-tryby.png)

Niżej na tym samym panelu: temperatura zewnętrzna, docelowa temperatura zasilania z krzywej, rzeczywiste temperatury wody (wyjście Two i wejście Twi), nachylenie i przesunięcie krzywej oraz progi trybu AUTO. Obok jest tabela **COP** (chwilowy, dzienny, miesięczny, roczny).

![Parametry krzywej i COP](img/panel-parametry-cop.png)

Wzór: *temperatura wody = temperatura w domu + nachylenie × 20 × ((różnica temperatur dom–dwór) / 20)^0,7 + przesunięcie*, ograniczone do 25–55 °C.

- **Nachylenie** mówi, jak mocno rośnie temperatura wody, gdy robi się zimno. Dom ciepły i szybko się grzeje: zmniejsz. Dom ciągle wychładza się: zwiększ.
- **Przesunięcie równoległe** podnosi lub obniża całą krzywą o stałą wartość.
- Zmieniaj **po 0,02 nachylenia** i obserwuj 1–2 doby. Dom ma dużą bezwładność, efekt nie jest natychmiastowy.
- Najpierw **włącz automatykę tylko na próbę** i patrz, czy sensownie zmienia nastawę CO.

Więcej o logice: [`homeassistant/logic.md`](../homeassistant/logic.md).

## 7. Etap 4: tryb AUTO i strefy podłogówki

- **Tryb AUTO** (`heatpump_mode_auto.yaml`): HA wybiera ECO / QUIET / TURBO według temperatury zewnętrznej. Progi znajdziesz w pliku i w [`homeassistant/logic.md`](../homeassistant/logic.md). Ręczna zmiana trybu z pilota wyłącza AUTO, żeby HA z Tobą nie walczył.
- **Strefy** (`heatpump_zones_example.yaml`): to **tylko przykład**. Pokazuje, jak otwierać zawory podłogówki przekaźnikami Shelly zależnie od temperatury w pokoju. Skopiuj schemat dla każdej swojej strefy i podmień encje na własne. Elektrykę siłowników 230 V zleć elektrykowi.
- **Alerty** (`heatpump_alerts.yaml`): powiadomienie z opisem, gdy pompa zgłosi kod błędu.

## 8. Etap 5: COP i statystyki

Po kilku dniach działania warto zrobić drugi panel ze statystykami dobowymi: zużycie prądu i ciepło, stopniogodziny grzewcze, temperatura zewnętrzna, **zasilanie wg krzywej vs rzeczywiste (Two)**, komfort w pokojach i częstotliwość sprężarki. Pozwala to porównywać ustawienia: zmieniaj **jedną rzecz naraz** i trzymaj ją co najmniej 3 doby.

![Panel statystyk dobowych](img/panel-statystyki.png)


- `heatpump_template.yaml` liczy **moc cieplną** i **COP** (potrzebuje pomiaru zużycia prądu pompy i wartości przepływu).
- `heatpump_utility_meter.yaml` to propozycja liczników dobowych/miesięcznych/rocznych. Dostosuj nazwy encji do swoich liczników.
- COP z estymaty przepływu jest **orientacyjny**, nie laboratoryjny. Dokładne wzory, źródła błędu i sposób kalibracji: [`cop.md`](cop.md).

## 9. Rozwiązywanie problemów

| Objaw | Co sprawdzić |
|---|---|
| ESP32 nie łączy się z Wi-Fi | Dane w `secrets.yaml`, zasięg, sieć 2,4 GHz |
| Brak danych z pompy / watchdog restartuje ESP co 2 min | Zamienione linie **A i B**, zła masa, uszkodzony przewód, zły moduł RS485 |
| Dane są, ale „bezsensowne” | Parzystość musi być **EVEN (8E1)**, szybkość 9600. Porównaj z wyświetlaczem pilota |
| Odczyt działa, zapis nie | Sprawdź w logach, czy zapis jest ponawiany. Zapis działa tylko w ciszy na magistrali |
| Krzywa „nie zmienia” nastawy | Czy włączony `krzywa_grzewcza_wlaczona`? Czy czujniki temperatury mają wartość? (Narzędzia deweloperskie, Stany) |
| Błąd po skopiowaniu pakietów | Brakujące pomocniki lub encje. Sprawdź nazwy w tabelach w [`homeassistant/README.md`](../homeassistant/README.md) |
| Inny model pompy | Adresy rejestrów mogą się różnić: [`compatibility.md`](compatibility.md) |

Pułapki znalezione w praktyce: [`lessons-learned.md`](lessons-learned.md).

## 10. Słowniczek

| Pojęcie | Znaczenie |
|---|---|
| **Home Assistant (HA)** | Darmowy system automatyki domowej na własnym sprzęcie |
| **ESPHome** | Narzędzie do programowania ESP32 przez plik konfiguracyjny (bez kodowania od zera) |
| **ESP32** | Tani mikrokontroler z Wi-Fi |
| **RS485 / Modbus RTU** | Przewodowy standard komunikacji, którym pilot rozmawia z pompą |
| **Rejestr** | „Komórka pamięci” w pompie z jedną wartością (np. temperatura) |
| **CO / CWU** | Centralne ogrzewanie / ciepła woda użytkowa |
| **Krzywa grzewcza** | Zależność temperatury wody grzewczej od pogody |
| **COP** | Ile kWh ciepła dostajesz z 1 kWh prądu (np. COP 4 = 4 kWh ciepła) |
| **Pakiet (package)** | Plik YAML w HA z grupą powiązanych czujników i automatyzacji |
| **Pomocnik (helper)** | Suwak/przełącznik tworzony w interfejsie HA |
| **Shelly** | Wi-Fi'owe przekaźniki do sterowania zaworami |

## 11. Gdzie dalej

- Zasada budowy ramek i mapa rejestrów: [`protocol/`](../protocol/modbus-registers.md)
- Prywatność przy publikowaniu własnych plików: [`privacy-checklist.md`](privacy-checklist.md)
- Pochodzenie i licencja (GPL-3.0, PyHaier): główny [`README.md`](../README.md)
