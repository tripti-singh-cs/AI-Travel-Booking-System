# ✈️ AI Travel Booking System

An AI-powered travel planning system built using **LangGraph, LangChain, Groq, Tavily, and PostgreSQL**.

It uses multiple AI agents to search flights and hotels, create an itinerary, and generate a final travel response.

## 🚀 Features

* ✈️ Flight search using Flight Agent
* 🏨 Hotel search using Tavily
* 🗓️ AI-generated travel itinerary
* 🤖 Multi-agent workflow with LangGraph
* 💾 Persistent conversation memory with PostgreSQL
* ⚡ Fast LLM responses using Groq

## 🏗️ Workflow

```text
User
 ↓
Flight Agent
 ↓
Hotel Agent
 ↓
Itinerary Agent
 ↓
Final Response Agent
 ↓
Final Travel Plan
```

## 🛠️ Tech Stack

* Python
* LangGraph
* LangChain
* Groq
* Tavily
* PostgreSQL
* Psycopg

## 📁 Project Structure

```text
ai-travel-booking-system/
│
├── tools/
│   ├── tavily_tool.py
│   └── flight_tool.py
│
├── main.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## ⚙️ Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-travel-booking-system.git
cd ai-travel-booking-system
```

### 2. Create virtual environment

```bash
uv venv
```

Activate it:

```bash
# Windows
.venv\Scripts\activate

# Git Bash
source .venv/Scripts/activate
```

### 3. Install dependencies

```bash
uv pip install -r requirements.txt
```

### 4. Add environment variables

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
AVIATIONSTACK_API_KEY= your_aviationstack_api_key
TAVILY_API_KEY=your_tavily_api_key
DATABASE_URL=your_postgresql_url
```

### 5. Run

```bash
python app.py
```

## 💡 Example

```text
Enter travel request:

Plan a 5-day trip from Delhi to Goa with flights and hotels.
```

The system searches for travel information and generates a personalized itinerary.

## 🔮 Future Improvements

* Real-time hotel booking
* Flight booking
* Weather Agent
* Budget Planner Agent
* Streamlit UI
* User authentication

## 👩‍💻 Author

**Tripti Singh**