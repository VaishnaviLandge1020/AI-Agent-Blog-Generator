from ollama import chat


def analysis_agent(research_data):

    prompt = f"""
    You are a Senior Technical Analyst.

    Analyze the following research:

    {research_data}

    Provide:

    1. Major Insights
    2. Risks
    3. Recommendations
    4. Summary

    Keep the response concise and professional.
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