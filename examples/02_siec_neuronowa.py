"""
02_siec_neuronowa.py
====================

Pełna sieć neuronowa OD ZERA, ucząca się funkcji XOR.

Dlaczego XOR jest ważny?
  Jeden neuron NIE potrafi nauczyć się XOR.
  To zatrzymało rozwój AI na ~15 lat (1969-1986).
  Sieć z warstwą ukrytą sobie radzi — i to jest istota deep learningu.

Co tu jest zaimplementowane od zera:
  - Forward pass (przepuszczenie danych)
  - Funkcja aktywacji sigmoid + jej pochodna
  - Backpropagation (propagacja błędu wstecz)
  - Aktualizacja wag (gradient descent)

Bez NumPy. Tylko Python. Powolne, ale wszystko widać.

Uruchom:
    python 02_siec_neuronowa.py
"""

import math
import random


# ────────────────────────────────────────────────────────────
# Sigmoid i jej pochodna
# ────────────────────────────────────────────────────────────
def sigmoid(x):
    # Zabezpieczenie przed overflow
    if x < -500:
        return 0.0
    if x > 500:
        return 1.0
    return 1.0 / (1.0 + math.exp(-x))


def sigmoid_derivative(y):
    """Pochodna sigmoid wyrażona przez WARTOŚĆ wyjściową y = sigmoid(x)."""
    return y * (1.0 - y)


# ────────────────────────────────────────────────────────────
# Sieć: 2 wejścia → 4 neurony ukryte → 1 wyjście
# ────────────────────────────────────────────────────────────
class NeuralNetwork:
    def __init__(self, n_input, n_hidden, n_output, lr=0.5):
        self.lr = lr

        # Wagi warstwy ukrytej: macierz [n_input × n_hidden]
        self.W1 = [
            [random.uniform(-1, 1) for _ in range(n_hidden)]
            for _ in range(n_input)
        ]
        self.b1 = [random.uniform(-1, 1) for _ in range(n_hidden)]

        # Wagi warstwy wyjściowej: macierz [n_hidden × n_output]
        self.W2 = [
            [random.uniform(-1, 1) for _ in range(n_output)]
            for _ in range(n_hidden)
        ]
        self.b2 = [random.uniform(-1, 1) for _ in range(n_output)]

        self.n_input = n_input
        self.n_hidden = n_hidden
        self.n_output = n_output

    def forward(self, x):
        """Forward pass — zwraca wyjście oraz aktywacje warstwy ukrytej."""
        # Warstwa ukryta
        hidden = []
        for j in range(self.n_hidden):
            z = sum(x[i] * self.W1[i][j] for i in range(self.n_input)) + self.b1[j]
            hidden.append(sigmoid(z))

        # Warstwa wyjściowa
        output = []
        for k in range(self.n_output):
            z = sum(hidden[j] * self.W2[j][k] for j in range(self.n_hidden)) + self.b2[k]
            output.append(sigmoid(z))

        return output, hidden

    def train_one(self, x, target):
        """
        Trenuje sieć na jednym przykładzie (forward + backward + update).
        Zwraca loss (MSE).
        """
        # ── FORWARD PASS ──
        output, hidden = self.forward(x)

        # ── LOSS (MSE) ──
        loss = sum((target[k] - output[k]) ** 2 for k in range(self.n_output))

        # ── BACKWARD PASS ──
        # Błąd warstwy wyjściowej:
        #   delta_output = (target - output) * sigmoid'(output)
        delta_output = [
            (target[k] - output[k]) * sigmoid_derivative(output[k])
            for k in range(self.n_output)
        ]

        # Błąd warstwy ukrytej (propagacja błędu wstecz):
        #   delta_hidden = (suma delta_output * W2) * sigmoid'(hidden)
        delta_hidden = []
        for j in range(self.n_hidden):
            error = sum(delta_output[k] * self.W2[j][k] for k in range(self.n_output))
            delta_hidden.append(error * sigmoid_derivative(hidden[j]))

        # ── UPDATE WAG ──
        # Warstwa wyjściowa
        for j in range(self.n_hidden):
            for k in range(self.n_output):
                self.W2[j][k] += self.lr * delta_output[k] * hidden[j]
        for k in range(self.n_output):
            self.b2[k] += self.lr * delta_output[k]

        # Warstwa ukryta
        for i in range(self.n_input):
            for j in range(self.n_hidden):
                self.W1[i][j] += self.lr * delta_hidden[j] * x[i]
        for j in range(self.n_hidden):
            self.b1[j] += self.lr * delta_hidden[j]

        return loss

    def predict(self, x):
        output, _ = self.forward(x)
        return output


# ────────────────────────────────────────────────────────────
# Trening na XOR
# ────────────────────────────────────────────────────────────
training_data = [
    ([0, 0], [0]),
    ([0, 1], [1]),
    ([1, 0], [1]),
    ([1, 1], [0]),
]


def main():
    print("=" * 60)
    print("  Sieć neuronowa uczy się XOR (klasyczny problem!)")
    print("=" * 60)
    print("""
  Architektura:    2 wejścia → 4 ukryte (sigmoid) → 1 wyjście
  Loss:            MSE
  Optymalizacja:   gradient descent + backpropagation
""")

    random.seed(42)
    net = NeuralNetwork(n_input=2, n_hidden=4, n_output=1, lr=0.5)

    n_epochs = 10000
    print_every = 1000

    print("Trening...")
    print("─" * 60)
    # FIX: nie mutujemy globalnej listy training_data — kopiujemy ją
    #      przed shuffle, żeby kolejność była stabilna na zewnątrz pętli.
    data = list(training_data)
    for epoch in range(n_epochs):
        total_loss = 0
        random.shuffle(data)  # Mieszamy KOPIĘ w każdej epoce
        for x, target in data:
            total_loss += net.train_one(x, target)

        if epoch % print_every == 0 or epoch == n_epochs - 1:
            print(f"  Epoka {epoch + 1:>5} | loss: {total_loss:.6f}")

    print("\n" + "─" * 60)
    print("Wyniki końcowe:")
    print("─" * 60)

    test_data = [
        ([0, 0], 0),
        ([0, 1], 1),
        ([1, 0], 1),
        ([1, 1], 0),
    ]
    for x, target in test_data:
        pred = net.predict(x)[0]
        rounded = round(pred)
        mark = "✓" if rounded == target else "✗"
        print(f"  {x} → {pred:.4f}  (zaokrąglone: {rounded})  oczekiwane: {target}  {mark}")

    print("\n" + "=" * 60)
    print("  💡 Co się stało?")
    print("=" * 60)
    print("""
  Sieć z 4 neuronami w warstwie ukrytej nauczyła się
  funkcji XOR — czego pojedynczy neuron NIGDY by nie umiał.

  Dokładnie tak samo (tylko miliardy razy więcej parametrów)
  działają wielkie modele językowe jak ChatGPT.

  Algorytm który właśnie zobaczyłeś to BACKPROPAGATION —
  wymyślony w 1986 r., wciąż używany w 2026 r.
""")


if __name__ == "__main__":
    main()
