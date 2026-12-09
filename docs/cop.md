# Jak liczony jest COP i jak bardzo mu ufać

COP w tym projekcie jest **szacunkiem**, nie pomiarem. Pompa Haier nie podaje mocy cieplnej ani przepływu, więc trzeba je wyliczyć. Poniżej jest dokładnie jak, co może być błędne i jak poprawić dokładność.

## 1. Wzory (jak w `heatpump_template.yaml`)

| Wielkość | Wzór |
|---|---|
| Moc cieplna [kW] | `przepływ [l/min] ÷ 60 × 4,186 × ΔT` gdzie ΔT = Two − Twi (woda wyjście minus wejście) |
| COP chwilowy | `moc cieplna [kW] ÷ moc elektryczna pompy ciepła [kW]` |
| COP średni (doba, miesiąc, rok) | `ciepło z licznika [kWh] ÷ prąd z licznika [kWh]` (z liczników `utility_meter`, a nie średnia z chwilowych) |

Warunki, żeby liczyć:
- sprężarka pracuje (częstotliwość > 0 Hz),
- ΔT jest dodatnie,
- moc elektryczna pompy większa niż 0,3 kW (poniżej tego COP jest bez sensu).

Ciepło i prąd są liczone osobno dla **CO** i **CWU** (po stanie zaworu trójdrogowego), dlatego jest `COP CO` i `COP CWU`.

## 2. Skąd przepływ

Pompa nie zna przepływu, a przepływomierza zwykle nie ma. Są dwie drogi:

1. **Wartość stała (pomocnik).** Wpisujesz do `input_number.przeplyw_c_o_l_min` przepływ obiegu c.o. w l/min. To wartość używana do liczenia mocy cieplnej. Najdokładniejsza, jeśli przepływ naprawdę jest stały.
2. **Szacunek z poboru pompy obiegowej.** Gdy pompa obiegowa pracuje w stałym trybie (np. stałe obroty), jej pobór prądu zależy od przepływu. Czujnik `Pompa IBO przepływ szac.` przelicza moc z gniazdka pomiarowego na l/min liniowo: `(P − 18,5 W) ÷ 18,05 × 1000 ÷ 60`. **Te współczynniki są skalibrowane tylko dla pompy IBO MAGI 2 25-80/180** w moim układzie. Przy innej pompie nie mają sensu.

### Jak skalibrować własną pompę obiegową

1. Ustaw pompę obiegową na stałe obroty (stały tryb, nie automatyczny).
2. Zmierz prawdziwy przepływ przynajmniej w jednym punkcie: przepływomierz, ultradźwiękowy czujnik zakładany na rurę, albo ręcznie (wiadro z miarką i stoper na odpływie, jeśli to możliwe w Twojej instalacji).
3. Zapisz pobór pompy w tym punkcie. Dla drugiego punktu zmień obroty lub przymknij zawory i zmierz ponownie.
4. Z dwóch punktów wyznacz prostą `przepływ = (P − P0) ÷ a` i wpisz własne współczynniki zamiast 18,5 i 18,05.

## 3. Ile można temu ufać

COP z estymaty jest **orientacyjny**. Dobry do **porównywania ustawień i trendów**, słaby do porównań z kartą katalogową.

Główne źródła błędu:

- **Czujniki Two i Twi.** Błąd rzędu 0,5–1 K jest normalny. Przy ΔT rzędu 3–5 K (podłogówka, niska temperatura) to nawet 20–30% błędu mocy cieplnej.
- **Przepływ nie jest stały.** Zawory stref, zmiana obrotów pompy i zmiana trybu pompy obiegowej zmieniają go. Szacunek z poboru pompy jest przybliżeniem.
- **Stany nieustalone.** Start sprężarki, odszranianie i krótkie cykle zaburzają COP chwilowy. Dlatego patrz na średnie dobowe i miesięczne, a nie na pojedyncze odczyty.
- **Bufor i obiegi.** Ciepło liczone z Two−Twi dotyczy tylko obiegu, na którym stoją czujniki.
- **Pobór prądu.** Licznik mierzy też elektronikę pompy (np. postój), więc COP całoroczny jest nieco niższy niż „samej sprężarki”.
- **Czynnik.** Wzór zakłada wodę. Przy glikolu ciepło właściwe jest inne.

## 4. Jak poprawić dokładność

- Zamontuj **przepływomierz** (nawet tani, na przewodzie powrotnym) i wpisuj jego wartość zamiast stałej. To najlepszy pojedynczy krok.
- Użyj dokładnych czujników temperatury na zasilaniu i powrocie (np. dwa DS18B20 blisko siebie, skalibrowane w jednej kąpieli) zamiast polegać tylko na Two/Twi z pompy.
- Porównuj COP **w tych samych przedziałach temperatury zewnętrznej** i **osobno dla każdego trybu** (ECO / QUIET / TURBO).
- Nie wyciągaj wniosków z jednej doby. Zmieniaj jedną rzecz naraz i trzymaj ustawienie min. 3 doby.

Zobacz też: [`../homeassistant/logic.md`](../homeassistant/logic.md), [`lessons-learned.md`](lessons-learned.md).
