import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

# Try the 'latest' alias which is most stable across API updates
try:
    llm = ChatGoogleGenerativeAI(model="gemini-flash-latest")
    response = llm.invoke("Say hello in a friendly way.")
    print(response.content)
except Exception as e:
    print(f"Error: {e}")
    print("\n--- Available models for your key ---")
    import google.generativeai as genai
    genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(m.name)