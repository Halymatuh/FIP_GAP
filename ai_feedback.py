import os
from openai import OpenAI


def generate_feedback(gpa, grade):

    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        return "OpenAI API key is not configured."

    try:
        client = OpenAI(api_key=api_key)

        response = client.responses.create(
            model="gpt-5.5",
            instructions=(
                "You are an academic study advisor. "
                "Give one practical study suggestion in 20 words or fewer."
            ),
            input=f"Student GPA: {gpa}/5.0, Grade: {grade}"
        )

        feedback = response.output_text.strip()

        words = feedback.split()

        if len(words) > 20:
            feedback = " ".join(words[:20])

        return feedback

    except Exception as error:
        print(f"\nOpenAI API Error: {error}")
        return "Unable to generate AI feedback."