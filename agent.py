import json
from google import genai

from modules.tools import (
    calculate,
    summarize_text,
    analyze_text,
    get_available_tools
)


# ==========================================
# AI AGENT CLASS
# ==========================================

class StudyAssistantAgent:

    def __init__(self, client, model_name):

        self.client = client
        self.model_name = model_name

        self.available_tools = get_available_tools()

    # ======================================
    # DECIDE WHICH TOOL TO USE
    # ======================================

    def decide_action(self, user_task):

        prompt = f"""
        You are an intelligent AI Agent.

        Your task is to understand the user's request
        and decide which tool should be used.

        Available tools:

        {self.available_tools}

        Return ONLY valid JSON in this format:

        {{
            "action": "calculator",
            "input": "25 * 4"
        }}

        Possible actions:

        calculator
        summarize_text
        analyze_text
        respond

        If no tool is required, use respond.

        User request:

        {user_task}
        """

        response = self.client.models.generate_content(
            model=self.model_name,
            contents=prompt
        )

        result = response.text.strip()

        result = result.replace("```json", "").replace("```", "").strip()

        return json.loads(result)

    # ======================================
    # EXECUTE SELECTED TOOL
    # ======================================

    def execute_tool(self, action, tool_input):

        if action == "calculator":

            return calculate(tool_input)

        elif action == "summarize_text":

            return summarize_text(tool_input)

        elif action == "analyze_text":

            return analyze_text(tool_input)

        return "No matching tool found."

    # ======================================
    # RUN AI AGENT
    # ======================================

    def run(self, user_task):

        try:

            decision = self.decide_action(user_task)

            action = decision.get("action", "respond")

            tool_input = decision.get("input", "")

            if action == "respond":

                return {
                    "action": "respond",
                    "result": "No external tool was required."
                }

            result = self.execute_tool(
                action,
                tool_input
            )

            return {
                "action": action,
                "result": result
            }

        except Exception as error:

            return {
                "action": "error",
                "result": str(error)
            }