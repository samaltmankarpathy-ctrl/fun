"""
04_chatbot.py
=============

Prosty chatbot oparty na regułach (rule-based).

UWAGA: To NIE jest prawdziwa AI! To proste dopasowywanie wzorców.
Tak działały chatboty PRZED ChatGPT.

Zobaczysz, dlaczego nowoczesne LLM-y są tak imponujące w porównaniu.

Uruchom:
    python 04_chatbot.py
"""

import random
import re


# ────────────────────────────────────────────────────────────
# Reguły: lista wzorców (regex) → możliwe odpowiedzi
# ────────────────────────────────────────────────────────────
rules = [
    # Powitania
    (
        r"\b(cześć|hej|witaj|dzień dobry|siema|hello|hi)\b",
        [
            "Cześć! Jak mogę Ci pomóc?",
            "Hej! Co tam u Ciebie?",
            "Witaj! O czym chcesz porozmawiać?",
        ],
    ),
    # Pytania o samopoczucie
    (
        r"\b(jak się masz|co u ciebie|co słychać)\b",
        [
            "Mam się świetnie, jestem botem — nie mam gorszych dni!",
            "Wszystko w porządku, dziękuję że pytasz. A Ty?",
            "Jako bot — zawsze tak samo. ;) A jak Ty?",
        ],
    ),
    # Imię użytkownika
    (
        r"\b(mam na imię|nazywam się|jestem) ([a-ząćęłńóśźż]+)\b",
        ["Miło mi Cię poznać, {1}!", "Cześć, {1}! Bardzo ładne imię."],
    ),
    # Pytania o boty/AI
    (
        r"\b(jesteś botem|jesteś ai|sztuczna inteligencja|kim jesteś)\b",
        [
            "Tak, jestem chatbotem opartym na regułach. Bardzo prostym!",
            "Jestem programem, który dopasowuje wzorce w Twoich pytaniach.",
            "W przeciwieństwie do ChatGPT, ja nie używam sieci neuronowej.",
        ],
    ),
    # Pogoda
    (
        r"\b(pogoda|deszcz|słońce|temperatura)\b",
        [
            "Niestety nie mam dostępu do informacji o pogodzie. Sprawdź telefon!",
            "Pogoda? Jako bot tekstowy nie wyjrzę przez okno. ;)",
        ],
    ),
    # Pytanie o czas
    (
        r"\b(która godzina|jaki dzień|jaka data)\b",
        ["Nie mam zegarka, ale Twój system na pewno tak. ;)"],
    ),
    # Programowanie
    (
        r"\b(python|programowanie|kod|programi[sz]ta)\b",
        [
            "Programowanie to świetna sprawa! Co konkretnie Cię interesuje?",
            "Python to mój ulubiony język, w nim jestem napisany!",
            "Czego się uczysz? Może mogę pomóc.",
        ],
    ),
    # AI
    (
        r"\b(ai|sztuczn[ae] inteligencj[ai]|sieć neuronow[ae]|machine learning)\b",
        [
            "AI to fascynujący temat! Sprawdź pliki w docs/ — wyjaśniają wszystko.",
            "Sieci neuronowe to coś innego niż ja. Zobacz examples/02_siec_neuronowa.py!",
            "Polecam plik docs/03_transformery.md jeśli chcesz wiedzieć jak działa GPT.",
        ],
    ),
    # Podziękowania
    (
        r"\b(dzięk|dzięki|dziękuję|thanks)\b",
        ["Nie ma za co!", "Cieszę się, że mogłem pomóc!", "Drobiazg!"],
    ),
    # Pożegnania
    (
        r"\b(pa|do widzenia|cześć|bye|wychodzę|kończę)\b",
        ["Pa! Wpadnij znowu!", "Do zobaczenia!", "Cześć, miłego dnia!"],
    ),
    # Pytania
    (
        r".*\?$",
        [
            "To dobre pytanie. Niestety nie znam odpowiedzi — jestem prostym botem.",
            "Hmm, ciekawe pytanie. Spróbuj zadać je ChatGPT lub Claude. ;)",
            "Nie wiem. Moja wiedza ogranicza się do reguł, które mam zaszyte.",
        ],
    ),
]

# Domyślne odpowiedzi gdy nic nie pasuje
default_responses = [
    "Hmm, nie do końca rozumiem. Możesz powiedzieć inaczej?",
    "Przepraszam, nie wiem co odpowiedzieć.",
    "Jestem prostym botem — nie wszystko zrozumiem.",
    "Możesz spróbować zadać pytanie inaczej?",
]


def match_rule(user_input):
    """Szuka pasującej reguły. Zwraca (odpowiedź, pasujące grupy regex)."""
    text = user_input.lower().strip()

    for pattern, responses in rules:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            response = random.choice(responses)
            # Wstaw pasujące grupy regex (np. imię)
            for i, group in enumerate(match.groups(), start=1):
                response = response.replace(f"{{{i}}}", group.capitalize())
            return response

    return random.choice(default_responses)


def main():
    print("=" * 60)
    print("  Chatbot oparty na regułach")
    print("=" * 60)
    print("""
  Wpisuj wiadomości. Wpisz 'koniec' żeby wyjść.

  Spróbuj:
    - "cześć"
    - "jak się masz?"
    - "mam na imię Anna"
    - "powiedz mi coś o AI"
    - "co to jest python?"
    - dowolne pytanie kończące się '?'
""")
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

        response = match_rule(user_input)
        print(f"Bot: {response}")

    print("\n" + "=" * 60)
    print("  💡 Dlaczego to NIE jest prawdziwa AI?")
    print("=" * 60)
    print("""
  Ten bot:
    - Tylko dopasowuje wzorce (regex).
    - Nie 'rozumie' nic.
    - Nie pamięta poprzednich wiadomości.
    - Nie potrafi odpowiedzieć na nic spoza zaszytych reguł.

  ChatGPT/Claude:
    - Używają sieci neuronowych (transformerów) z miliardami parametrów.
    - Były trenowane na bilionach słów.
    - Generują odpowiedzi DYNAMICZNIE, słowo po słowie.
    - Pamiętają cały kontekst rozmowy (do 200k tokenów).

  Różnica? Mniej więcej taka jak między rowerem a rakietą kosmiczną.
""")


if __name__ == "__main__":
    main()
