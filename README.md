# AI Assignment 3 – ELIZA vs Modern LLM

## 📌 Overview

This project compares two AI systems:

1. **ELIZA (1966)** – A rule-based chatbot that simulates a Rogerian psychotherapist using pattern matching.
2. **Modern LLM** – A lightweight language model (`distilgpt2`) that generates responses using a neural network.

The goal is to observe and understand the key differences between **past and present AI**.

---

## 📁 Files in This Repository

| File | Description |
|------|-------------|
| `eliza.py` | ELIZA chatbot implementation (modified with custom rules) |
| `llm.py` | Modern language model using Hugging Face's `distilgpt2` |
| `chat_comparison.py` | Script to compare both systems side by side |
| `screenshots/` | Folder containing conversation screenshots for both bots |

---

## 🧠 Key Observations

| Feature | ELIZA | Modern LLM |
|---------|-------|-------------|
| **Approach** | Pattern matching & substitution | Neural language modelling |
| **Understanding** | No real understanding — reflects user input | Generates new text based on learned patterns |
| **Context** | None — each response is independent | Limited short-term context |
| **Response quality** | Repetitive, predictable | More varied, sometimes creative or off-topic |
| **Example response to "I am tired"** | "Why are you tired?" | "Maybe you should rest for a while." |

---

## 🧪 Example Prompts Used

- Hello
- My name is Nasiphi
- I feel stressed
- I am tired
- Because I have exams
- My mother is strict
- I need more sleep
- quit

---

## 🚀 How to Run the Project

1. Install dependencies:
   ```bash
   pip install nltk transformers torch

   python eliza.py
   python llm.py
   python chat_comparison.py
