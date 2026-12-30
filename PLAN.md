# Plan dodawania słów (500 → 5000)

## Skąd bierzemy słowa

1. **Listy Goethe-Institut** A1, A2, B1: trzon poziomów podstawowych (jeszcze nieporównane z aplikacją).
2. **Kolejka częstotliwości** `tools/kolejka.tsv`: 6000 kandydatów od najczęstszych w napisach filmowych, bez słów już dodanych.
3. **Potrzeby własne:** sklep i systemy zacienień, wakacje, codzienne sytuacje. Wchodzą nawet, gdy są rzadkie.

## Etapy

| Etap | Słowa | Trzon | Proporcje w partii 100: ogólne / sklep / wakacje i codzienne |
|---|---|---|---|
| 1 | 501–1000 | luki A1 i A2, góra kolejki | 60 / 20 / 20 |
| 2 | 1001–2000 | A2, kolejka | 70 / 15 / 15 |
| 3 | 2001–3000 | B1, kolejka | 75 / 15 / 10 |
| 4 | 3001–5000 | kolejka, słownictwo B1–B2 i branżowe | 80 / 10 / 10 |

## Zasady każdej partii (100 słów)

1. Uruchom `tools/kolejka.py` i bierz słowa od góry. Pominięcie wymaga powodu: imię, wykrzyknik, wulgaryzm, zła forma podstawowa, duplikat.
2. Kolejka jest surowa (automatyczne sprowadzanie do formy podstawowej), więc każde słowo trzeba sprawdzić.
3. Rzeczownik: rodzajnik i liczba mnoga.
4. Jedno krótkie, naturalne zdanie, możliwie ze słów już znanych. Tłumaczenie po polsku.
5. Po partii: test, nowa wersja, nagrania (workflow "Nagrania ElevenLabs", limit 0).
6. Scenki: około 10 na każde 100 słów, uzupełniane co 500 słów.
7. Po każdym etapie: przegląd zdań, najlepiej przez kogoś znającego niemiecki.

## Do pilnowania

- Znaki ElevenLabs: około 8–9 tys. na 100 słów, czyli około 400 tys. na drogę z 500 do 5000.
- Rozmiar nagrań: dziś 29 MB, przy 5000 słów około 300 MB. Przy około 2000 słów zmienić pobieranie offline, żeby nie ściągać wszystkiego naraz.

Źródło częstotliwości: FrequencyWords (hermitdave), dane OpenSubtitles, CC BY-SA 4.0.
