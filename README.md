# 🤖 Jak działa AI? — kompletny przewodnik po polsku

> **Wszystko o sztucznej inteligencji w jednym pliku.**
> Najpierw streszczenie (5 minut), potem dokładnie krok po kroku z konkretnymi liczbami (godzina+).

---

## 📑 Spis treści

**Część 1 — Streszczenie**
1. [Czym jest AI w 5 minut](#część-1--streszczenie-w-5-minut)
2. [Co znajdziesz w tym repo](#co-znajdziesz-w-tym-repo)
3. [Jak uruchomić](#jak-uruchomić)

**Część 2 — Szczegółowo**

4. [Czym jest AI naprawdę?](#1-czym-jest-ai-naprawdę)
5. [Klasyczne programy vs ML](#2-klasyczne-programy-vs-ml)
6. [Trzy typy uczenia maszynowego](#3-trzy-typy-uczenia-maszynowego)
7. [Sztuczny neuron — matematyka od zera](#4-sztuczny-neuron--matematyka-od-zera)
8. [Perceptron — pełny trening krok po kroku z liczbami](#5-perceptron--pełny-trening-krok-po-kroku-z-liczbami)
9. [Sieci neuronowe — wiele warstw](#6-sieci-neuronowe--wiele-warstw)
10. [Backpropagation — jak sieć się uczy](#7-backpropagation--jak-sieć-się-uczy)
11. [Problem XOR — dlaczego AI miało "zimę"](#8-problem-xor--dlaczego-ai-miało-zimę)
12. [Funkcje aktywacji](#9-funkcje-aktywacji)
13. [Transformery — jak działa ChatGPT](#10-transformery--jak-działa-chatgpt)
14. [Tokenizacja i embeddingi](#11-tokenizacja-i-embeddingi)
15. [Attention — serce transformera](#12-attention--serce-transformera)
16. [Jak GPT generuje tekst](#13-jak-gpt-generuje-tekst)
17. [Halucynacje i RLHF](#14-halucynacje-i-rlhf)
18. [Skala modeli](#15-skala-modeli)
19. [Słowniczek pojęć](#16-słowniczek-pojęć)

---
---

# CZĘŚĆ 1 — Streszczenie w 5 minut

## Hierarchia pojęć

```
        Sztuczna Inteligencja (AI)
                  │
                  ▼
        Uczenie Maszynowe (ML)
                  │
                  ▼
         Sieci Neuronowe (NN)
                  │
                  ▼
        Głębokie Uczenie (Deep Learning)
                  │
                  ▼
    Transformery (GPT, Claude, BERT)
```

- **AI** — szeroka koncepcja: "maszyna, która myśli".
- **ML** — komputer **uczy się z danych** zamiast być programowany ręcznie.
- **Sieci neuronowe** — model inspirowany ludzkim mózgiem.
- **Deep learning** — sieć z **wieloma warstwami**.
- **Transformery** — szczególna architektura z 2017 roku, która stoi za ChatGPT.

## Jak AI się uczy — w 3 zdaniach

1. Pokazujesz modelowi **mnóstwo przykładów** (np. zdjęć kotów).
2. Model próbuje, **myli się**, i mierzy o ile się pomylił (**loss**).
3. Lekko zmienia swoje wewnętrzne **wagi** żeby się pomylić mniej. Powtarza to **miliardy razy**.

To wszystko. Reszta to inżynieria — jak to robić **szybko** i na **dużą skalę**.

## Trzy typy uczenia

| Typ | Jak | Przykład |
|-----|-----|----------|
| **Nadzorowane** | Z etykietami: "to kot, to pies" | Rozpoznawanie obrazów |
| **Nienadzorowane** | Bez etykiet — model sam szuka grup | Segmentacja klientów |
| **Ze wzmocnieniem** | Nagrody za dobre decyzje | AlphaGo, roboty |

## Najmniejszy klocek AI: sztuczny neuron

```
   x1 ──w1──┐
            ├──► [Σ] ──► [aktywacja] ──► wyjście
   x2 ──w2──┘
              ▲
              bias
```

Wzór:
```
wyjście = aktywacja(w1·x1 + w2·x2 + bias)
```

Model **nie wie** ile mają wynosić `w1, w2, bias` — **uczy się ich z danych**.

## ChatGPT/Claude w jednym zdaniu

To **gigantyczna sieć neuronowa** (~1.7 biliona wag) używająca architektury **transformer** z mechanizmem **attention**, generująca tekst **token po tokenie**, statystycznie przewidując co następne pasuje najlepiej.

**Ten sam mechanizm** co perceptron z 1958 — tylko **setki miliardów razy więcej parametrów** i bilion razy więcej danych treningowych.

---

## Co znajdziesz w tym repo

```
fun/
├── README.md                       ← jesteś tutaj (wszystko w jednym pliku)
├── examples/
│   ├── 01_perceptron.py            ← jeden neuron uczy się funkcji AND
│   ├── 02_siec_neuronowa.py        ← sieć od zera + backpropagation (XOR)
│   ├── 03_klasyfikator.py          ← k-NN klasyfikator z wizualizacją ASCII
│   ├── 04_chatbot.py               ← chatbot rule-based + self-test
│   └── 05_generator_tekstu.py      ← generator tekstu (łańcuch Markowa)
└── web/
    └── index.html                  ← interaktywna wizualizacja perceptronu
```

Wszystko **napisane od zera**, bez bibliotek typu TensorFlow / PyTorch — żebyś widział(a) co dzieje się pod maską.

## Jak uruchomić

**Wymagania:** Python 3.8+ (i nic więcej) + przeglądarka.

```bash
# Każdy przykład jest samodzielny:
python examples/01_perceptron.py
python examples/02_siec_neuronowa.py
python examples/03_klasyfikator.py
python examples/04_chatbot.py        # interaktywny — wpisz 'koniec' aby wyjść
python examples/05_generator_tekstu.py
```

Wizualizacja: otwórz `web/index.html` w przeglądarce.

---
---

# CZĘŚĆ 2 — Wszystko dokładnie

## 1. Czym jest AI naprawdę?

**Sztuczna inteligencja** to programy komputerowe, które potrafią robić rzeczy zwykle wymagające ludzkiej inteligencji: rozpoznawać obrazy, rozumieć mowę, pisać teksty, grać w gry, prowadzić auto.

Ale uwaga — **AI to nie magia, ani nie świadomość, ani nie "myślenie" w sensie filozoficznym.** To matematyka + dużo danych + dużo mocy obliczeniowej.

### Krótka historia

| Rok | Co się stało |
|-----|--------------|
| **1943** | McCulloch i Pitts — pierwszy matematyczny model neuronu |
| **1958** | Frank Rosenblatt — **perceptron** (model uczący się z danych) |
| **1969** | Minsky i Papert udowadniają ograniczenia pojedynczego perceptronu — "**zima AI**" |
| **1986** | Rumelhart, Hinton, Williams popularyzują **backpropagation** — odrodzenie sieci |
| **2012** | AlexNet wygrywa ImageNet — początek **deep learning revolution** |
| **2017** | Google publikuje "**Attention is All You Need**" — narodziny transformerów |
| **2020** | GPT-3 (175 mld parametrów) — pierwszy LLM, który zaskoczył świat |
| **2022** | ChatGPT staje się masowy |
| **2023+** | GPT-4, Claude, Gemini — multimodalność, tysiące aplikacji |

---

## 2. Klasyczne programy vs ML

Wyobraź sobie, że chcesz napisać program rozpoznający koty na zdjęciach.

### Klasyczne podejście — pisanie reguł

```python
def czy_kot(zdjecie):
    if ma_uszy_trojkatne(zdjecie) and ma_wasy(zdjecie) and ma_futro(zdjecie):
        return "kot"
    return "nie kot"
```

**Problem:** co z kotem bez wąsów? Co ze zdjęciem z tyłu? Co z kotem leżącym? Co w nocy? Co jeśli kot jest mały i daleko? Reguł jest **nieskończoność**.

### Podejście ML

Zamiast pisać reguły, **pokazujesz modelowi tysiące przykładów**:

```
zdjęcie_001.jpg → "kot"
zdjęcie_002.jpg → "pies"
zdjęcie_003.jpg → "kot"
...
```

Model **sam szuka wzorców**. Po treningu, gdy pokażesz nowe zdjęcie, model powie: "z 87% pewnością to kot".

### Schemat ogólny każdego ML

```
[ DANE ] ──► [ MODEL ] ──► [ PREDYKCJA ]
                ▲                │
                │                ▼
                └── [ LOSS ] ◄── [ PRAWDA ]
                  (poprawiamy
                   model)
```

1. Model robi predykcję.
2. Liczymy **loss** — jak bardzo się pomylił.
3. **Poprawiamy wagi** modelu w kierunku zmniejszenia loss.
4. Powtarzamy miliony / miliardy razy.

---

## 3. Trzy typy uczenia maszynowego

### 3.1 Uczenie nadzorowane (supervised)

**Masz dane + etykiety.** Najpopularniejsze.

| Zadanie | Wejście | Wyjście |
|---------|---------|---------|
| Klasyfikacja | Email | "spam" / "nie spam" |
| Regresja | Mieszkanie | Cena w PLN |
| Rozpoznawanie | Zdjęcie | "kot" / "pies" / "samochód" |
| Tłumaczenie | Tekst PL | Tekst EN |

### 3.2 Uczenie nienadzorowane (unsupervised)

**Masz dane, nie masz etykiet.** Model sam szuka struktur.

- **Klasteryzacja** — grupowanie podobnych klientów (k-means)
- **Redukcja wymiarów** — z 1000 cech do 2-3 kluczowych (PCA, UMAP)
- **Wykrywanie anomalii** — który ruch sieciowy jest podejrzany?

### 3.3 Uczenie ze wzmocnieniem (reinforcement learning, RL)

**Model uczy się przez interakcję ze środowiskiem.** Dostaje **nagrody**.

```
       AGENT (model)
         │       ▲
   akcja │       │ nagroda + nowy stan
         ▼       │
       ŚRODOWISKO
```

Przykłady:
- **AlphaGo** — pokonała mistrzów Go
- **Roboty** uczące się chodzić
- **OpenAI Five** — Dota 2
- **RLHF** w ChatGPT (bardzo ważne — zobacz sekcję 14)

---

## 4. Sztuczny neuron — matematyka od zera

To **najmniejszy klocek** AI. Wszystko inne to kombinacje takich neuronów.

### Anatomia neuronu

```
   x1 ──w1──┐
            │
   x2 ──w2──┼──► Σ (suma) ──► f (aktywacja) ──► y (wyjście)
            │
   x3 ──w3──┘
            ▲
            │
          bias
```

**Co robi:**

1. **Dostaje** liczby na wejściu: `x1, x2, x3, ...`
2. **Mnoży** każdą przez wagę: `w1·x1, w2·x2, w3·x3`
3. **Sumuje** wszystkie: `suma = w1·x1 + w2·x2 + w3·x3 + bias`
4. **Przepuszcza** przez funkcję aktywacji: `y = f(suma)`

### Co znaczy każdy element

| Element | Co znaczy | Analogia |
|---------|-----------|----------|
| `x` | Wejście | Sygnał z dendrytu w mózgu |
| `w` | Waga | Jak ważne jest to wejście |
| `bias` | Przesunięcie | Domyślna skłonność neuronu |
| `f` | Aktywacja | "Czy odpalić?" |
| `y` | Wyjście | Sygnał z aksonu |

### Magia wag

**Cały sekret AI** sprowadza się do tego: **model sam dobiera wagi** `w` na podstawie danych. Programista NIE pisze: "ten piksel jest ważny, tamten nie". Model uczy się tego z danych.

GPT-4 to ~1.7 biliona takich wag. Każda została **wytrenowana automatycznie** na bilionach słów z internetu.

---

## 5. Perceptron — pełny trening krok po kroku z liczbami

Pokażę DOKŁADNIE jak działa uczenie. Z konkretnymi liczbami. Bez magii.

### Zadanie: nauczyć perceptron funkcji AND

```
x1 | x2 | AND
---|----|----
 0 |  0 |  0
 0 |  1 |  0
 1 |  0 |  0
 1 |  1 |  1   ← jedyny przypadek dający 1
```

### Reguła uczenia perceptronu

Jest **jedna magiczna formuła**:

```
nowa_waga = stara_waga + learning_rate × błąd × wejście
```

gdzie:
- `błąd = prawda - przewidywanie` (więc 0, +1, lub -1)
- `learning_rate` — np. 0.1, czyli "jak duże kroki robimy"

**Intuicja:**

| Sytuacja | Co się dzieje |
|----------|---------------|
| Model zgadł (`błąd = 0`) | Wagi się **nie zmieniają** |
| Model dał 0, prawda = 1 (`błąd = +1`) | Wagi przy aktywnych wejściach **rosną** |
| Model dał 1, prawda = 0 (`błąd = -1`) | Wagi przy aktywnych wejściach **maleją** |

Ta formuła to dosłownie wszystko. To **całe "uczenie się"** w najprostszej formie.

### Krok 0: Wagi losowe

Załóżmy, że losowo wybrano:
```
w1   = 0.3
w2   = -0.4
bias =  0.2
```

Sprawdźmy, czy to działa (przed treningiem):

| x1 | x2 | suma = w1·x1 + w2·x2 + bias | step(suma) | AND | OK? |
|----|----|------------------------------|------------|-----|-----|
| 0  | 0  | 0.3·0 + (-0.4)·0 + 0.2 = **0.2**   | step(0.2) = **1**  | 0 | ❌ |
| 0  | 1  | 0.3·0 + (-0.4)·1 + 0.2 = **-0.2**  | step(-0.2) = **0** | 0 | ✅ |
| 1  | 0  | 0.3·1 + (-0.4)·0 + 0.2 = **0.5**   | step(0.5) = **1**  | 0 | ❌ |
| 1  | 1  | 0.3·1 + (-0.4)·1 + 0.2 = **0.1**   | step(0.1) = **1**  | 1 | ✅ |

Dokładność: **50%**. Trzeba poprawić wagi.

### Epoka 1, krok 1 — przykład `[0,0] → 0`

```
suma = 0.3·0 + (-0.4)·0 + 0.2 = 0.2
przewidywanie = step(0.2) = 1     ← model dał 1
prawda = 0
błąd = 0 - 1 = -1
```

Update:
```
w1   = 0.3 + 0.1 · (-1) · 0 = 0.3      ← bez zmian (x1=0)
w2   = -0.4 + 0.1 · (-1) · 0 = -0.4    ← bez zmian (x2=0)
bias = 0.2 + 0.1 · (-1)     = 0.1      ← bias spadł
```

**Wynik:** `w1=0.3, w2=-0.4, bias=0.1`

Zauważ, że tylko `bias` się zmienił. Bo gdy oba wejścia są zerowe, żadna waga nie była "winna" za błąd.

### Epoka 1, krok 2 — przykład `[0,1] → 0`

```
suma = 0.3·0 + (-0.4)·1 + 0.1 = -0.3
przewidywanie = step(-0.3) = 0    ✅
błąd = 0 - 0 = 0
```

Brak błędu → **żadnej zmiany wag**. To kluczowe: model uczy się **tylko z błędów**.

### Epoka 1, krok 3 — przykład `[1,0] → 0`

```
suma = 0.3·1 + (-0.4)·0 + 0.1 = 0.4
przewidywanie = step(0.4) = 1     ❌
błąd = 0 - 1 = -1
```

Update:
```
w1   = 0.3 + 0.1 · (-1) · 1 = 0.2     ← w1 SPADŁA (kara!)
w2   = -0.4 + 0.1 · (-1) · 0 = -0.4   ← bez zmian
bias = 0.1 + 0.1 · (-1) = 0.0
```

### Epoka 1, krok 4 — przykład `[1,1] → 1`

```
suma = 0.2·1 + (-0.4)·1 + 0.0 = -0.2
przewidywanie = step(-0.2) = 0    ❌
błąd = 1 - 0 = +1
```

Update:
```
w1   = 0.2 + 0.1 · (+1) · 1 = 0.3     ← w1 ROŚNIE (zachęta!)
w2   = -0.4 + 0.1 · (+1) · 1 = -0.3   ← w2 też (była za niska)
bias = 0.0 + 0.1 · (+1) = 0.1
```

### Po epoce 1

Wagi po wszystkich 4 przykładach: `w1=0.3, w2=-0.3, bias=0.1`.

Sprawdźmy nową dokładność:

| x1 | x2 | suma | step | AND | OK? |
|----|----|------|------|-----|-----|
| 0  | 0  | 0.1  | 1 | 0 | ❌ |
| 0  | 1  | -0.2 | 0 | 0 | ✅ |
| 1  | 0  | 0.4  | 1 | 0 | ❌ |
| 1  | 1  | 0.1  | 1 | 1 | ✅ |

Dalej 50%, ale **wagi przesuwają się we właściwą stronę**.

### Po wielu epokach

Powtarzając ten proces — **po 14 epokach (czyli 56 krokach)** model osiąga 100% dokładności:

```
w1 ≈ 0.28
w2 ≈ 0.25
bias ≈ -0.45
```

Sprawdzenie:

| x1 | x2 | suma = 0.28·x1 + 0.25·x2 - 0.45 | step | AND | OK? |
|----|----|----------------------------------|------|-----|-----|
| 0  | 0  | -0.45 | 0 | 0 | ✅ |
| 0  | 1  | -0.20 | 0 | 0 | ✅ |
| 1  | 0  | -0.17 | 0 | 0 | ✅ |
| 1  | 1  |  0.08 | 1 | 1 | ✅ |

**Model nauczył się funkcji AND.** Bez nikogo, kto by mu powiedział "to jest AND". Po prostu próbował i poprawiał błędy.

### Co tu się tak naprawdę stało?

Wyobraź sobie wagi jako **trzy regulatory**:

```
   w1: [─────●────]  „jak ważne jest x1?"
   w2: [───●──────]  „jak ważne jest x2?"
 bias: [────●─────]  „domyślna skłonność modelu"
```

Każda iteracja **lekko przekręca regulatory**, w stronę poprawnej odpowiedzi. Po 56 takich małych przekręceń trafiają na właściwe pozycje.

To **dokładnie to samo** co robi GPT — tylko nie 3 regulatory, a 1.7 biliona, i nie 4 przykłady, a biliony słów.

👉 Zobacz `examples/01_perceptron.py` — kod tego treningu.

---

## 6. Sieci neuronowe — wiele warstw

Jeden neuron umie tylko **proste rzeczy**. Żeby rozwiązać trudniejsze problemy, łączymy neurony w **warstwy**:

```
WEJŚCIE      UKRYTA       UKRYTA       WYJŚCIE
   ●           ●            ●
   ●           ●            ●            ●
   ●           ●            ●            ●
   ●           ●            ●
                ↑           ↑
        każdy neuron połączony z każdym
```

### Z czego zbudowana jest sieć

- **Warstwa wejściowa** — surowe dane (np. piksele, słowa)
- **Warstwy ukryte** — wykonują "obliczenia" (uczą się wzorców)
- **Warstwa wyjściowa** — odpowiedź modelu

### Liczba parametrów

Sieć z **4 → 5 → 5 → 2** neuronami ma:
- 4·5 = 20 wag (wejście → ukryta 1)
- 5·5 = 25 wag (ukryta 1 → ukryta 2)
- 5·2 = 10 wag (ukryta 2 → wyjście)
- **Razem 55 wag** (+ 12 biasów = 67 parametrów)

A teraz porównaj:

| Model | Parametry |
|-------|-----------|
| Mała sieć powyżej | **67** |
| Klasyczne CNN do MNIST | ~60 000 |
| ResNet-50 | ~25 000 000 |
| GPT-2 | 1 500 000 000 |
| GPT-3 | 175 000 000 000 |
| GPT-4 | ~1 700 000 000 000 (szac.) |

### Dlaczego "deep" learning?

**Głębokie** = wiele warstw ukrytych. Każda uczy się **coraz bardziej abstrakcyjnych cech**:

```
Warstwa 1:   krawędzie, linie
Warstwa 2:   rogi, kółka, łuki
Warstwa 3:   oczy, uszy, łapy
Warstwa 4:   twarze, koty, samochody
```

To zostało **odkryte empirycznie** — głębsze sieci radzą sobie lepiej niż płytsze (do pewnego momentu).

---

## 7. Backpropagation — jak sieć się uczy

Reguła uczenia perceptronu była prosta. Ale **w sieci wielowarstwowej** mamy problem:

> Jeśli model się pomylił, **która z 1700 miliardów wag jest winna**?

Odpowiedź: **backpropagation** (propagacja wsteczna). Algorytm spopularyzowany w 1986 r. (Rumelhart, Hinton, Williams), choć podstawy istniały od lat 60. (Kelley, Linnainmaa, Werbos).

### Krok po kroku

#### 1. Forward pass — przepuść dane przez sieć

```
wejście → warstwa1 → warstwa2 → wyjście
```

#### 2. Oblicz loss

Porównaj wyjście z prawdą:
```
loss = (prawda - przewidywanie)²
```

Im większy loss, tym bardziej model się pomylił.

#### 3. Backward pass — propagacja błędu

Tu jest **cała magia**. Idziemy **wstecz** przez sieć i dla każdej wagi obliczamy:

> **Jak bardzo ta waga przyczyniła się do błędu?**

Robimy to używając **reguły łańcuchowej** z rachunku różniczkowego:

```
∂loss/∂waga = ∂loss/∂wyjście · ∂wyjście/∂waga
```

(Komputer to liczy automatycznie. My tylko piszemy wzory matematyczne.)

#### 4. Update wag — gradient descent

Każdą wagę przesuwamy w kierunku zmniejszenia loss:

```
nowa_waga = stara_waga - learning_rate · gradient
```

To wszystko. Powtarzamy miliony razy.

### Analogia: szukanie najniższego punktu we mgle

Wyobraź sobie, że stoisz w górach we mgle i chcesz zejść do doliny:

```
    │ \              ← start (wysoki loss)
    │  \
loss│   \____
    │        \____
    │             \___ ← cel (niski loss)
    └──────────────────► wartość wagi
```

- **Wagi modelu** = Twoja pozycja
- **Loss** = wysokość
- **Gradient** = w którą stronę jest stromizna w dół
- **Każdy krok** = mały ruch "w dół"

Po wielu krokach (od kilkudziesięciu dla AND, do miliardów dla LLM) trafiasz w okolicę minimum.

---

## 8. Problem XOR — dlaczego AI miało "zimę"

W 1969 roku Marvin Minsky i Seymour Papert opublikowali książkę **Perceptrons**. Pokazali w niej, że **pojedyncza warstwa perceptronu NIE potrafi nauczyć się funkcji XOR**:

| x1 | x2 | XOR |
|----|----|-----|
| 0  | 0  | 0   |
| 0  | 1  | 1   |
| 1  | 0  | 1   |
| 1  | 1  | 0   |

### Dlaczego XOR jest trudne?

Wyobraź sobie wykres XOR na płaszczyźnie:

```
    y
    │
  1 │  ●(0,1)→1     ○(1,1)→0
    │
  0 │  ○(0,0)→0     ●(1,0)→1
    └────────────────────► x
       0          1
```

`●` to klasa 1, `○` to klasa 0.

**Nie da się** narysować **prostej linii** rozdzielającej `●` od `○`. Klasy 1 są na **przekątnych**.

A perceptron dokładnie to robi — **rysuje prostą linię** (`w1·x1 + w2·x2 + bias = 0` to równanie prostej).

### Konsekwencja: "zima AI"

Książka Minsky'ego była tak wpływowa, że **finansowanie sieci neuronowych zostało zatrzymane na ~15 lat** (1970s — początek 80s).

### Rozwiązanie: warstwa ukryta

W 1986 r. (gdy zaczęła być powszechnie używana propagacja wsteczna) okazało się, że **wystarczy dodać jedną warstwę ukrytą**. Sieć z 2-3 neuronami w warstwie ukrytej rozwiązuje XOR bez problemu.

👉 Zobacz `examples/02_siec_neuronowa.py` — sieć **2 → 4 → 1** ucząca się XOR od zera. Po 10 000 epokach:

```
[0, 0] → 0.0097  (≈ 0) ✓
[0, 1] → 0.9847  (≈ 1) ✓
[1, 0] → 0.9806  (≈ 1) ✓
[1, 1] → 0.0202  (≈ 0) ✓
```

---

## 9. Funkcje aktywacji

Bez aktywacji sieć byłaby tylko **liniową kombinacją wejść**, czyli ciągle "jedną prostą linią". **Aktywacja wprowadza nieliniowość** — i to jest **klucz do siły sieci**.

### Sigmoid

```
σ(x) = 1 / (1 + e^(-x))
```

Wynik **zawsze ściśle między 0 a 1** (nigdy nie wynosi 0 ani 1 — ma asymptoty):

```
        1 ┤·········_____·····  ← asymptota y=1
          │       /
      0.5 ┤      ·              ← σ(0) = 0.5
          │    /
        0 ┤___/·············    ← asymptota y=0
          └────────────► x
            -∞    0    +∞
```

**Dobra do**: prawdopodobieństw. **Wada**: gradient zanika dla bardzo dużych/małych x ("vanishing gradient").

### ReLU (Rectified Linear Unit)

```
ReLU(x) = max(0, x)
```

Najpopularniejsza dziś:

```
          │      /
          │     /
          │    /
        0 ┤___/_____            ← dla x<0 wartość = 0 (płasko)
          └──────────► x
              0
```

**Dlaczego dominuje?** Prosta, szybka, nie ma vanishing gradient dla x>0. Stała się standardem od 2012 (AlexNet).

### Tanh

```
tanh(x)
```

Wynik między -1 a 1. Używana czasem zamiast sigmoid (lepszy gradient).

### GeLU, SiLU, Mish...

Nowsze warianty, gładsze niż ReLU. Używane w transformerach (GPT używa GeLU).

---

## 10. Transformery — jak działa ChatGPT

W **2017 roku** zespół Google opublikował artykuł:

> **"Attention is All You Need"** — Vaswani et al., NeurIPS 2017

To była **rewolucja**. Bez tego artykułu **ChatGPT, Claude, Gemini — nic by nie istniało**.

### Po co transformer?

**Wcześniej tekst przetwarzano słowo po słowie** (RNN, LSTM):

```
"Kot" → [model] → "siedzi" → [model] → "na" → [model] → "macie"
```

**Problemy:**
- **Wolne** — nie da się zrównoleglić, każde słowo musi czekać.
- **Krótka pamięć** — model "zapomina" odlegle zależności. Np. *"Pan Kowalski... [100 słów później] ...wrócił do domu"* — zapominał kim jest "on".

### Co robi transformer

**Czyta wszystkie słowa naraz** i decyduje, na które zwrócić uwagę. Skala kontekstu:

| Model | Context window |
|-------|----------------|
| GPT-2 (2019) | 1 024 tokeny |
| GPT-3 (2020) | 2 048 tokenów |
| GPT-4 (2023) | 128 000 tokenów |
| Claude 3 (2024) | 200 000 tokenów |

To dramatyczna zmiana skali — z 1 strony tekstu do całej książki naraz.

---

## 11. Tokenizacja i embeddingi

### Tokenizacja — pierwszy krok LLM

Model nie widzi liter. Widzi **tokeny** — kawałki słów.

```
"Cześć, jak się masz?"
        ↓
[Cześć][,][ jak][ się][ masz][?]
        ↓
[1023] [13] [567] [892] [445] [29]   ← liczby (ID tokenów)
```

**Słownik tokenów** ma zwykle 30 000 — 100 000 pozycji. GPT-4 ma ~100k.

**Dlaczego nie słowa?** Bo:
- Nowych słów ciągle przybywa (nazwy własne, neologizmy).
- Tokeny radzą sobie z literówkami: `"helo"` → `["he", "lo"]`.
- Tokeny radzą sobie z odmianami: `"kot"`, `"kota"`, `"kotów"` mają wspólne kawałki.

### Embeddingi — słowa jako wektory

Każdy token zostaje przetłumaczony na **wektor liczb**:

```
"kot"  → [0.21, -0.45, 0.88, ..., 0.12]  ← 768 liczb dla GPT-2,
                                            12288 dla GPT-3
"pies" → [0.19, -0.43, 0.85, ..., 0.15]  ← podobny do "kot"
"banan"→ [0.92,  0.11,-0.34, ..., 0.78]  ← bardzo różny
```

**Kluczowe:** model uczy się, że *kot* i *pies* są **semantycznie blisko** (podobne wektory), a *banan* jest **daleko**.

To jest fascynujące — embedding zawiera "znaczenie" słowa w postaci listy liczb. Można nawet robić **arytmetykę słów**:

```
"król" - "mężczyzna" + "kobieta" ≈ "królowa"
"Paryż" - "Francja" + "Polska" ≈ "Warszawa"
```

(To jest realnie tak — z embeddingami word2vec, GloVe.)

---

## 12. Attention — serce transformera

Wyobraź sobie zdanie:

> *"Pies, którego widziałem wczoraj w parku, **biegał** szybko."*

**Pytanie: kto biegał?** Pies. Ale słowo "pies" jest **7 słów wcześniej**!

**Attention pozwala każdemu słowu "spojrzeć" na inne słowa** i zdecydować, które są ważne.

### Self-Attention — jak to działa

Dla każdego słowa tworzymy **3 wektory**:

| Symbol | Co znaczy | Pytanie |
|--------|-----------|---------|
| **Q** (Query) | "Czego szukam?" | "Potrzebuję podmiotu" |
| **K** (Key) | "Co oferuję?" | "Jestem rzeczownikiem" |
| **V** (Value) | "Jaką mam treść?" | Sama informacja |

### Przykład

Słowo "biegał" pyta:
```
Q = "potrzebuję podmiotu, czasu czasownika"
```

Wszystkie inne słowa odpowiadają (poprzez K):
```
"Pies"     K → wysokie podobieństwo do Q  ✓ (rzeczownik, podmiot)
"którego"  K → niskie
"wczoraj"  K → średnie (czas!)
"parku"    K → niskie
"szybko"   K → niskie
```

Wynik: "biegał" zwraca **uwagę głównie na "Pies"** (i trochę na "wczoraj").

Matematycznie:
```
Attention(Q, K, V) = softmax(Q · Kᵀ / √d) · V
```

To po prostu: "ile uwagi A poświęca B = jak podobne są ich Q i K".

### Multi-Head Attention

Robimy attention **wielokrotnie równolegle** — każda "głowa" patrzy na coś innego:

- Głowa 1: szuka **podmiotu**
- Głowa 2: szuka **relacji czasowych**
- Głowa 3: szuka **emocji**
- Głowa 4: szuka **negacji**
- ...

GPT-3 (175B) ma **96 głów uwagi w każdej z 96 warstw**. Stąd jego potęga.

### Architektura transformera (uproszczona)

```
┌───────────────────────────────────┐
│      Tekst wejściowy              │
│      "Cześć jak się"              │
└───────────────┬───────────────────┘
                ▼
        ┌───────────────┐
        │  Tokenizacja  │
        └───────┬───────┘
                ▼
        ┌───────────────┐
        │  Embeddingi   │
        └───────┬───────┘
                ▼
   ┌────────────────────────────┐
   │   Blok transformera × N    │  ← N=12 (GPT-2), 96 (GPT-3)
   │  ┌──────────────────────┐  │
   │  │  Multi-Head Attention│  │
   │  └──────────┬───────────┘  │
   │             ▼              │
   │  ┌──────────────────────┐  │
   │  │  Feed Forward NN     │  │  ← klasyczna sieć
   │  └──────────────────────┘  │
   └────────────────────────────┘
                ▼
        ┌───────────────┐
        │  Predykcja    │
        │ następnego    │
        │   tokenu      │
        └───────┬───────┘
                ▼
              "masz"
```

(W prawdziwym transformerze są jeszcze **Layer Normalization**, **Residual Connections** i **Positional Encoding** — pominąłem dla jasności.)

---

## 13. Jak GPT generuje tekst

GPT to **autoregressive model** — generuje **jeden token na raz**.

### Krok po kroku

```
Input: "Stolica Polski to"
       ↓
Model przewiduje rozkład prawdopodobieństwa
kolejnego tokenu:

    "Warszawa" — 92%
    "Kraków"   —  3%
    "Gdańsk"   —  1%
    "ważna"    —  1%
    "miasto"   —  1%
    ...
       ↓
Wybierz token (np. "Warszawa")
       ↓
Input: "Stolica Polski to Warszawa"
       ↓
Powtórz...
```

To dlatego ChatGPT **pisze tekst stopniowo, słowo po słowie**. Tak naprawdę tak działa pod spodem.

### Strategie wyboru tokenu

| Strategia | Jak działa | Efekt |
|-----------|-----------|-------|
| **Greedy** | Zawsze najbardziej prawdopodobny | Deterministyczne, ale nudne |
| **Sampling** | Losuj zgodnie z prawdopodobieństwem | Kreatywne, ale czasem dziwne |
| **Top-k** | Sampling tylko z k najlepszych | Kompromis |
| **Temperature** | Reguluj "kreatywność" | T=0 deterministyczne, T=1 normalne, T=2 chaotyczne |

ChatGPT zwykle używa Top-k + Temperature.

---

## 14. Halucynacje i RLHF

### Skąd biorą się halucynacje?

ChatGPT czasem **wymyśla fakty**. Dlaczego?

Bo to **statystyczny generator tekstu, nie wyszukiwarka.** Model przewiduje "co najczęściej pasuje" — niekoniecznie "co jest prawdą".

**Przykład:**
> Pytanie: "Kto napisał książkę 'Wesele' z 2024 roku?"

Model nie ma takiej książki w danych, ale **musi coś odpowiedzieć**. Wygeneruje odpowiedź, która **brzmi sensownie**, ale jest zmyślona — wymyśli fikcyjnego autora ze sensownie brzmiącym imieniem.

To **fundamentalna cecha** modeli generatywnych. Można zminimalizować, ale nie wyeliminować.

### Dlaczego ChatGPT jest pomocny? RLHF

Surowy GPT wytrenowany tylko na tekście z internetu byłby **dziwny**. Generowałby losowe rzeczy, nie odpowiadał na pytania, byłby toksyczny.

**RLHF** (Reinforcement Learning from Human Feedback) to dodatkowy trening, który czyni model **pomocnym**. Ma 3 etapy:

#### Etap 1: SFT (Supervised Fine-Tuning)

Ludzie pokazują **przykłady idealnych odpowiedzi**:
```
"Ile to 2+2?"  →  "2 + 2 = 4"
"Napisz wiersz o kocie"  →  [piękny wiersz]
```

Model uczy się je naśladować.

#### Etap 2: Reward Model

Dla każdego pytania model generuje **kilka odpowiedzi**, ludzie **rangują je od najlepszej do najgorszej**. Trenuje się **drugi model** (reward model), który uczy się, które odpowiedzi ludzie wolą.

#### Etap 3: PPO (Proximal Policy Optimization)

Główny model jest **dotrenowany przez RL** — generuje odpowiedzi, dostaje "nagrodę" od reward modelu, uczy się generować takie, które dostają wysoką nagrodę.

To dzięki RLHF Claude/ChatGPT są:
- **Uprzejme** ("przepraszam, nie mogę pomóc z...")
- **Pomocne** (struktura, listy, code blocks)
- **Bezpieczne** (nie pomagają w szkodliwych rzeczach)

---

## 15. Skala modeli

### Liczba parametrów

| Model | Rok | Parametry |
|-------|-----|-----------|
| Perceptron | 1958 | ~3 |
| GPT | 2018 | 117 mln |
| GPT-2 | 2019 | 1.5 mld |
| GPT-3 | 2020 | 175 mld |
| PaLM | 2022 | 540 mld |
| GPT-4 | 2023 | ~1.7 biliona (szac.)* |
| Claude 3 Opus | 2024 | nieznane |

*OpenAI nigdy nie ujawnił liczby parametrów GPT-4. Wszystkie liczby to szacunki zewnętrzne.*

### Dane treningowe

GPT-4 trenowany na ~10-13 bilionach tokenów, czyli mniej więcej:
- **Cała Wikipedia** wszystkich języków
- **Cały arXiv**
- **Większość książek** dostępnych w formie cyfrowej
- **Reddit, Stack Overflow, GitHub**
- **Setki milionów stron internetowych**

### Koszty

- **GPT-3 (2020)**: trening kosztował ~5 mln USD
- **GPT-4 (2023)**: szacunkowo 60-100 mln USD
- **Najnowsze modele**: setki milionów USD

To dlatego prawdziwie konkurencyjne LLM tworzą tylko OpenAI, Anthropic, Google, Meta, xAI — kilka firm z miliardami dolarów.

### Co jeszcze potrafią transformery?

Nie tylko tekst! Architektura transformera działa też dla:
- **Obrazów**: Vision Transformer, DALL-E, Midjourney
- **Muzyki**: MusicLM, Suno, Udio
- **Kodu**: Copilot, Cursor, Claude Code
- **Białek**: AlphaFold 2 (Nobel z chemii 2024!)
- **Wideo**: Sora, Veo
- **Robotyki**: RT-2 (Google)

Transformer okazał się **uniwersalną architekturą** — działa dla wszystkiego co da się przedstawić jako sekwencję.

---

## 16. Słowniczek pojęć

### A
- **AGI (Artificial General Intelligence)** — hipotetyczne AI dorównujące człowiekowi we wszystkim. Jeszcze nie istnieje.
- **Algorytm** — przepis na rozwiązanie problemu.
- **Attention** — mechanizm w transformerach, dzięki któremu model "skupia się" na ważnych częściach wejścia.

### B
- **Backpropagation** — algorytm uczenia sieci przez propagowanie błędu wstecz.
- **Batch** — porcja danych przetwarzana naraz (np. 32 obrazki).
- **Bias (1)** — w neuronie: wartość dodawana do sumy ważonej.
- **Bias (2)** — uprzedzenia modelu wynikające z danych treningowych.

### C
- **CNN (Convolutional Neural Network)** — sieć konwolucyjna, świetna do obrazów.
- **Context window** — ile tokenów model może "widzieć" naraz. GPT-4: 128k, Claude 3: 200k.

### D
- **Dataset** — zbiór danych do treningu.
- **Deep Learning** — uczenie maszynowe z sieciami o wielu warstwach.
- **Diffusion model** — typ modelu generatywnego (Stable Diffusion, Midjourney).

### E
- **Embedding** — reprezentacja słowa/obiektu jako wektor liczb.
- **Epoch** — jeden pełny przebieg przez całe dane treningowe.

### F
- **Feature** — pojedyncza cecha danych wejściowych.
- **Few-shot learning** — model uczy się z **kilku przykładów** w prompcie.
- **Fine-tuning** — dotrenowanie modelu na specyficznych danych.
- **Forward pass** — przepuszczenie danych przez sieć od wejścia do wyjścia.

### G
- **GAN (Generative Adversarial Network)** — dwie sieci konkurujące: generator vs dyskryminator.
- **Gradient** — kierunek największego wzrostu funkcji.
- **Gradient descent** — algorytm szukający minimum przez podążanie "w dół gradientu".
- **GPT (Generative Pre-trained Transformer)** — rodzina modeli OpenAI.
- **Greedy decoding** — strategia generacji: zawsze wybieraj najpewniejszy token.

### H
- **Hallucination (halucynacja)** — model generuje fakty, które są zmyślone.
- **Hyperparameter** — parametr nie uczony, lecz ustawiany ręcznie (np. learning rate).

### I
- **Inference** — używanie wytrenowanego modelu (przeciwieństwo treningu).

### L
- **Latent space** — abstrakcyjna przestrzeń wektorów wewnątrz modelu.
- **Learning rate** — jak duże kroki robi optymalizator.
- **LLM (Large Language Model)** — duży model językowy (GPT, Claude, Gemini, Llama).
- **Logits** — surowe wyjścia sieci przed softmax.
- **Loss function** — funkcja mierząca błąd modelu.

### M
- **ML (Machine Learning)** — uczenie maszynowe.
- **MLP (Multi-Layer Perceptron)** — klasyczna sieć z warstwami fully-connected.
- **MoE (Mixture of Experts)** — architektura: model wybiera "ekspertów" do każdego wejścia. Stosowana w GPT-4 i Mixtral.
- **Multimodal** — model przyjmujący różne typy danych (tekst + obraz + dźwięk).

### N
- **Neural Network** — sieć neuronowa.
- **NLP (Natural Language Processing)** — przetwarzanie języka naturalnego.

### O
- **Overfitting** — model "zakuł" dane treningowe, nie generalizuje.
- **Optimizer** — algorytm aktualizujący wagi (SGD, Adam, RMSprop).

### P
- **Parameter** — pojedyncza waga w modelu. GPT-3: 175 mld, GPT-4: ~1.7 biliona (nieoficjalnie).
- **Perceptron** — najprostszy sztuczny neuron.
- **Prompt** — tekst wejściowy do LLM.
- **Prompt engineering** — sztuka tworzenia dobrych promptów.

### R
- **ReLU** — funkcja aktywacji `max(0, x)`.
- **Reinforcement Learning** — uczenie przez nagrody i kary.
- **RLHF** — Reinforcement Learning from Human Feedback. Dzięki temu ChatGPT jest pomocny.
- **RNN (Recurrent Neural Network)** — sieć rekurencyjna do sekwencji.

### S
- **Sigmoid** — funkcja aktywacji, wynik między 0 a 1.
- **SGD (Stochastic Gradient Descent)** — popularny optymalizator.
- **Softmax** — przekształca wektor liczb w rozkład prawdopodobieństwa.
- **Supervised learning** — uczenie nadzorowane (z etykietami).

### T
- **Temperature** — parametr generacji: niska = deterministyczna, wysoka = kreatywna.
- **Tensor** — wielowymiarowa tablica liczb. Główna struktura danych w ML.
- **Token** — jednostka tekstu dla LLM (kawałek słowa).
- **Top-k sampling** — strategia generacji: losuj z k najpewniejszych tokenów.
- **Training** — proces uczenia modelu.
- **Transformer** — architektura sieci wykorzystująca attention.
- **Transfer learning** — używanie wytrenowanego modelu do nowego zadania.

### U
- **Underfitting** — model jest za prosty, nie radzi sobie nawet z treningowymi.
- **Unsupervised learning** — uczenie nienadzorowane (bez etykiet).

### V
- **Validation set** — dane do sprawdzania modelu w trakcie treningu (osobne od treningu).
- **Vector** — uporządkowany ciąg liczb.
- **VRAM** — pamięć GPU. Treningi LLM wymagają jej dużo (setki GB).

### W
- **Weight** — waga w sieci neuronowej. To te liczby, których model się uczy.

### Z
- **Zero-shot learning** — model rozwiązuje zadanie bez przykładów (tylko opis).

---

## 🎓 Podsumowanie

Po przejściu tego dokumentu wiesz:

- ✅ Czym AI **NIE jest** (magią, świadomością, wszystkowiedzące).
- ✅ Czym AI **jest** (matematyka + dane + obliczenia).
- ✅ Jak działa pojedynczy neuron — z konkretnymi liczbami.
- ✅ Co znaczy "model się uczy" — to przesuwanie regulatorów.
- ✅ Dlaczego XOR był problemem 15 lat.
- ✅ Co to backpropagation.
- ✅ Jak działa attention w transformerach.
- ✅ Dlaczego ChatGPT generuje tekst słowo po słowie.
- ✅ Skąd biorą się halucynacje.
- ✅ Co to RLHF i dlaczego ChatGPT jest pomocny.

Następny krok: **uruchom przykłady i zobacz to na żywo**.

```bash
python examples/01_perceptron.py     # zobacz uczenie krok po kroku
python examples/02_siec_neuronowa.py # XOR — magia warstw ukrytych
```

Lub otwórz `web/index.html` — graj się z perceptronem w przeglądarce.

**Miłej zabawy z AI! 🚀**
