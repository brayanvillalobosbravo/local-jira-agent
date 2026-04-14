"""
Langchain tools for JIRA operations.
Each tool corresponds to a specific JIRA action.
"""
from langchain_core.tools import tool
from typing import List
from config import settings


def create_jira_tools(jira_client, llm) -> List:
    """
    Create Langchain tools for JIRA operations.
    
    Args:
        jira_client: Instance of JiraClient
        llm: Language model for analysis and estimation
    
    Returns:
        List of tool functions
    """
    
    @tool
    def get_assigned_tickets(status_filter: str = None) -> str:
        """
        Get tickets assigned to the current user, optionally filtered by status.
        Use this when the user asks about their tickets, assignments, or workload.
        
        When user asks for tickets with specific statuses (e.g., "open", "in progress", "done"),
        pass those statuses in the status_filter parameter.
        
        Examples:
        - "show my open tickets" -> status_filter="Open"
        - "show my open or in progress tickets" -> status_filter="Open,In Progress"
        - "show all my tickets" -> status_filter=None (or omit parameter)
        
        Common status values: Open, In Progress, Done, Closed, Resolved, Blocked/Hold
        
        Args:
            status_filter: Comma-separated status names (e.g., "Open,In Progress"). Leave empty for all tickets.
        """
        try:
            # Parse status filter if provided
            statuses = None
            if status_filter:
                # Handle both comma-separated and "or" separated inputs
                status_filter = status_filter.replace(' or ', ',').replace(' OR ', ',')
                statuses = [s.strip() for s in status_filter.split(',') if s.strip()]
                print(f"[DEBUG] Filtering by statuses: {statuses}")
            
            tickets = jira_client.get_assigned_tickets(status_filter=statuses)
            
            if not tickets:
                filter_msg = f" with status {status_filter}" if status_filter else ""
                return f"You have no assigned tickets{filter_msg}."
            
            filter_msg = f" (filtered by status: {status_filter})" if status_filter else ""
            result = f"You have {len(tickets)} assigned ticket(s){filter_msg}:\n\n"
            
            for ticket in tickets:
                result += f"🎫 {ticket['key']}: {ticket['summary']}\n"
                result += f"   Project: {ticket['project']} ({ticket['project_name']})\n"
                result += f"   Status: {ticket['status']} | Priority: {ticket['priority']}\n"
                result += f"   Updated: {ticket['updated']}\n\n"
            return result
        except Exception as e:
            return f"Error: {str(e)}"
    
    @tool
    def get_reported_tickets(status_filter: str = None) -> str:
        """
        Get tickets where the current user is the Reporter, optionally filtered by status.
        Use this when the user asks about tickets they reported.
        
        Args:
            status_filter: Comma-separated status names (e.g., "Open,In Progress"). Leave empty for all tickets.
        """
        try:
            statuses = None
            if status_filter:
                status_filter = status_filter.replace(' or ', ',').replace(' OR ', ',')
                statuses = [s.strip() for s in status_filter.split(',') if s.strip()]
                print(f"[DEBUG] Filtering by statuses: {statuses}")
            tickets = jira_client.get_reported_tickets(status_filter=statuses)
            if not tickets:
                filter_msg = f" with status {status_filter}" if status_filter else ""
                return f"You have not reported any tickets{filter_msg}."
            filter_msg = f" (filtered by status: {status_filter})" if status_filter else ""
            result = f"You have reported {len(tickets)} ticket(s){filter_msg}:\n\n"
            for ticket in tickets:
                result += f"🎫 {ticket['key']}: {ticket['summary']}\n"
                result += f"   Project: {ticket['project']} ({ticket['project_name']})\n"
                result += f"   Status: {ticket['status']} | Priority: {ticket['priority']}\n"
                result += f"   Updated: {ticket['updated']}\n\n"
            return result
        except Exception as e:
            return f"Error: {str(e)}"
    
    @tool
    def get_developer_assigned_tickets(status_filter: str = None) -> str:
        """
        Get tickets where the current user is the Developer Assigned, optionally filtered by status.
        Use this when the user asks about tickets they are the developer for.
        
        Args:
            status_filter: Comma-separated status names (e.g., "Open,In Progress"). Leave empty for all tickets.
        """
        try:
            statuses = None
            if status_filter:
                status_filter = status_filter.replace(' or ', ',').replace(' OR ', ',')
                statuses = [s.strip() for s in status_filter.split(',') if s.strip()]
                print(f"[DEBUG] Filtering by statuses: {statuses}")
            tickets = jira_client.get_developer_assigned_tickets(status_filter=statuses)
            if not tickets:
                filter_msg = f" with status {status_filter}" if status_filter else ""
                return f"You have no tickets as Developer Assigned{filter_msg}."
            filter_msg = f" (filtered by status: {status_filter})" if status_filter else ""
            result = f"You are Developer Assigned for {len(tickets)} ticket(s){filter_msg}:\n\n"
            for ticket in tickets:
                result += f"🎫 {ticket['key']}: {ticket['summary']}\n"
                result += f"   Project: {ticket['project']} ({ticket['project_name']})\n"
                result += f"   Status: {ticket['status']} | Priority: {ticket['priority']}\n"
                result += f"   Updated: {ticket['updated']}\n\n"
            return result
        except Exception as e:
            return f"Error: {str(e)}"
    
    @tool
    def get_assigned_pair_tickets(status_filter: str = None) -> str:
        """
        Get tickets where the current user is the Assigned Pair, optionally filtered by status.
        Use this when the user asks about tickets they are the assigned pair for.
        
        Args:
            status_filter: Comma-separated status names (e.g., "Open,In Progress"). Leave empty for all tickets.
        """
        try:
            statuses = None
            if status_filter:
                status_filter = status_filter.replace(' or ', ',').replace(' OR ', ',')
                statuses = [s.strip() for s in status_filter.split(',') if s.strip()]
                print(f"[DEBUG] Filtering by statuses: {statuses}")
            tickets = jira_client.get_assigned_pair_tickets(status_filter=statuses)
            if not tickets:
                filter_msg = f" with status {status_filter}" if status_filter else ""
                return f"You have no tickets as Assigned Pair{filter_msg}."
            filter_msg = f" (filtered by status: {status_filter})" if status_filter else ""
            result = f"You are Assigned Pair for {len(tickets)} ticket(s){filter_msg}:\n\n"
            for ticket in tickets:
                result += f"🎫 {ticket['key']}: {ticket['summary']}\n"
                result += f"   Project: {ticket['project']} ({ticket['project_name']})\n"
                result += f"   Status: {ticket['status']} | Priority: {ticket['priority']}\n"
                result += f"   Updated: {ticket['updated']}\n\n"
            return result
        except Exception as e:
            return f"Error: {str(e)}"
    
    @tool
    def get_ticket_comments(ticket_key: str) -> str:
        """Get all comments on a specific JIRA ticket. Input should be the ticket key (e.g., PROJ-123)."""
        try:
            comments = jira_client.get_ticket_comments(ticket_key)
            if not comments:
                return f"No comments found on ticket {ticket_key}."
            
            result = f"Comments on {ticket_key}:\n\n"
            for i, comment in enumerate(comments, 1):
                result += f"💬 Comment {i} by {comment['author']} ({comment['created']}):\n"
                result += f"   {comment['body']}\n\n"
            return result
        except Exception as e:
            return f"Error: {str(e)}"
    
    @tool
    def summarize_ticket_comments(ticket_key: str) -> str:
        """
        Get a summary of all comments on a JIRA ticket using AI analysis.
        Use this when the user asks for a 'summary of comments' or wants comments summarized.
        Input should be the ticket key (e.g., PROJ-123).
        """
        try:
            comments = jira_client.get_ticket_comments(ticket_key)
            if not comments:
                return f"No comments found on ticket {ticket_key}."
            
            # Build comments text for LLM
            comments_text = f"Comments on ticket {ticket_key}:\n\n"
            for i, comment in enumerate(comments, 1):
                comments_text += f"Comment {i} by {comment['author']} ({comment['created']}):\n"
                comments_text += f"{comment['body']}\n\n"
            
            # Limit comment text to avoid overwhelming the LLM
            max_chars = 3000  # Limit to ~3000 chars to keep it fast
            if len(comments_text) > max_chars:
                comments_text = comments_text[:max_chars] + "\n\n[... additional comments truncated for summary ...]"
                print(f"[DEBUG] Comments truncated to {max_chars} chars for faster processing")
            
            # Ask LLM to summarize with a concise prompt
            summary_prompt = f"""Summarize these JIRA comments briefly:

{comments_text}

Provide a concise summary covering:
- Main points
- Key decisions  
- Action items
- Concerns"""
            
            print(f"[DEBUG] Asking LLM to summarize {len(comments)} comments...")
            print(f"[DEBUG] This will take 20-40 seconds with local models...")
            
            # Add progress indicator
            import threading
            import time
            done = [False]
            start_time = time.time()
            
            def show_progress():
                while not done[0]:
                    time.sleep(5)
                    if not done[0]:
                        elapsed = time.time() - start_time
                        print(f"[DEBUG] ⏳ Still summarizing... {elapsed:.0f}s elapsed")
            
            progress_thread = threading.Thread(target=show_progress, daemon=True)
            progress_thread.start()
            
            try:
                summary = llm.invoke(summary_prompt)
                done[0] = True
                elapsed = time.time() - start_time
                print(f"[DEBUG] ✅ Summary completed in {elapsed:.2f}s")
            except Exception as e:
                done[0] = True
                raise e
            
            return f"Summary of comments on {ticket_key} ({len(comments)} comment(s)):\n\n{summary.content}"
        except Exception as e:
            return f"Error: {str(e)}"
    
    @tool
    def create_ticket(project_key: str, summary: str, description: str, issue_type: str = "Task") -> str:
        """Create a new JIRA ticket. Requires project_key, summary, description, and optionally issue_type (default: Task)."""
        try:
            ticket_key = jira_client.create_ticket(project_key, summary, description, issue_type)
            return f"✓ Successfully created ticket {ticket_key}"
        except Exception as e:
            return f"Error: {str(e)}"
    
    @tool
    def update_ticket_status(ticket_key: str, status: str) -> str:
        """Update the status of a JIRA ticket. Requires ticket_key and the new status (e.g., 'In Progress', 'Done')."""
        try:
            success = jira_client.update_ticket_status(ticket_key, status)
            if success:
                return f"✓ Successfully updated {ticket_key} to '{status}'"
            return f"Failed to update {ticket_key}"
        except Exception as e:
            return f"Error: {str(e)}"
    
    @tool
    def add_comment(ticket_key: str, comment: str) -> str:
        """Add a comment to a JIRA ticket. Requires ticket_key and the comment text."""
        try:
            success = jira_client.add_comment(ticket_key, comment)
            if success:
                return f"✓ Successfully added comment to {ticket_key}"
            return f"Failed to add comment to {ticket_key}"
        except Exception as e:
            return f"Error: {str(e)}"
    
    @tool
    def analyze_ticket(ticket_key: str) -> str:
        """Analyze a JIRA ticket and provide insights, suggestions, and considerations. Input should be the ticket key (e.g., PROJ-123)."""
        try:
            ticket = jira_client.get_ticket_details(ticket_key)
            
            # Create analysis prompt
            analysis_prompt = f"""
Analyze the following JIRA ticket and provide insights and suggestions:

Ticket: {ticket['key']}
Summary: {ticket['summary']}
Description: {ticket['description']}
Status: {ticket['status']}
Priority: {ticket['priority']}

Please provide:
1. A brief analysis of the ticket
2. Potential challenges or considerations
3. Suggestions for implementation approach
4. Any missing information that might be needed
"""
            
            analysis = llm.invoke(analysis_prompt)
            return f"Analysis for {ticket_key}:\n\n{analysis.content}"
        except Exception as e:
            return f"Error: {str(e)}"
    
    @tool
    def estimate_ticket(ticket_key: str) -> str:
        """Estimate the time required to complete a JIRA ticket based on its content and context. Input should be the ticket key (e.g., PROJ-123)."""
        try:
            ticket = jira_client.get_ticket_details(ticket_key)
            context = settings.get_context_content()
            
            # Create estimation prompt
            estimation_prompt = f"""
Based on the following context and ticket details, provide a time estimate for completing this ticket.

Context (estimation guidelines):
{context}

Ticket: {ticket['key']}
Summary: {ticket['summary']}
Description: {ticket['description']}
Priority: {ticket['priority']}

Please provide:
1. Estimated time to complete (in hours or days)
2. Justification for the estimate
3. Any assumptions made
4. Potential risks that could affect the estimate
"""
            
            estimation = llm.invoke(estimation_prompt)
            return f"Estimation for {ticket_key}:\n\n{estimation.content}"
        except Exception as e:
            return f"Error: {str(e)}"
    
    tools_list = [
        get_assigned_tickets,
        get_reported_tickets,
        get_developer_assigned_tickets,
        get_assigned_pair_tickets,
        get_ticket_comments,
        summarize_ticket_comments,
        create_ticket,
        update_ticket_status,
        add_comment,
        analyze_ticket,
        estimate_ticket
    ]
    print(f"[DEBUG] Returning {len(tools_list)} tools")
    return tools_list

