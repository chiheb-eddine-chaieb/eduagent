from transformers import pipeline

generator = pipeline(
    "text-generation",
    model="TinyLlama/TinyLlama-1.1B-Chat-v1.0"
)
def ask_llm(prompt):

    response = generator(
        prompt,
        max_length=100
    )

    return response[0]["generated_text"]