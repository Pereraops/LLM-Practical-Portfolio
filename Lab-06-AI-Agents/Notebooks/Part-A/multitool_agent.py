
# 1. IMPORT REQUIRED LIBRARIES

import operator  # Perform mathematical operations
import pyautogui  # Control keyboard and mouse actions
import pygetwindow as gw  # Manage application windows

import subprocess  # Open Windows applications
import time  # Add delays between operations

from datetime import datetime  # Get the current date and time
from zoneinfo import ZoneInfo  # Handle Sri Lanka's time zone

import platform  # Retrieve operating system information
import psutil  # Retrieve CPU and memory information

from langchain_ollama import ChatOllama  # Connect to the local Llama model
from langchain.tools import tool  # Define tools for the AI agent
from langchain_core.messages import ToolMessage  # Send tool results back to the LLM


# 2. INITIALIZE THE LARGE LANGUAGE MODEL

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


# 3. CREATE HELPER FUNCTION FOR CALCULATOR INPUT

def type_calculator_expression(expression):

    # Remove unnecessary spaces and convert the power operator
    expression = expression.replace(" ", "")
    expression = expression.replace("**", "^")

    # Type each character using the Calculator keyboard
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
        # Calculate the result using Python
        result = eval(expression, {"__builtins__": {}}, {})

        # Open Windows Calculator
        subprocess.Popen("calc.exe")
        time.sleep(2)

        # Activate the Calculator window
        windows = gw.getWindowsWithTitle("Calculator")

        if windows:
            windows[0].activate()
            time.sleep(1)

        # Clear the previous calculation
        pyautogui.press("esc")
        time.sleep(0.5)

        # Convert the power operator to Calculator format
        calculator_expression = expression.replace("**", "^")

        # Remove unnecessary spaces
        calculator_expression = calculator_expression.replace(" ", "")

        # Enter the expression into Calculator
        type_calculator_expression(calculator_expression)

        # Perform the calculation
        pyautogui.press("enter")
        time.sleep(1)

        return str(result)

    except Exception as e:
        return f"Error: {e}"


# 5. CREATE DATE AND TIME TOOL

@tool
def get_current_datetime() -> str:
    """Get the current date and time in Sri Lanka."""

    # Retrieve the current time using the Sri Lankan time zone
    current_time = datetime.now(ZoneInfo("Asia/Colombo"))

    return current_time.strftime("%Y-%m-%d %H:%M:%S")


# 6. CREATE NOTEPAD TOOL

@tool
def open_notepad(text: str) -> str:
    """Open Windows Notepad and write the provided text."""

    try:
        # Open Windows Notepad
        subprocess.Popen("notepad.exe")
        time.sleep(2)

        # Type the user-provided text into Notepad
        pyautogui.write(text, interval=0.05)

        return f"Successfully wrote the following text in Notepad: {text}"

    except Exception as e:
        return f"Error opening Notepad: {e}"


# 7. CREATE FILE SEARCH TOOL

@tool
def search_files(directory: str, extension: str = "") -> str:
    """Search for files with a specific extension, excluding virtual environments."""

    try:
        import os

        # Check whether the specified directory exists
        if not os.path.isdir(directory):
            return f"Directory does not exist: {directory}"

        matching_files = []

        # Search through the directory and its subdirectories
        for root, dirs, files in os.walk(directory):

            # Skip virtual environments and unnecessary folders
            dirs[:] = [
                folder for folder in dirs
                if folder not in ["lab06_env", ".git", "__pycache__"]
            ]

            for file in files:

                # Search all files if no extension is specified
                if not extension or file.lower().endswith(
                    extension.lower() if extension.startswith(".")
                    else "." + extension.lower()
                ):
                    matching_files.append(os.path.join(root, file))

        # Return the matching file paths
        if matching_files:
            return "\n".join(matching_files)

        if extension:
            return f"No {extension} files found in {directory}"

        return f"No files found in {directory}"

    except Exception as e:
        return f"Error searching files: {e}"


# 8. CREATE FILE CREATION TOOL

@tool
def create_text_file(directory: str, filename: str, content: str) -> str:
    """Create a text file in the specified directory."""

    try:
        import os

        # Check whether the specified directory exists
        if not os.path.isdir(directory):
            return f"Directory does not exist: {directory}"

        # Get the file name and create the complete file path
        filename = os.path.basename(filename)
        file_path = os.path.join(directory, filename)

        # Create the file and write the provided content
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(content)

        return f"File created successfully: {file_path}"

    except Exception as e:
        return f"Error creating file: {e}"


# 9. CREATE SYSTEM INFORMATION TOOL

@tool
def get_system_information() -> str:
    """Retrieve operating system, processor and memory information."""

    try:
        # Retrieve operating system details
        os_name = platform.system()
        os_version = platform.version()

        # Retrieve processor and CPU information
        processor = platform.processor()
        cpu_cores = psutil.cpu_count(logical=True)

        # Retrieve RAM information
        memory = psutil.virtual_memory()
        total_memory = round(memory.total / (1024 ** 3), 2)
        available_memory = round(memory.available / (1024 ** 3), 2)

        return (
            f"Operating System: {os_name}\n"
            f"OS Version: {os_version}\n"
            f"Processor: {processor}\n"
            f"CPU Cores: {cpu_cores}\n"
            f"Total RAM: {total_memory} GB\n"
            f"Available RAM: {available_memory} GB"
        )

    except Exception as e:
        return f"Error retrieving system information: {e}"


# 10. REGISTER ALL TOOLS WITH THE LLM

tools = [
    calculator,
    get_current_datetime,
    open_notepad,
    search_files,
    create_text_file,
    get_system_information
]

# Display the registered tools
print("Available tools:", [t.name for t in tools])

# Connect the tools to the language model
llm_with_tools = llm.bind_tools(
    tools,
    tool_choice="auto"
)


# 11. TEST TOOL REGISTRATION

response = llm_with_tools.invoke(
    "Calculate 25 multiplied by 4"
)

print("Tool calls:", response.tool_calls)


# 12. IMPLEMENT THE AGENT EXECUTION LOOP

# Create a dictionary to access tools by their names
tools_by_name = {tool.name: tool for tool in tools}

print("\n===== MULTI-TOOL AI AGENT =====")

# Continuously accept user requests
while True:
    user_input = input("\nYou: ")

    # Stop the agent when the user enters exit or quit
    if user_input.lower() in ["exit", "quit"]:
        print("Agent stopped.")
        break

    messages = [("human", user_input)]

    # Prevent the same tool action from running more than once
    executed_tool_calls = {}

    # Continue processing until the agent provides a final answer
    while True:
        response = llm_with_tools.invoke(messages)

        messages.append(response)

        # Check whether the LLM selected any tools
        if not response.tool_calls:
            print("\nAgent:", response.content)
            break

        # Execute the selected tools
        for tool_call in response.tool_calls:

            call_key = (
                tool_call["name"],
                str(tool_call["args"])
            )

            # Check whether this action was already executed
            if call_key in executed_tool_calls:
                tool_result = executed_tool_calls[call_key]

            else:
                selected_tool = tools_by_name[tool_call["name"]]

                print(f"\n[TOOL SELECTED] {tool_call['name']}")
                print("[TOOL ARGUMENTS]", tool_call["args"])

                # Execute the selected tool
                tool_result = selected_tool.invoke(
                    tool_call["args"]
                )

                executed_tool_calls[call_key] = tool_result

                print("[TOOL RESULT]", tool_result)

            # Send the tool result back to the LLM
            messages.append(
                ToolMessage(
                    content=str(tool_result),
                    tool_call_id=tool_call["id"]
                )
            )
