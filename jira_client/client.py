"""
JIRA API Client for interacting with JIRA.
Handles authentication and API operations.
"""
from jira import JIRA
from typing import List, Dict, Any, Optional
from config import settings


class JiraClient:
    """Client for JIRA API operations."""

    def __init__(self):
        """Initialize JIRA client with credentials from settings."""
        try:
            self.jira = JIRA(
                server=settings.JIRA_SERVER,
                basic_auth=(settings.JIRA_EMAIL, settings.JIRA_API_TOKEN)
            )
            self.current_user = self.jira.current_user()
            print(f"✓ Connected to JIRA as {self.current_user}")
        except Exception as e:
            raise Exception(f"Failed to connect to JIRA: {str(e)}")

    def get_assigned_tickets(self, status_filter: Optional[List[str]] = None) -> List[Dict[str, Any]]:
        """
        Get tickets assigned to the current user.
        
        Args:
            status_filter: Optional list of status names to filter by (e.g., ['Open', 'In Progress'])
        
        Returns:
            List of ticket dictionaries
        """
        try:
            # Build JQL query
            jql = 'assignee = currentUser()'
            
            if status_filter and len(status_filter) > 0:
                # Normalize status names and create filter
                statuses = [f'"{status}"' for status in status_filter]
                status_clause = ' OR '.join([f'status = {s}' for s in statuses])
                jql += f' AND ({status_clause})'
            
            jql += ' ORDER BY updated DESC'
            
            print(f"[DEBUG] JQL Query: {jql}")
            issues = self.jira.search_issues(jql)
            print(f"[DEBUG] Found {len(issues)} tickets")
            
            tickets = []
            for issue in issues:
                tickets.append({
                    'key': issue.key,
                    'project': issue.fields.project.key,
                    'project_name': issue.fields.project.name,
                    'summary': issue.fields.summary,
                    'status': issue.fields.status.name,
                    'description': issue.fields.description or 'No description',
                    'priority': issue.fields.priority.name if issue.fields.priority else 'None',
                    'created': str(issue.fields.created),
                    'updated': str(issue.fields.updated)
                })
            return tickets
        except Exception as e:
            raise Exception(f"Failed to get assigned tickets: {str(e)}")

    def get_reported_tickets(self, status_filter: Optional[List[str]] = None) -> List[Dict[str, Any]]:
        """
        Get tickets where the current user is the Reporter.
        
        Args:
            status_filter: Optional list of status names to filter by (e.g., ['Open', 'In Progress'])
        
        Returns:
            List of ticket dictionaries
        """
        try:
            jql = 'reporter = currentUser()'
            if status_filter and len(status_filter) > 0:
                statuses = [f'"{status}"' for status in status_filter]
                status_clause = ' OR '.join([f'status = {s}' for s in statuses])
                jql += f' AND ({status_clause})'
            jql += ' ORDER BY updated DESC'
            print(f"[DEBUG] JQL Query: {jql}")
            issues = self.jira.search_issues(jql)
            print(f"[DEBUG] Found {len(issues)} tickets (reported)")
            tickets = []
            for issue in issues:
                tickets.append({
                    'key': issue.key,
                    'project': issue.fields.project.key,
                    'project_name': issue.fields.project.name,
                    'summary': issue.fields.summary,
                    'status': issue.fields.status.name,
                    'description': issue.fields.description or 'No description',
                    'priority': issue.fields.priority.name if issue.fields.priority else 'None',
                    'created': str(issue.fields.created),
                    'updated': str(issue.fields.updated)
                })
            return tickets
        except Exception as e:
            raise Exception(f"Failed to get reported tickets: {str(e)}")

    def get_developer_assigned_tickets(self, status_filter: Optional[List[str]] = None) -> List[Dict[str, Any]]:
        """
        Get tickets where the current user is the Developer Assigned.
        
        Args:
            status_filter: Optional list of status names to filter by (e.g., ['Open', 'In Progress'])
        
        Returns:
            List of ticket dictionaries
        """
        try:
            # Replace 'customfield_12345' with the actual custom field ID for Developer Assigned
            developer_field = getattr(settings, 'JIRA_DEVELOPER_FIELD', 'customfield_12345')
            jql = f'{developer_field} = currentUser()'
            if status_filter and len(status_filter) > 0:
                statuses = [f'"{status}"' for status in status_filter]
                status_clause = ' OR '.join([f'status = {s}' for s in statuses])
                jql += f' AND ({status_clause})'
            jql += ' ORDER BY updated DESC'
            print(f"[DEBUG] JQL Query: {jql}")
            issues = self.jira.search_issues(jql)
            print(f"[DEBUG] Found {len(issues)} tickets (developer assigned)")
            tickets = []
            for issue in issues:
                tickets.append({
                    'key': issue.key,
                    'project': issue.fields.project.key,
                    'project_name': issue.fields.project.name,
                    'summary': issue.fields.summary,
                    'status': issue.fields.status.name,
                    'description': issue.fields.description or 'No description',
                    'priority': issue.fields.priority.name if issue.fields.priority else 'None',
                    'created': str(issue.fields.created),
                    'updated': str(issue.fields.updated)
                })
            return tickets
        except Exception as e:
            raise Exception(f"Failed to get developer assigned tickets: {str(e)}")

    def get_assigned_pair_tickets(self, status_filter: Optional[List[str]] = None) -> List[Dict[str, Any]]:
        """
        Get tickets where the current user is the Assigned Pair.
        
        Args:
            status_filter: Optional list of status names to filter by (e.g., ['Open', 'In Progress'])
        
        Returns:
            List of ticket dictionaries
        """
        try:
            # Replace 'customfield_67890' with the actual custom field ID for Assigned Pair
            pair_field = getattr(settings, 'JIRA_PAIR_FIELD', 'customfield_67890')
            jql = f'{pair_field} = currentUser()'
            if status_filter and len(status_filter) > 0:
                statuses = [f'"{status}"' for status in status_filter]
                status_clause = ' OR '.join([f'status = {s}' for s in statuses])
                jql += f' AND ({status_clause})'
            jql += ' ORDER BY updated DESC'
            print(f"[DEBUG] JQL Query: {jql}")
            issues = self.jira.search_issues(jql)
            print(f"[DEBUG] Found {len(issues)} tickets (assigned pair)")
            tickets = []
            for issue in issues:
                tickets.append({
                    'key': issue.key,
                    'project': issue.fields.project.key,
                    'project_name': issue.fields.project.name,
                    'summary': issue.fields.summary,
                    'status': issue.fields.status.name,
                    'description': issue.fields.description or 'No description',
                    'priority': issue.fields.priority.name if issue.fields.priority else 'None',
                    'created': str(issue.fields.created),
                    'updated': str(issue.fields.updated)
                })
            return tickets
        except Exception as e:
            raise Exception(f"Failed to get assigned pair tickets: {str(e)}")

    def get_ticket_details(self, ticket_key: str) -> Dict[str, Any]:
        """Get detailed information about a specific ticket."""
        try:
            issue = self.jira.issue(ticket_key)
            return {
                'key': issue.key,
                'project': issue.fields.project.key,
                'project_name': issue.fields.project.name,
                'summary': issue.fields.summary,
                'status': issue.fields.status.name,
                'description': issue.fields.description or 'No description',
                'priority': issue.fields.priority.name if issue.fields.priority else 'None',
                'assignee': issue.fields.assignee.displayName if issue.fields.assignee else 'Unassigned',
                'reporter': issue.fields.reporter.displayName if issue.fields.reporter else 'Unknown',
                'created': str(issue.fields.created),
                'updated': str(issue.fields.updated)
            }
        except Exception as e:
            raise Exception(f"Failed to get ticket details for {ticket_key}: {str(e)}")

    def get_ticket_comments(self, ticket_key: str) -> List[Dict[str, Any]]:
        """Get all comments on a specific ticket."""
        print(f"[DEBUG] Fetching comments for ticket: {ticket_key}")
        try:
            issue = self.jira.issue(ticket_key)
            print(f"[DEBUG] Found {len(issue.fields.comment.comments)} comments")
            comments = []
            for comment in issue.fields.comment.comments:
                comments.append({
                    'author': comment.author.displayName,
                    'body': comment.body,
                    'created': str(comment.created),
                    'updated': str(comment.updated)
                })
            return comments
        except Exception as e:
            raise Exception(f"Failed to get comments for {ticket_key}: {str(e)}")

    def create_ticket(self, project_key: str, summary: str, description: str,
                     issue_type: str = 'Task') -> str:
        """Create a new JIRA ticket."""
        try:
            new_issue = self.jira.create_issue(
                project=project_key,
                summary=summary,
                description=description,
                issuetype={'name': issue_type}
            )
            return new_issue.key
        except Exception as e:
            raise Exception(f"Failed to create ticket: {str(e)}")

    def update_ticket_status(self, ticket_key: str, status: str) -> bool:
        """Update the status of a ticket."""
        try:
            issue = self.jira.issue(ticket_key)
            transitions = self.jira.transitions(issue)

            # Find the transition that matches the desired status
            transition_id = None
            for t in transitions:
                if t['name'].lower() == status.lower():
                    transition_id = t['id']
                    break

            if transition_id:
                self.jira.transition_issue(issue, transition_id)
                return True
            else:
                available = [t['name'] for t in transitions]
                raise Exception(f"Status '{status}' not available. Available transitions: {', '.join(available)}")
        except Exception as e:
            raise Exception(f"Failed to update ticket status: {str(e)}")

    def add_comment(self, ticket_key: str, comment_text: str) -> bool:
        """Add a comment to a ticket."""
        try:
            self.jira.add_comment(ticket_key, comment_text)
            return True
        except Exception as e:
            raise Exception(f"Failed to add comment to {ticket_key}: {str(e)}")

    def get_available_projects(self) -> List[Dict[str, str]]:
        """Get list of available projects."""
        try:
            projects = self.jira.projects()
            return [{'key': p.key, 'name': p.name} for p in projects]
        except Exception as e:
            raise Exception(f"Failed to get projects: {str(e)}")

