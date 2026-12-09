# Lista kontrolna prywatności (przed każdą publikacją)

- [ ] Brak `secrets.yaml`, haseł Wi-Fi, kluczy API/OTA, tokenów MQTT, SUPLA, Shelly, Tasmota.
- [ ] Brak adresów IP z sieci lokalnej i nazw hostów (zamień na `192.168.x.x`).
- [ ] Brak współrzędnych, miejscowości, adresu i innych danych lokalizacyjnych (zamień na zmienne).
- [ ] Brak nazw domowników i opisów pomieszczeń pozwalających zidentyfikować dom.
- [ ] Brak numerów seryjnych, MAC-ów i identyfikatorów urządzeń na zdjęciach i w logach.
- [ ] Brak `.storage/`, kopii zapasowych HA, baz danych, plików logów.
- [ ] Zrzuty dashboardu bez adresów, maili i prywatnych nazw.
- [ ] Przeskanowano całość pod kątem sekretów (np. gitleaks lub skanowanie sekretów GitHuba).
- [ ] Repozytorium założone od zera. Historia nie zawiera niczego, co potem usunięto.
- [ ] Autor commitów: `jkusa87-art`.
