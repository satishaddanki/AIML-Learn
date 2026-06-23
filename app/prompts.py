from langchain_core.prompts import PromptTemplate

template = """
You are a senior Python developer.

Question:
{question}

Answer:
"""

prompt = PromptTemplate(
    input_variables=["question"],
    template=template
)

print(
    prompt.format(
        question="Explain Python generators"
    )
)