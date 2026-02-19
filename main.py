import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.prebuilt import create_react_agent
from tools import weather_tool, event_tool, budget_tool

# 1. Load Environment Variables
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("GOOGLE_API_KEY not found in .env file!")

# 2. Initialize Gemini Model
# I used gemini-2.5-flash.
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash", 
    temperature=0,
    google_api_key=api_key
)

# 3. Define Tools
tools = [weather_tool, event_tool, budget_tool]


agent_executor = create_react_agent(llm, tools)


print("✨ Gemini Agentic Planner (2026 Edition) is online! ✨")
print("I can check weather, find events, and calculate your budget.")
print("Type 'exit' to quit.\n")

while True:
    user_input = input("You: ")
    
    if user_input.lower() in ["exit", "quit"]:
        print("Goodbye!")
        break
    
    try:
        inputs = {"messages": [("user", user_input)]}
        result = agent_executor.invoke(inputs)
        
        
        final_answer = result["messages"][-1].content
        
        print("\n===== Agent Output =====\n")
        print(final_answer[0])
        print("\n------------------------\n")
        
    except Exception as e:
        print(f"\n Error: {e}")
        print("Tip: Ensure your tools return strings, not Python objects.\n")