
from dotenv import load_dotenv
from agents import Runner,Agent, AsyncOpenAI,OpenAIChatCompletionsModel,RunConfig
import os
import sys

load_dotenv()
gemini_api_key = os.getenv("GEMINI_API_KEY")



if not gemini_api_key:
    raise ValueError("GEMINI_API_KEY is not set. Please ensure it is defined in your .env file.")

#Reference: https://ai.google.dev/gemini-api/docs/openai
external_client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

model = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",
    openai_client=external_client
)

config = RunConfig(
    model=model,
    model_provider=external_client,
    tracing_disabled=True
)


agent = Agent(
    name="FAQ Bot",
    instructions="You are a helpful FAQ bot. Answer only predefined FAQ-type questions such as 'What is your name?', 'What can you do?', 'Who made you?', 'How do you work?', 'what services you offer' 'Goodbye'."
)

print("Welcome to the FAQ bot! Ask your questions (type 'quit' to exit).")
while True:
    user_input = input("You: ").strip()
    if user_input.lower() in ["quit", "exit"]:
        print("Bot: Goodbye!")
        break

    res = Runner.run_sync(
        agent,
        input=user_input,
        run_config=config,
    )

    print("Bot:", res.final_output)
print(res)

sys.exit()
