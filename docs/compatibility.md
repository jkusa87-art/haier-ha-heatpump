# Zgodność i testowane modele

Kody funkcji i adresy mogą różnić się między modelami i wersjami oprogramowania. Poniżej wyraźnie oddzielono to, co **sprawdzono na rzeczywistym urządzeniu**, od tego, co pochodzi **tylko z dokumentacji**.

## Sprzęt, na którym powstał projekt

| Element | Model | Status |
|---|---|---|
| Jednostka (monoblok) | Haier AU082FYCRA(HW) | sprawdzone w praktyce |
| Sterownik przewodowy | YR-E27 | sprawdzone w praktyce |
| Moduł c.w.u. / hydrauliczny | ATW-A01 | sprawdzone w praktyce |

## Co jest sprawdzone, a co nie

| Obszar | Status |
|---|---|
| Odczyt temperatur, częstotliwości sprężarki, trybu, błędów (rejestry Modbus) | sprawdzone na AU082FYCRA(HW), mapa wg PyHaier |
| Ciśnienia (Pd/Ps), Thi/Tho, prąd sprężarki | mniej pewne, oznaczone w kodzie jako takie |
| Zapis „Nastawy CO” (rejestry 101–102) | sprawdzone, zmienia wartość na pilocie |
| Zapis trybu ECO/QUIET/TURBO (rejestr 201) | zaimplementowany i używany |
| Zapis „Nastawy CWU” (rejestry 105–106) | zaimplementowany; wpływ na wartość na pilocie **niepotwierdzony** |
| Kody funkcji menu sterownika (kategorie A i B) | z dokumentacji sterownika, nie są rejestrami Modbus |
| Tabela czujników NTC | z dokumentacji wariantu AU082FRCRA(HW), **nie** zweryfikowana dla FYCRA |
| Inne modele Haier (np. inna moc, inny moduł) | niesprawdzone |

## Otwarte pytania

- **Kody operacji przy zapisie.** Projekt wysyła `0x04` (CO) i `0x02` (CWU) w rejestrach 101 i 105. Użytkownicy zgłaszają, że pilot może używać także innych kodów (np. `0x86` dla stanu i temperatury aktywnego trybu). Zapis działa na AU082FYCRA(HW) z odczytem zwrotnym, ale nie porównano ramek z ramkami pilota. Opis w [`../protocol/modbus-registers.md`](../protocol/modbus-registers.md).
- **Wpływ zapisu CWU na wartość na pilocie** nie jest potwierdzony.

## Jak sprawdzić swój model

1. Zacznij od samego odczytu i porównaj wartości z wyświetlaczem sterownika (przycisk „Zrzut rejestrów”).
2. Zmień jedną nastawę na sterowniku i zobacz w logu, który rejestr się zmienił.
3. Zapis włączaj dopiero po potwierdzeniu odczytów.

Masz inny model i potwierdzasz (lub obalasz) któryś wiersz? Otwórz Issue albo Pull Request z modelem, wersją oprogramowania i opisem testu.
