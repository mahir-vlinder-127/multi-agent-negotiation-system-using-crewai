# 🧠 Multi-Agent Negotiation System (CrewAI + Groq)

A round-based autonomous negotiation simulation built using **CrewAI**, where two AI agents (Buyer and Seller) strategically negotiate product prices under real-world constraints like budget limits and inventory availability.

This project demonstrates practical implementation of **agent-to-agent communication, structured outputs, state management, and orchestration logic**.

---

## 🚀 Overview

The system simulates a marketplace where:

- 🛒 A **Buyer Agent** tries to maximize value within a fixed budget.
- 🏪 A **Seller Agent** tries to maximize profit while managing inventory.
- 🔁 A **Negotiation Engine** coordinates multi-round interaction.
- 📦 Structured JSON ensures reliable agent communication.

The negotiation continues until:
- A deal is accepted
- Budget is exhausted
- Maximum rounds are reached

---

## 🏗️ Architecture

```
User
  │
  ▼
Negotiation Engine (Python Controller)
  │
  ├── Buyer Agent (CrewAI)
  │
  └── Seller Agent (CrewAI)
         │
         ▼
   Structured JSON Exchange
         │
         ▼
Final Agreement / Termination
```

### Core Components

| Component | Responsibility |
|------------|----------------|
| Buyer Agent | Generates strategic offers under budget constraints |
| Seller Agent | Evaluates offers and responds with counteroffers |
| Negotiation Engine | Controls rounds, validates constraints, updates state |
| LLM (Groq) | Provides reasoning and negotiation intelligence |

---

## 🛠️ Tech Stack

- Python 3.11+
- CrewAI
- LiteLLM
- Groq API (Llama 3.3 70B)
- Pydantic
- JSON structured outputs

---

## ⚙️ Installation

### 1️⃣ Clone Repository

```bash
git clone git@github.com:mahir-vlinder-127/multi-agent-negotiation-system-using-crewai.git
cd simulate-negotiation
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Set Environment Variables

Create a `.env` file:

```
GROQ_API_KEY=your_api_key_here
```

---

## ▶️ Running the Simulation

```bash
python main.py
```

You will see:

- Round-by-round negotiation logs
- Structured JSON from Buyer & Seller
- Final deal outcome

---

## 🧠 How CrewAI Is Used

Each agent is defined with:

- Role
- Goal
- Backstory
- Structured task
- Strict JSON output format

CrewAI manages:

- Prompt construction
- LLM invocation
- Agent execution flow
- Response wrapping (CrewOutput)

The negotiation engine extracts:

```python
buyer_output.raw
```

to parse structured JSON safely.

---

## 📦 Example Output

```json
{
  "message": "Looking to purchase high-value goods within budget.",
  "offers": [
    {
      "item_name": "Refrigerator",
      "quantity": 2,
      "offered_price_per_unit": 1100
    }
  ],
  "accept": false
}
```

---

## 🔐 Business Constraints Enforced

The backend validates:

- Budget limits
- Inventory stock
- Max per customer limits
- Valid JSON structure

This ensures deterministic behavior even if the LLM makes mistakes.

---

## 🔄 Negotiation Flow

1. Buyer proposes offer
2. Seller evaluates
3. Engine validates constraints
4. State updates
5. Loop continues

---