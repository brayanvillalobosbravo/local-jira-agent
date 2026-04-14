"""
JIRA Agent - Main Entry Point
An interactive CLI agent for managing JIRA tickets using natural language.
"""
import sys
from config import settings
from agent import JiraChatAgent


def main():
    """Main entry point for the JIRA Agent."""
    print("\n[DEBUG] ========== JIRA AGENT STARTUP ==========")
    print("[DEBUG] Python version:", sys.version)
    print("\n🚀 Starting JIRA Agent...")
    
    # Validate configuration
    print("\n📋 Validating configuration...")
    print("[DEBUG] Calling settings.validate()...")
    if not settings.validate():
        print("\n❌ Configuration validation failed!")
        print("Please check your .env file and ensure all required variables are set.")
        print("Refer to .env.example for the required format.")
        print("[DEBUG] Exiting with code 1")
        sys.exit(1)
    
    print("✓ Configuration validated")
    
    # Initialize and run agent
    try:
        print("\n🔧 Initializing JIRA Agent...")
        print("[DEBUG] Creating JiraChatAgent instance...")
        agent = JiraChatAgent()
        print("✓ Agent initialized successfully\n")
        
        # Run interactive session
        print("[DEBUG] Starting run_interactive_session()...")
        agent.run_interactive_session()
        
    except KeyboardInterrupt:
        print("\n[DEBUG] KeyboardInterrupt in main()")
        print("\n👋 Interrupted by user. Goodbye!")
        sys.exit(0)
    except Exception as e:
        print(f"\n[DEBUG] Exception in main(): {str(e)}")
        import traceback
        print(f"[DEBUG] Full traceback:\n{traceback.format_exc()}")
        print(f"\n❌ Fatal error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()

