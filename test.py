# blog_generator.py
from openai import OpenAI
from dotenv import load_dotenv
import os

# last inn miljøvariabler
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_blog(topic: str, words: int = 150):
    r = client.responses.create(
        model="gpt-4o-mini",
        input=f"Write one cohesive blog paragraph (~{words} words) about: {topic}",
        temperature=0.5,
        max_output_tokens=400,
    )
    return r.output_text.strip()

if __name__ == "__main__":
    while True:
        topic = input("Enter a topic (blank to quit): ").strip()
        if not topic:
            break
        print("\n" + generate_blog(topic) + "\n")
