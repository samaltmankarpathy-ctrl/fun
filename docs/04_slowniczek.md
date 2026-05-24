# 📖 Słowniczek pojęć AI

Krótkie definicje najważniejszych terminów.

## A

**AGI (Artificial General Intelligence)** — hipotetyczne AI dorównujące człowiekowi we wszystkim. Jeszcze nie istnieje.

**Algorytm** — przepis na rozwiązanie problemu. ML to algorytmy, które uczą się z danych.

**Attention** — mechanizm w transformerach, dzięki któremu model "skupia się" na ważnych częściach wejścia.

## B

**Backpropagation** — algorytm uczenia sieci neuronowych przez propagowanie błędu wstecz.

**Batch** — porcja danych przetwarzana naraz w treningu (np. 32 obrazki).

**Bias (1)** — w neuronie: wartość dodawana do sumy ważonej.

**Bias (2)** — w sensie społecznym: uprzedzenia modelu wynikające z danych treningowych.

## C

**CNN (Convolutional Neural Network)** — sieć konwolucyjna, świetna do obrazów.

**Confidence** — pewność modelu co do predykcji (np. 87%).

**Context window** — ile tokenów model może "widzieć" naraz. GPT-4: 128k, Claude 3: 200k.

## D

**Dataset** — zbiór danych do treningu.

**Deep Learning** — uczenie maszynowe z sieciami o wielu warstwach.

**Diffusion model** — typ modelu generatywnego (Stable Diffusion, Midjourney).

## E

**Embedding** — reprezentacja słowa/obiektu jako wektor liczb.

**Epoch** — jeden pełny przebieg przez całe dane treningowe.

**Epoch vs iteration** — epoch = wszystkie dane, iteration = jeden batch.

## F

**Feature** — pojedyncza cecha danych wejściowych (np. wiek użytkownika).

**Few-shot learning** — model uczy się z **kilku przykładów** w prompcie.

**Fine-tuning** — dotrenowanie wytrenowanego modelu na specyficznych danych.

**Forward pass** — przepuszczenie danych przez sieć od wejścia do wyjścia.

## G

**GAN (Generative Adversarial Network)** — dwie sieci konkurujące: jedna generuje, druga rozpoznaje.

**Gradient** — kierunek największego wzrostu funkcji.

**Gradient descent** — algorytm szukający minimum przez podążanie "w dół gradientu".

**GPT (Generative Pre-trained Transformer)** — rodzina modeli OpenAI.

## H

**Hallucination (halucynacja)** — model generuje fakty, które są zmyślone.

**Hyperparameter** — parametr nie uczony, lecz ustawiany ręcznie (np. learning rate).

## I

**Inference** — używanie wytrenowanego modelu (przeciwieństwo treningu).

## L

**Latent space** — abstrakcyjna przestrzeń wektorów wewnątrz modelu.

**Learning rate** — jak duże kroki robi optymalizator. Za duże → niestabilne, za małe → wolne.

**LLM (Large Language Model)** — duży model językowy (GPT, Claude, Gemini, Llama).

**Loss function** — funkcja mierząca błąd modelu.

## M

**ML (Machine Learning)** — uczenie maszynowe.

**MLP (Multi-Layer Perceptron)** — klasyczna sieć neuronowa z warstwami fully-connected.

**Multimodal** — model przyjmujący różne typy danych (tekst + obraz + dźwięk).

## N

**Neural Network** — sieć neuronowa.

**NLP (Natural Language Processing)** — przetwarzanie języka naturalnego.

## O

**Overfitting** — model "zakuł" dane treningowe, nie generalizuje.

**Optimizer** — algorytm aktualizujący wagi (SGD, Adam, RMSprop).

## P

**Parameter** — pojedyncza waga w modelu. GPT-3: 175 mld, GPT-4: szacunkowo ~1.7 biliona (nieoficjalne).

**Perceptron** — najprostszy sztuczny neuron.

**Prompt** — tekst wejściowy do LLM.

**Prompt engineering** — sztuka tworzenia dobrych promptów.

## R

**ReLU** — funkcja aktywacji `max(0, x)`. Najpopularniejsza w deep learningu.

**Reinforcement Learning** — uczenie przez nagrody i kary.

**RLHF** — Reinforcement Learning from Human Feedback. Dzięki temu ChatGPT jest pomocny.

**RNN (Recurrent Neural Network)** — sieć rekurencyjna do sekwencji.

## S

**Sigmoid** — funkcja aktywacji wynik między 0 a 1.

**SGD (Stochastic Gradient Descent)** — najpopularniejszy optymalizator.

**Softmax** — przekształca wektor liczb w rozkład prawdopodobieństwa.

**Supervised learning** — uczenie nadzorowane (z etykietami).

## T

**Tensor** — wielowymiarowa tablica liczb. Główna struktura danych w ML.

**Token** — jednostka tekstu dla LLM (kawałek słowa).

**Training** — proces uczenia modelu.

**Transformer** — architektura sieci wykorzystująca attention. Stoi za LLM.

**Transfer learning** — używanie wytrenowanego modelu do nowego zadania.

## U

**Underfitting** — model jest za prosty, nie radzi sobie nawet z treningowymi.

**Unsupervised learning** — uczenie nienadzorowane (bez etykiet).

## V

**Validation set** — dane do sprawdzania modelu w trakcie treningu.

**Vector** — uporządkowany ciąg liczb.

**VRAM** — pamięć GPU. Treningi LLM wymagają jej dużo (setki GB).

## W

**Weight** — waga w sieci neuronowej. To te liczby, których model się uczy.

## Z

**Zero-shot learning** — model rozwiązuje zadanie bez przykładów (tylko opis).

---

➡️ [Wróć do README](../README.md)
