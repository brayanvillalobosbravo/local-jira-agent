"""
Utility functions for the JIRA Agent.
"""
from typing import Dict, Any
import json


def format_ticket_summary(ticket: Dict[str, Any]) -> str:
    """
    Format a ticket dictionary into a readable summary.
    
    Args:
        ticket: Dictionary containing ticket information
    
    Returns:
        Formatted string representation of the ticket
    """
    return f"""
Ticket: {ticket.get('key', 'N/A')}
Summary: {ticket.get('summary', 'N/A')}
Status: {ticket.get('status', 'N/A')}
Priority: {ticket.get('priority', 'N/A')}
Assignee: {ticket.get('assignee', 'N/A')}
Description: {ticket.get('description', 'N/A')[:200]}...
"""


def safe_json_parse(json_str: str) -> Dict[str, Any]:
    """
    Safely parse JSON string with error handling.
    
    Args:
        json_str: JSON string to parse
    
    Returns:
        Parsed dictionary or empty dict on error
    """
    try:
        return json.loads(json_str)
    except json.JSONDecodeError:
        return {}


def truncate_text(text: str, max_length: int = 200) -> str:
    """
    Truncate text to a maximum length with ellipsis.
    
    Args:
        text: Text to truncate
        max_length: Maximum length before truncation
    
    Returns:
        Truncated text
    """
    if len(text) <= max_length:
        return text
    return text[:max_length] + "..."

