from app.prompts import prompt
from app.llm import llm

chain = prompt | llm