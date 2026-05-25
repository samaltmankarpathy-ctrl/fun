# ❌ Argumenty PRZECIW — czyli dlaczego LLM-y NIE prowadzą do AGI

12 argumentów technicznych + 5 filozoficznych. Każdy oceniony w 3 wymiarach (siła / dowody / waga).

---

## 🔧 ARGUMENTY TECHNICZNE

---

### ARGUMENT 1: Token-by-token autoregresja ≠ rozumowanie

LLM generuje **jeden token po drugim**. Nie może:
- Cofnąć się
- Sprawdzić ścieżek alternatywnych
- Skoczyć od końca do początku

Człowiek myśląc o problemie — robi to wszystko.

> **Demonstracja:** Spróbuj kazać GPT zacząć rozwiązanie matematyczne **od odpowiedzi**, potem ją uzasadnić. Nie potrafi, bo każdy token zależy od poprzedniego.

- **Siła:** 8/10
- **Dowody:** 9/10 (architektoniczne, niezaprzeczalne)
- **Waga:** 7/10

---

### ARGUMENT 2: Brak grounding w rzeczywistości

LLM operuje na symbolach bez ich **ugruntowania** w fizycznej rzeczywistości. To **klasyczny problem symbol grounding** (Stevan Harnad, 1990).

LLM "wie", że *słońce wschodzi na wschodzie* — ale nie wie:
- Co to słońce
- Co znaczy wschodzić
- Gdzie jest wschód

To **gra w domino**, nie rozumienie.

- **Siła:** 8/10 (filozoficznie głęboki)
- **Dowody:** 7/10 (trudne do empirycznego pomiaru)
- **Waga:** 6/10

---

### ARGUMENT 3: Halucynacje są **architektoniczne**

LLM **nigdy** nie powie "nie wiem" z głębi modelu. Powie tak tylko jeśli zostało wytrenowane do mówienia tego.

To znaczy: pewność LLM jest **fałszywa**. Model nie wie, czy wie.

> **Test:** Zapytaj GPT-4 o cytat z fikcyjnej książki ("Kowalski, *Filozofia statystyki*, str. 247"). Z wysokim prawdopodobieństwem **wymyśli** cytat.

To nie jest bug. To **nieuniknione** w architekturze przewidywania kolejnego tokenu.

- **Siła:** 9/10
- **Dowody:** 10/10 (każdy może przetestować)
- **Waga:** 8/10

---

### ARGUMENT 4: Brak online learning

LLM ma **wagi zamrożone** po treningu. Każda rozmowa zaczyna się **od zera** (poza kontekstem).

Człowiek/zwierzę:
- Uczy się **codziennie**
- Pamięta **całe życie**
- Adaptuje się w **sekundach**

LLM nie potrafi **ani jednej** z tych rzeczy.

- **Siła:** 9/10
- **Dowody:** 10/10 (architektoniczne)
- **Waga:** 8/10

---

### ARGUMENT 5: Limited context window

GPT-4: 128k tokenów. Claude 3: 200k.

Brzmi dużo, ale:
- Człowiek pamięta **całe życie**
- "Lost in the middle" — informacje w środku kontekstu są **gorzej** wyciągane
- Po przekroczeniu okna LLM **halucynuje** o wcześniejszym kontekście

- **Siła:** 7/10
- **Dowody:** 8/10
- **Waga:** 5/10 (problemu można częściowo unikać przez RAG)

---

### ARGUMENT 6: Brak prawdziwego rozumowania

> **Apple Research, 2024:** Model dostaje zadanie *"Oliver pluje 44 kiwi w piątek, 58 w sobotę, 2× tyle w niedzielę co w piątek, ALE 5 było mniejszych niż średnia. Ile kiwi?"*
>
> Frontier LLM-y odejmują 5 — bo "5 mniejszych" wygląda istotne.
>
> Ale to **nieistotny szum**. Pytanie nie zależy od rozmiaru.

LLM **nie rozumie**. **Statystycznie pasuje** do wzorów z treningu.

- **Siła:** 9/10
- **Dowody:** 9/10 (rygorystyczne badania)
- **Waga:** 8/10

---

### ARGUMENT 7: Nie generalizuje poza dystrybucję

LLM wytrenowany na X. Daj mu zadanie z X' (zbliżone, ale inne). Często **załamuje się**.

Człowiek może uczyć się **radykalnie nowego**. Może rozumieć rzeczy, których nie ma w bazie.

> Einstein wymyślił teorię względności — **nie było jej** w dostępnych dla niego tekstach. **LLM nigdy nie wymyśli teorii względności.** Może co najwyżej skompilować z istniejących źródeł.

- **Siła:** 8/10
- **Dowody:** 7/10 (filozoficznie ostry, empirycznie subtelny)
- **Waga:** 7/10

---

### ARGUMENT 8: Sample inefficiency — różnica 6-7 rzędów wielkości

| Zadanie | Człowiek | LLM |
|---------|----------|-----|
| Nauka jeżdżenia samochodem | 20 godzin | Miliardy godzin danych Tesla i wciąż brak Level 5 |
| Nauka pojęcia "kot" | 5 zdjęć | Miliony zdjęć/opisów |
| Nauka nowego języka (do bazowej komunikacji) | 100 godzin | Petabajty |

To nie jest "trochę inaczej". To **fundamentalnie inny mechanizm**.

- **Siła:** 9/10 (emfatyczny)
- **Dowody:** 9/10
- **Waga:** 8/10

---

### ARGUMENT 9: Brak embodiment

Niektórzy filozofowie (Andy Clark, Antonio Damasio): inteligencja **nie istnieje bez ciała**. Pojęcia takie jak ciężar, ciepło, ból, zmęczenie, głód są niezrozumiałe bez ciała.

LLM operuje na nich jako symbolach. Nie czuje.

Czy to ma znaczenie dla AGI? **Nie wiemy.** Otwarte pytanie.

- **Siła:** 6/10 (kontrowersyjny argument filozoficzny)
- **Dowody:** 4/10 (trudno udowodnić)
- **Waga:** 4/10

---

### ARGUMENT 10: Brak prawdziwych celów

Człowiek **chce** czegoś. Ma **motywacje**. Robi rzeczy z **własnej woli**.

LLM:
- Nie chce niczego
- Reaguje tylko na prompt
- Bez promptu — siedzi w bezruchu
- Nie eksploruje świata

**AGI** powinien działać autonomicznie. LLM nie umie.

- **Siła:** 8/10
- **Dowody:** 9/10
- **Waga:** 7/10

---

### ARGUMENT 11: Diminishing returns w skalowaniu

```
GPT-2 → GPT-3:    100× compute → 50% lepszy   (skala działa)
GPT-3 → GPT-4:     10× compute → 30% lepszy   (skala słabnie)
GPT-4 → GPT-5/o3:   3× compute → 10% lepszy   (skala dogasa)
```

Sygnał **wyczerpania paradygmatu**. Jak pomysł "lepszy silnik parowy" w 1900.

- **Siła:** 8/10
- **Dowody:** 7/10 (trendy widoczne, ale nie ostateczne)
- **Waga:** 6/10

---

### ARGUMENT 12: Internet się **skończył**

LLM trenuje na tekstach z internetu. Ale:
- Wszystkie publicznie dostępne książki, artykuły, fora — **już użyte**
- Synthetic data → degeneracja modeli
- Modele po-2025 trenowane na własnym output → **mode collapse**

To **kanibalizm wiedzy**. Po pewnym momencie nowsze modele będą **gorsze**.

- **Siła:** 7/10
- **Dowody:** 8/10 (Shumailov et al. 2024 "The Curse of Recursion")
- **Waga:** 6/10

---

## 🧠 ARGUMENTY FILOZOFICZNE

---

### ARGUMENT F1: Chinese Room (John Searle, 1980)

Człowiek w pokoju manipuluje chińskimi znakami zgodnie z regułami, nie znając chińskiego. Z zewnątrz wygląda jak rozumie. **Wewnątrz nikt nie rozumie**.

Searle: to dokładnie LLM.

- **Siła:** 7/10 (sporny w filozofii)
- **Dowody:** N/A (filozoficzny)
- **Waga:** 5/10

---

### ARGUMENT F2: Stochastic Parrot (Bender, Gebru, 2021)

> *"LLM to statystyczna papuga. Powtarza wzory bez rozumienia. Imponująca papuga, ale papuga."*

LLM nie ma intencji, nie ma rozumienia, jest statystyczną maszyną do produkcji tekstu.

- **Siła:** 7/10
- **Dowody:** 6/10
- **Waga:** 5/10

---

### ARGUMENT F3: Frame Problem

Klasyczny problem AI: jak system wie, **co jest istotne**?

Człowiek widzi sytuację — automatycznie wie, co ważne. LLM zwraca uwagę na **pozornie ważne** (jak rozmiar kiwi w przykładzie wyżej).

To problem nierozwiązany w AI od **50 lat**. LLM go nie rozwiązuje — udaje, że go nie ma.

- **Siła:** 8/10
- **Dowody:** 8/10
- **Waga:** 6/10

---

### ARGUMENT F4: Common Sense Problem

5-letnie dziecko wie:
- Puścisz coś → spadnie
- Woda wyleje się → mokro
- Ktoś smutny → nie zaczepiać

LLM "wie" to tylko jeśli było napisane w treningu. Nie **wnioskuje** z modelu świata.

- **Siła:** 8/10
- **Dowody:** 8/10
- **Waga:** 6/10

---

### ARGUMENT F5: Emergent abilities = artefakt metryki?

Schaeffer et al. (2023): wiele "emergent abilities" to **artefakty pomiaru**, nie prawdziwy skok.

Gdy zmierzysz inaczej — krzywa jest **gładka**, nie wybucha.

To podważa cały argument *"skalujmy dalej, AGI się pojawi"*.

- **Siła:** 7/10
- **Dowody:** 8/10
- **Waga:** 6/10

---

## 🐈 ARGUMENT KOTA — najmocniejszy

| Mój kot potrafi | LLM potrafi |
|-----------------|-------------|
| Planować skok na półkę (mierzy, nie skacze gdy niepewny) | Nie |
| Pamiętać wczorajsze jedzenie | Nie |
| Uczyć się w jednej próbie (gorące = nigdy więcej) | Nie |
| Rozumieć obiekty 3D z każdej strony | Nie |
| Czuć ból, głód, przywiązanie | Nie |
| Adaptować się do nowego mieszkania w godzinach | Nie |
| Komunikować się intencjonalnie | Nie |

**Kot ma 250 mln neuronów. GPT-4 ma 1.7 biliona parametrów. Stosunek 7000:1.**

> Kot jest **mądrzejszy** niż GPT-4 w istotnych wymiarach inteligencji.

- **Siła:** 10/10 (emfatyczny)
- **Dowody:** 10/10 (każdy z kotem może to potwierdzić)
- **Waga:** 9/10 — **najsilniejszy argument w całym repo**

---

## 📊 Podsumowanie wag — strona PRZECIW

| # | Argument | Waga |
|---|----------|------|
| 1 | Token-by-token | 7 |
| 2 | Brak grounding | 6 |
| 3 | **Halucynacje fundamentalne** | **8** |
| 4 | **Brak online learning** | **8** |
| 5 | Limited context | 5 |
| 6 | **Brak prawdziwego rozumowania** | **8** |
| 7 | Brak generalizacji | 7 |
| 8 | **Sample inefficiency** | **8** |
| 9 | Brak embodiment | 4 |
| 10 | Brak celów | 7 |
| 11 | Diminishing returns | 6 |
| 12 | Internet się skończył | 6 |
| F1 | Chinese Room | 5 |
| F2 | Stochastic Parrot | 5 |
| F3 | Frame Problem | 6 |
| F4 | Common Sense | 6 |
| F5 | Emergent = artefakt | 6 |
| 🐈 | **Argument kota** | **9** |
| **ŚREDNIA WAGA** | | **6.4** |

**Suma znormalizowana (z 10):** ~6.8

---

## 🎯 Najsilniejsze argumenty PRZECIW (top 5)

1. 🐈 **Argument kota** (waga 9) — fundamentalny test: jeśli prosty zwierzak jest mądrzejszy niż gigantyczny LLM, to skala nie jest odpowiedzią
2. **Halucynacje fundamentalne** (8) — LLM **nigdy** nie wie, czy wie
3. **Brak online learning** (8) — życie to ciągłe uczenie się; LLM jest fotografią
4. **Brak prawdziwego rozumowania** (8) — Apple Research pokazuje, że to wciąż interpolacja
5. **Sample inefficiency** (8) — różnica 6-7 rzędów wielkości to nie "trochę"

---

## 📈 Stosunek sił

```
PRO:      ~3.2
PRZECIW:  ~6.8
─────────────────
Stosunek: 1 : 2.1 na korzyść PRZECIW
```

Czyli — **dwa razy** więcej i mocniejszych argumentów PRZECIW LLM = AGI niż za.

---

[← Argumenty ZA](za.md) | [Statystyki →](statystyki.md)
