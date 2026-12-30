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

## Tempo: dodajemy tyle, ile się uczysz

| Nowych słów dziennie | 100 słów starcza na | 500 → 5000 potrwa |
|---|---|---|
| 5 | 20 dni | około 2,5 roku |
| 8 | 13 dni | około 1,5 roku |

- Nową partię dodajemy, gdy zostaje mniej niż 100 niepoznanych słów.
- Nagrania rozkładają się wtedy same: przy 5 słowach dziennie to około 13 tys. znaków miesięcznie, przy 8 około 20 tys.

## Punkt kontrolny co 500 słów

Zanim dodamy dalej:

1. Czy powtórki mieszczą się w 10–15 minutach? Jeśli nie: mniej nowych słów dziennie.
2. Które słowa stale wypadają? Poprawiamy zdanie lub tłumaczenie.
3. Czy w pracy albo na wyjeździe czegoś zabrakło? Te słowa wchodzą poza kolejnością.
4. Czy scenki są za łatwe, czy za trudne?

## Poprawki do źródeł

- Napisy filmowe zawyżają słowa typu zabijać, broń, policja. Takie słowa przesuwamy dalej, jeśli nie są potrzebne na co dzień.
- W etapach 1–3 pierwszeństwo ma słowo z listy Goethe przed słowem tylko częstym w napisach.
- Od etapu 2 część partii (około 10 ze 100) to gotowe zwroty, np. „Ich hätte gern…”, „Kann ich Ihnen helfen?”.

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
