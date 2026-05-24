# 🧠 Sieci neuronowe — głęboko pod maską

## Inspiracja: ludzki mózg

Twój mózg ma **~86 miliardów neuronów**. Każdy neuron:
1. Otrzymuje sygnały od innych neuronów (przez **dendryty**)
2. Sumuje je
3. Jeśli suma przekroczy próg, **wysyła sygnał** dalej (przez **akson**)

Pierwszy matematyczny model neuronu zaproponowali **McCulloch i Pitts w 1943 roku**. W **1958** Frank Rosenblatt rozszerzył ten pomysł do **perceptronu** — pierwszego modelu, który **uczył się** z danych.

---

## Sztuczny neuron (perceptron)

```
   x1 ──w1──┐
            │
   x2 ──w2──┼──► Σ ──► f(Σ) ──► wyjście
            │
   x3 ──w3──┘
            ▲
            │
          bias
```

Wzór:
```
y = f(w1·x1 + w2·x2 + w3·x3 + b)
```

Gdzie:
- `x1, x2, x3` — **wejścia** (np. piksele)
- `w1, w2, w3` — **wagi** (model uczy się ich wartości)
- `b` — **bias** (przesunięcie)
- `f` — **funkcja aktywacji** (np. sigmoid, ReLU)

---

## Funkcje aktywacji

Bez aktywacji sieć byłaby tylko liniową kombinacją wejść. **Aktywacja wprowadza nieliniowość** — i to jest klucz do siły sieci.

### Sigmoid
```
σ(x) = 1 / (1 + e^(-x))
```
Wynik **zawsze ściśle między 0 a 1** (nigdy nie wynosi 0 ani 1 — ma asymptoty).
Dobry do prawdopodobieństw.

```
        1 ┤·········_____·····  ← asymptota y=1
          │       /
      0.5 ┤      ·              ← σ(0) = 0.5
          │    /
        0 ┤___/·············    ← asymptota y=0
          └────────────► x
            -∞    0    +∞
```

### ReLU (najpopularniejsza dziś)
```
ReLU(x) = max(0, x)
```
Proste i działa świetnie:
```
          │      /
          │     /
          │    /
        0 ┤___/_____            ← dla x<0 wartość = 0 (płasko)
          └──────────► x
              0
```

### tanh
Wynik między -1 a 1, użyteczne w niektórych przypadkach.

---

## Sieć wielowarstwowa

Jeden neuron umie tylko **proste rzeczy** (np. funkcję AND). Żeby rozwiązać trudniejsze problemy, łączymy neurony w **warstwy**:

```
WEJŚCIE      UKRYTA       UKRYTA       WYJŚCIE
   ●           ●            ●
   ●           ●            ●            ●
   ●           ●            ●            ●
   ●           ●            ●
                ↑           ↑
        każdy neuron połączony z każdym
```

Każde połączenie ma swoją wagę. Sieć z 4 → 5 → 5 → 2 ma:
- 4·5 + 5·5 + 5·2 = **55 wag** (+ biasy)

GPT-3 ma **175 miliardów** parametrów (oficjalnie). GPT-4 — OpenAI nie ujawnił, ale szacunki zewnętrzne (SemiAnalysis i inni) mówią o ~1.7 biliona. Tak, **bilion**.

---

## Backpropagation — jak sieć się uczy?

To **najważniejszy algorytm w deep learningu**. Idea pojawiała się wielokrotnie (Kelley 1960, Linnainmaa 1970, Werbos 1974), ale została **spopularyzowana w 1986 r.** dzięki słynnemu artykułowi Rumelharta, Hintona i Williamsa.

### Krok po kroku:

#### 1. Forward pass (przepuść dane przez sieć)
```
wejście → warstwa1 → warstwa2 → wyjście
```

#### 2. Oblicz loss
Porównaj wyjście z prawdziwą odpowiedzią:
```
loss = (prawdziwa - przewidziana)²
```

#### 3. Backward pass (propagacja błędu)
Dla każdej wagi w sieci obliczamy: **jak bardzo ta waga przyczyniła się do błędu?**

To robimy używając **reguły łańcuchowej** z rachunku różniczkowego:
```
∂loss/∂waga = ∂loss/∂wyjście · ∂wyjście/∂waga
```

(Spokojnie — komputer to liczy, my tylko piszemy wzory.)

#### 4. Update wag
```
nowa_waga = stara_waga - learning_rate · gradient
```

Powtarzamy **miliony razy** i sieć się uczy!

---

## Słynny problem: XOR

W 1969 r. Minsky i Papert udowodnili, że **pojedynczy perceptron NIE potrafi nauczyć się XOR**:

| x1 | x2 | XOR |
|----|----|-----|
| 0  | 0  | 0   |
| 0  | 1  | 1   |
| 1  | 0  | 1   |
| 1  | 1  | 0   |

To **zatrzymało rozwój AI na ~15 lat** (tzw. "AI winter").

Rozwiązanie? **Wielowarstwowa sieć neuronowa.** Jedna warstwa ukryta wystarczy, żeby rozwiązać XOR.

👉 Zobacz `examples/02_siec_neuronowa.py` — sieć ucząca się XOR od zera.

---

## Architektury sieci

### Fully Connected (FC / Dense)
Najprostsza — każdy neuron połączony z każdym. Dobra do tabel danych.

### Convolutional Neural Network (CNN)
Filtry przesuwane po obrazku. **Standard w computer vision.**
```
[obraz] → [filtr] → [feature mapy] → [pooling] → ... → [klasyfikacja]
```

### Recurrent Neural Network (RNN / LSTM)
Pamięta poprzednie wejścia. Dobra do **sekwencji** (tekst, mowa).

### Transformer
**Rewolucja 2017**. Używa "uwagi" (attention). Stoi za GPT, Claude, BERT.
👉 Więcej w [03_transformery.md](03_transformery.md)

---

## Dlaczego "deep" learning?

**Głębokie** = wiele warstw ukrytych.

Każda warstwa uczy się **coraz bardziej abstrakcyjnych cech**:

```
Warstwa 1:   krawędzie, linie
Warstwa 2:   rogi, kółka, łuki
Warstwa 3:   oczy, uszy, łapy
Warstwa 4:   twarze, koty, samochody
```

Bez deep learningu obecne AI nie istniałoby.

---

➡️ Następnie: [Transformery — jak działa GPT](03_transformery.md)
