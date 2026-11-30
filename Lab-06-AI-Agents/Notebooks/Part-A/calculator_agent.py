
# 1. IMPORT REQUIRED LIBRARIES

import pyautogui
import pygetwindow as gw
import subprocess
import time

from langchain_ollama import ChatOllama
from langchain.tools import tool
from langchain_core.messages import ToolMessage


# 2. INITIALIZE THE LARGE LANGUAGE MODEL

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


# 3. CREATE HELPER FUNCTION TO TYPE CALCULATOR EXPRESSIONS

def type_calculator_expression(expression):

    # Remove spaces and convert power operator
    expression = expression.replace(" ", "")
    expression = expression.replace("**", "^")

    # Type each character using keyboard actions
    for char in expression:

        if char.isdigit() or char == ".":
            pyautogui.write(char)

        elif char == "+":
            pyautogui.press("add")

        elif char == "-":
            pyautogui.press("subtract")

        elif char == "*":
            pyautogui.press("multiply")

        elif char == "/":
            pyautogui.press("divide")

        elif char == "(":
            pyautogui.hotkey("shift", "9")

        elif char == ")":
            pyautogui.hotkey("shift", "0")

        elif char == "^":
            pyautogui.hotkey("shift", "6")

        time.sleep(0.15)


# 4. CREATE CALCULATOR TOOL

@tool
def calculator(expression: str) -> str:
    """Open Windows Calculator and perform mathematical calculations."""

    try:
        # Calculate the result
        result = eval(expression, {"__builtins__": {}}, {})

        # Open Windows Calculator
        subprocess.Popen("calc.exe")
        time.sleep(2)

        # Find and activate the Calculator window
        windows = gw.getWindowsWithTitle("Calculator")

        if windows:
            windows[0].activate()
            time.sleep(1)

        # Clear previous input
        pyautogui.press("esc")
        time.sleep(0.5)

        # Enter the mathematical expression
        type_calculator_expression(expression)

        # Perform the calculation
        pyautogui.press("enter")
        time.sleep(1)

        return str(result)

    except Exception as e:
        return f"Error: {e}"


# 5. REGISTER CALCULATOR TOOL WITH THE LLM

tools = [calculator]

llm_with_tools = llm.bind_tools(tools)

# Display the registered tools
print("Available tools:", [t.name for t in tools])

tools_by_name = {
    tool.name: tool for tool in tools
}


# 6. IMPLEMENT THE AGENT EXECUTION LOOP

print("\n===== CALCULATOR AI AGENT =====")

while True:

    # Get input from the user
    user_input = input("\nYou: ")

    # Stop the agent when the user enters exit or quit
    if user_input.lower() in ["exit", "quit"]:
        print("Agent stopped.")
        break

    messages = [("human", user_input)]

    # Continue processing until the agent provides a final answer
    while True:

        response = llm_with_tools.invoke(messages)

        messages.append(response)

        # Display the final response if no tool is requested
        if not response.tool_calls:
            print("\nAgent:", response.content)
            break

        # Execute the tool selected by the LLM
        for tool_call in response.tool_calls:

            selected_tool = tools_by_name[tool_call["name"]]

            print(f"\n[TOOL SELECTED] {tool_call['name']}")

            tool_result = selected_tool.invoke(tool_call["args"])

            print("[TOOL RESULT]", tool_result)

            # Send the tool result back to the LLM
            messages.append(
                ToolMessage(
                    content=str(tool_result),
                    tool_call_id=tool_call["id"]
                )
            )
