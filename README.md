# 🤖 Jak działa AI? — Edukacyjny projekt po polsku

Praktyczny przewodnik po sztucznej inteligencji. Zobaczysz **jak naprawdę działa AI** — od pojedynczego neuronu po architekturę stojącą za ChatGPT.

Wszystko **napisane od zera**, bez bibliotek typu TensorFlow / PyTorch — żebyś zrozumiał(a), **co dzieje się pod maską**.

---

## 📚 Spis treści

1. [Co to jest AI?](#co-to-jest-ai)
2. [Jak AI się uczy?](#jak-ai-się-uczy)
3. [Sztuczny neuron — najmniejszy klocek](#sztuczny-neuron)
4. [Sieci neuronowe](#sieci-neuronowe)
5. [Co znajdziesz w tym repo?](#co-znajdziesz-w-tym-repo)
6. [Jak uruchomić](#jak-uruchomić)

---

## Co to jest AI?

**Sztuczna inteligencja (AI)** to programy komputerowe, które potrafią robić rzeczy zwykle wymagające ludzkiej inteligencji: rozpoznawać obrazy, rozumieć mowę, pisać teksty, grać w gry.

Ale uwaga — **AI to nie magia**. To matematyka + dużo danych + dużo mocy obliczeniowej.

### Hierarchia pojęć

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
    Transformery (GPT, BERT, Claude, itd.)
```

- **AI** — szeroka koncepcja: "maszyna, która myśli"
- **ML** — komputer uczy się z danych zamiast być programowany "ręcznie"
- **Sieci neuronowe** — model inspirowany ludzkim mózgiem
- **Deep Learning** — sieci neuronowe z wieloma warstwami
- **Transformery** — szczególna architektura, która zrewolucjonizowała AI w 2017 r. (artykuł "Attention is All You Need")

---

## Jak AI się uczy?

Najprostsza analogia: **AI uczy się jak dziecko, ale tylko na przykładach.**

### Przykład: rozpoznawanie kotów

1. Pokazujesz modelowi **tysiące zdjęć**: "to kot", "to nie kot", "to kot"...
2. Model szuka **wzorców** — np. "uszy w trójkątne", "wąsy", "futro"
3. Po treningu pokazujesz **nowe** zdjęcie i model mówi: "85% szans, że to kot"

### Trzy główne typy uczenia

| Typ | Jak działa | Przykład |
|-----|-----------|----------|
| **Nadzorowane** | Dane mają etykiety (kot/pies) | Rozpoznawanie obrazów |
| **Nienadzorowane** | Dane bez etykiet — model sam szuka grup | Segmentacja klientów |
| **Ze wzmocnieniem** | Model dostaje "nagrody" za dobre decyzje | AlphaGo, gry |

---

## Sztuczny neuron

To **najmniejszy klocek** AI. Robi 3 rzeczy:

1. **Przyjmuje** liczby (wejścia: `x1`, `x2`, ...)
2. **Mnoży** każde wejście przez wagę (`w1`, `w2`, ...) i sumuje
3. **Przepuszcza** wynik przez funkcję aktywacji (np. "jeśli > 0, to 1, inaczej 0")

```
   x1 ──w1──┐
            ├──► [Σ] ──► [aktywacja] ──► wyjście
   x2 ──w2──┘
```

Wzór:
```
wyjście = aktywacja(w1*x1 + w2*x2 + bias)
```

**Magia uczenia** polega na tym, że model **sam dobiera wagi** `w1, w2, ...` na podstawie danych treningowych. Robi to algorytmem zwanym **propagacją wsteczną** (backpropagation).

👉 Zobacz `examples/01_perceptron.py` — działający neuron od zera.

---

## Sieci neuronowe

Jeden neuron to mało. Ale jak połączymy ich tysiące w **warstwy**, uzyskujemy potężne narzędzie.

```
   wejście         warstwa ukryta       wyjście
     ●               ●   ●   ●
     ●     ──►       ●   ●   ●     ──►   ● (kot)
     ●               ●   ●   ●            ● (pies)
     ●               ●   ●   ●
```

- **Warstwa wejściowa** — np. piksele obrazka
- **Warstwy ukryte** — uczą się wzorców (krawędzie → kształty → obiekty)
- **Warstwa wyjściowa** — odpowiedź modelu

GPT-3 ma **175 miliardów** parametrów (wag). GPT-4 — nieoficjalnie szacowany na **~1.7 biliona** (OpenAI nie ujawnił dokładnej liczby). Ale zasada jest dokładnie taka sama jak w `examples/02_siec_neuronowa.py`.

---

## Co znajdziesz w tym repo?

```
fun/
├── README.md                       ← jesteś tutaj
├── docs/
│   ├── 01_uczenie_maszynowe.md    ← podstawy ML krok po kroku
│   ├── 02_sieci_neuronowe.md      ← jak działają sieci, backpropagation
│   ├── 03_transformery.md         ← jak działa GPT/Claude
│   └── 04_slowniczek.md           ← słownik pojęć AI
├── examples/
│   ├── 01_perceptron.py           ← najprostszy neuron uczy się funkcji AND
│   ├── 02_siec_neuronowa.py       ← sieć od zera (XOR — klasyk!)
│   ├── 03_klasyfikator.py         ← k-NN klasyfikator z wizualizacją ASCII
│   ├── 04_chatbot.py              ← chatbot rule-based + self-test
│   └── 05_generator_tekstu.py     ← generator tekstu (łańcuch Markowa)
└── web/
    └── index.html                  ← interaktywna wizualizacja perceptronu
```

### Przykłady wyników

**Sieć neuronowa ucząca się XOR** (`02_siec_neuronowa.py`):
```
[0, 0] → 0.0097  (zaokrąglone: 0)  oczekiwane: 0  ✓
[0, 1] → 0.9847  (zaokrąglone: 1)  oczekiwane: 1  ✓
[1, 0] → 0.9806  (zaokrąglone: 1)  oczekiwane: 1  ✓
[1, 1] → 0.0202  (zaokrąglone: 0)  oczekiwane: 0  ✓
```

**Generator tekstu Markowa** (`05_generator_tekstu.py`):
```
📝 Rząd n=2:
   • Słońce zachodziło powoli za horyzontem.
   • Kot zasnął na macie. Pies biegał po ogrodzie.
   • Kot patrzył przez okno. Pies leżał spokojnie obok kota.
```

**Klasyfikator k-NN — granica decyzyjna w ASCII** (`03_klasyfikator.py`):
```
        -5 -4 -3 -2 -1  0  1  2  3  4  5
       ─────────────────────────────────
    5 │  . # # # # # # # # # #
    3 │  . . # # # x # x x # #
    0 │  . . . o . # # # # # #
   -2 │  . . . o o . . # # # #
   -5 │  . . . . . . . . . . #
```
(`.` = obszar klasy 0, `#` = klasy 1, `o`/`x` = punkty treningowe)

---

## Jak uruchomić

### Wymagania
- **Python 3.8+** — i nic więcej (zero zewnętrznych bibliotek)
- **Przeglądarka** (do wizualizacji)

### Przykłady w Pythonie

```bash
# Każdy przykład jest samodzielny:
python examples/01_perceptron.py
python examples/02_siec_neuronowa.py
python examples/03_klasyfikator.py
python examples/04_chatbot.py        # interaktywny — wpisz 'koniec' aby wyjść
python examples/05_generator_tekstu.py
```

### Wizualizacja w przeglądarce

Otwórz plik `web/index.html` w przeglądarce. Co potrafi:

- 🖱️ **Mysz**: lewy klik = czerwony punkt, prawy = niebieski
- 📱 **Dotyk**: wybierz tryb przyciskiem, dotykaj wykresu
- ⚡ **Trening**: 1 epoka, 50 epok, lub do zbieżności
- 📊 **Statystyki na żywo**: wagi, błędy, dokładność
- 📥 **Gotowe wzory**: liniowo separowalne, koło, XOR
- 🟡 **Wizualizacja** granicy decyzyjnej + wyróżnione źle sklasyfikowane punkty

---

## 🎓 Sugerowana ścieżka nauki

1. ✅ Przeczytaj `docs/01_uczenie_maszynowe.md`
2. ✅ Uruchom `examples/01_perceptron.py` i zobacz jak się uczy
3. ✅ Otwórz `web/index.html` — pobaw się: spróbuj liniowych danych, potem XOR
4. ✅ Przeczytaj `docs/02_sieci_neuronowe.md`
5. ✅ Uruchom `examples/02_siec_neuronowa.py` (XOR — klasyczny problem!)
6. ✅ Pobaw się chatbotem `examples/04_chatbot.py` — zwróć uwagę na ograniczenia
7. ✅ Przeczytaj `docs/03_transformery.md` żeby zrozumieć ChatGPT

---

## 💡 Po przejściu tego repo będziesz wiedzieć:

- ✅ Czym różni się AI od ML od deep learning
- ✅ Jak naprawdę działa "uczenie się" modelu
- ✅ Czym jest gradient descent i backpropagation
- ✅ Dlaczego XOR był problemem 30 lat
- ✅ Jak działa attention mechanism w transformerach
- ✅ Dlaczego ChatGPT czasem "halucynuje"

---

**Miłej zabawy z AI! 🚀**
