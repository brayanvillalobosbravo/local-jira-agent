# JIRA Agent - Project Requirements

## Overview
This document outlines the requirements for building an intelligent agent that assists with daily JIRA tasks using natural language commands.

## Core Functionality

The agent should provide an interactive chat interface where users can issue natural language commands to manage their JIRA workflow.

### Required Features

#### Ticket Management
- **View Assigned Tickets**: Check all tickets assigned to the user with summary and status information
- **View Reported Tickets**: Check tickets where the user is the reporter
- **Ticket Comments**: View comments on specific tickets
- **Create Tickets**: Create new JIRA tickets with title and description
- **Update Status**: Update ticket status (e.g., "In Progress", "Done", "Closed")
- **Add Comments**: Add comments to specific tickets

#### AI-Powered Features
- **Ticket Analysis**: Analyze ticket content and provide insights or suggestions
- **Time Estimation**: Estimate time required to complete tickets based on:
  - Ticket description and details
  - Context from a special context file (context.txt)
  - Historical patterns and complexity

### JIRA Integration
- Integrate with JIRA's REST API to:
  - Retrieve ticket information
  - Query assigned/reported tickets
  - Create and update tickets
  - Manage comments
  - Update ticket statuses
- Use API token authentication for secure access

## Technical Stack

### Core Technologies
- **Python** - Primary programming language
- **Ollama** - Local language model runtime
- **ChatOllama** - Ollama integration for chat
- **Langchain** - LLM framework for:
  - Conversation flow management
  - Tool calling and orchestration
  - Integration with language model
- **JIRA API Library** - Python library for JIRA interactions

### Architecture Requirements
- **Modular Design**: Separate concerns into distinct modules
- **Configuration Management**: Use environment variables for credentials
- **Error Handling**: Graceful error handling and user feedback
- **Extensibility**: Easy to add new tools and capabilities

## User Interaction

### Interface
- Interactive command-line interface (CLI)
- Natural language input processing
- Clear, formatted output
- Support for common exit commands (exit, quit)

### Example Use Cases
```
User: "Show me my open tickets"
Agent: [Displays list of open tickets with key, summary, status]

User: "What are the comments on PROJ-123?"
Agent: [Displays all comments on ticket PROJ-123]

User: "Create a ticket: Fix login bug"
Agent: [Creates ticket and confirms creation]

User: "Estimate time for PROJ-456"
Agent: [Analyzes ticket and provides time estimate with reasoning]
```

## Implementation Notes

### Context File
- Maintain a `context.txt` file for estimation context
- File should contain:
  - Team velocity information
  - Complexity guidelines
  - Historical patterns
  - Project-specific details

### Configuration
- Store sensitive information in `.env` file:
  - JIRA server URL
  - User email
  - API token
  - Ollama configuration
  - Model selection

### Agent Behavior
- Use Langchain's ReAct pattern for tool selection
- LLM should intelligently choose appropriate tools
- Provide clear feedback during operations
- Handle ambiguous requests gracefully

## Success Criteria

- ✅ Successfully authenticate with JIRA API
- ✅ Retrieve and display assigned/reported tickets
- ✅ View comments on specific tickets
- ✅ Create new tickets via natural language
- ✅ Update ticket status
- ✅ Add comments to tickets
- ✅ Analyze tickets using AI
- ✅ Provide time estimations based on context
- ✅ Interactive chat experience
- ✅ Modular, maintainable code structure

## Future Enhancements (Optional)

- Web-based UI (e.g., Gradio)
- Bulk operations
- Custom JQL queries
- Sprint management
- Report generation
- Integration with other tools (Slack, Teams)
- Voice commands
