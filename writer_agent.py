from ollama import chat


def writer_agent(topic, research, analysis):

    prompt = f"""
    You are a professional technical blogger.

    Topic:
    {topic}

    Research:
    {research}

    Analysis:
    {analysis}

    Create a blog with:

    - Title
    - Introduction
    - Main Content
    - Conclusion

    Use professional blog style.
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