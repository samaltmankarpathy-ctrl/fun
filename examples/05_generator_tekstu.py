"""
05_generator_tekstu.py
======================

Generator tekstu oparty na łańcuchu Markowa.

Zasada (uproszczone wyjaśnienie GPT):
  Mając ostatnie N tokenów, jaki token prawdopodobnie wystąpi następny?
  Łańcuch Markowa odpowiada na to STATYSTYCZNIE — na podstawie
  częstotliwości w treningu.

  GPT robi DOKŁADNIE TO SAMO, ale dla 100k+ tokenów kontekstu
  i z setkami miliardów parametrów. Idea jest jednak zaskakująco
  podobna — to "GPT z 1948 roku".

Uruchom:
    python 05_generator_tekstu.py
"""

import random
import re
from collections import defaultdict


# Tekst treningowy — im więcej i bardziej różnorodny, tym ciekawszy generator.
TRAINING_TEXT = """
Kot siedział na macie. Pies biegał po ogrodzie. Kot patrzył przez okno.
Pies szczekał głośno na listonosza. Słońce świeciło jasno na niebie.
Kot wygrzewał się leniwie na słońcu. Pies bawił się piłką w trawie.
Dziecko śmiało się głośno. Kot mruczał zadowolony. Pies wrócił ze
spaceru zmęczony. Słońce zachodziło powoli za horyzontem. Niebo
zmieniało kolor na czerwony. Wieczorem zapanowała cisza w domu. Kot
zasnął na macie. Pies leżał spokojnie obok kota. Dziecko zasnęło w
łóżku z ulubioną zabawką. Cały dom pogrążył się we śnie. Rano słońce
wzeszło ponownie nad horyzontem. Kot przeciągnął się leniwie. Pies
machał ogonem radośnie. Dziecko obudziło się wesołe. Wszyscy byli
szczęśliwi w nowym dniu. Sztuczna inteligencja uczy się z danych
treningowych. Sieć neuronowa to model matematyczny inspirowany mózgiem.
Komputer przetwarza ogromne ilości danych szybko. Algorytm znajduje
ukryte wzorce w danych. Programista pisze kod każdego dnia z pasją.
Python to popularny język programowania w dziedzinie AI. Sieć
neuronowa składa się z połączonych neuronów. Każdy neuron oblicza
ważoną sumę wejść. Model uczy się przez wiele iteracji treningu.
Dane treningowe są bardzo ważne dla jakości modelu. Niebo jest
niebieskie i piękne każdego dnia. Kot lubi spać przez cały dzień.
Pies uwielbia biegać po parku.
"""


# Tokeny kończące zdanie.
SENTENCE_END = {".", "!", "?"}


def tokenize(text):
    """Zamienia tekst na listę tokenów (słowa + interpunkcja).

    FIX: poprzednia wersja wyrzucała kropki — przez co generowany tekst
         nie miał zdań. Teraz interpunkcja jest osobnymi tokenami.

    Przykład:
      'Kot biegł. Pies też!'
      → ['kot', 'biegł', '.', 'pies', 'też', '!']
    """
    text = text.lower()
    return re.findall(r"[a-ząćęłńóśźż]+|[.,!?;:]", text)


def detokenize(tokens):
    """Składa tokeny w tekst, kapitalizuje początek zdania."""
    out = []
    capitalize_next = True
    for tok in tokens:
        if tok in ".,!?;:":
            # Interpunkcja przylega do poprzedniego słowa
            out.append(tok)
            if tok in SENTENCE_END:
                capitalize_next = True
        else:
            word = tok.capitalize() if capitalize_next else tok
            out.append(" " + word if out else word)
            capitalize_next = False
    return "".join(out)


def build_markov_chain(tokens, n=2):
    """Buduje łańcuch Markowa rzędu n.

    Klucz: krotka n ostatnich tokenów.
    Wartość: lista tokenów które po nich wystąpiły.

    Zachowujemy duplikaty — to daje rozkład prawdopodobieństwa
    (jeśli "kot" występuje 3× po "duży" a "pies" 1×, "kot" jest
    wybierany 3× częściej).
    """
    chain = defaultdict(list)
    for i in range(len(tokens) - n):
        key = tuple(tokens[i:i + n])
        chain[key].append(tokens[i + n])
    return chain


def get_sentence_starts(tokens, n):
    """Zwraca klucze które rozpoczynały zdania w treningu."""
    starts = []
    # Pierwszy token w tekście to początek zdania
    if len(tokens) >= n:
        starts.append(tuple(tokens[:n]))
    # Po każdej kropce / wykrzykniku / pytajniku — kolejny start
    for i in range(len(tokens) - n):
        if tokens[i] in SENTENCE_END and i + 1 + n <= len(tokens):
            candidate = tuple(tokens[i + 1:i + 1 + n])
            # Tylko jeśli to słowa (nie kolejna interpunkcja)
            if all(t.isalpha() for t in candidate):
                starts.append(candidate)
    return starts or [tuple(tokens[:n])]


def generate_text(chain, sentence_starts, n=2, max_length=40):
    """Generuje tekst, zaczyna od początku zdania, kończy na kropce."""
    start_key = random.choice(sentence_starts)
    result = list(start_key)

    for _ in range(max_length - n):
        key = tuple(result[-n:])
        if key not in chain:
            break
        next_tok = random.choice(chain[key])
        result.append(next_tok)
        # Naturalnie kończ na kropce/wykrzykniku/pytajniku po min. 5 słowach
        if next_tok in SENTENCE_END and sum(1 for t in result if t.isalpha()) >= 5:
            break

    return detokenize(result)


def show_chain_examples(chain, max_keys=8):
    """Wypisuje próbkę reguł — co po czym może wystąpić, z częstością."""
    print("\nPrzykładowe reguły łańcucha (statystyka 'co po czym'):")
    print("─" * 60)
    for key in list(chain.keys())[:max_keys]:
        counts = {}
        for w in chain[key]:
            counts[w] = counts.get(w, 0) + 1
        items = sorted(counts.items(), key=lambda x: -x[1])
        formatted = ", ".join(f"'{w}'×{c}" for w, c in items)
        key_str = " ".join(key)
        print(f"  {key_str:<28} → {formatted}")


def main():
    print("=" * 60)
    print("  Generator tekstu — łańcuch Markowa")
    print("=" * 60)

    tokens = tokenize(TRAINING_TEXT)
    n_words = sum(1 for t in tokens if t.isalpha())
    print(f"\nTekst treningowy: {len(tokens)} tokenów ({n_words} słów),")
    print(f"                  {len(set(tokens))} unikalnych tokenów.")

    print("\n" + "─" * 60)
    print("Generowanie tekstu dla różnych rzędów n:")
    print("(większe n = bliżej oryginału, mniejsze n = bardziej kreatywne)")
    print("─" * 60)

    random.seed(42)

    for n in [1, 2, 3]:
        chain = build_markov_chain(tokens, n=n)
        starts = get_sentence_starts(tokens, n)
        print(f"\n📝 Rząd n={n}  ({len(chain)} unikalnych kluczy):")
        for _ in range(3):
            text = generate_text(chain, starts, n=n, max_length=30)
            print(f"   • {text}")

    # Próbka reguł
    show_chain_examples(build_markov_chain(tokens, n=2))

    print("\n" + "=" * 60)
    print("  💡 Co ma to wspólnego z GPT?")
    print("=" * 60)
    print("""
  Łańcuch Markowa:
    - Patrzy na N OSTATNICH tokenów.
    - Wybiera kolejny token statystycznie z treningu.
    - N jest bardzo małe (zwykle 2-5).
    - Tekst lokalnie sensowny, globalnie — nie.

  GPT-4:
    - Patrzy na DO 128 000 tokenów kontekstu.
    - Wybiera kolejny token za pomocą sieci neuronowej z bilionami
      parametrów wytrenowanych na bilionach słów.
    - 'Rozumie' złożone konteksty, gramatykę, sens.
    - Ale CO DO ZASADY robi to samo: 'jaki token następny?'

  Łańcuch Markowa to GPT z 1948 roku. ;)
""")


if __name__ == "__main__":
    main()
