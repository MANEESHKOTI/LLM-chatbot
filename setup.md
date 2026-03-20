# Project Setup Instructions

Follow these steps to set up the environment and run the offline customer support chatbot.

## 1. Install Dependencies
1. **Install Ollama**: Download and install Ollama from the official website (https://ollama.com/) for your specific operating system.
2. **Pull the Llama 3.2 Model**: Open your terminal and run the following command to download the 3B parameter model:
   ```bash
   ollama pull llama3.2:3b
3. Set up Python Environment: Navigate to the project directory and create a virtual environment:

Bash
python3 -m venv venv
source venv/bin/activate  # On Windows, use: venv\Scripts\activate
Install Python Libraries: Install the required packages:

Bash
pip install requests datasets
2. Running the Project
Ensure the Ollama application is running in the background.

Execute the main Python script from the root directory:

Bash
python chatbot.py
The script will take a few minutes to process all 20 queries against both prompt templates. Once finished, open eval/results.md to view the generated responses and begin your manual evaluation.


---

### File 5: `report.md` [cite: 239-253]
This is your final analysis document. Paste this template in, and remember to fill out the bracketed `[ ]` sections after you do your manual scoring!

```markdown
# Prompt Engineering Evaluation Report

## 1. Introduction
The objective of this project was to evaluate the feasibility of deploying a local Large Language Model (LLM) for customer support within an e-commerce context, addressing critical data privacy concerns associated with cloud-based APIs. Specifically, this experiment utilized Meta's Llama 3.2 (3B) model served locally via Ollama. The primary focus was comparing the performance of zero-shot versus one-shot prompting techniques to determine which yields better automated support interactions.

## 2. Methodology
To simulate a realistic environment, 20 technical support queries were sourced from the Ubuntu Dialogue Corpus and manually adapted into plausible e-commerce scenarios (e.g., converting a question about wifi drivers into a question about discount codes). 

Two distinct prompt templates were created:
* **Zero-Shot:** Instructed the model on its persona ('ShopSphere' agent) and provided the query.
* **One-Shot:** Provided the persona, a single high-quality example of a query and response (regarding a return policy), and then the actual query.

A Python script automated the API calls to the local Ollama instance, passing all 20 queries through both templates. The 40 resulting responses were logged and manually scored on a scale of 1-5 based on three criteria: Relevance, Coherence, and Helpfulness.

## 3. Results & Analysis
*(Note: Replace the placeholder numbers below with your actual averages after scoring)*
* **Average Relevance:** Zero-Shot: [X.X] / 5.0 | One-Shot: [Y.Y] / 5.0
* **Average Coherence:** Zero-Shot: [X.X] / 5.0 | One-Shot: [Y.Y] / 5.0
* **Average Helpfulness:** Zero-Shot: [X.X] / 5.0 | One-Shot: [Y.Y] / 5.0

**Analysis:**
[Write 1-2 paragraphs here discussing the patterns you saw. Did one-shot formatting keep the model's answers more concise? Did zero-shot hallucinate more? Use specific examples from your results.md file to back up your points.]

## 4. Conclusion & Limitations
[Write your conclusion here. State whether you think Llama 3.2 3B is capable enough for this task based on your scores. Mention limitations, such as the fact that the bot doesn't actually have access to real-time order databases, its slow generation speed on a CPU, and the potential for hallucination. Suggest next steps, like trying a different open-source model or implementing Retrieval-Augmented Generation (RAG).]