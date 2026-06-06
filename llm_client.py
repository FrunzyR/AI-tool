import os
import ollama


MODEL_NAME = "llama3.1"

client = ollama.Client(
    host=os.getenv("OLLAMA_HOST", "http://localhost:11434")
)


def ask_model(prompt: str) -> str:
    response = client.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"].strip()