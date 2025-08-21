# FAQ Chatbot Agent

This project is a CLI Based **simple chatbot agent** built with the **OpenAI Agent SDK** and **Google Gemini API**.I have built in while loop so i can ask many question in one run with role indicator of my question and bot answer.

The agent is designed to answer a set of predefined FAQ-style questions such as:

- "What is your name?"
- "What can you do?"
- "Who made you?"
- "How do you work?"
- "What services you offer?"
- "Goodbye"

---

## 🚀 Setup Instructions

1. **Clone the repository** (or copy the Python file into your project folder).

2. **Install dependencies:**
   ```bash
   pip install openai-agents python-dotenv

Create a .env file in your project directory:
***
GEMINI_API_KEY=your_api_key_here***


You can obtain your API key from Google AI Studio
.

2. **Run the chatbot:**
   ```bash
   uv run main.py

## 📝 Example Interaction (Tested with 5 Questions)

Below is a test run of the chatbot

Q1
You: what is your name
Bot: I am a large language model, trained by Google.

Q2
You: what can you do
Bot: I can answer questions on a variety of topics, provide summaries, generate creative content like poems or stories, translate languages, and much more. I am still under development, but I'll try my best to fulfill your requests. How can I help you today?

Q3
You: what made you
Bot: I am a large language model, trained by Google.

Q4
You: how do you work
Bot: Thanks for asking! I'm a large language model, trained by Google. Essentially, I've been fed a massive amount of text data, and I've learned to identify patterns and relationships within that data.

Here's a simplified breakdown of how I work:

* **Training:** Google used a huge dataset of text and code to train me. During this process, I learned to predict the next word in a sequence, understand grammar, and even recognize different topics and styles of writing.
* **Understanding Your Input:** When you ask me a question or give me a prompt, I analyze the text to understand what you're asking.
* **Generating a Response:** Based on my training and understanding of your input, I generate a response that I think is helpful and relevant.

It's important to remember that I don't "think" or "understand" in the same way that humans do. I'm essentially a very sophisticated pattern-matching machine.

Q5.
You: what services you offer
Bot: I can provide information, answer questions, generate different creative text formats (like poems, code, scripts, musical pieces, email, letters, etc.) and try my best to fulfill your requirements.

QUITING
You: quit
Bot: Goodbye!