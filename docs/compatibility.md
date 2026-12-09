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
| Odczyt temperatur, częstotliwości sprężarki, trybu, błędów | sprawdzone na AU082FYCRA(HW) |
| Zapis „Nastawy CO” (kod A-02) | sprawdzone, zmienia wartość na pilocie |
| Zapis „Nastawy CWU” | **niepotwierdzone**: nie zmienia nastawy na pilocie |
| Tabela kodów funkcji (kategorie A i B) | z dokumentacji sterownika, weryfikowana wybiórczo |
| Tabela czujników NTC | z dokumentacji wariantu AU082FRCRA(HW), **nie** zweryfikowana dla FYCRA |
| Inne modele Haier (np. inna moc, inny moduł) | niesprawdzone |

## Jak sprawdzić swój model

1. Zacznij od samego odczytu i porównaj wartości z wyświetlaczem sterownika.
2. Zmień jedną nastawę na sterowniku i zobacz, który kod funkcji się zmienił.
3. Zapis włączaj dopiero po potwierdzeniu odczytów.

Masz inny model i potwierdzasz (lub obalasz) któryś wiersz? Otwórz Issue albo Pull Request z modelem, wersją oprogramowania i opisem testu.
