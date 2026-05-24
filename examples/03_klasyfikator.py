"""
03_klasyfikator.py
==================

Klasyfikator k-Nearest Neighbors (k-NN) od zera.

Zadanie: punkty na płaszczyźnie 2D należą do dwóch klas (czerwone/niebieskie).
Mając nowy punkt, model przewiduje jego klasę patrząc na k najbliższych
sąsiadów z danych treningowych.

To NAJPROSTSZY algorytm ML, jaki istnieje:
  - Brak prawdziwego "uczenia" — model po prostu zapamiętuje dane.
  - Predykcja = "kogo masz najbliżej?"

Mimo to działa zaskakująco dobrze!

Uruchom:
    python 03_klasyfikator.py
"""

import math
import random


def distance(p1, p2):
    """Odległość euklidesowa między dwoma punktami 2D."""
    return math.sqrt((p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2)


def knn_predict(train_data, point, k=3):
    """
    Przewiduje klasę punktu na podstawie k najbliższych sąsiadów.

    train_data: lista krotek (punkt, klasa)
    point: punkt do sklasyfikowania
    k: liczba sąsiadów do uwzględnienia
    """
    # Oblicz odległości do wszystkich punktów treningowych
    distances = [(distance(point, p), label) for p, label in train_data]

    # Posortuj po odległości i weź k najbliższych
    distances.sort(key=lambda x: x[0])
    neighbors = distances[:k]

    # Głosowanie większościowe
    votes = {}
    for _, label in neighbors:
        votes[label] = votes.get(label, 0) + 1

    return max(votes, key=votes.get)


def generate_data(n_per_class=30, seed=42):
    """Generuje 2 klastry punktów: klasa 0 wokół (-2, -2), klasa 1 wokół (2, 2)."""
    random.seed(seed)

    data = []
    # Klasa 0: czerwone, środek (-2, -2)
    for _ in range(n_per_class):
        x = random.gauss(-2, 1.0)
        y = random.gauss(-2, 1.0)
        data.append(((x, y), 0))

    # Klasa 1: niebieskie, środek (2, 2)
    for _ in range(n_per_class):
        x = random.gauss(2, 1.0)
        y = random.gauss(2, 1.0)
        data.append(((x, y), 1))

    return data


def visualize_decision_boundary(train_data, k=3):
    """Rysuje siatkę z predykcjami (ASCII art).

    FIX: oryginalnie używałem '0' i '1' do oznaczenia klas — co
         mieszało się z liczbami osi. Teraz znaki '.' i '#' są
         wyraźnie różne od cyfr osi.
         Punkty treningowe zaznaczam jako 'o' / 'x'.
    """
    print("\nGranica decyzyjna (ASCII):")
    print("  '.' = klasa 0 (czerwona)   '#' = klasa 1 (niebieska)")
    print("  'o' = punkt treningowy klasy 0   'x' = punkt klasy 1")
    print()

    # Mapuj punkty treningowe na komórki siatki (po zaokrągleniu)
    train_cells = {}
    for (px, py), label in train_data:
        cell = (round(px), round(py))
        train_cells[cell] = label

    # Nagłówek osi X
    print("        " + " ".join(f"{x:>2}" for x in range(-5, 6)))
    print("       " + "─" * 33)

    for y in range(5, -6, -1):
        line = f"  {y:>3} │ "
        for x in range(-5, 6):
            if (x, y) in train_cells:
                line += " " + ("o" if train_cells[(x, y)] == 0 else "x")
            else:
                pred = knn_predict(train_data, (x, y), k=k)
                line += " " + ("." if pred == 0 else "#")
        print(line)


def main():
    print("=" * 60)
    print("  k-Nearest Neighbors (k-NN) — klasyfikator")
    print("=" * 60)

    # Generuj dane treningowe
    train_data = generate_data(n_per_class=30)
    print(f"\nWygenerowano {len(train_data)} punktów treningowych:")
    n0 = sum(1 for _, label in train_data if label == 0)
    n1 = sum(1 for _, label in train_data if label == 1)
    print(f"  Klasa 0 (czerwone): {n0}")
    print(f"  Klasa 1 (niebieskie): {n1}")

    # Test
    print("\n" + "─" * 60)
    print("Test predykcji (k=3):")
    print("─" * 60)

    test_points = [
        ((-3, -3), 0),
        ((-1, -1), 0),
        ((0, 0), None),    # Pomiędzy klastrami!
        ((1, 1), 1),
        ((3, 3), 1),
        ((-2, 2), None),   # Trudny przypadek
        ((2, -2), None),   # Trudny przypadek
    ]

    for point, expected in test_points:
        pred = knn_predict(train_data, point, k=3)
        if expected is None:
            note = "(między klastrami)"
        elif pred == expected:
            note = "✓"
        else:
            note = "✗"
        print(f"  punkt {point} → klasa {pred}  {note}")

    # Pokaż wizualizację
    visualize_decision_boundary(train_data, k=3)

    # Test z różnym k
    print("\n" + "─" * 60)
    print("Wpływ parametru k na predykcję dla punktu (1, -1):")
    print("─" * 60)
    for k in [1, 3, 5, 7, 11]:
        pred = knn_predict(train_data, (1, -1), k=k)
        print(f"  k={k:2d} → klasa {pred}")

    print("\n" + "=" * 60)
    print("  💡 Czego się nauczyłeś?")
    print("=" * 60)
    print("""
  - k-NN nie ma "treningu" w klasycznym sensie. Po prostu zapamiętuje
    dane i przy predykcji szuka najbliższych sąsiadów.

  - Małe k (np. 1) → wrażliwe na szum.
    Duże k (np. 11) → "uśredniają" klasy, mniej elastyczne.

  - To jeden z PIERWSZYCH algorytmów ML, jakich uczy się student
    informatyki. Mimo prostoty bywa bardzo skuteczny.

  - Wada: dla dużych zbiorów danych jest WOLNY (musi przejrzeć
    wszystkie punkty przy każdej predykcji).
""")


if __name__ == "__main__":
    main()
