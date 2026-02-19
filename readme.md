# 🌍 Gemini 2.5 Agentic Event Planner

An intelligent, autonomous event planning assistant built with **Google Gemini 2.5 Flash** and **LangChain**. This agent uses the **ReAct (Reasoning + Acting)** pattern to process real-world data, call custom Python tools, and help users plan trips with real-time weather and budget constraints.

## ✨ Features

- **Intelligent Reasoning**: Powered by Gemini 2.5 Flash to handle complex, multi-step planning.
- **Dynamic Weather Integration**: Fetches real-time forecasts for any city.
- **Event Discovery**: Scans local activities based on user-defined interests (Music, Food, Family).
- **Smart Budgeting**: Automatically calculates total event costs and compares them against daily limits.
- **Modern Agent Architecture**: Built using the 2026 consolidated `create_react_agent` standard.

---

## 🛠️ Tech Stack

- **LLM**: Google Gemini 2.5 Flash
- **Framework**: LangChain v0.3+ & LangGraph
- **Language**: Python 3.12+
- **APIs**: OpenWeatherMap, Eventbrite (Mocked)

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone [https://github.com/your-username/gemini-event-planner.git](https://github.com/your-username/gemini-event-planner.git)
cd gemini-event-planner
```

## Configure Environment Variables

Create a `.env` file in the project root and add your API keys:

```env
GOOGLE_API_KEY=your_gemini_api_key
WEATHER_API_KEY=your_openweathermap_key
```

## Run the Agent

```bash
python main.py
```

## 📝 Example Query

**User:**  
"I'm visiting Islamabad on February 21, 2026. What's the weather like, and can you find a low-cost family activity for me?"

**Agent Workflow:**

**Thought:** I need to check the weather for Islamabad on 2026-02-21 first.

**Action:** `weather_tool(city="Islamabad", date_str="2026-02-21")`

**Observation:** "Clear sky, 19°C."

**Thought:** The weather is good. Now I'll find family-friendly events.

**Action:** `event_tool(city="Islamabad", preferences="family")`

**Final Answer:** Provides a curated plan including the weather forecast and the "Family Park Day" event.

## 📂 Project Structure

- **main.py**: The entry point that initializes the Gemini LLM and the Agent Executor.
- **tools.py**: Contains custom-built Python tools (Weather, Events, Budget).
- **requirements.txt**: List of necessary Python packages.
- **.env.example**: A template for required environment variables.

---
