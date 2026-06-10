import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

from langchain_core.messages import HumanMessage

load_dotenv()

llm = ChatGroq(
    model = "llama-3.3-70b-versatile",
    temperature= 0.7
)

class WaterIntakeAgent:

    def __init__(self):
        self.history = []

    def analyse_intake(self, intake_ml):

        prompt = f"""
        You are a hydration assistant. the user has consumed {intake_ml} ml of the water today.
        Provide a hydration status and suggest if they need to drink more water.
        """

        response = llm.invoke([HumanMessage(content = prompt)])

        return response.content
    
if __name__ == "__main__":

    agent = WaterIntakeAgent()
    intake = 1500
    feedback = agent.analyse_intake(intake)

    print(f"Hydration Analysis: {feedback}")