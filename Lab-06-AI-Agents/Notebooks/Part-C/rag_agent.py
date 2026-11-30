
# 1. IMPORT REQUIRED LIBRARIES

import sys
import sqlite3
import ast
import operator
from pathlib import Path

from langchain_ollama import ChatOllama
from langchain.tools import tool

import subprocess
import time
import pyautogui
import pygetwindow as gw


# 2. CONFIGURE PROJECT PATHS

PART_C_DIR = Path(__file__).resolve().parent
LAB06_DIR = PART_C_DIR.parents[1]
PROJECT_DIR = LAB06_DIR.parent

# Locate the existing Lab 05 RAG implementation
LAB05_SCRIPTS = PROJECT_DIR / "Lab-05-RAG-Pipeline" / "Scripts"

# Locate the existing Part B SQLite database
MEMORY_DB = LAB06_DIR / "Notebooks" / "Part-B" / "memory.db"

# Allow Python to import the existing Lab 05 RAG modules
# without copying or modifying the original implementation
sys.path.insert(0, str(LAB05_SCRIPTS))

# Import the existing Corrective RAG function
from rag_pipeline import ask_university


# 3. CREATE MEMORY SEARCH TOOL

@tool
def search_memory(query: str) -> str:
    """Search previously stored user information in SQLite."""

    import re

    # Connect to the existing SQLite memory database
    conn = sqlite3.connect(MEMORY_DB)
    cursor = conn.cursor()

    stop_words = {
        "what", "is", "my", "the", "a", "an",
        "do", "i", "for", "how", "much", "many",
        "please", "me", "tell", "about", "can",
        "you", "from", "in", "of", "stored",
        "memory", "retrieve", "user", "information"
    }

    # Extract keywords from the user's search query
    words = re.findall(r"[a-zA-Z]+", query.lower())

    # Remove common words so the search focuses on meaningful keywords
    keywords = [
        word for word in words
        if word not in stop_words and len(word) > 1
    ]

    if not keywords:
        # Retrieve recent memories when the query is too general
        # so the agent can identify the relevant information
        cursor.execute("""
            SELECT DISTINCT information
            FROM memories
            ORDER BY id DESC
            LIMIT 20
        """)

    else:
        # Build an SQL query that matches all extracted keywords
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

        # Prepare the search parameters
        parameters = [f"%{word}%" for word in keywords]

        cursor.execute(sql, parameters)

    # Retrieve the matching records and close the database connection
    results = cursor.fetchall()
    conn.close()

    # Return the retrieved memory records
    if results:
        return "\n".join(row[0] for row in results)

    return "No matching memories found."


# 4. CREATE RAG SEARCH TOOL

@tool
def rag_search(question: str) -> str:
    """Search university documents and return an evidence-based answer."""

    try:
        # Reuse the Corrective RAG pipeline developed in Lab 05
        result = ask_university(question)

        # Extract the generated answer and its source information
        answer = result.get("answer", "No answer returned.")
        sources = result.get("sources", [])

        if sources:
            # Include document names and page numbers to identify the evidence
            source_details = "\n".join(
                f"- {source['document']}, Page {source['page']}"
                for source in sources
            )

            return (
                f"Answer:\n{answer}\n\n"
                f"Sources:\n{source_details}"
            )

        return answer

    except Exception as e:
        return f"RAG Search Error: {e}"


# 5. CREATE SAFE CALCULATION FUNCTION

def safe_calculate(expression: str):
    """Evaluate basic mathematical expressions safely."""

    # Define the mathematical operators permitted in calculations
    allowed_operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.FloorDiv: operator.floordiv,
        ast.Mod: operator.mod,
        ast.Pow: operator.pow
    }

    # Evaluate the expression using an allowlist of supported AST nodes
    def evaluate(node):

        if isinstance(node, ast.Expression):
            return evaluate(node.body)

        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
                return node.value

            raise ValueError("Only numeric values are allowed.")

        elif isinstance(node, ast.BinOp):
            op_type = type(node.op)

            if op_type not in allowed_operators:
                raise ValueError("Unsupported mathematical operator.")

            left = evaluate(node.left)
            right = evaluate(node.right)

            # Prevent excessively large exponent calculations
            if op_type == ast.Pow and abs(right) > 1000:
                raise ValueError("Exponent is too large.")

            return allowed_operators[op_type](left, right)

        elif isinstance(node, ast.UnaryOp):
            value = evaluate(node.operand)

            if isinstance(node.op, ast.USub):
                return -value

            elif isinstance(node.op, ast.UAdd):
                return value

            raise ValueError("Unsupported unary operator.")

        raise ValueError("Invalid mathematical expression.")

    # Parse the expression into an Abstract Syntax Tree
    tree = ast.parse(expression, mode="eval")

    # Evaluate the parsed mathematical expression
    return evaluate(tree)


# 6. CREATE CALCULATOR TOOL

@tool
def calculator(expression: str) -> str:
    """Calculate an expression and display it in Windows Calculator."""

    try:
        # Validate and calculate the expression before interacting with the app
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

        # Type the mathematical expression
        expression = expression.replace(" ", "")
        expression = expression.replace("**", "^")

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

        # Perform the calculation in Windows Calculator
        pyautogui.press("enter")
        time.sleep(1)

        # Return the calculated result to the AI agent
        return str(result)

    except Exception as e:
        return f"Calculator Error: {e}"


# 7. INITIALIZE THE LARGE LANGUAGE MODEL

# Load the locally available Ollama language model
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


# 8. REGISTER TOOLS WITH THE LLM

tools = [
    calculator,
    search_memory,
    rag_search
]

# Make the three tools available to the language model
llm_with_tools = llm.bind_tools(tools)

# Create a dictionary to access tools by their names
tools_by_name = {
    tool.name: tool for tool in tools
}

print("\nRAG AI Agent tools registered successfully!")
print("Available tools:", list(tools_by_name.keys()))


# 9. DEFINE SYSTEM INSTRUCTIONS

# Guide the agent in selecting the correct tool for each user request
system_prompt = """
You are an Intelligent University AI Agent with three tools:

1. calculator:
Use this tool whenever the user requests a mathematical calculation.

2. search_memory:
Use this tool whenever the user asks about previously stored personal information.

3. rag_search:
Use this tool whenever the user asks questions about university information,
modules, lectures, assignments or university documents.

IMPORTANT RULES:

- Always use the appropriate tool.
- Never invent information from memory.
- Never invent university information.
- Use the exact information returned by the tools.
- For university questions, use RAG Search.
- For stored personal information, use Memory Search.
- For calculations, use the Calculator.

MEMORY SEARCH RULES:

- When Memory Search returns stored information, use it to answer the user's question.
- Identify and include all relevant information from the returned records.
- Do not claim that no information is stored when the tool returns matching records.
- Ignore unrelated records that do not answer the user's question.
- Do not invent or change stored values.

Explain the tool results clearly and naturally.
"""


# 10. IMPLEMENT THE AGENT EXECUTION LOOP

from langchain_core.messages import SystemMessage, ToolMessage

print("\n================================")
print("       UNIVERSITY AI AGENT")
print("================================")

# Keep the agent running until the user enters exit or quit
while True:

    user_input = input("\nYou: ").strip()

    if user_input.lower() in ["exit", "quit"]:
        print("Agent stopped.")
        break

    # Create a new conversation context for each user request
    messages = [
        SystemMessage(content=system_prompt),
        ("human", user_input)
    ]

    while True:

        # Ask the language model to respond or select an appropriate tool
        response = llm_with_tools.invoke(messages)

        messages.append(response)

        # Display the final answer when no tools are selected
        if not response.tool_calls:
            print("\nAgent:", response.content)
            break

        rag_result = None

        # Execute the tools selected by the LLM
        for tool_call in response.tool_calls:

            tool_name = tool_call["name"]
            selected_tool = tools_by_name[tool_name]
            tool_args = tool_call["args"]

            print(f"\n[TOOL SELECTED] {tool_name}")
            print("[TOOL ARGUMENTS]", tool_args)

            # Execute the selected tool with the arguments provided by the LLM
            tool_result = selected_tool.invoke(tool_args)

            print("[TOOL RESULT]", tool_result)

            # Add the tool result to the conversation history
            messages.append(
                ToolMessage(
                    content=str(tool_result),
                    tool_call_id=tool_call["id"]
                )
            )

            # Store the RAG result for direct display
            if tool_name == "rag_search":
                rag_result = str(tool_result)

        # Display the RAG answer directly to preserve its evidence and sources
        if rag_result is not None:
            print("\nAgent:", rag_result)
            break
