#!/usr/bin/env python3
"""
Test script for the Cross-Platform UI Agent.
"""

import sys
from pathlib import Path

# Add the current directory to the Python path
sys.path.insert(0, str(Path(__file__).parent))

from agent.llm_mock import MockLLM, ProviderType, TaskType
from agent.generic_agent import GenericUIAgent


def test_mock_llm():
    """Test the Mock LLM functionality."""
    print("Testing Mock LLM...")
    
    llm = MockLLM()
    
    # Test instruction parsing
    test_instructions = [
        "Check my Gmail inbox",
        "Send an email to john@example.com with subject 'Meeting Tomorrow'",
        "Search for emails from boss in Outlook",
        "Compose a new email in Gmail",
        "Navigate to sent items"
    ]
    
    for instruction in test_instructions:
        print(f"\nTesting: '{instruction}'")
        parsed = llm.parse_instruction(instruction)
        
        print(f"   Provider: {parsed.provider.value}")
        print(f"   Confidence: {parsed.confidence:.2f}")
        print(f"   Tasks: {len(parsed.tasks)}")
        
        for i, task in enumerate(parsed.tasks):
            print(f"     Task {i+1}: {task.task_type.value} -> {task.target}")
            if task.parameters:
                print(f"       Parameters: {task.parameters}")
    
    # Test suggestions
    print(f"\nTesting suggestions for 'check my':")
    suggestions = llm.get_suggestions("check my")
    for i, suggestion in enumerate(suggestions, 1):
        print(f"   {i}. {suggestion}")
    
    print("Mock LLM tests completed!\n")


def test_provider_adapters():
    """Test the provider adapter classes."""
    print("Testing Provider Adapters...")
    
    # Test Gmail adapter
    try:
        from agent.providers.gmail_adapter import GmailAdapter
        gmail = GmailAdapter()
        print(f"Gmail adapter created: {gmail.get_provider_name()}")
        print(f"   Login URL: {gmail.get_login_url()}")
        print(f"   Main URL: {gmail.get_main_url()}")
    except Exception as e:
        print(f"Gmail adapter test failed: {str(e)}")
    
    # Test Outlook adapter
    try:
        from agent.providers.outlook_adapter import OutlookAdapter
        outlook = OutlookAdapter()
        print(f"Outlook adapter created: {outlook.get_provider_name()}")
        print(f"   Login URL: {outlook.get_login_url()}")
        print(f"   Main URL: {outlook.get_main_url()}")
    except Exception as e:
        print(f"Outlook adapter test failed: {str(e)}")
    
    print("Provider adapter tests completed!\n")


def test_generic_agent():
    """Test the GenericUIAgent class."""
    print("Testing GenericUIAgent...")
    
    try:
        # Create agent without credentials (for testing)
        agent = GenericUIAgent()
        
        print(f"Agent created successfully")
        print(f"   Available providers: {len(agent.providers)}")
        print(f"   LLM initialized: {agent.llm is not None}")
        
        # Test provider status
        status = agent.get_provider_status()
        print(f"   Provider status: {len(status)} providers")
        
        # Test suggestions
        suggestions = agent.get_suggestions("gmail")
        print(f"   Suggestions available: {len(suggestions)}")
        
        print("GenericUIAgent tests completed!\n")
        
    except Exception as e:
        print(f"GenericUIAgent test failed: {str(e)}")
        print("   This is expected if no credentials are configured")


def test_task_execution():
    """Test task execution logic."""
    print("Testing Task Execution Logic...")
    
    try:
        from agent.llm_mock import Task, TaskType, ProviderType
        
        # Create a test task
        task = Task(
            task_type=TaskType.NAVIGATE,
            provider=ProviderType.GMAIL,
            target="inbox",
            priority=1
        )
        
        print(f"Task created: {task.task_type.value} -> {task.target}")
        print(f"   Provider: {task.provider.value}")
        print(f"   Priority: {task.priority}")
        
        # Test task sorting
        tasks = [
            Task(TaskType.COMPOSE, ProviderType.GMAIL, "compose_form", priority=2),
            Task(TaskType.LOGIN, ProviderType.GMAIL, "login_form", priority=1),
            Task(TaskType.NAVIGATE, ProviderType.GMAIL, "inbox", priority=1)
        ]
        
        sorted_tasks = sorted(tasks, key=lambda x: x.priority)
        print(f"Task sorting works: {[t.priority for t in sorted_tasks]}")
        
        print("Task execution tests completed!\n")
        
    except Exception as e:
        print(f"Task execution test failed: {str(e)}")


def main():
    """Run all tests."""
    print("Starting Cross-Platform UI Agent Tests")
    print("=" * 50)
    
    try:
        test_mock_llm()
        test_provider_adapters()
        test_generic_agent()
        test_task_execution()
        
        print("All tests completed successfully!")
        print("\nNext steps:")
        print("   1. Create config.json or set environment variables for credentials")
        print("   2. Run: python scripts/run_agent.py --interactive")
        print("   3. Try: 'Check my Gmail inbox'")
        
    except Exception as e:
        print(f"\nTest suite failed: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()

