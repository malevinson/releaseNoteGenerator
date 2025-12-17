"""
Release note generator for JIRA tickets.
"""
import os
import re
import argparse
from dotenv import load_dotenv
import pyperclip

load_dotenv()


def generate_release_notes(pr_messages):
    """
    Takes a list of PR messages in format "TICKET-ID: Note" and returns a formatted release string.
    Each item will be formatted as: "https://jira.{JIRA_DOMAIN}.com/browse/TICKET-ID - Note"
    
    Environment variables (required):
    - JIRA_DOMAIN: The JIRA domain
    - TICKET_PREFIX: The ticket prefix to match
    """

    jira_domain = os.getenv("JIRA_DOMAIN")
    ticket_prefix = os.getenv("TICKET_PREFIX")

    if not jira_domain or not ticket_prefix:
        raise RuntimeError("JIRA_DOMAIN and TICKET_PREFIX environment variables must be set")
    
    # If no PR messages provided, create example messages (will be copied to clipboard)
    if not pr_messages:
        example_msg1 = f"{ticket_prefix}-1234: Example ticket description"
        example_msg2 = f"{ticket_prefix}-5678: Another example ticket"
        pr_messages = [example_msg1, example_msg2]
    
    formatted_messages = []
    for msg in pr_messages:
        msg = msg.strip()
        pattern = rf'^({ticket_prefix}-\d+):\s*(.+)$'
        match = re.match(pattern, msg)
        if match:
            ticket_id = match.group(1)
            note = match.group(2).strip()
            formatted_msg = f"https://jira.{jira_domain}.com/browse/{ticket_id} - {note}"
            formatted_messages.append(formatted_msg)
        else:
            formatted_messages.append(msg)
    
    body = "\n\n".join(formatted_messages)
    result = body
    
    # Copy to clipboard and print
    try:
        pyperclip.copy(result)
        print(result)
        print("\n✓ Copied to clipboard!")
    except Exception:
        # If clipboard fails, just print
        print(result)
        print("\n⚠ Could not copy to clipboard, but output is above")
    
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Generate release notes from PR messages"
    )
    parser.add_argument(
        "messages",
        nargs="*",
        help="PR messages in format 'TICKET-ID: Note' (if none provided, shows example)"
    )
    args = parser.parse_args()
    
    generate_release_notes(args.messages)