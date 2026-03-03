import json
from crewai import Task, Crew, Process
from agents import buyer_agent, seller_agent
from models import NegotiationResponse

INVENTORY = {
    "Refrigerator": {"price": 1200, "stock": 5, "max_per_customer": 2},
    "Washing Machine": {"price": 900, "stock": 4, "max_per_customer": 2},
    "Sofa Set": {"price": 1500, "stock": 1},
    "Dining Table": {"price": 800, "stock": 3}
}

class NegotiationEngine:
    def __init__(self, budget=5000):
        self.initial_budget = budget
        self.budget = budget
        self.purchases = {}
        self.rounds = 0
        self.max_rounds = 6

    def run(self):
        conversation_context = ""
        seller_last_response = ""

        while self.rounds < self.max_rounds and self.budget > 0:
            self.rounds += 1
            print(f"\n===== ROUND {self.rounds} =====")

            buyer_task = Task(
                    description=f"""
                Budget Remaining: {self.budget}

                Inventory:
                {json.dumps(INVENTORY, indent=2)}

                Seller last response:
                {seller_last_response}

                You MUST respond in valid JSON only:

                {{
                "message": "short negotiation reasoning",
                "offers": [
                    {{
                    "item_name": "Item Name",
                    "quantity": 1,
                    "offered_price_per_unit": 1000
                    }}
                ],
                "accept": false
                }}
                """,
                expected_output="Valid JSON negotiation proposal from buyer.",
                agent=buyer_agent
            )

            crew = Crew(
                agents=[buyer_agent],
                tasks=[buyer_task],
                process=Process.sequential
            )

            buyer_output = crew.kickoff()
            buyer_json = json.loads(buyer_output.raw)

            seller_task = Task(
                description=f"""
            Buyer Offer:
            {json.dumps(buyer_json, indent=2)}

            Inventory:
            {json.dumps(INVENTORY, indent=2)}

            Respond in VALID JSON format:

            {{
            "message": "counter offer reasoning",
            "offers": [
                {{
                "item_name": "Item Name",
                "quantity": 1,
                "offered_price_per_unit": 1100
                }}
            ],
            "accept": false
            }}
            """,
                expected_output="Valid JSON counter-offer from seller.",
                agent=seller_agent
            )

            crew = Crew(
                agents=[seller_agent],
                tasks=[seller_task],
                process=Process.sequential
            )

            seller_output = crew.kickoff()
            seller_json = json.loads(seller_output.raw)

            seller_last_response = seller_output

            self.process_agreement(seller_json)

            if seller_json["accept"]:
                break

        self.final_report()

    def process_agreement(self, seller_json):
        if not seller_json["accept"]:
            return

        for offer in seller_json["offers"]:
            item = offer["item_name"]
            qty = offer["quantity"]
            price = offer["offered_price_per_unit"]

            total_cost = qty * price

            if (
                item in INVENTORY and
                INVENTORY[item]["stock"] >= qty and
                total_cost <= self.budget
            ):
                INVENTORY[item]["stock"] -= qty
                self.budget -= total_cost
                self.purchases[item] = {
                    "quantity": qty,
                    "price_per_unit": price
                }

    def final_report(self):
        print("\n====== FINAL REPORT ======")
        print("Purchases:", json.dumps(self.purchases, indent=2))
        print("Total Spent:", self.initial_budget - self.budget)
        print("Remaining Budget:", self.budget)

        spent = self.initial_budget - self.budget
        efficiency = (spent / self.initial_budget) * 10
        print("Negotiation Efficiency Score:", round(efficiency, 2), "/10")