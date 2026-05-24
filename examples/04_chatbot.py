"""
04_chatbot.py
=============

Prosty chatbot oparty na regułach (rule-based).

UWAGA: To NIE jest prawdziwa AI! To dopasowywanie wzorców regex.
Tak działały chatboty PRZED erą LLM-ów (ChatGPT, Claude itd.).

Cel edukacyjny: zobaczyć, jak ŁATWO ten typ bota się "rozwala"
i dlaczego nowoczesne modele są tak imponujące w porównaniu.

Uruchom:
    python 04_chatbot.py
"""

import random
import re


# ────────────────────────────────────────────────────────────
# Reguły: lista (wzorzec_regex, lista_możliwych_odpowiedzi).
# Kolejność MA ZNACZENIE — pierwsza pasująca reguła wygrywa.
# Dlatego specyficzne reguły idą PRZED ogólnymi.
# ────────────────────────────────────────────────────────────
rules = [
    # ── Pożegnania (PRZED powitaniami!) ──
    # Uwaga: nie używamy "cześć" — to słowo dwuznaczne (powitanie i pożegnanie).
    (
        r"\b(do widzenia|dowidzenia|narazie|nara|pa pa|zegnam|żegnam|bye|wychodzę|kończę|koniec rozmowy)\b",
        ["Pa! Wpadnij znowu.", "Do zobaczenia!", "Miłego dnia!"],
    ),

    # ── Powitania ──
    (
        r"\b(cześć|czesc|hej|witaj|witam|dzień dobry|dobry wieczór|siema|hello|hi|yo)\b",
        [
            "Cześć! Jak mogę Ci pomóc?",
            "Hej! Co u Ciebie?",
            "Witaj! O czym chcesz porozmawiać?",
        ],
    ),

    # ── Samopoczucie ──
    (
        r"\b(jak się masz|jak sie masz|co u ciebie|co słychać|co slychac|jak leci)\b",
        [
            "Mam się świetnie — jako bot nie mam gorszych dni!",
            "Wszystko gra. A Ty?",
            "Jako program — zawsze tak samo. ;) A jak Ty?",
        ],
    ),

    # ── Imię użytkownika (z wstawianiem grupy) ──
    # Grupa 1 = imię. Bot je wyłapie i wstawi w odpowiedź.
    (
        r"\b(?:mam na imię|nazywam się|jestem)\s+([a-ząćęłńóśźż]+)\b",
        ["Miło mi Cię poznać, {1}!", "Cześć {1}, miło Cię widzieć."],
    ),

    # ── Pytania kim jest bot ──
    (
        r"\b(jesteś botem|jestes botem|jesteś ai|kim jesteś|kim jestes|czy jesteś człowiekiem)\b",
        [
            "Jestem chatbotem opartym na regułach. Bardzo prostym!",
            "Jestem programem dopasowującym wzorce — w odróżnieniu od ChatGPT, nie używam sieci neuronowej.",
            "Jestem botem rule-based, kilkaset linii kodu w Pythonie. ;)",
        ],
    ),

    # ── Pogoda ──
    (
        r"\b(pogoda|deszcz|śnieg|temperatura|prognoza)\b",
        [
            "Niestety nie mam dostępu do danych pogodowych. Sprawdź telefon!",
            "Pogoda? Jako bot tekstowy nie wyjrzę przez okno.",
        ],
    ),

    # ── Czas / data ──
    (
        r"\b(która godzina|ktora godzina|jaki dzień|jaki dzien|jaka data|która jest)\b",
        ["Nie mam zegarka, ale Twój system pewnie tak."],
    ),

    # ── Programowanie ──
    (
        r"\b(python|programowanie|programować|programowac|kod|programist[a-ząęłóśż]*)\b",
        [
            "Programowanie to świetna sprawa! Co konkretnie Cię interesuje?",
            "Python to mój ulubiony język — w nim jestem napisany!",
            "Czego się uczysz? Może pomogę.",
        ],
    ),

    # ── AI / ML / sieci neuronowe ──
    # \b zapewnia, że "ai" pasuje tylko jako samodzielne słowo.
    (
        r"\b(ai|sztuczna inteligencja|sztuczną inteligencję|sieć neuronowa|sieci neuronowe|machine learning|deep learning|gpt|chatgpt|claude)\b",
        [
            "AI to fascynujący temat! Sprawdź pliki w docs/ — wyjaśniają wszystko od zera.",
            "Sieci neuronowe to coś zupełnie innego niż ja. Zobacz examples/02_siec_neuronowa.py!",
            "Polecam plik docs/03_transformery.md jeśli chcesz wiedzieć jak działa GPT.",
        ],
    ),

    # ── Podziękowania ──
    # FIX: oryginalnie było \bdzięk\b które NIE pasowało do "dziękuję"
    #      (bo \b wymaga końca słowa, a po "dzięk" idzie "uję").
    # Teraz: rdzeń "dzięk" + dowolna końcówka (\w*).
    (
        r"\b(dzięk\w*|dziek\w*|thanks|thx)\b",
        ["Nie ma za co!", "Cieszę się, że mogłem pomóc.", "Drobiazg!"],
    ),

    # ── Generyczne pytanie (na końcu — łapie cokolwiek z "?") ──
    (
        r".*\?\s*$",
        [
            "To dobre pytanie. Niestety nie znam odpowiedzi — jestem prostym botem.",
            "Hmm, ciekawe pytanie. Spróbuj zadać je ChatGPT lub Claude. ;)",
            "Nie wiem. Moja wiedza ogranicza się do reguł zaszytych w kodzie.",
        ],
    ),
]

# Domyślne odpowiedzi — gdy nic nie pasuje
default_responses = [
    "Hmm, nie do końca rozumiem. Możesz powiedzieć inaczej?",
    "Przepraszam, nie wiem co odpowiedzieć.",
    "Jestem prostym botem — nie wszystko zrozumiem.",
    "Zadaj pytanie inaczej, może się dogadamy.",
]


def match_rule(user_input):
    """Szuka pasującej reguły i zwraca odpowiedź (string).

    1. Normalizuje wejście (strip + lower).
    2. Iteruje po regułach w kolejności i zwraca pierwszą pasującą.
    3. Jeśli nic nie pasuje — losowa domyślna odpowiedź.
    """
    text = user_input.strip().lower()

    for pattern, responses in rules:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            response = random.choice(responses)
            # Wstaw pasujące grupy w miejsce {1}, {2}, ...
            for i, group in enumerate(match.groups(), start=1):
                if group is not None:
                    response = response.replace(f"{{{i}}}", group.capitalize())
            return response

    return random.choice(default_responses)


def run_self_test():
    """Szybki test pokrycia reguł — pokazuje że bot działa."""
    print("─" * 60)
    print("Self-test (sprawdzam czy reguły działają poprawnie):")
    print("─" * 60)
    test_cases = [
        ("cześć", "powitanie"),
        ("dzięki!", "podziękowanie"),
        ("dziękuję bardzo", "podziękowanie"),
        ("mam na imię Anna", "imię"),
        ("jak się masz?", "samopoczucie"),
        ("powiedz mi o AI", "ai"),
        ("co to jest python?", "programowanie"),
        ("do widzenia", "pożegnanie"),
        ("xyz blablabla", "domyślne"),
    ]
    random.seed(0)  # Deterministyczne odpowiedzi do testu
    for inp, expected in test_cases:
        out = match_rule(inp)
        print(f"  '{inp}'  →  {out}  ({expected})")
    print()


def main():
    print("=" * 60)
    print("  Chatbot oparty na regułach")
    print("=" * 60)

    run_self_test()

    print("─" * 60)
    print("Tryb interaktywny. Wpisz 'koniec' żeby wyjść.")
    print("─" * 60)
    print("  Spróbuj: cześć | jak się masz? | mam na imię Anna |")
    print("           powiedz coś o AI | co to jest python? | do widzenia")
    print("─" * 60)

    while True:
        try:
            user_input = input("Ty: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBot: Pa!")
            break

        if not user_input:
            continue

        if user_input.lower() in ("koniec", "exit", "quit"):
            print("Bot: Do zobaczenia!")
            break

        print(f"Bot: {match_rule(user_input)}")

    print("\n" + "=" * 60)
    print("  💡 Dlaczego to NIE jest prawdziwa AI?")
    print("=" * 60)
    print("""
  Ten bot:
    - Tylko dopasowuje wzorce regex.
    - Nie 'rozumie' nic — operuje na napisach, nie znaczeniu.
    - Nie pamięta poprzednich wiadomości.
    - Nie potrafi odpowiedzieć na nic spoza zaszytych reguł.

  ChatGPT / Claude:
    - Sieci neuronowe (transformery) z miliardami parametrów.
    - Trenowane na bilionach słów.
    - Generują odpowiedzi token-po-tokenie, dynamicznie.
    - Pamiętają kontekst całej rozmowy (do 200k tokenów).

  Różnica jak między rowerem a rakietą kosmiczną.
""")


if __name__ == "__main__":
    main()
