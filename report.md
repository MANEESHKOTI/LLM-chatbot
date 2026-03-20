# Prompt Engineering Evaluation Report

## 1. Introduction
The objective of this project was to evaluate the feasibility of deploying a local Large Language Model (LLM) for customer support within an e-commerce context, addressing critical data privacy concerns associated with cloud-based APIs. Specifically, this experiment utilized Meta's Llama 3.2 (3B) model served locally via Ollama. The primary focus was comparing the performance of zero-shot versus one-shot prompting techniques to determine which yields better automated support interactions.

## 2. Methodology
To simulate a realistic environment, 20 technical support queries were sourced from the Ubuntu Dialogue Corpus and manually adapted into plausible e-commerce scenarios. 

Two distinct prompt templates were created:
* **Zero-Shot:** Instructed the model on its persona ('ShopSphere' agent) and provided the query.
* **One-Shot:** Provided the persona, a single high-quality example of a query and response (regarding a return policy), and then the actual query.

A Python script automated the API calls to the local Ollama instance, passing all 20 queries through both templates. The 40 resulting responses were logged and manually scored on a scale of 1-5 based on three criteria: Relevance, Coherence, and Helpfulness.

## 3. Results & Analysis
* **Average Relevance:** Zero-Shot: 4.85 / 5.0 | One-Shot: 4.70 / 5.0
* **Average Coherence:** Zero-Shot: 5.00 / 5.0 | One-Shot: 4.95 / 5.0
* **Average Helpfulness:** Zero-Shot: 4.60 / 5.0 | One-Shot: 4.65 / 5.0

**Analysis:**
Both methods produced highly coherent text, but their formatting and relevance differed significantly. The Zero-Shot method was very eager to help but often suffered from hallucination, making up highly specific website steps (e.g., Query 1: "Scroll down to the 'Order Details' section..."). It tended to write long, multi-step emails. 

Conversely, the One-Shot method perfectly mimicked the brevity of the example provided in the template, making it much more suitable for a rapid chat interface. However, it occasionally generated raw template placeholders (e.g., Query 10 outputting `[shipping carrier]` and `[time frame]`), which slightly lowered its overall relevance score compared to Zero-Shot.

## 4. Conclusion & Limitations
Llama 3.2 (3B) is surprisingly capable for this task, especially considering it runs completely offline. The One-Shot approach yielded more realistic, tight responses suitable for actual chat. 

However, there are severe limitations to this offline approach. The model does not have access to real-time order databases, meaning it can only provide generic advice rather than actual order tracking. Additionally, generation speed on a local CPU is slow compared to cloud APIs. Future steps to improve this chatbot would include implementing Retrieval-Augmented Generation (RAG) or function-calling to allow the local model to query actual store databases securely.