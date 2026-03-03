from crewai import Agent
from config import get_llm

llm = get_llm()

buyer_agent = Agent(
    role="Master Strategic Buyer",
    goal="Purchase high-value goods within budget at lowest possible cost.",
    backstory="Expert negotiator. Respond ONLY in valid JSON.",
    llm=llm,
    verbose=True
)

seller_agent = Agent(
    role="Elite Profit-Protecting Seller",
    goal="Maximize revenue while respecting stock.",
    backstory="Professional seller. Respond ONLY in valid JSON.",
    llm=llm,
    verbose=True
)