# Offline E-Commerce Customer Support Chatbot

## Overview
This project demonstrates the deployment of a functional, offline customer support chatbot for a fictional e-commerce store, 'ShopSphere'. By utilizing Ollama and Meta's Llama 3.2 (3B) language model locally, this architecture ensures zero customer data leaves the host network, mitigating privacy risks associated with cloud-based LLM APIs (like OpenAI) and eliminating API costs.

## Methodology
The core of this project focuses on prompt engineering and model evaluation. 
1.  **Data Sourcing:** 20 technical queries from the Ubuntu Dialogue Corpus were manually adapted into realistic e-commerce inquiries.
2.  **Prompt Engineering:** The model was tested using two distinct prompting strategies:
    * *Zero-Shot:* System instructions without examples.
    * *One-Shot:* System instructions accompanied by a single, optimal query-response example to guide tone and format.
3.  **Local Inference:** A Python script orchestrates HTTP POST requests to the local Ollama API (`http://localhost:11434/api/generate`), processes the 20 queries through both templates, and logs the 40 responses.
4.  **Evaluation:** Responses were manually evaluated and scored (1-5) based on Relevance, Coherence, and Helpfulness.

## Key Findings
* [Insert a bullet point summarizing which prompt method worked better]
* [Insert a bullet point summarizing the model's coherence and speed]
* [Insert a bullet point noting a primary limitation, like lack of database access]

*For a detailed breakdown of the evaluation and scores, please refer to `report.md` and `eval/results.md`.*

## Project Structure
* `chatbot.py`: Main execution script.
* `prompts/`: Contains the `zero_shot_template.txt` and `one_shot_template.txt` files.
* `eval/`: Contains the generated outputs and manual scoring table (`results.md`).
* `setup.md`: Instructions for installing dependencies and running the project locally.
* `report.md`: Deep-dive analysis of the prompting experiment.