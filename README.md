# JIRA Agent

An intelligent agent that helps manage JIRA tasks using natural language commands. Built with Langchain and Ollama for seamless integration with your JIRA workflow.

## Features

### Core Capabilities
- ⚡ **Fast JIRA operations** (~1-2 seconds) using intelligent intent detection
- 📋 **View tickets**: Get assigned, reported, or developer-assigned tickets with status filtering
- 💬 **Comments**: View and add comments to specific tickets
- ✨ **Create & Update**: Create new tickets and update ticket status (In Progress, Done, etc.)
- 🧠 **AI Analysis**: Analyze tickets and provide insights based on content
- ⏱️ **Time Estimation**: Estimate time required for tickets using context file
- 🐛 **Debug Mode**: Comprehensive debug output to track agent progress

### Interface Options
- **CLI**: Interactive command-line interface (default)
- **Gradio UI**: Web-based chat interface (use `app_gradio.py`)

> 💡 **Performance Note**: The agent uses LLM-based tool calling where the AI model intelligently decides which tools to use. Response time varies based on the Ollama model selected (1-30 seconds). Progress indicators show the agent is working.

## Prerequisites

- **Python 3.9 or higher**
- **Ollama** installed and running locally ([Download](https://ollama.ai))
- **JIRA account** with API access
- **JIRA API Token** ([Generate here](https://id.atlassian.com/manage-profile/security/api-tokens))

## Quick Start

### 1. Clone and Install

```powershell
# Clone repository (if not already)
cd c:\dev\POC\jira-agent

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure JIRA

Copy the example environment file and edit with your credentials:

```powershell
Copy-Item .env.example .env
```

Edit `.env` file:
```env
JIRA_SERVER=https://your-domain.atlassian.net
JIRA_EMAIL=your-email@example.com
JIRA_API_TOKEN=your-api-token-here
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=qwen3:4b
CONTEXT_FILE_PATH=./context.txt
```

### 3. Set Up Ollama

Install Ollama and start the service:

```powershell
# Start Ollama service
ollama serve

# In a new terminal, pull recommended model
ollama pull qwen3:4b
```

**Model Recommendations:**
- `qwen3:4b` - Fast, lightweight (RECOMMENDED for development)
- `mistral` - Balanced performance
- `qwen3.5:9b` - Highest quality (slower)

## Usage

### CLI Interface (Default)

Run the interactive CLI:
```powershell
python main.py
```

### Gradio Web Interface

Run the web-based chat interface:
```powershell
python app_gradio.py
```

Then open your browser to the displayed URL (typically http://localhost:7860).

### Example Commands

**View Tickets:**
- "Show me all my assigned tickets"
- "Show my open tickets"
- "What tickets am I working on?"
- "List my In Progress tickets"
- "Show tickets I reported"

**Comments:**
- "What are the comments on ticket PROJ-123?"
- "Show me comments for PROJ-456"
- "Add comment 'Working on this' to ticket PROJ-123"
- "Comment on PROJ-789: 'Fixed the login issue'"

**Create & Update:**
- "Create a ticket titled 'Fix login bug' with description 'Users cannot login'"
- "Create a new ticket: Add dark mode support"
- "Move ticket PROJ-123 to In Progress"
- "Update PROJ-456 status to Done"

**Analysis & Estimation:**
- "Analyze ticket PROJ-456 and give me insights"
- "What can you tell me about PROJ-789?"
- "Estimate time for ticket PROJ-123"
- "How long will PROJ-456 take?"

**Exit:**
Type `exit`, `quit`, or press `Ctrl+C` to end the session.

## Available Tools

The agent has access to the following JIRA tools:

1. **get_assigned_tickets** - Get tickets assigned to you (with optional status filter)
2. **get_reported_tickets** - Get tickets you reported (with optional status filter)
3. **get_developer_assigned_tickets** - Get tickets assigned to specific developers
4. **get_ticket_comments** - View comments on a specific ticket
5. **summarize_ticket_comments** - Get a summary of ticket comments
6. **create_ticket** - Create a new JIRA ticket
7. **update_ticket_status** - Update ticket status
8. **add_comment** - Add a comment to a ticket
9. **analyze_ticket** - AI-powered ticket analysis
10. **estimate_ticket** - Estimate time required using context file

## Project Structure

```
jira-agent/
├── main.py                  # CLI entry point
├── app_gradio.py           # Gradio web UI entry point
├── demo_ollama.py          # Demo script for testing Ollama
├── requirements.txt        # Python dependencies
├── .env.example           # Environment template
├── .env                   # Your configuration (not in git)
├── context.txt            # Context for AI estimations
│
├── config/
│   ├── __init__.py
│   └── settings.py        # Configuration management & validation
│
├── jira_client/
│   ├── __init__.py
│   └── client.py         # JIRA API integration layer
│
├── agent/
│   ├── __init__.py
│   ├── chat_agent.py     # Main agent logic & conversation flow
│   └── tools.py          # Langchain tools for JIRA operations
│
└── utils/
    ├── __init__.py
    └── helpers.py        # Utility functions
```

## Architecture

### Components

**Configuration Layer** (`config/`)
- Loads environment variables from `.env`
- Validates JIRA credentials
- Manages context file for estimations

**JIRA Client** (`jira_client/`)
- Handles authentication using API tokens
- Provides methods for all JIRA operations
- Error handling and connection management

**Agent Layer** (`agent/`)
- **chat_agent.py**: Manages conversation flow and LLM interaction
- **tools.py**: Defines Langchain tools that the agent can use
- Uses ReAct pattern for decision-making

**Utilities** (`utils/`)
- Helper functions for formatting and text processing

### How It Works

1. User enters natural language command
2. Agent uses Ollama LLM to understand intent
3. LLM decides which tool(s) to use
4. Agent executes tool(s) via JIRA API
5. Results are formatted and returned to user

## Context File

The `context.txt` file is used by the estimation tool to provide domain-specific context. Edit this file to include:
- Team velocity information
- Complexity guidelines
- Historical data
- Project-specific constraints

Example:
```
Our team typically completes:
- Simple bugs: 2-4 hours
- Medium features: 1-2 days
- Complex features: 3-5 days

Consider technical debt and testing time.
```

## Troubleshooting

### Common Issues

**"Configuration validation failed"**
- Ensure `.env` file exists and contains all required variables
- Verify JIRA credentials are correct
- Check JIRA_SERVER URL format (https://your-domain.atlassian.net)

**"Connection to Ollama failed"**
- Ensure Ollama is running: `ollama serve`
- Check OLLAMA_BASE_URL is correct (default: http://localhost:11434)
- Verify model is pulled: `ollama list`

**"JIRA API error"**
- Verify your API token is valid
- Check your JIRA email is correct
- Ensure you have permissions for the requested operation

**Slow responses**
- Try a smaller/faster model (qwen3:4b)
- Reduce context window size in agent configuration
- Check Ollama resource usage

## Development

### Installing in Development Mode

```powershell
# Create virtual environment
python -m venv .venv

# Activate virtual environment
.\.venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
```

### Adding New Tools

1. Define tool function in `agent/tools.py`
2. Add `@tool` decorator with clear description
3. Implement JIRA API method in `jira_client/client.py` if needed
4. Tool is automatically available to agent

### Testing

```powershell
# Run demo to test Ollama connection
python demo_ollama.py

# Run main agent
python main.py
```

## Technology Stack

- **Python 3.9+** - Core language
- **Langchain** - LLM framework and agent orchestration
- **Ollama** - Local LLM runtime
- **ChatOllama** - Ollama integration for Langchain
- **JIRA Python Library** - JIRA API client
- **python-dotenv** - Environment configuration
- **Gradio** - Web UI (optional)

## Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

MIT License - see LICENSE file for details

## Support

For issues and questions:
- Check [Troubleshooting](#troubleshooting) section
- Review [context.txt](context.txt) for estimation context
- Check Ollama documentation: https://ollama.ai
- Check JIRA API documentation: https://developer.atlassian.com/cloud/jira/platform/rest/v3/

## Roadmap

Potential future enhancements:
- [ ] Bulk operations support
- [ ] Custom JQL query support
- [ ] Sprint management
- [ ] Report generation
- [ ] Slack/Teams integration
- [ ] Voice command support
- [ ] Multi-project support

---

**Built with ❤️ using Langchain and Ollama**

