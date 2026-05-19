from dotenv import load_dotenv
from langchain_groq import ChatGroq
import re

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile"
)


# Detect sensitive information
def safety_check(state):
    query = state["query"]

    sensitive_patterns = [
        r"\b\d{10}\b",                 # phone number
        r"\b\d{12}\b",                 # aadhaar-like
        r"password",
        r"credit card",
        r"bank account",
        r"api key",
        r"secret",
        r"otp"
    ]

    for pattern in sensitive_patterns:
        if re.search(pattern, query.lower()):
            return {
                "category": "sensitive"
            }

    return {
        "category": "safe"
    }


# Normal chatbot
def normal_chat(state):
    query = state["query"]

    prompt = f"""
    You are a professional customer support AI.

    Answer naturally and helpfully.

    Customer: {query}
    """

    result = llm.invoke(prompt)

    return {
        "response": result.content
    }


# Human approval node
def human_approval(state):
    print("\n===== HUMAN APPROVAL REQUIRED =====")
    print(f"\nSensitive Query Detected:")
    print(state["query"])

    approval = input("\nApprove response? (yes/no): ")

    if approval.lower() == "yes":
        return {
            "approved": True
        }

    return {
        "approved": False,
        "response": "Request blocked due to sensitive information."
    }