import ast
import operator


# ==========================================
# SAFE CALCULATOR TOOL
# ==========================================

OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod
}


def calculate(expression):
    """Safely evaluate basic mathematical expressions."""

    try:

        tree = ast.parse(expression, mode="eval")

        def evaluate(node):

            if isinstance(node, ast.Expression):
                return evaluate(node.body)

            if isinstance(node, ast.Constant):

                if type(node.value) in (int, float):
                    return node.value

                raise ValueError("Only numbers are allowed.")

            if isinstance(node, ast.BinOp):

                operation = OPERATORS.get(type(node.op))

                if operation is None:
                    raise ValueError("Unsupported operator.")

                left = evaluate(node.left)
                right = evaluate(node.right)

                if isinstance(node.op, ast.Pow) and abs(right) > 10:
                    raise ValueError("Exponent is too large.")

                return operation(left, right)

            if isinstance(node, ast.UnaryOp):

                if isinstance(node.op, ast.USub):
                    return -evaluate(node.operand)

                if isinstance(node.op, ast.UAdd):
                    return evaluate(node.operand)

            raise ValueError("Invalid mathematical expression.")

        result = evaluate(tree)

        return str(result)

    except ZeroDivisionError:
        return "Cannot divide by zero."

    except Exception:
        return "Invalid calculation. Please enter a valid expression."


# ==========================================
# TEXT SUMMARIZATION TOOL
# ==========================================

def summarize_text(text, max_words=100):
    """Create a simple text summary."""

    words = text.split()

    if len(words) <= max_words:
        return text

    summary = " ".join(words[:max_words])

    return summary + "..."


# ==========================================
# TEXT ANALYSIS TOOL
# ==========================================

def analyze_text(text):
    """Analyze basic text information."""

    words = text.split()

    sentences = [
        sentence.strip()
        for sentence in text.split(".")
        if sentence.strip()
    ]

    return {
        "word_count": len(words),
        "character_count": len(text),
        "sentence_count": len(sentences)
    }


# ==========================================
# AVAILABLE TOOL DESCRIPTIONS
# ==========================================

def get_available_tools():

    return """
    Available tools:

    1. Calculator:
       Performs mathematical calculations.

    2. Text Summarizer:
       Creates a short summary of text.

    3. Text Analyzer:
       Counts words, characters and sentences.
    """