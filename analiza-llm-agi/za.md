# ✅ Argumenty ZA — czyli dlaczego LLM-y MOGĄ być drogą do AGI

Każdy argument oceniony w 3 wymiarach:
- **Siła** (1-10) — jak silny logicznie
- **Dowody** (1-10) — jak dobrze udokumentowany
- **Waga** (1-10) — łącznie, biorąc pod uwagę kontrargumenty

---

## ARGUMENT 1: Skalowanie działało lepiej niż oczekiwano

> **Empiryczny fakt:** Każdy 10× wzrost compute dawał lepszy model. To było zaskoczeniem dla wszystkich.

| Generacja | Compute | Capability |
|-----------|---------|------------|
| GPT-2 (2019) | 1× | Generuje tekst |
| GPT-3 (2020) | 100× | Few-shot learning, zadziwiające |
| GPT-4 (2023) | ~1000× | Profesjonalny poziom w wielu zadaniach |
| o1/o3 (2024-25) | + reasoning | Złoto w olimpiadach matematycznych |

**Argument:** Jeśli skala działała wczoraj, działa pewnie dziś, działa pewnie jutro.

- **Siła:** 8/10 (silna empiryczna obserwacja)
- **Dowody:** 9/10 (mierzalne)
- **Waga:** 6/10 (bo niemiarodajne — krzywa może się wypłaszczyć)

---

## ARGUMENT 2: Emergent abilities

> Nowe zdolności pojawiają się "z niczego" przy określonej skali. Few-shot learning, chain-of-thought, code generation — żaden nie był projektowany.

**Konsekwencja:** AGI też może "nagle się pojawić" przy odpowiedniej skali.

- **Siła:** 7/10
- **Dowody:** 6/10 (Schaeffer 2023 wykazuje, że niektóre to artefakty metryki)
- **Waga:** 4/10 (osłabiony przez krytykę)

---

## ARGUMENT 3: Multimodal opens new doors

> GPT-4o, Claude 3.5, Gemini przyjmują obraz, dźwięk. Zaczynają tworzyć **wewnętrzne reprezentacje** świata przez piksele i fonemy.

To może być **most** do world models LeCuna — wewnątrz architektury LLM.

- **Siła:** 7/10
- **Dowody:** 5/10 (wczesne wyniki, niejednoznaczne)
- **Waga:** 5/10

---

## ARGUMENT 4: Tools + memory + RL = nowa architektura

> Frontier modele (o3, Claude Opus 4) NIE są już czystymi LLM-ami. Mają:
> - Wywołania narzędzi (kod, wyszukiwarka, kalkulatory)
> - Kontekst rozszerzony przez RAG
> - Reinforcement learning na rozumowaniu (process reward models)

System złożony może osiągnąć rzeczy, których pojedynczy LLM nie potrafi.

- **Siła:** 8/10
- **Dowody:** 7/10 (o3 pokonuje benchmarki uważane za "AGI-complete")
- **Waga:** 7/10 — najsilniejszy argument PRO

---

## ARGUMENT 5: Reasoning models (o1, o3, Claude with extended thinking)

> Modele o1/o3 robią **chain-of-thought** wewnętrznie. Generują "myśli", potem odpowiedź. Wyniki: pierwsze złoto na IMO, top 1% programistów.

To nie jest już "predict next token". To jest **wewnętrzny dialog**.

- **Siła:** 7/10
- **Dowody:** 8/10 (mierzalne benchmarki)
- **Waga:** 6/10 (ale wciąż ograniczone do tokenów)

---

## ARGUMENT 6: Bitter Lesson Suttona

> **Richard Sutton (2019):** "Skala wygrywa nad pomysłami. Nie wkładajcie ludzkiej wiedzy. Skalujcie."

Historia AI = historia, gdzie **prostsze metody + skala** pokonują skomplikowane podejścia.

LLM = prosta metoda + skala. Wygra?

- **Siła:** 6/10
- **Dowody:** 6/10 (sam Sutton w 2024 zaprzecza, że LLM to to, o czym pisał)
- **Waga:** 4/10 (osłabiony przez retraktację autora)

---

## ARGUMENT 7: We don't know what 100× more compute will do

> **Sam Altman:** *"Każdy nowy poziom skali nas zaskakuje."*

Argument z niepewności: skoro nie wiemy, co przyniesie kolejne 100× — może AGI?

- **Siła:** 5/10 (to jest argument z niewiedzy, słaby logicznie)
- **Dowody:** 3/10 (anegdotyczne)
- **Waga:** 3/10

---

## ARGUMENT 8: $5-7 bilionów w grze nie może się **całkowicie** mylić

> Jeśli **cała branża** stawia bilion + dolarów, to oczekiwanie zwrotu wynika z czegoś realnego.

Argument "rynek wie najlepiej".

- **Siła:** 4/10 (rynek wielokrotnie się mylił — dot.com 2000, housing 2007)
- **Dowody:** 6/10 (historie pokazują że duża skala kapitału nie gwarantuje racji)
- **Waga:** 3/10 (Thielowski "większość się myli")

---

## 📊 Podsumowanie wag — strona PRO

| Argument | Waga |
|----------|------|
| 1. Skalowanie działało | 6 |
| 2. Emergent abilities | 4 |
| 3. Multimodal | 5 |
| 4. **Tools + memory + RL = system** | **7** |
| 5. Reasoning models | 6 |
| 6. Bitter Lesson Suttona | 4 |
| 7. We don't know | 3 |
| 8. Pieniądze w grze | 3 |
| **ŚREDNIA WAGA** | **4.75** |

**Suma znormalizowana (z 10):** ~3.2

---

## 🎯 Najsilniejszy argument PRO (jeśli musisz wybrać 1)

**Argument 4: Tools + memory + RL.**

Bo to **rzeczywiście** zmienia architekturę. Modele po-2024 to nie są już czyste LLM. To **systemy hybrydowe**, które mogą obejść część fundamentalnych ograniczeń LLM.

To jedyny argument, który **realnie odpowiada na krytyki** strony PRZECIW.

---

## 🤔 Jak ocenić siebie

Jeśli czytasz te argumenty i myślisz:
- "Rynek się nie myli" → **3/10 świadomości historycznej**
- "Skala wystarczy" → **5/10** (możliwe, ale ryzykowne założenie)
- "Tools + RL może działać" → **7/10** (to pozycja zaawansowana)
- "Trzeba poczekać 5 lat i zobaczyć" → **8/10** (zdrowy sceptycyzm)

---

[← Powrót do README](README.md) | [Argumenty PRZECIW →](przeciw.md)
