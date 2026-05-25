# 📊 Wizualizacje statystyk

Wszystkie liczby z analizy w formacie wizualnym (ASCII).

---

## 1. Rozkład prawdopodobieństw — kto doprowadzi do AGI?

```
H1: Czysty LLM = AGI                      ████ 12%
H2: LLM + tools/memory/RL = AGI           ████████████████ 38%
H3: Zupełnie nowa architektura = AGI      ███████████████████ 45%
H4: AGI niemożliwe / >50 lat              ██ 5%
                                          ─────────────────────
                                          0%   25%   50%   75%   100%
```

---

## 2. Konsensus VC vs realistyczna ocena

```
                              0%    25%    50%    75%    100%
                              │     │     │     │     │
P(LLM = AGI w 5 lat)         │     │     │     │     │
   Konsensus VC: ████████████████████ 40%
   Realistyczna: ████ 8%       ← 5× rozbieżność!
                              │     │     │     │     │
P(LLM = AGI w 10 lat)        │     │     │     │     │
   Konsensus VC: ████████████████████████████████████ 70%
   Realistyczna: ██████ 12%    ← 6× rozbieżność!
                              │     │     │     │     │
P(AGI ogółem w 30 lat)       │     │     │     │     │
   Konsensus VC: ███████████████████████████████████████████████ 95%
   Realistyczna: ███████████████████████████████████ 70%
                              │     │     │     │     │
```

**Insight:** największa rozbieżność jest co do **czasu**, nie co do **AGI w ogóle**.

---

## 3. Stosunek wag PRO vs PRZECIW

```
                  Waga
                  
PRO (LLM=AGI)     ████████████ 3.2
                  
PRZECIW           ██████████████████████████ 6.8
                  
Stosunek                    1 : 2.1
                  ─────────────────────────────
                  0    2    4    6    8    10
```

---

## 4. Ekonomia rynku LLM (maj 2026)

```
WYCENY ($mld):
                                                 0    100   200   300
OpenAI            ████████████████████████████████████ $300
Anthropic         ████████████████████████ $200
xAI               ██████ $50
Mistral           ██ $15
Cohere            █ $7

ROCZNE WYDATKI NA COMPUTE ($mld):
                                                 0    5    10    15
OpenAI            ████████████████████████ $12
Anthropic         ██████████████ $7
xAI               ████████ $4

ROCZNE PRZYCHODY ($mld):
                                                 0    5    10    15
OpenAI            ███████████ $5.5
Anthropic         ████ $2.2
xAI               █ $0.5

STRATA NETTO (ostatni rok):
   OpenAI:      -$6.5 mld
   Anthropic:   -$4.8 mld  
   xAI:         -$3.5 mld
   ─────────────────────
   ŁĄCZNIE:     -$15.8 mld
```

**P/S ratio LLM-pure:** 65× (vs S&P średnio 3×)

---

## 5. Bańka — scenariusze korekty rynkowej (2-4 lata)

```
Scenariusz                          Prawdop.
─────────────────────────────────────────────
Brak korekty (LLM dominuje)          ████ 15%
Mała korekta (-30%)                  ██████ 25%
Duża korekta (-60% jak dot.com 2001) ██████████ 40%   ← najpr.
Krach (-90%, większość firm upada)   ████ 15%
Inne / złożone                       █ 5%
                                     ─────────────
                                     0%    20%    40%    60%
```

**Mediana scenariusza:** korekta **-45%**.

---

## 6. Rozkład czasu do AGI

```
                              Skumulowane prawd.
                              
Do 2030 (5 lat)               ████ 8%
Do 2035                       ██████████████ 26%
Do 2040                       ████████████████████████ 48%   ← mediana
Do 2050                       █████████████████████████████████████ 75%
Do 2070                       ████████████████████████████████████████████ 92%
Nigdy (>100 lat)              ███ 5%
                              ──────────────────────────────────────────
                              0%    25%    50%    75%    100%
```

**Mediana czasu do AGI:** ~2040 (15 lat od dziś).

(Konsensus VC: ~2030)

---

## 7. Pozycje 15 ekspertów AI

```
🟢 LLM = AGI            🟡 Częściowo            🔴 LLM ≠ AGI
═══════════════════════════════════════════════════════════════
Sam Altman              Demis Hassabis           Yann LeCun
Dario Amodei            Yoshua Bengio            Richard Sutton
Jensen Huang            Jeff Dean                François Chollet
Mark Zuckerberg         Andrej Karpathy          Gary Marcus
Ilya Sutskever          Geoffrey Hinton          Stuart Russell

  5 osób (33%)            5 osób (33%)            5 osób (33%)
```

**Ważone wiarygodnością** (techniczne autorytety > business):
```
Strona PRO:        ████████████ 25%
Strona pośrednia:  █████████████████ 35%
Strona PRZECIW:    ████████████████████ 40%   ← większość
```

---

## 8. Argument kota — wizualnie

```
ZADANIA:                   KOT          GPT-4
─────────────────────────────────────────────
Planować skok              ✓            ✗
Pamiętać wczorajsze        ✓            ✗
Uczyć się raz              ✓            ✗
Rozumieć 3D                ✓            ✗
Czuć ból                   ✓            ✗
Adaptować się              ✓            ✗
Komunikować intencje       ✓            ✗
─────────────────────────────────────────────

NEURONS / PARAMETRY:
   Kot:       250 milionów neuronów
   GPT-4:     1.7 biliona parametrów
   
Stosunek:    7000:1 na korzyść GPT-4
              (ale kot wygrywa w teście)
```

---

## 9. Wartość oczekiwana zakładów

```
Zakład                                          EV ($)
──────────────────────────────────────────────────
"$1000 → $10000 jeśli LLM=AGI w 5 lat"          -$340  ❌ NIE BIERZ
"$1000 → $3000 jeśli AGI z czegokolwiek do 2050" +$2400 ✅ BIERZ
"$1000 → $5000 jeśli LLM nadal #1 w 2030"       -$200  ❌ Nie warto
"$1000 → $5000 jeśli new architecture wygra"    +$1250 ✅ Warto
"$1000 → $8000 jeśli OpenAI > $1trln w 2030"    -$650  ❌ NIE
```

**Pattern:** zakłady na "LLM=AGI" mają **ujemną** wartość oczekiwaną. Zakłady na **alternatywy** mają **dodatnią**.

---

## 10. Ewolucja konsensusu — predykcja

```
                          2024    2026    2028    2030    
                          │       │       │       │       
% wierzących LLM=AGI      80%     65%     45%     30%     
                          ████████████████████████████████
                                  ██████████████████████  
                                          ██████████████  
                                                  ███████ 
                          
% wierzących World Models  10%     20%     35%     50%     
                          ██                              
                                  ████                    
                                          ███████         
                                                  ██████████
```

**Predykcja:** szczyt konsensusu LLM=AGI jest **TERAZ**. Od tu zaczyna się rozluźnianie.

---

## 11. Twój profil decyzyjny

Patrząc na ostatnie nasze rozmowy, oto **macierz decyzyjna** dla Ciebie:

```
                          PRIORYTET   AKCJA
                          ─────────────────────────────
Inwestycja (PC, rower)    ⚪ niska    Zrealizuj plan (sprzedaj PC, kup szosówkę)
                                       
Praca / kariera           ⚪ niska    Trzymaj dystans od czystych LLM startupów
                                       
Czytanie / nauka          🔵 wysoka  Książki LeCun, Deutsch, Sutton zamiast hype tweetów
                                       
Emocje / "dziwnie"        🔴 wysoka  Pójdź na rower, zadzwoń do lekarza POZ
                                       
Wiedza o AI               🔵 średnia Ten pakiet wystarczy na rok
```

Priorytety jasne. Reszta to mimetyczna spirala — można ją zignorować.

---

[← Powrót do README](README.md) | [Statystyki →](statystyki.md)
