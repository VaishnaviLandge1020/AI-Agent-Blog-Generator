from ollama import chat


def research_agent(topic):

    prompt = f"""
    You are a Technical Research Specialist.

    Research the topic:

    {topic}

    Provide:

    1. Key Concepts
    2. Best Practices
    3. Common Challenges
    4. Important Facts

    Keep it structured.
    """

    response = chat(
        model="llama3.2:1b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]