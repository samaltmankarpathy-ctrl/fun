"""
01_perceptron.py
================

Najprostszy perceptron uczący się funkcji logicznej AND.

To naprawdę jest "Hello World" sztucznej inteligencji.
Jeden neuron + bardzo prosty algorytm uczenia.

Bez NumPy, bez TensorFlow, bez PyTorcha. Tylko czysty Python.

Uruchom:
    python 01_perceptron.py
"""

import random


# ────────────────────────────────────────────────────────────
# Funkcja aktywacji: krok (step function)
# ────────────────────────────────────────────────────────────
def step(x):
    """Zwraca 1 jeśli x >= 0, w przeciwnym razie 0."""
    return 1 if x >= 0 else 0


# ────────────────────────────────────────────────────────────
# Perceptron
# ────────────────────────────────────────────────────────────
class Perceptron:
    def __init__(self, n_inputs, learning_rate=0.1):
        # Losowe wagi początkowe (małe wartości)
        self.weights = [random.uniform(-1, 1) for _ in range(n_inputs)]
        self.bias = random.uniform(-1, 1)
        self.lr = learning_rate

    def predict(self, inputs):
        """Forward pass: oblicz wyjście dla podanych wejść."""
        total = sum(w * x for w, x in zip(self.weights, inputs)) + self.bias
        return step(total)

    def train(self, inputs, target):
        """
        Aktualizuje wagi na podstawie jednego przykładu.
        Zwraca błąd (0 jeśli model się nie pomylił).
        """
        prediction = self.predict(inputs)
        error = target - prediction

        # Reguła uczenia perceptronu:
        # nowa_waga = stara_waga + learning_rate * błąd * wejście
        for i in range(len(self.weights)):
            self.weights[i] += self.lr * error * inputs[i]
        self.bias += self.lr * error

        return error


# ────────────────────────────────────────────────────────────
# Trening: nauczmy perceptron funkcji AND
# ────────────────────────────────────────────────────────────
#
#   x1 | x2 | AND
#   ---|----|----
#    0 |  0 |  0
#    0 |  1 |  0
#    1 |  0 |  0
#    1 |  1 |  1
#
training_data = [
    ([0, 0], 0),
    ([0, 1], 0),
    ([1, 0], 0),
    ([1, 1], 1),
]


def main():
    print("=" * 50)
    print("  Perceptron uczy się funkcji AND")
    print("=" * 50)

    random.seed(42)  # Powtarzalne wyniki
    perceptron = Perceptron(n_inputs=2, learning_rate=0.1)

    print(f"\nWagi początkowe: {[round(w, 3) for w in perceptron.weights]}")
    print(f"Bias początkowy: {round(perceptron.bias, 3)}\n")

    # Sprawdzenie przed treningiem
    print("PRZED TRENINGIEM:")
    for inputs, target in training_data:
        pred = perceptron.predict(inputs)
        mark = "✓" if pred == target else "✗"
        print(f"  {inputs} → przewidywane: {pred}, prawidłowe: {target}  {mark}")

    # Trening
    print("\n" + "─" * 50)
    print("Rozpoczynam trening...")
    print("─" * 50)

    n_epochs = 20
    for epoch in range(n_epochs):
        total_error = 0
        for inputs, target in training_data:
            error = perceptron.train(inputs, target)
            total_error += abs(error)
        print(f"  Epoka {epoch + 1:2d} | błędy: {total_error}")
        if total_error == 0:
            print(f"  ✓ Model się nauczył w {epoch + 1} epokach!")
            break

    # Sprawdzenie po treningu
    print("\nPO TRENINGU:")
    for inputs, target in training_data:
        pred = perceptron.predict(inputs)
        mark = "✓" if pred == target else "✗"
        print(f"  {inputs} → przewidywane: {pred}, prawidłowe: {target}  {mark}")

    print(f"\nWagi końcowe: {[round(w, 3) for w in perceptron.weights]}")
    print(f"Bias końcowy: {round(perceptron.bias, 3)}")

    print("\n" + "=" * 50)
    print("  💡 Co się stało?")
    print("=" * 50)
    print("""
  Perceptron sam dobrał wagi (w1, w2) i bias tak, żeby:
      step(w1·x1 + w2·x2 + bias) = AND(x1, x2)

  Robił to przez wielokrotną korektę wag w odpowiedzi na błędy.
  To miniaturowa wersja tego, co robi GPT-4 — tylko z setkami
  miliardów razy większą liczbą wag. :)
""")


if __name__ == "__main__":
    main()
