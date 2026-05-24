# 📘 Uczenie maszynowe — od zera

## Po co w ogóle ML?

Wyobraź sobie, że chcesz napisać program rozpoznający koty na zdjęciach.

**Klasyczne podejście:** programista pisze reguły:
```python
if ma_uszy_trojkatne and ma_wasy and ma_futro:
    return "kot"
```

Problem? Co z kotem bez wąsów? Co ze zdjęciem z tyłu? Co z czarnym kotem w nocy?

**Reguł jest nieskończoność.** Ludzki mózg radzi sobie świetnie, ale jak to opisać kodem?

**Podejście ML:** zamiast pisać reguły, **pokazujemy modelowi tysiące przykładów** i pozwalamy mu samemu znaleźć wzorce.

---

## Jak to działa krok po kroku?

### Krok 1: Zbieranie danych

Potrzebujesz danych z **etykietami** (przy uczeniu nadzorowanym):

```
zdjęcie_001.jpg → "kot"
zdjęcie_002.jpg → "pies"
zdjęcie_003.jpg → "kot"
...
```

**Im więcej danych, tym lepiej.** GPT-4 był trenowany na bilionach słów z internetu.

### Krok 2: Wybór modelu

Model to **funkcja matematyczna z parametrami** (wagami). Na początku wagi są **losowe**.

```python
def model(zdjecie, wagi):
    # Skomplikowana matematyka
    return prawdopodobienstwo_ze_to_kot
```

### Krok 3: Funkcja straty (loss)

Mierzy **jak bardzo model się myli**.

```python
def loss(prawdziwa_odpowiedz, odpowiedz_modelu):
    return (prawdziwa_odpowiedz - odpowiedz_modelu) ** 2
```

- Loss = 0 → model się nie myli
- Loss duże → model bardzo się myli

**Cel uczenia: minimalizować loss.**

### Krok 4: Optymalizacja (gradient descent)

To **serce ML**. Dla każdej wagi sprawdzamy: "Czy zwiększenie tej wagi zmniejszy loss?"

Wyobraź sobie, że stoisz w górach we mgle i chcesz zejść do doliny:
- **Wagi modelu** = Twoja pozycja
- **Loss** = wysokość
- **Gradient** = w którą stronę jest stromizna w dół
- **Każdy krok** = mały ruch w stronę "w dół"

```
    │ \              ← start (wysoki loss)
    │  \
loss│   \____
    │        \____
    │             \___ ← cel (niski loss)
    └──────────────────► wartość wagi
```

Po wielu krokach — od kilkudziesięciu (proste problemy jak AND) do miliardów (LLM-y) — model znajduje wagi, dla których popełnia mało błędów.

### Krok 5: Walidacja

Sprawdzasz model na **danych, których nie widział podczas treningu**. Jeśli świetnie radzi sobie z treningowymi, ale słabo z nowymi → **przeuczenie (overfitting)**. Model zapamiętał odpowiedzi zamiast nauczyć się wzorców.

---

## Trzy typy uczenia

### 1. Uczenie nadzorowane (Supervised)

**Masz dane + etykiety.** Najpopularniejsze.

Przykłady:
- Klasyfikacja: spam / nie spam
- Regresja: przewidywanie ceny mieszkania
- Rozpoznawanie obrazów

### 2. Uczenie nienadzorowane (Unsupervised)

**Masz dane, nie masz etykiet.** Model sam szuka struktur.

Przykłady:
- Klasteryzacja klientów (k-means)
- Redukcja wymiarów (PCA)
- Wykrywanie anomalii

### 3. Uczenie ze wzmocnieniem (Reinforcement Learning)

**Model uczy się przez interakcję ze środowiskiem.** Dostaje nagrody.

Przykłady:
- AlphaGo (gra w Go)
- Roboty uczące się chodzić
- Trenowanie agentów do gier

---

## Przykładowe pojęcia, które warto znać

| Pojęcie | Co znaczy |
|---------|-----------|
| **Cecha (feature)** | Wejściowa wartość, np. wiek, wzrost |
| **Etykieta (label)** | Prawidłowa odpowiedź, np. "kot" |
| **Trening (training)** | Proces uczenia modelu |
| **Inferencja (inference)** | Używanie wytrenowanego modelu |
| **Epoka (epoch)** | Jeden pełen przebieg przez dane treningowe |
| **Batch** | Mała porcja danych przetwarzana razem |
| **Learning rate** | Jak duże kroki robi optymalizator |
| **Overfitting** | Model "zakuł" zamiast się nauczyć |
| **Underfitting** | Model jest za prosty, nie radzi sobie |

---

➡️ Następnie: [Sieci neuronowe](02_sieci_neuronowe.md)
