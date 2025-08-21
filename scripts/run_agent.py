#!/usr/bin/env python3
"""
Command-line interface for the Cross-Platform UI Agent.
"""

import argparse
import sys
import os
import json
from pathlib import Path

# Add the parent directory to the Python path to import the agent module
sys.path.insert(0, str(Path(__file__).parent.parent))

from agent.generic_agent import GenericUIAgent
from agent.llm_mock import ProviderType


def print_banner():
    """Print the application banner."""
    banner = """
╔══════════════════════════════════════════════════════════════╗
║                 Cross-Platform UI Agent                      ║
║                                                              ║
║  Intelligent web automation with LLM-driven task execution   ║
╚══════════════════════════════════════════════════════════════╝
"""
    print(banner)


def print_help():
    """Print help information."""
    help_text = """
Available Commands:
------------------
help                    - Show this help message
status                  - Show provider status
test <provider>        - Test connection to a provider
login <provider>       - Login to a specific provider
logout <provider>      - Logout from a specific provider
suggest <partial>      - Get suggestions for completing an instruction
quit, exit             - Exit the application

Examples:
---------
> Check my Gmail inbox
> Send an email to john@example.com with subject "Meeting Tomorrow"
> Search for emails from boss in Outlook
> status
> test gmail
> suggest "check my"

Providers: gmail, outlook
"""
    print(help_text)


def print_status(agent: GenericUIAgent):
    """Print the status of all providers."""
    print("\n Provider Status:")
    print("=" * 50)
    
    status = agent.get_provider_status()
    
    if not status:
        print(" No providers available")
        return
    
    for provider_name, provider_status in status.items():
        print(f"\n {provider_name.upper()}:")
        
        if 'error' in provider_status:
            print(f"    Error: {provider_status['error']}")
            continue
        
        print(f"    Name: {provider_status['name']}")
        print(f"    Logged In: {'✅ Yes' if provider_status['logged_in'] else '❌ No'}")
        print(f"    Current URL: {provider_status.get('current_url', 'N/A')}")
        
        if provider_status.get('logged_in'):
            if 'unread_count' in provider_status:
                print(f"   📬 Unread Emails: {provider_status['unread_count']}")
            
            if 'folders' in provider_status:
                folders = provider_status['folders']
                if folders:
                    print(f"   📁 Folders: {', '.join(folders[:5])}")
                    if len(folders) > 5:
                        print(f"      ... and {len(folders) - 5} more")
    
    print("\n" + "=" * 50)


def test_provider(agent: GenericUIAgent, provider_name: str):
    """Test connection to a specific provider."""
    try:
        provider_type = ProviderType(provider_name.lower())
        print(f"\n🧪 Testing connection to {provider_name}...")
        
        success = agent.test_provider_connection(provider_type)
        
        if success:
            print(f"✅ Connection test successful for {provider_name}")
        else:
            print(f"❌ Connection test failed for {provider_name}")
            
    except ValueError:
        print(f"❌ Unknown provider: {provider_name}")
        print("Available providers: gmail, outlook")


def login_provider(agent: GenericUIAgent, provider_name: str):
    """Login to a specific provider."""
    try:
        provider_type = ProviderType(provider_name.lower())
        print(f"\n Logging into {provider_name}...")
        
        # This will trigger automatic login if credentials are available
        success = agent.test_provider_connection(provider_type)
        
        if success:
            print(f"✅ Successfully connected to {provider_name}")
        else:
            print(f"❌ Failed to connect to {provider_name}")
            
    except ValueError:
        print(f"❌ Unknown provider: {provider_name}")
        print("Available providers: gmail, outlook")


def logout_provider(agent: GenericUIAgent, provider_name: str):
    """Logout from a specific provider."""
    try:
        provider_type = ProviderType(provider_name.lower())
        print(f"\n Logging out from {provider_name}...")
        
        success = agent.logout_from_provider(provider_type)
        
        if success:
            print(f"✅ Successfully logged out from {provider_name}")
        else:
            print(f"❌ Failed to logout from {provider_name}")
            
    except ValueError:
        print(f"❌ Unknown provider: {provider_name}")
        print("Available providers: gmail, outlook")


def get_suggestions(agent: GenericUIAgent, partial: str):
    """Get suggestions for completing a partial instruction."""
    print(f"\n💡 Suggestions for '{partial}':")
    print("-" * 40)
    
    suggestions = agent.get_suggestions(partial)
    
    if suggestions:
        for i, suggestion in enumerate(suggestions, 1):
            print(f"{i}. {suggestion}")
    else:
        print("No suggestions available")
    
    print("-" * 40)


def interactive_mode(agent: GenericUIAgent):
    """Run the agent in interactive mode."""
    print("\n Interactive Mode - Type your instructions or commands")
    print("Type 'help' for available commands, 'quit' to exit")
    print("-" * 60)
    
    while True:
        try:
            user_input = input("\n🤖 Agent > ").strip()
            
            if not user_input:
                continue
            
            # Check for commands
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("👋 Goodbye!")
                break
            
            elif user_input.lower() == 'help':
                print_help()
                continue
            
            elif user_input.lower() == 'status':
                print_status(agent)
                continue
            
            elif user_input.lower().startswith('test '):
                provider = user_input[5:].strip()
                test_provider(agent, provider)
                continue
            
            elif user_input.lower().startswith('login '):
                provider = user_input[6:].strip()
                login_provider(agent, provider)
                continue
            
            elif user_input.lower().startswith('logout '):
                provider = user_input[7:].strip()
                logout_provider(agent, provider)
                continue
            
            elif user_input.lower().startswith('suggest '):
                partial = user_input[8:].strip()
                get_suggestions(agent, partial)
                continue
            
            # Execute the instruction
            print(f"\n Executing: {user_input}")
            print("-" * 40)
            
            success = agent.execute_task(user_input)
            
            if success:
                print("✅ Task completed successfully!")
            else:
                print("❌ Task failed")
            
            print("-" * 40)
            
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Error: {str(e)}")


def main():
    """Main function."""
    parser = argparse.ArgumentParser(
        description="Cross-Platform UI Agent - Intelligent web automation",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s "Check my Gmail inbox"
  %(prog)s "Send email to john@example.com with subject 'Meeting'"
  %(prog)s --interactive
  %(prog)s --status
        """
    )
    
    parser.add_argument(
        'instruction',
        nargs='?',
        help='Natural language instruction to execute'
    )
    
    parser.add_argument(
        '--interactive', '-i',
        action='store_true',
        help='Run in interactive mode'
    )
    
    parser.add_argument(
        '--status', '-s',
        action='store_true',
        help='Show provider status and exit'
    )
    
    parser.add_argument(
        '--config', '-c',
        help='Path to configuration file'
    )
    
    parser.add_argument(
        '--test-provider',
        choices=['gmail', 'outlook'],
        help='Test connection to a specific provider'
    )
    
    args = parser.parse_args()
    
    # Print banner
    print_banner()
    
    try:
        # Load configuration if specified
        config = {}
        if args.config:
            config_path = Path(args.config)
            if config_path.exists():
                with open(config_path, 'r') as f:
                    config = json.load(f)
                print(f"📁 Loaded configuration from {config_path}")
            else:
                print(f"  Configuration file not found: {config_path}")
        
        # Initialize the agent
        print(" Initializing Cross-Platform UI Agent...")
        agent = GenericUIAgent(config=config)
        
        # Handle different modes
        if args.status:
            print_status(agent)
            return
        
        elif args.test_provider:
            test_provider(agent, args.test_provider)
            return
        
        elif args.interactive:
            interactive_mode(agent)
            return
        
        elif args.instruction:
            print(f" Executing instruction: {args.instruction}")
            print("-" * 50)
            
            success = agent.execute_task(args.instruction)
            
            if success:
                print("✅ Task completed successfully!")
            else:
                print("❌ Task failed")
                sys.exit(1)
        
        else:
            # No arguments provided, show help
            print_help()
            print("\n Try one of these examples:")
            print("  python scripts/run_agent.py 'Check my Gmail inbox'")
            print("  python scripts/run_agent.py --interactive")
            print("  python scripts/run_agent.py --status")
    
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
    except Exception as e:
        print(f"\n Fatal error: {str(e)}")
        sys.exit(1)
    finally:
        # Clean up
        try:
            if 'agent' in locals():
                agent.close_all_providers()
        except:
            pass


if __name__ == "__main__":
    main()

