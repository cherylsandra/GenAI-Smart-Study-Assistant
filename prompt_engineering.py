# ==========================================
# PROMPT ENGINEERING MODULE
# ==========================================

def zero_shot_prompt(question):
    """Generate a zero-shot prompt."""

    return f"""
    Answer the following question clearly and accurately.

    Question: {question}

    Provide a simple and understandable explanation.
    """


def few_shot_prompt(question):
    """Generate a few-shot prompt."""

    return f"""
    You are an educational AI assistant.

    Example 1:
    Question: What is AI?
    Answer: AI enables machines to perform tasks that
    normally require human intelligence.

    Example 2:
    Question: What is Python?
    Answer: Python is a programming language used for
    software development, automation and AI.

    Now answer this question:

    Question: {question}
    Answer:
    """


def role_based_prompt(question):
    """Generate a role-based prompt."""

    return f"""
    Act as an experienced university professor.

    Explain the following topic to a second-year
    engineering student.

    Topic: {question}

    Requirements:
    1. Use simple English.
    2. Explain step by step.
    3. Include practical examples.
    4. Highlight important concepts.
    """


def structured_prompt(question):
    """Generate a structured output prompt."""

    return f"""
    Answer the following question using this structure:

    Topic: 
    Definition:
    Key Points:
    Explanation:
    Practical Example:
    Conclusion:

    Question: {question}

    Return the answer using the specified headings.
    """


def summarization_prompt(text):
    """Generate a summarization prompt."""

    return f"""
    Summarize the following content.

    Requirements:
    - Identify the main ideas.
    - Highlight important points.
    - Use simple language.
    - Avoid unnecessary repetition.

    Content:

    {text}
    """


def question_answer_prompt(context, question):
    """Generate a context-based question answering prompt."""

    return f"""
    Answer the question using the provided context.

    Context:
    {context}

    Question:
    {question}

    If the answer is not available in the context,
    clearly mention that.
    """