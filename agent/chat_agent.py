"""
Chat agent for JIRA operations.
Manages conversation flow and integrates with Langchain and Ollama.
"""
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage
from typing import Optional
from config import settings
from jira_client import JiraClient
from agent.tools import create_jira_tools


class JiraChatAgent:
    """Interactive chat agent for JIRA operations."""
    
    def __init__(self):
        """Initialize the chat agent with LLM and tools."""
        print("[DEBUG] Initializing JiraChatAgent...")
        
        # Initialize Ollama LLM
        print(f"[DEBUG] Setting up Ollama LLM - Model: {settings.OLLAMA_MODEL}, URL: {settings.OLLAMA_BASE_URL}")
        self.llm = ChatOllama(
            base_url=settings.OLLAMA_BASE_URL,
            model=settings.OLLAMA_MODEL,
            temperature=0.7,
            num_ctx=2048  # Limit context window for faster responses
        )
        print("[DEBUG] Ollama LLM initialized")
        
        # Initialize JIRA client
        print("[DEBUG] Initializing JIRA client...")
        self.jira_client = JiraClient()
        print("[DEBUG] JIRA client initialized")
        
        # Create tools
        print("[DEBUG] Creating Langchain tools...")
        self.tools = create_jira_tools(self.jira_client, self.llm)
        print(f"[DEBUG] Created {len(self.tools)} tools")
        for tool in self.tools:
            print(f"[DEBUG]   - {tool.name}: {tool.description[:60]}...")
        
        # Bind tools to LLM
        print("[DEBUG] Binding tools to LLM...")
        self.llm_with_tools = self.llm.bind_tools(self.tools)
        print("[DEBUG] Tools bound successfully")
        
        # Create tools map for easy lookup
        self.tools_map = {tool.name: tool for tool in self.tools}
        print("[DEBUG] Agent initialized successfully")
    
    def _quick_parse_for_tool_args(self, user_input: str, tool_name: str) -> dict:
        """
        Quickly extract tool arguments using pattern matching.
        This is faster than relying on the LLM to extract parameters.
        
        Args:
            user_input: The user's query
            tool_name: The tool that needs arguments
            
        Returns:
            Dictionary of arguments for the tool
        """
        import re
        user_lower = user_input.lower()
        args = {}
        
        if tool_name == 'get_assigned_tickets':
            # Extract status filters
            statuses = []
            
            # Check for specific status keywords
            if 'open' in user_lower:
                statuses.append('Open')
            if 'in progress' in user_lower or 'in-progress' in user_lower:
                statuses.append('In Progress')
            if 'done' in user_lower:
                statuses.append('Done')
            if 'closed' in user_lower:
                statuses.append('Closed')
            if 'resolved' in user_lower:
                statuses.append('Resolved')
            if 'blocked' in user_lower or 'hold' in user_lower:
                statuses.append('Blocked/Hold')
                
            if statuses:
                args['status_filter'] = ','.join(statuses)
                print(f"[DEBUG] 🎯 Extracted status filter: {args['status_filter']}")
        
        elif tool_name == 'get_ticket_comments' or tool_name == 'summarize_ticket_comments':
            # Extract ticket key
            ticket_match = re.search(r'\b([A-Z]+-\d+)\b', user_input)
            if ticket_match:
                args['ticket_key'] = ticket_match.group(1)
                print(f"[DEBUG] 🎯 Extracted ticket key: {args['ticket_key']}")
        
        elif tool_name == 'analyze_ticket' or tool_name == 'estimate_ticket':
            # Extract ticket key
            ticket_match = re.search(r'\b([A-Z]+-\d+)\b', user_input)
            if ticket_match:
                args['ticket_key'] = ticket_match.group(1)
                print(f"[DEBUG] 🎯 Extracted ticket key: {args['ticket_key']}")
        
        return args
    
    def _detect_simple_intent(self, user_input: str) -> Optional[dict]:
        """
        Try to detect simple/common intents using fast pattern matching.
        Returns intent dict if detected, None if query is too complex for patterns.
        
        This allows us to bypass slow LLM tool calling for obvious queries.
        """
        print("[DEBUG] Checking for simple intent patterns...")
        user_lower = user_input.lower()
        
        # Pattern: Show/get my tickets as Reporter (prioritize before generic assignment)
        if any(keyword in user_lower for keyword in [
            'my reported', 'tickets i reported', 'i am the reporter', "i'm the reporter", 'where i am reporter', "where i'm the reporter", 'reported tickets', "where i'm reporter", "where i am the reporter"]):
            if any(keyword in user_lower for keyword in ['ticket', 'tickets', 'reported', 'reporter']):
                intent = {'tool_name': 'get_reported_tickets'}
                intent['args'] = self._quick_parse_for_tool_args(user_input, 'get_reported_tickets')
                print(f"[DEBUG] ⚡ Simple intent detected: {intent}")
                return intent

        # Pattern: Show/get my tickets (with optional status)
        if any(keyword in user_lower for keyword in ['my tickets', 'my assigned', 'what am i working', 'show me']):
            if any(keyword in user_lower for keyword in ['ticket', 'tickets', 'assigned', 'workload']):
                intent = {'tool_name': 'get_assigned_tickets'}
                intent['args'] = self._quick_parse_for_tool_args(user_input, 'get_assigned_tickets')
                print(f"[DEBUG] ⚡ Simple intent detected: {intent}")
                return intent
        
        # Pattern: Summarize comments (prioritize over just getting comments)
        if 'summary' in user_lower or 'summarize' in user_lower:
            if 'comment' in user_lower:
                import re
                ticket_match = re.search(r'\b([A-Z]+-\d+)\b', user_input)
                if ticket_match:
                    intent = {'tool_name': 'summarize_ticket_comments'}
                    intent['args'] = {'ticket_key': ticket_match.group(1)}
                    print(f"[DEBUG] ⚡ Simple intent detected: {intent}")
                    return intent
        
        # Pattern: Get/show comments (raw comments, not summary)
        if 'comment' in user_lower and any(kw in user_lower for kw in ['get', 'show', 'what', 'read', 'see', 'list']):
            import re
            ticket_match = re.search(r'\b([A-Z]+-\d+)\b', user_input)
            if ticket_match:
                intent = {'tool_name': 'get_ticket_comments'}
                intent['args'] = {'ticket_key': ticket_match.group(1)}
                print(f"[DEBUG] ⚡ Simple intent detected: {intent}")
                return intent
        
        # Pattern: Show/get my tickets as Developer Assigned
        if any(keyword in user_lower for keyword in ['developer assigned', 'tickets i am developer', 'i am the developer', 'where i am developer']):
            if any(keyword in user_lower for keyword in ['ticket', 'tickets', 'developer']):
                intent = {'tool_name': 'get_developer_assigned_tickets'}
                intent['args'] = self._quick_parse_for_tool_args(user_input, 'get_developer_assigned_tickets')
                print(f"[DEBUG] ⚡ Simple intent detected: {intent}")
                return intent

        # Pattern: Show/get my tickets as Assigned Pair
        if any(keyword in user_lower for keyword in ['assigned pair', 'tickets i am pair', 'i am the pair', 'where i am pair', 'pair tickets']):
            if any(keyword in user_lower for keyword in ['ticket', 'tickets', 'pair']):
                intent = {'tool_name': 'get_assigned_pair_tickets'}
                intent['args'] = self._quick_parse_for_tool_args(user_input, 'get_assigned_pair_tickets')
                print(f"[DEBUG] ⚡ Simple intent detected: {intent}")
                return intent

        print("[DEBUG] No simple pattern matched, will use LLM")
        return None
    
    def chat(self, user_input: str) -> str:
        """
        Process user input and return agent response.
        Uses hybrid approach: fast pattern matching for simple queries, LLM for complex ones.
        
        Args:
            user_input: Natural language command from user
        
        Returns:
            Agent's response
        """
        print(f"\n[DEBUG] Processing user input: '{user_input}'")
        import time
        
        try:
            # First, try fast pattern matching for simple/common queries
            simple_intent = self._detect_simple_intent(user_input)
            
            if simple_intent:
                # Execute tool directly without LLM
                print(f"[DEBUG] 🚀 Using fast path (no LLM needed)")
                tool_name = simple_intent['tool_name']
                tool_args = simple_intent.get('args', {})
                
                if tool_name in self.tools_map:
                    tool = self.tools_map[tool_name]
                    print(f"[DEBUG] 🔨 Executing tool: {tool_name} with args: {tool_args}")
                    
                    try:
                        start = time.time()
                        result = tool.invoke(tool_args)
                        elapsed = time.time() - start
                        print(f"[DEBUG] ✅ Tool executed in {elapsed:.2f}s")
                        return result
                    except Exception as e:
                        print(f"[DEBUG] ❌ Tool error: {str(e)}")
                        return f"Error executing {tool_name}: {str(e)}"
                else:
                    print(f"[DEBUG] ❌ Tool {tool_name} not found")
                    return f"Tool {tool_name} not available"
            
            # Complex query - use LLM for intelligent tool selection
            print("[DEBUG] 🧠 Using LLM path (complex query)")
            
            # Create messages for the LLM
            messages = [
                SystemMessage(content="""You are a helpful JIRA assistant that helps users manage their JIRA tickets through natural language commands.

You have access to tools to interact with JIRA. When the user asks you to do something:
1. Identify the appropriate tool to use
2. CAREFULLY EXTRACT any parameters from the user's request (like status filters, ticket keys, etc.)
3. Call the tool with the extracted parameters

IMPORTANT: 
- When user mentions status filters like "open", "in progress", "done", you MUST pass them in the status_filter parameter
- When user asks for a "summary of comments", use summarize_ticket_comments (NOT get_ticket_comments)
- When user asks to "show/get comments", use get_ticket_comments

Available tools:
- get_assigned_tickets(status_filter): Get tickets with optional status filter
- get_ticket_comments(ticket_key): Get raw comments on a specific ticket
- summarize_ticket_comments(ticket_key): Get AI summary of comments on a ticket
- create_ticket: Create a new ticket
- update_ticket_status: Update ticket status
- add_comment: Add a comment to a ticket
- analyze_ticket: Analyze a ticket and provide insights
- estimate_ticket: Estimate time for a ticket

Be concise and helpful. Format your responses clearly."""),
                HumanMessage(content=user_input)
            ]
            
            print("[DEBUG] Invoking LLM with tools...")
            print(f"[DEBUG] Message count: {len(messages)}")
            print(f"[DEBUG] Tools available: {len(self.tools)}")
            print(f"[DEBUG] This may take 30-120 seconds with local Ollama models...")
            
            # Progress indicator
            import threading
            start_time = time.time()
            
            def print_progress():
                """Print progress while waiting for LLM response."""
                while not done[0]:
                    time.sleep(10)
                    if not done[0]:
                        elapsed = time.time() - start_time
                        print(f"[DEBUG] ⏳ Still processing... {elapsed:.0f}s elapsed (this is normal for local LLMs)")
            
            done = [False]
            progress_thread = threading.Thread(target=print_progress, daemon=True)
            progress_thread.start()
            
            # Invoke LLM with tools
            try:
                response = self.llm_with_tools.invoke(messages)
                done[0] = True
                elapsed = time.time() - start_time
                print(f"[DEBUG] ✅ LLM response received in {elapsed:.2f} seconds")
                print(f"[DEBUG] Response type: {type(response)}")
            except Exception as invoke_error:
                done[0] = True
                print(f"[DEBUG] ❌ Invoke failed: {str(invoke_error)}")
                raise
            
            # Check if the LLM wants to use a tool
            if hasattr(response, 'tool_calls') and response.tool_calls:
                print(f"[DEBUG] 🔧 LLM requested {len(response.tool_calls)} tool call(s)")
                
                tool_results = []
                for i, tool_call in enumerate(response.tool_calls, 1):
                    tool_name = tool_call['name']
                    tool_args = tool_call.get('args', {})
                    print(f"[DEBUG] 🔨 Executing tool {i}/{len(response.tool_calls)}: {tool_name}")
                    print(f"[DEBUG]    Arguments: {tool_args}")
                    
                    if tool_name in self.tools_map:
                        tool = self.tools_map[tool_name]
                        try:
                            start = time.time()
                            if tool_args:
                                result = tool.invoke(tool_args)
                            else:
                                result = tool.invoke({})
                            elapsed = time.time() - start
                            print(f"[DEBUG] ✅ Tool {tool_name} completed in {elapsed:.2f}s")
                            print(f"[DEBUG]    Result preview: {result[:100]}...")
                            tool_results.append(result)
                        except Exception as e:
                            print(f"[DEBUG] ❌ Tool {tool_name} error: {str(e)}")
                            tool_results.append(f"Error executing {tool_name}: {str(e)}")
                    else:
                        print(f"[DEBUG] ❌ Tool {tool_name} not found in tools_map")
                        tool_results.append(f"Tool {tool_name} not available")
                
                # Return combined results
                final_result = "\n\n".join(tool_results)
                print(f"[DEBUG] 📤 Returning {len(tool_results)} tool result(s)")
                return final_result
            else:
                # No tool call, return the LLM response directly
                print("[DEBUG] 💬 No tool calls, LLM provided direct response")
                if hasattr(response, 'content'):
                    print(f"[DEBUG]    Response preview: {response.content[:100]}...")
                    return response.content
                print(f"[DEBUG]    Returning str representation")
                return str(response)
                
        except Exception as e:
            print(f"[DEBUG] ❌ ERROR in chat method: {str(e)}")
            import traceback
            print(f"[DEBUG] Full traceback:\n{traceback.format_exc()}")
            return f"Error processing your request: {str(e)}"
    
    def run_interactive_session(self):
        """Run an interactive chat session."""
        print("\n" + "="*60)
        print("🤖 JIRA Agent - Interactive CLI")
        print("="*60)
        print("\nWelcome! I'm your JIRA assistant. Ask me to help with your tickets.")
        print("Type 'exit' or 'quit' to end the session.\n")
        print("Examples:")
        print("  - Show me all my assigned tickets")
        print("  - Show me my open or in progress tickets")
        print("  - What are the comments on ticket PROJ-123?")
        print("  - Summarize the comments on ticket PROJ-123")
        print("  - Create a ticket for fixing login bug")
        print("  - Move ticket PROJ-123 to In Progress")
        print("  - Add comment to ticket PROJ-456")
        print("  - Analyze ticket PROJ-789")
        print("  - Estimate time for ticket PROJ-101")
        print("\n" + "="*60 + "\n")
        
        while True:
            try:
                user_input = input("You: ").strip()
                
                if not user_input:
                    continue
                
                if user_input.lower() in ['exit', 'quit', 'bye']:
                    print("\n👋 Goodbye! Have a great day!")
                    break
                
                print("\n🤖 Agent:")
                response = self.chat(user_input)
                print(response)
                print("\n" + "-"*60 + "\n")
                
            except KeyboardInterrupt:
                print("\n\n👋 Session interrupted. Goodbye!")
                break
            except Exception as e:
                print(f"\n❌ Error: {str(e)}\n")

