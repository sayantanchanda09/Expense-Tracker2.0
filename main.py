from datetime import date
from typing import Literal

from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel

load_dotenv()  # reads the key from .env


class Expense(BaseModel):  # the shape we want back
    amount: float
    category: Literal["Food", "Travel", "Shopping", "Bills", "Other"]
    expense_date: date


client = genai.Client()

text = input("What did you spend? ")

interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input=f"Today is {date.today()}. Extract the expense from: {text}",
    response_format={
        "type": "text",
        "mime_type": "application/json",
        "schema": Expense.model_json_schema(),
    },
)

expense = Expense.model_validate_json(interaction.output_text)

print("Amount:", expense.amount)
print("Category:", expense.category)
print("Date:", expense.expense_date)