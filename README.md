# Słonie

Rozwiązanie zadania „Słonie”. Mamy `n` słoni o masach `m₁…mₙ`, ustawionych w kolejności `a`.
Trzeba je przestawić do kolejności `b`, zamieniając miejscami po dwa słonie. Jedna zamiana
kosztuje sumę mas obu słoni. Szukamy najmniejszego łącznego kosztu.

**W skrócie**

- Przechodzi 17 z 17 testów, w tym 4 testy z `n = 1 000 000`.
- Złożoność czasowa i pamięciowa to `O(n)`.
- Najwolniejszy test trwa **0,66 s**.

## Uruchomienie

```bash
python3 main.py < zadanie_B/slo1.in
# 30518
```

Wymagania: Python 3.

## Jak to działa

Pokażę to na małym przykładzie z pięcioma słoniami. Żeby nie mylić numeru słonia z jego masą,
każdego słonia nazywam tu jego masą.

| Pozycja | 1 | 2 | 3 | 4 | 5 |
|---|:-:|:-:|:-:|:-:|:-:|
| **Teraz** | 1 | 20 | 30 | 40 | 10 |
| **Ma być** | 1 | 10 | 20 | 30 | 40 |

### Krok 1: podział na cykle

Słoń 10 ma stanąć tam, gdzie teraz stoi 20. Słoń 20 ma stanąć tam, gdzie stoi 30. Słoń 30
idzie na miejsce 40, a 40 na miejsce 10. Wychodzi zamknięty krąg, czyli **cykl**.
Słoń 1 już stoi dobrze i tworzy osobny cykl, który nic nie kosztuje.

```mermaid
flowchart LR
    subgraph C1["Cykl z 4 słoni"]
        direction LR
        s10((10)) --> s20((20)) --> s30((30)) --> s40((40))
        s40 --> s10
    end
    subgraph C2["Już na miejscu"]
        s1((1))
    end
```

Strzałka `X → Y` oznacza, że słoń X ma pójść na miejsce, na którym teraz stoi Y.

Zamiany wewnątrz jednego cyklu nie ruszają pozostałych, więc program liczy koszt każdego
cyklu osobno i sumuje wyniki. Dla cyklu są dwa sposoby i program wybiera tańszy.

### Krok 2: sposób A, praca najlżejszego słonia z cyklu

Najlżejszy w cyklu jest słoń 10. Zamienia się kolejno z każdym słoniem, który stoi na jego
docelowym miejscu. Każda zamiana ustawia co najmniej jednego słonia na swoim miejscu.

| Krok | Zamiana | Kolejność po zamianie | Koszt |
|---|---|---|--:|
| start | | `1 20 30 40 10` | |
| 1 | 10 ↔ 40 | `1 20 30 10 40` | 50 |
| 2 | 10 ↔ 30 | `1 20 10 30 40` | 40 |
| 3 | 10 ↔ 20 | `1 10 20 30 40` | 30 |
| | | **Razem** | **120** |

### Krok 3: sposób B, pożyczenie najlżejszego słonia ze stada

Słoń 1 jest dziesięć razy lżejszy od słonia 10. Opłaca się więc wpuścić go do cyklu, żeby
wykonał całą pracę, a na koniec oddać go na jego miejsce.

| Krok | Zamiana | Kolejność po zamianie | Koszt |
|---|---|---|--:|
| start | | `1 20 30 40 10` | |
| 1 | 1 ↔ 10 (wejście do cyklu) | `10 20 30 40 1` | 11 |
| 2 | 1 ↔ 40 | `10 20 30 1 40` | 41 |
| 3 | 1 ↔ 30 | `10 20 1 30 40` | 31 |
| 4 | 1 ↔ 20 | `10 1 20 30 40` | 21 |
| 5 | 1 ↔ 10 (powrót na miejsce) | `1 10 20 30 40` | 11 |
| | | **Razem** | **115** |

Mimo dwóch dodatkowych zamian sposób B jest tańszy o 5. Wynik 115 potwierdza zarówno
`main.py`, jak i przeszukanie wszystkich możliwych ciągów zamian.

### Krok 4: wzory

Program nie wykonuje zamian, tylko liczy koszt od razu ze wzoru. Dla każdego cyklu:

- `k` to liczba słoni w cyklu,
- `suma` to ich łączna masa,
- `cmin` to najlżejszy słoń w cyklu,
- `gmin` to najlżejszy słoń w całym stadzie.

| Sposób | Wzór | W przykładzie |
|---|---|---|
| A | `suma + (k − 2) · cmin` | 100 + 2 · 10 = **120** |
| B | `suma + cmin + (k + 1) · gmin` | 100 + 10 + 5 · 1 = **115** |

Skąd te wzory? W sposobie A każdy słoń z cyklu poza `cmin` rusza się raz, a `cmin` rusza się
`k − 1` razy. W sposobie B dochodzą dwie zamiany `gmin ↔ cmin`, a całą pracę wykonuje `gmin`.

**Dlaczego wystarczą dwa sposoby?** Każdy słoń z cyklu musi się ruszyć co najmniej raz,
więc `suma` zawsze wchodzi do kosztu. Dodatkowe ruchy najtaniej wykonuje najlżejszy słoń:
`cmin` z wnętrza cyklu albo `gmin` z zewnątrz. Innego kandydata nie ma.

## Decyzje w kodzie

- **Szybkie wczytywanie.** `sys.stdin.buffer.read().split()` wczytuje całe wejście
  (do 3 milionów liczb) jednym wywołaniem.
- **Pętla zamiast rekurencji.** Cykl może mieć milion słoni, a rekurencja w Pythonie
  przekroczyłaby limit głębokości stosu.
- **Dwie tablice.** `p[x]` mówi, który słoń zajmuje teraz miejsce słonia `x`, a `seen`
  zaznacza słonie już odwiedzone.
- **Bez wyjątków w kodzie.** Słoń, który już stoi na swoim miejscu, tworzy cykl z `k = 1`.
  Dla niego sposób A daje `m − m = 0`, więc nie potrzeba osobnego warunku.
- **Duże wyniki.** Wynik sięga 3,4 mld, czyli przekracza zakres 32-bitowej liczby całkowitej.
  Liczby całkowite w Pythonie nie mają limitu, więc kod działa bez zmian.

## Wyniki testów

| Test | n | Czas | Wynik |
|---|---:|---:|:---:|
| slo1ocen | 8 | 0,015 s | ✅ |
| slo1 | 10 | 0,019 s | ✅ |
| slo2ocen | 11 | 0,015 s | ✅ |
| slo3ocen | 15 | 0,018 s | ✅ |
| slo2 | 100 | 0,016 s | ✅ |
| slo3 | 1 000 | 0,018 s | ✅ |
| slo4 | 10 000 | 0,021 s | ✅ |
| slo5 | 100 000 | 0,040 s | ✅ |
| slo4ocen | 500 000 | 0,198 s | ✅ |
| slo6 | 920 000 | 0,588 s | ✅ |
| slo7 | 960 000 | 0,643 s | ✅ |
| slo8a | 980 000 | 0,639 s | ✅ |
| slo8b | 980 000 | 0,435 s | ✅ |
| slo9a | 1 000 000 | 0,472 s | ✅ |
| slo9b | 1 000 000 | 0,582 s | ✅ |
| slo10a | 1 000 000 | 0,661 s | ✅ |
| slo10b | 1 000 000 | 0,633 s | ✅ |
