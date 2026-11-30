
# 1. IMPORT REQUIRED LIBRARIES

from pathlib import Path
from datetime import datetime, time, timedelta
from zoneinfo import ZoneInfo

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

from langchain_ollama import ChatOllama
from langchain.tools import tool
from langchain_core.messages import SystemMessage, ToolMessage


# 2. CONFIGURE PROJECT PATHS

PART_D_DIR = Path(__file__).resolve().parent
LAB06_DIR = PART_D_DIR.parents[1]

CREDENTIALS_FILE = LAB06_DIR / "credentials.json"
TOKEN_FILE = LAB06_DIR / "token.json"

TIMEZONE = ZoneInfo("Asia/Colombo")

SCOPES = [
    "https://www.googleapis.com/auth/calendar.events"
]


# 3. CONFIGURE GOOGLE CALENDAR AUTHENTICATION

from googleapiclient.errors import HttpError


def get_calendar_service():
    """Authenticate with Google and return the Calendar API service."""

    credentials = None

    # Load previously saved OAuth tokens
    if TOKEN_FILE.exists():
        credentials = Credentials.from_authorized_user_file(
            str(TOKEN_FILE), SCOPES
        )

    # Refresh expired credentials or request user authorization
    if not credentials or not credentials.valid:

        if credentials and credentials.expired and credentials.refresh_token:
            credentials.refresh(Request())

        else:
            if not CREDENTIALS_FILE.exists():
                raise FileNotFoundError(
                    "OAuth credentials file is missing. "
                    "Please place credentials.json in the Lab-06-AI-Agents folder."
                )

            flow = InstalledAppFlow.from_client_secrets_file(
                str(CREDENTIALS_FILE), SCOPES
            )

            credentials = flow.run_local_server(port=0)

        # Save authorized credentials locally
        TOKEN_FILE.write_text(credentials.to_json())

    return build("calendar", "v3", credentials=credentials)


# 4. CREATE CALENDAR EVENT TOOL

@tool
def create_calendar_event(
    summary: str,
    start_datetime: str,
    end_datetime: str,
    description: str = ""
) -> str:
    """
    Create a Google Calendar event.

    Required:
    - Event title
    - Start date/time in YYYY-MM-DDTHH:MM format
    - End date/time in YYYY-MM-DDTHH:MM format

    An optional description can also be provided.
    """

    # Validate required text fields
    if not isinstance(summary, str) or not summary.strip():
        return "Validation Error: An event title is required."

    if not isinstance(start_datetime, str) or not start_datetime.strip():
        return "Validation Error: A start date and time are required."

    if not isinstance(end_datetime, str) or not end_datetime.strip():
        return "Validation Error: An end date and time are required."

    if not isinstance(description, str):
        return "Validation Error: The description must be text."

    if len(summary.strip()) > 1024:
        return "Validation Error: The event title is too long."

    if len(description) > 8192:
        return "Validation Error: The event description is too long."

    # Validate and convert date/time values
    try:
        start = datetime.fromisoformat(start_datetime.strip())
        end = datetime.fromisoformat(end_datetime.strip())

        # Date-only values are not valid event start/end times
        if start_datetime.strip().find("T") == -1:
            return "Validation Error: Use YYYY-MM-DDTHH:MM for the start date and time."

        if end_datetime.strip().find("T") == -1:
            return "Validation Error: Use YYYY-MM-DDTHH:MM for the end date and time."

        # Convert both values to Sri Lankan local time
        if start.tzinfo is None:
            start = start.replace(tzinfo=TIMEZONE)
        else:
            start = start.astimezone(TIMEZONE)

        if end.tzinfo is None:
            end = end.replace(tzinfo=TIMEZONE)
        else:
            end = end.astimezone(TIMEZONE)

    except ValueError:
        return (
            "Validation Error: Invalid date/time format. "
            "Use YYYY-MM-DDTHH:MM, for example 2026-12-01T10:00."
        )

    # Check event time logic
    if end <= start:
        return "Validation Error: The event end time must be after its start time."

    # Create the event in Google Calendar
    try:
        service = get_calendar_service()

        event = {
            "summary": summary.strip(),
            "description": description.strip(),
            "start": {
                "dateTime": start.isoformat(),
                "timeZone": "Asia/Colombo"
            },
            "end": {
                "dateTime": end.isoformat(),
                "timeZone": "Asia/Colombo"
            }
        }

        created_event = service.events().insert(
            calendarId="primary",
            body=event
        ).execute()

        return (
            "Event created successfully!\n"
            f"Title: {created_event.get('summary')}\n"
            f"Start: {created_event.get('start', {}).get('dateTime')}\n"
            f"Event link: {created_event.get('htmlLink')}"
        )

    except HttpError as e:
        return (
            "Google Calendar API Error: "
            f"Request failed with HTTP status {e.resp.status}."
        )

    except FileNotFoundError as e:
        return f"Authentication Error: {e}"

    except Exception:
        return (
            "Calendar Event Error: An unexpected error occurred. "
            "Please check your OAuth authentication and try again."
        )

# 5. CHECK TODAY'S SCHEDULE TOOL

@tool
def check_today_schedule() -> str:
    """Retrieve today's events from the primary Google Calendar."""

    try:
        service = get_calendar_service()

        # Calculate the start and end of today in Sri Lankan time
        now = datetime.now(TIMEZONE)
        start_of_day = datetime.combine(
            now.date(), time.min, tzinfo=TIMEZONE
        )
        end_of_day = start_of_day + timedelta(days=1)

        # Retrieve today's calendar events
        events_result = service.events().list(
            calendarId="primary",
            timeMin=start_of_day.isoformat(),
            timeMax=end_of_day.isoformat(),
            maxResults=100,
            singleEvents=True,
            orderBy="startTime"
        ).execute()

        events = events_result.get("items", [])

        if not events:
            return "There are no events scheduled for today."

        # Format the retrieved events
        schedule = []

        for event in events:
            start = event.get("start", {}).get(
                "dateTime",
                event.get("start", {}).get("date", "")
            )

            end = event.get("end", {}).get(
                "dateTime",
                event.get("end", {}).get("date", "")
            )

            schedule.append(
                f"Event: {event.get('summary', 'Untitled Event')}\n"
                f"Start: {start}\n"
                f"End: {end}"
            )

        return (
            f"Today's Schedule ({now.date()}):\n\n"
            + "\n\n".join(schedule)
        )

    except Exception as e:
        return f"Calendar Schedule Error: {e}"


# 6. INITIALIZE THE LANGUAGE MODEL

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


# 7. REGISTER CALENDAR TOOLS

tools = [
    create_calendar_event,
    check_today_schedule
]

llm_with_tools = llm.bind_tools(tools)

tools_by_name = {
    selected_tool.name: selected_tool
    for selected_tool in tools
}

print("\nGoogle Calendar Agent initialized successfully!")
print("Available tools:", list(tools_by_name.keys()))



# 8. DEFINE SYSTEM INSTRUCTIONS

current_date = datetime.now(TIMEZONE).strftime("%A, %d %B %Y")

system_prompt = f"""
Today's date in Sri Lanka is {current_date}.
Use this date as the reference when interpreting today, tomorrow, and other relative dates.
Never use a date from your training data instead of this current date.

You have access to two tools:

1. create_calendar_event:
Creates a new event in the user's Google Calendar.

2. check_today_schedule:
Retrieves the user's schedule for today.

IMPORTANT RULES FOR EVENT CREATION:

- Before creating an event, ensure that you have all four required details:
  1. Event title
  2. Event date
  3. Start time
  4. End time

- If any required detail is missing, ask the user for it.
- NEVER invent or assume an event title, date, start time, or end time.
- NEVER use example dates or outdated dates as actual event dates.
- Interpret relative dates such as "today" and "tomorrow" using the current date in Sri Lanka (Asia/Colombo).
- If the current date is unclear, ask the user for the exact date.
- Use the date and time format YYYY-MM-DDTHH:MM when calling the creation tool.
- Ensure the end time is later than the start time.
- Do not call the creation tool until all required details have been provided.
- If the user provides incomplete information, ask only for the missing details.
- An optional event description may be included if provided by the user.

GENERAL RULES:

- Use the appropriate tool for calendar requests.
- Never claim an event was created unless the tool confirms success.
- Never invent calendar events or schedule information.
- Use the exact information returned by the tools.
- Interpret calendar times using Sri Lankan local time.
- Explain tool results clearly and accurately.
- If a tool returns a validation or authentication error, explain the error without claiming success.
"""



# 9. IMPLEMENT THE AGENT EXECUTION LOOP

print("\n================================")
print("      GOOGLE CALENDAR AGENT")
print("================================")

while True:

    user_input = input("\nYou: ").strip()

    if user_input.lower() in ["exit", "quit"]:
        print("Agent stopped.")
        break

    messages = [
        SystemMessage(content=system_prompt),
        ("human", user_input)
    ]

    while True:

        response = llm_with_tools.invoke(messages)
        messages.append(response)

        if not response.tool_calls:
            print("\nAgent:", response.content)
            break

        for tool_call in response.tool_calls:

            tool_name = tool_call["name"]
            tool_args = tool_call["args"]

            print(f"\n[TOOL SELECTED] {tool_name}")
            print("[TOOL ARGUMENTS]", tool_args)

            # Validate required details before creating an event
            if tool_name == "create_calendar_event":

                required_fields = [
                    "summary",
                    "start_datetime",
                    "end_datetime"
                ]

                missing_fields = [
                    field for field in required_fields
                    if tool_args.get(field) is None
                    or not str(tool_args.get(field)).strip()
                ]

                if missing_fields:
                    tool_result = (
                        "Event creation was not performed. "
                        "The following required details are missing: "
                        + ", ".join(missing_fields)
                        + ". Ask the user to provide these details "
                          "before trying again."
                    )

                else:
                    selected_tool = tools_by_name[tool_name]
                    tool_result = selected_tool.invoke(tool_args)

            else:
                selected_tool = tools_by_name[tool_name]
                tool_result = selected_tool.invoke(tool_args)

            print("[TOOL RESULT]", tool_result)

            messages.append(
                ToolMessage(
                    content=str(tool_result),
                    tool_call_id=tool_call["id"]
                )
            )
