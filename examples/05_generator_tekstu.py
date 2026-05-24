"""
05_generator_tekstu.py
======================

Generator tekstu oparty na łańcuchu Markowa.

Zasada działania (uproszczone wyjaśnienie GPT):
  Mając ostatnie N słów, jakie słowo prawdopodobnie wystąpi następne?
  Łańcuch Markowa odpowiada na to PROSTO: na podstawie statystyki
  z tekstu treningowego.

  GPT robi DOKŁADNIE TO SAMO, ale dla 100k+ tokenów kontekstu
  i z setkami miliardów parametrów. Generalna idea jest jednak
  zaskakująco podobna.

Uruchom:
    python 05_generator_tekstu.py
"""

import random
import re
from collections import defaultdict


# Tekst treningowy (jeśli chcesz lepszy model — wklej tu więcej tekstu!)
TRAINING_TEXT = """
Kot siedział na macie. Pies biegał po ogrodzie. Kot patrzył przez okno.
Pies szczekał głośno. Słońce świeciło jasno na niebie. Kot wygrzewał się
na słońcu. Pies bawił się piłką. Dziecko śmiało się głośno. Kot mruczał
zadowolony. Pies wrócił z spaceru. Słońce zachodziło powoli za horyzontem.
Niebo zmieniało kolor. Wieczorem zapanowała cisza. Kot zasnął na macie.
Pies leżał obok kota. Dziecko zasnęło w łóżku. Cały dom pogrążył się we
śnie. Rano słońce wzeszło ponownie. Kot przeciągnął się leniwie. Pies
machał ogonem radośnie. Dziecko obudziło się wesołe. Wszyscy byli szczęśliwi.
Sztuczna inteligencja uczy się z danych. Sieć neuronowa to model matematyczny.
Komputer przetwarza dane szybko. Algorytm znajduje wzorce w danych.
Programista pisze kod każdego dnia. Python to popularny język programowania.
Sieć neuronowa składa się z neuronów. Każdy neuron oblicza wartość.
Model uczy się przez wiele iteracji. Dane treningowe są bardzo ważne.
Słońce świeci jasno każdego dnia. Niebo jest niebieskie i piękne.
Kot lubi spać przez cały dzień. Pies uwielbia biegać po parku.
"""


def tokenize(text):
    """Zamienia tekst na listę słów (małe litery)."""
    text = text.lower()
    words = re.findall(r"\b[a-ząćęłńóśźż]+\b", text)
    return words


def build_markov_chain(words, n=2):
    """
    Buduje łańcuch Markowa rzędu n.

    Klucz: krotka n słów.
    Wartość: lista słów które po nich wystąpiły.

    Przykład dla n=2:
      "kot siedział na macie. kot biegał po ogrodzie."
      → {("kot", "siedział"): ["na"],
         ("siedział", "na"): ["macie"],
         ("kot", "biegał"): ["po"], ...}
    """
    chain = defaultdict(list)
    for i in range(len(words) - n):
        key = tuple(words[i:i + n])
        next_word = words[i + n]
        chain[key].append(next_word)
    return chain


def generate_text(chain, n=2, length=30, seed=None):
    """Generuje tekst przewidując po słowie."""
    if seed is None:
        # Losowy start
        start_key = random.choice(list(chain.keys()))
    else:
        start_key = seed

    result = list(start_key)

    for _ in range(length - n):
        key = tuple(result[-n:])
        if key not in chain:
            break  # Brak ciągu w treningu
        # Wylosuj następne słowo (proporcjonalnie do częstości!)
        next_word = random.choice(chain[key])
        result.append(next_word)

    return " ".join(result)


def main():
    print("=" * 60)
    print("  Generator tekstu — łańcuch Markowa")
    print("=" * 60)

    words = tokenize(TRAINING_TEXT)
    print(f"\nTekst treningowy: {len(words)} słów, {len(set(words))} unikalnych")

    print("\n" + "─" * 60)
    print("Generowanie tekstu dla różnych rzędów n:")
    print("─" * 60)

    random.seed(42)

    for n in [1, 2, 3]:
        chain = build_markov_chain(words, n=n)
        print(f"\n📝 Rząd n={n} ({len(chain)} unikalnych kluczy):")
        for i in range(3):
            text = generate_text(chain, n=n, length=20)
            print(f"   • {text}")

    # Pokaż jak wyglądają reguły
    print("\n" + "─" * 60)
    print("Przykładowe reguły z łańcucha (n=2):")
    print("─" * 60)
    chain = build_markov_chain(words, n=2)
    sample_keys = list(chain.keys())[:8]
    for key in sample_keys:
        next_words = chain[key]
        # Policz częstość
        counts = {}
        for w in next_words:
            counts[w] = counts.get(w, 0) + 1
        formatted = ", ".join(f"'{w}' ({c}×)" for w, c in counts.items())
        print(f"  {' '.join(key):<30} → {formatted}")

    print("\n" + "=" * 60)
    print("  💡 Co ma to wspólnego z GPT?")
    print("=" * 60)
    print("""
  Łańcuch Markowa:
    - Patrzy na N OSTATNICH słów.
    - Wybiera następne słowo na podstawie statystyki z treningu.
    - N jest bardzo małe (2-5).
    - Tekst jest "prawie sensowny" lokalnie, ale traci sens globalnie.

  GPT-4:
    - Patrzy na DO 128 000 ostatnich tokenów.
    - Wybiera następne słowo na podstawie sieci neuronowej z bilionami
      parametrów wytrenowanych na bilionach słów.
    - "Rozumie" złożone konteksty, gramatykę, znaczenie.
    - Ale CO DO ZASADY robi to samo: 'jakie słowo następne?'

  Łańcuch Markowa to GPT z 1948 roku. ;)
""")


if __name__ == "__main__":
    main()
