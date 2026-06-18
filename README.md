# Pierwsze wersje platformy TMK (kwiecień-maj 2025)

To repozytorium zawiera historyczne pliki — pierwsze wersje platformy do automatyzacji handlu, zbudowanej bez znajomości programowania, wyłącznie z pomocą ChatGPT.

## Pliki

| Plik | Opis | Linii |
|------|------|-------|
| `BotServer.py` | Serwer FastAPI — jeden endpoint `/webhook`, zapis sygnału do CSV | 62 |
| `Automatization.bat` | Uruchamianie ngroka z palca (darmowa wersja) | 3 |
| `TorekMarketKiller_v_1.0.py` | Launcher: odpala FastAPI + ngrok jako subprocesy | 84 |
| `TorekMarketKiller_v_1.1.py` | v1.4 — tray, watchdogi, monitoring internetu i tunelu, auto-restart | 305 |
| `Kod EA.txt` | Expert Advisor (MQL4) — odczyt sygnału, otwarcie pozycji, zapis do historii | ~100 |
| `TESTOWY LOG.txt` | Pierwsza ręczna komenda webhooka z PowerShell | 2 |
| `bot.log` | Ostatni log z 3 maja 2025 | ~15 |

## Kontekst

Te pliki to początek platformy, która 14 miesięcy później rozrosła się do ~34 000 linii kodu. Wszystko zaczęło się od 146 linijek w dwóch oknach konsoli.

Więcej o historii powstania:
- [Artykuł #1: Paradoks Achillesa](https://tmk-tunnel.pl/artykul/paradoks-achillesa-wysoka-stopa-zwrotu)
- [Artykuł #3: Wspomnienia z placu budowy #1](https://tmk-tunnel.pl/artykul/wspomnienia-z-placu-budowy-1)

## Jak odpalić?

To historyczne artefakty — nie odpalą się bez Twoich własnych danych. Żeby zobaczyć jak to działało:

1. Załóż darmowe konto [ngrok](https://ngrok.com/)
2. Pobierz swój auth token
3. Wstaw token i domenę w miejsce placeholderów
4. Podmień ścieżkę do folderu `Files` terminala MT4/MT5

---

🤖 Zbudowane przez operatora LLM bez znajomości programowania. Maj 2025.
