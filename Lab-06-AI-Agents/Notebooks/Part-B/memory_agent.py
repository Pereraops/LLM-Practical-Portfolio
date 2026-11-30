
# 1. IMPORT REQUIRED LIBRARIES

import sqlite3
import ast
import operator
import subprocess
import time
import json
import uuid

import pyautogui
import pygetwindow as gw

from datetime import datetime
from pathlib import Path

from langchain_ollama import ChatOllama
from langchain.tools import tool
from langchain_core.messages import (
    ToolMessage,
    SystemMessage,
    AIMessage
)


# 2. INITIALIZE SQLITE DATABASE

# Set the database path in the current project folder
DB_PATH = Path(__file__).with_name("memory.db")


def initialize_database():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Create memories table if it does not already exist
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS memories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            information TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()

    print("SQLite database initialized successfully!")


# Initialize the database
initialize_database()


# 3. CREATE MEMORY STORAGE TOOL

@tool
def save_memory(information: str) -> str:
    """Save useful user information into SQLite memory without duplicates."""

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Check whether this information already exists
    cursor.execute(
        """
        SELECT id FROM memories
        WHERE LOWER(TRIM(information)) = LOWER(TRIM(?))
        """,
        (information,)
    )

    existing_record = cursor.fetchone()

    # Prevent duplicate information from being stored
    if existing_record:
        conn.close()
        return f"Information already exists in memory: {information}"

    # Save new information with its creation date and time
    cursor.execute(
        """
        INSERT INTO memories (information, created_at)
        VALUES (?, ?)
        """,
        (information, datetime.now().isoformat())
    )

    conn.commit()
    conn.close()

    return f"Memory saved successfully: {information}"


# 4. CREATE MEMORY SEARCH TOOL

@tool
def search_memory(query: str) -> str:
    """Search stored user information using relevant keywords."""

    import re

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Define common words to ignore during searching
    stop_words = {
        "what", "is", "my", "the", "a", "an",
        "do", "i", "for", "how", "much", "many",
        "calculate", "please", "me", "tell", "about",
        "can", "you", "months", "month",
        "12", "year", "years", "using", "exact",
        "amount", "stored", "memory", "retrieve",
        "from", "in", "of"
    }

    # Extract meaningful words and ignore numbers
    words = re.findall(r"[a-zA-Z]+", query.lower())

    keywords = [
        word for word in words
        if word not in stop_words and len(word) > 1
    ]

    if not keywords:
        conn.close()
        return "No useful search keywords provided."

    # Build a search condition for all meaningful keywords
    conditions = " AND ".join(
        ["LOWER(information) LIKE ?" for _ in keywords]
    )

    sql = f"""
        SELECT DISTINCT information
        FROM memories
        WHERE {conditions}
        ORDER BY id DESC
        LIMIT 20
    """

    parameters = [f"%{word}%" for word in keywords]

    # Execute the memory search
    cursor.execute(sql, parameters)
    results = cursor.fetchall()

    conn.close()

    # Return matching memories
    if results:
        return "\n".join(row[0] for row in results)

    return "No matching memories found."


# 5. CREATE SAFE MATHEMATICAL CALCULATION FUNCTION

def safe_calculate(expression: str):
    """Evaluate basic mathematical expressions safely."""

    # Define the mathematical operators allowed
    allowed_operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.FloorDiv: operator.floordiv,
        ast.Mod: operator.mod,
        ast.Pow: operator.pow
    }

    def evaluate(node):

        # Evaluate the complete mathematical expression
        if isinstance(node, ast.Expression):
            return evaluate(node.body)

        # Allow only numeric values
        elif isinstance(node, ast.Constant):

            if isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
                return node.value

            raise ValueError("Only numeric values are allowed.")

        # Evaluate mathematical operations
        elif isinstance(node, ast.BinOp):

            op_type = type(node.op)

            if op_type not in allowed_operators:
                raise ValueError("Unsupported mathematical operator.")

            left = evaluate(node.left)
            right = evaluate(node.right)

            # Prevent excessively large exponents
            if op_type == ast.Pow and abs(right) > 1000:
                raise ValueError("Exponent is too large.")

            return allowed_operators[op_type](left, right)

        # Handle positive and negative numbers
        elif isinstance(node, ast.UnaryOp):

            value = evaluate(node.operand)

            if isinstance(node.op, ast.USub):
                return -value

            elif isinstance(node.op, ast.UAdd):
                return value

            raise ValueError("Unsupported unary operator.")

        raise ValueError("Invalid mathematical expression.")

    # Parse and evaluate the expression
    tree = ast.parse(expression, mode="eval")

    return evaluate(tree)


# 6. CREATE HELPER FUNCTION FOR WINDOWS CALCULATOR

def type_calculator_expression(expression):

    # Remove spaces and convert the power operator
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


# 7. CREATE HELPER FUNCTION TO EXTRACT TEXT-BASED TOOL CALLS

def extract_text_tool_call(content):

    decoder = json.JSONDecoder()

    # Search the response for JSON tool-call information
    for index, char in enumerate(content):

        if char != "{":
            continue

        try:
            parsed, _ = decoder.raw_decode(content[index:])

            if (
                isinstance(parsed, dict)
                and parsed.get("name") in tools_by_name
            ):

                tool_name = parsed["name"]

                tool_args = parsed.get(
                    "parameters",
                    parsed.get("args", {})
                )

                # Create a standard tool-call structure
                return {
                    "name": tool_name,
                    "args": tool_args,
                    "id": str(uuid.uuid4()),
                    "type": "tool_call"
                }

        except json.JSONDecodeError:
            continue

    return None


# 8. CREATE CALCULATOR TOOL

@tool
def calculator(expression: str) -> str:
    """Calculate a mathematical expression and display it in Windows Calculator."""

    try:

        # Calculate the correct result using Python
        result = safe_calculate(expression)

        # Open Windows Calculator
        subprocess.Popen("calc.exe")
        time.sleep(2)

        # Find and activate the Calculator window
        windows = gw.getWindowsWithTitle("Calculator")

        if not windows:
            return "Error: Windows Calculator window not found."

        windows[0].activate()
        time.sleep(1)

        # Clear the previous calculation
        pyautogui.press("esc")
        time.sleep(0.5)

        # Enter the mathematical expression
        type_calculator_expression(expression)

        # Perform the calculation
        pyautogui.press("enter")
        time.sleep(1)

        return str(result)

    except Exception as e:

        return f"Calculator Error: {e}"


# 9. INITIALIZE THE LARGE LANGUAGE MODEL

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


# 10. REGISTER TOOLS WITH THE LLM

tools = [
    calculator,
    save_memory,
    search_memory
]

llm_with_tools = llm.bind_tools(tools)

# Create a dictionary to identify tools by name
tools_by_name = {
    t.name: t for t in tools
}

print("\nMemory Agent tools registered successfully!")

print("Available tools:", list(tools_by_name.keys()))


# 11. DEFINE SYSTEM INSTRUCTIONS

system_prompt = """
You are an AI Memory Assistant with three tools:

1. save_memory:
Use this tool whenever the user shares new personal
information or asks you to remember something.

IMPORTANT: Save the complete information as a meaningful
sentence. Do not save only a name, number, or isolated value.

Example:
User: "My name is Parami. Please remember this."
Save: "My name is Parami."

Required argument: information

2. search_memory:
Use this tool whenever the user asks about previously
stored information.

Required argument: query

3. calculator:
Use this tool whenever the user requests a calculation.

Required argument: expression


IMPORTANT RULES:

- Always use the appropriate tool.
- Never pretend information was saved.
- Never invent stored memories.
- Always search the database before answering questions
  about previously stored personal information.
- Use the exact information returned by the memory tool.


CALCULATION USING STORED MEMORY:

- If a calculation depends on stored information,
  call search_memory FIRST.
- Wait for the memory search result.
- Extract the correct numerical value.
- Then call calculator with the correct expression.
- Do not guess or substitute numerical values.
- If the required information cannot be found,
  ask the user instead of guessing.


TOOL EXECUTION:

- Use the tools sequentially when one depends on another.
- Do not call the calculator before receiving the
  memory search result.
- After receiving tool results, explain the answer naturally.
"""


# 12. IMPLEMENT THE AGENT EXECUTION LOOP

print("\n================================")
print("       MEMORY AI AGENT")
print("================================")

while True:

    # Get input from the user
    user_input = input("\nYou: ").strip()

    # Stop the agent when the user enters exit or quit
    if user_input.lower() in ["exit", "quit"]:
        print("Agent stopped.")
        break

    # Prepare messages with system instructions and user input
    messages = [
        SystemMessage(content=system_prompt),
        ("human", user_input)
    ]

    while True:

        response = llm_with_tools.invoke(messages)

        # First check structured tool calls
        tool_calls = response.tool_calls

        # Fallback for JSON returned as normal text
        if not tool_calls and response.content:

            extracted_call = extract_text_tool_call(
                response.content
            )

            if extracted_call:

                tool_calls = [extracted_call]

                response = AIMessage(
                    content="",
                    tool_calls=tool_calls
                )

        messages.append(response)

        # No tool calls: display the final answer
        if not tool_calls:

            print("\nAgent:", response.content)
            break

        # Execute the tools selected by the LLM
        for tool_call in tool_calls:

            tool_name = tool_call["name"]

            selected_tool = tools_by_name[tool_name]

            tool_args = dict(tool_call["args"])

            print(f"\n[TOOL SELECTED] {tool_name}")
            print("[TOOL ARGUMENTS]", tool_args)

            # Identify the required argument for each tool
            expected_arguments = {
                "save_memory": "information",
                "search_memory": "query",
                "calculator": "expression"
            }

            expected_key = expected_arguments[tool_name]

            # Normalize tool arguments if necessary
            if expected_key not in tool_args:

                if "q" in tool_args:
                    tool_args[expected_key] = tool_args.pop("q")

                elif "input" in tool_args:
                    tool_args[expected_key] = tool_args.pop("input")

                else:
                    raise ValueError(
                        f"Missing argument: {expected_key}"
                    )

            # Execute the selected tool
            tool_result = selected_tool.invoke(tool_args)

            print("[TOOL RESULT]", tool_result)

            # Return the tool result to the LLM
            messages.append(
                ToolMessage(
                    content=str(tool_result),
                    tool_call_id=tool_call["id"]
                )
            )
