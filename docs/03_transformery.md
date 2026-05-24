# 🚀 Transformery — jak działa ChatGPT i Claude

## Krótka historia

W **2017 roku** zespół Google opublikował artykuł:
> **"Attention is All You Need"** — Vaswani et al., NeurIPS 2017

To była **rewolucja**. Bez tego artykułu ChatGPT, Claude, Gemini — **nic by nie istniało**.

---

## Po co transformer?

Wcześniej tekst przetwarzano **słowo po słowie** (RNN/LSTM):

```
"Kot" → [model] → "siedzi" → [model] → "na" → [model] → "macie"
```

Problemy:
- Wolne (nie da się zrównoleglić)
- Zapomina dalekie zależności ("On powiedział... [100 słów później] ...że **on** lubi pizzę")

**Transformer:** czyta **wszystkie słowa naraz** i decyduje, na które zwrócić uwagę.

---

## Tokenizacja — pierwsze co robi LLM

Model nie widzi liter. Widzi **tokeny** (kawałki słów).

```
"Cześć, jak się masz?"
        ↓
[Cześć][,][ jak][ się][ masz][?]
        ↓
[1023] [13] [567] [892]  [445]  [29]
```

Każdy token to **liczba**. Model operuje na liczbach.

GPT-4 ma słownik **~100 000 tokenów**.

---

## Embeddings — słowa jako wektory

Każdy token → **wektor liczb** (np. 768 wymiarów dla GPT-2, 12288 dla GPT-3).

```
"kot"  → [0.21, -0.45, 0.88, ..., 0.12]  ← 768 liczb
"pies" → [0.19, -0.43, 0.85, ..., 0.15]  ← podobny do "kot"
"banan"→ [0.92,  0.11,-0.34, ..., 0.78]  ← bardzo różny
```

**Ważne:** model uczy się, że *kot* i *pies* to "podobne pojęcia" — ich wektory są blisko siebie.

---

## Mechanizm uwagi (Attention) — serce transformera

Wyobraź sobie zdanie:
> *"Pies, którego widziałem wczoraj w parku, **biegał** szybko."*

Pytanie: **kto biegał?** Pies. Ale słowo "pies" jest 7 słów wcześniej!

**Attention pozwala każdemu słowu "spojrzeć" na inne słowa** i zdecydować, które są ważne.

### Self-Attention krok po kroku

Dla każdego słowa tworzymy 3 wektory:
- **Q** (Query) — "czego szukam?"
- **K** (Key) — "co oferuję?"
- **V** (Value) — "jaką mam treść?"

```
Słowo "biegał" pyta:
  Q = "potrzebuję podmiotu"

Wszystkie inne słowa odpowiadają (K):
  "Pies" K  → wysokie podobieństwo do Q ✓
  "którego" K → niskie
  "wczoraj" K → niskie
  "parku" K → niskie

Wynik: "biegał" zwraca uwagę głównie na "Pies"
```

Matematycznie:
```
Attention(Q, K, V) = softmax(Q·Kᵀ / √d) · V
```

(Spokojnie — to po prostu "ile uwagi A poświęca B".)

### Multi-Head Attention

Robimy attention **wielokrotnie równolegle**, każda "głowa" patrzy na coś innego:
- Głowa 1: szuka podmiotu
- Głowa 2: szuka relacji czasowych
- Głowa 3: szuka emocji
- ...

GPT-3 ma **96 głów** uwagi w każdej z **96 warstw**. To dlatego rozumie tak złożone konteksty.

---

## Architektura transformera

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
        │  Embeddings   │
        └───────┬───────┘
                ▼
   ┌────────────────────────────┐
   │   Blok transformera × 96   │
   │  ┌──────────────────────┐  │
   │  │  Multi-Head Attention│  │
   │  └──────────┬───────────┘  │
   │             ▼              │
   │  ┌──────────────────────┐  │
   │  │  Feed Forward NN     │  │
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

---

## Jak GPT generuje tekst?

GPT to **autoregressive model** — generuje **jeden token na raz**:

```
Input: "Stolica Polski to"
                ↓
Model przewiduje rozkład prawdopodobieństwa kolejnego tokenu:
   "Warszawa" — 92%
   "Kraków"   — 3%
   "Gdańsk"   — 1%
   ...
                ↓
Wybierz token (np. "Warszawa")
                ↓
Input: "Stolica Polski to Warszawa"
                ↓
Powtórz...
```

To dlatego ChatGPT **pisze tekst stopniowo, słowo po słowie** — ono naprawdę tak działa pod spodem.

---

## Skąd biorą się "halucynacje"?

ChatGPT czasem **wymyśla fakty**. Dlaczego?

Bo to **statystyczny generator tekstu**, nie wyszukiwarka. Model przewiduje "co najczęściej pasuje" — niekoniecznie "co jest prawdą".

Przykład:
> Pytanie: "Kto napisał książkę 'Wesele' z 2024 roku?"

Model nie ma takiej książki w danych, ale **musi coś odpowiedzieć**. Generuje odpowiedź, która "brzmi sensownie", ale jest zmyślona.

---

## RLHF — dlaczego ChatGPT jest pomocny?

Surowy GPT-4 wytrenowany tylko na tekście z internetu byłby... dziwny. Generowałby losowe rzeczy, nie odpowiadał na pytania.

**RLHF** (Reinforcement Learning from Human Feedback) — dodatkowy trening:

1. Ludzie pokazują przykłady "dobrych" odpowiedzi
2. Ludzie oceniają odpowiedzi modelu (lepsza/gorsza)
3. Model uczy się preferować odpowiedzi, które ludzie wolą

To dzięki temu Claude/ChatGPT są **uprzejme, pomocne i bezpieczne**.

---

## Skala modeli

| Model | Parametry | Rok |
|-------|-----------|-----|
| GPT-2 | 1.5 mld | 2019 |
| GPT-3 | 175 mld | 2020 |
| GPT-4 | ~1700 mld (szac.) | 2023 |
| Claude 3 Opus | nieznane | 2024 |
| GPT-4o | nieznane | 2024 |

**Im większy model = więcej "rozumie"** (tzw. *emergent abilities*).

---

## Co jeszcze potrafią transformery?

Nie tylko tekst! Architektura transformera działa też dla:
- **Obrazów** (Vision Transformer, DALL-E)
- **Muzyki** (MusicLM, Suno)
- **Kodu** (Copilot, Cursor)
- **Białek** (AlphaFold 2)
- **Wideo** (Sora)

---

➡️ [Wróć do README](../README.md) | [Słowniczek pojęć](04_slowniczek.md)
