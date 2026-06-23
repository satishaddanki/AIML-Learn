# test_ollama.py

from langchain_ollama import OllamaLLM

llm = OllamaLLM(
    model="qwen2.5-coder:7b",
    base_url="http://localhost:11434"
)

response = llm.invoke("Say hello in one sentence.")

print(response)