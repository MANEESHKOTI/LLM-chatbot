import requests
import json
import os

# Define Constants as per the bible
OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"

def query_ollama(prompt):
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False # We want the full response at once
    }
    try:
        response = requests.post(OLLAMA_ENDPOINT, json=payload)
        response.raise_for_status() # Raise an exception for bad status codes
        # The actual response text is in the 'response' key of the JSON
        return json.loads(response.text).get("response", "").strip()
    except requests.exceptions.RequestException as e:
        print(f"Error querying Ollama: {e}")
        return "Error: Could not get a response from the model."

def load_template(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return f.read()

def main():
    # 1. Load the zero-shot and one-shot templates from their files
    try:
        zero_shot_template = load_template("prompts/zero_shot_template.txt")
        one_shot_template = load_template("prompts/one_shot_template.txt")
    except FileNotFoundError as e:
        print(f"Error loading templates: {e}. Make sure you are in the root 'ecommerce-chatbot' directory.")
        return

    # 2. Create a list of 20 adapted e-commerce queries
    queries = [
        "How do I track the shipping status of my recent order?",
        "My discount code is not working at checkout.",
        "I received the wrong item in my package. How do I exchange it?",
        "Can I change the shipping address for an order I just placed?",
        "What payment methods do you accept?",
        "My credit card keeps getting declined, but I know I have sufficient funds.",
        "How long does standard shipping usually take to arrive?",
        "I forgot my account password and cannot log in to check my order history.",
        "Is the 'Blue Denim Jacket' going to be restocked in size Medium soon?",
        "Do you offer international shipping to Canada?",
        "I want to cancel my subscription to your monthly premium box.",
        "Where can I find the sizing chart for your running shoes?",
        "The item I received is damaged. How do I get a refund?",
        "Can I apply two different promo codes to the same order?",
        "How do I delete my account and remove my saved payment information?",
        "I didn't receive an order confirmation email, did my order go through?",
        "Do you price match if an item goes on sale after I bought it?",
        "Are your cosmetic products cruelty-free and vegan?",
        "How can I contact a human representative on the phone?",
        "My gift card balance says zero, but I haven't used it yet."
    ]

    # 3. Open eval/results.md in write mode
    os.makedirs("eval", exist_ok=True)
    with open("eval/results.md", "w", encoding='utf-8') as f:
        # Write the required Markdown table header
        f.write("# Evaluation Results\n\n")
        f.write("| Query # | Customer Query | Prompting Method | Response | Relevance (1-5) | Coherence (1-5) | Helpfulness (1-5) |\n")
        f.write("|---|---|---|---|---|---|---|\n")

        # 4. Loop through each query
        for i, query in enumerate(queries, start=1):
            print(f"Processing Query {i}/20: {query}")
            
            # Format the zero-shot prompt and call query_ollama()
            zero_shot_prompt = zero_shot_template.replace("{query}", query)
            zero_shot_response = query_ollama(zero_shot_prompt)
            # Remove linebreaks so the markdown table doesn't break
            zero_shot_response_clean = zero_shot_response.replace('\n', ' ').replace('\r', '')
            f.write(f"| {i} | {query} | Zero-Shot | {zero_shot_response_clean} | | | |\n")

            # Format the one-shot prompt and call query_ollama()
            one_shot_prompt = one_shot_template.replace("{query}", query)
            one_shot_response = query_ollama(one_shot_prompt)
            # Remove linebreaks so the markdown table doesn't break
            one_shot_response_clean = one_shot_response.replace('\n', ' ').replace('\r', '')
            f.write(f"| {i} | {query} | One-Shot | {one_shot_response_clean} | | | |\n")
            
    print("\nSuccess! All 20 queries processed. Check eval/results.md to manually score the responses.")

if __name__ == "__main__":
    main()