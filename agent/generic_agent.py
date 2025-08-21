"""
Generic UI Agent for cross-platform web automation.
"""

import os
import time
from typing import Dict, List, Optional, Any
from dotenv import load_dotenv
from .llm_mock import MockLLM, ParsedInstruction, ProviderType
from .providers.gmail_adapter import GmailAdapter
from .providers.outlook_adapter import OutlookAdapter


class GenericUIAgent:
    """
    Main agent class for orchestrating web automation tasks.
    
    This class coordinates between the Mock LLM for instruction parsing
    and the appropriate provider adapters for task execution.
    """
    
    def __init__(self, config: Optional[Dict] = None):
        """
        Initialize the GenericUIAgent.
        
        Args:
            config: Configuration dictionary with credentials and settings
        """
        # Load environment variables
        load_dotenv()
        
        # Initialize components
        self.llm = MockLLM()
        self.providers = {}
        self.current_provider = None
        self.config = config or {}
        
        # Load credentials from config or environment
        self.credentials = self._load_credentials()
        
        # Initialize provider adapters
        self._initialize_providers()
    
    def _load_credentials(self) -> Dict[str, Dict[str, str]]:
        """Load credentials from config or environment variables."""
        credentials = {}
        
        # Gmail credentials
        gmail_username = self.config.get('gmail_username') or os.getenv('GMAIL_USERNAME')
        gmail_password = self.config.get('gmail_password') or os.getenv('GMAIL_PASSWORD')
        
        if gmail_username and gmail_password:
            credentials['gmail'] = {
                'username': gmail_username,
                'password': gmail_password
            }
        
        # Outlook credentials
        outlook_username = self.config.get('outlook_username') or os.getenv('OUTLOOK_USERNAME')
        outlook_password = self.config.get('outlook_password') or os.getenv('OUTLOOK_PASSWORD')
        
        if outlook_username and outlook_password:
            credentials['outlook'] = {
                'username': outlook_username,
                'password': outlook_password
            }
        
        return credentials
    
    def _initialize_providers(self):
        """Initialize available provider adapters."""
        try:
            # Initialize Gmail adapter if credentials available
            if 'gmail' in self.credentials:
                self.providers[ProviderType.GMAIL] = GmailAdapter()
                print("Gmail provider initialized")
            
            # Initialize Outlook adapter if credentials available
            if 'outlook' in self.credentials:
                self.providers[ProviderType.OUTLOOK] = OutlookAdapter()
                print("Outlook provider initialized")
            
            if not self.providers:
                print("Warning: No provider adapters initialized. Please check credentials.")
                
        except Exception as e:
            print(f"Error initializing providers: {str(e)}")
    
    def execute_task(self, instruction: str) -> bool:
        """
        Execute a task based on natural language instruction.
        
        Args:
            instruction: Natural language instruction from user
            
        Returns:
            True if task executed successfully, False otherwise
        """
        try:
            print(f"Processing instruction: {instruction}")
            
            # Parse instruction using Mock LLM
            parsed = self.llm.parse_instruction(instruction)
            print(f"Parsed instruction - Provider: {parsed.provider}, Confidence: {parsed.confidence:.2f}")
            
            # Check if we have the required provider
            if parsed.provider not in self.providers:
                print(f"Provider {parsed.provider} not available. Available: {list(self.providers.keys())}")
                return False
            
            # Set current provider
            self.current_provider = self.providers[parsed.provider]
            
            # Execute tasks in priority order
            sorted_tasks = sorted(parsed.tasks, key=lambda x: x.priority)
            
            for task in sorted_tasks:
                print(f"Executing task: {task.task_type} -> {task.target}")
                
                # Check if login is required
                if not self.current_provider.is_logged_in and task.task_type.value != "login":
                    print("Login required. Attempting to login...")
                    if not self._login_to_provider(parsed.provider):
                        print("Login failed. Cannot proceed with task.")
                        return False
                
                # Execute the task
                if not self.current_provider.execute_task(task):
                    print(f"Task execution failed: {task.task_type}")
                    return False
                
                # Small delay between tasks
                time.sleep(1)
            
            print("All tasks completed successfully!")
            return True
            
        except Exception as e:
            print(f"Error executing task: {str(e)}")
            return False
    
    def _login_to_provider(self, provider_type: ProviderType) -> bool:
        """Login to the specified provider using stored credentials."""
        try:
            if provider_type == ProviderType.GMAIL:
                creds = self.credentials.get('gmail')
                if not creds:
                    print("Gmail credentials not found")
                    return False
                
                return self.current_provider.login(creds['username'], creds['password'])
                
            elif provider_type == ProviderType.OUTLOOK:
                creds = self.credentials.get('outlook')
                if not creds:
                    print("Outlook credentials not found")
                    return False
                
                return self.current_provider.login(creds['username'], creds['password'])
            
            else:
                print(f"Login not implemented for provider: {provider_type}")
                return False
                
        except Exception as e:
            print(f"Error during login: {str(e)}")
            return False
    
    def get_provider_status(self) -> Dict[str, Any]:
        """Get status information for all providers."""
        status = {}
        
        for provider_type, provider in self.providers.items():
            try:
                provider_status = {
                    'name': provider.get_provider_name(),
                    'logged_in': provider.is_logged_in,
                    'current_url': provider.current_url
                }
                
                # Get additional provider-specific information
                if provider.is_logged_in:
                    try:
                        if hasattr(provider, 'get_unread_count'):
                            provider_status['unread_count'] = provider.get_unread_count()
                        
                        if hasattr(provider, 'get_folders'):
                            provider_status['folders'] = provider.get_folders()
                    except Exception as e:
                        provider_status['error'] = str(e)
                
                status[provider_type.value] = provider_status
                
            except Exception as e:
                status[provider_type.value] = {'error': str(e)}
        
        return status
    
    def logout_from_provider(self, provider_type: Optional[ProviderType] = None) -> bool:
        """Logout from the specified provider or current provider."""
        try:
            if provider_type:
                provider = self.providers.get(provider_type)
            else:
                provider = self.current_provider
            
            if not provider:
                print("No provider specified or available")
                return False
            
            if not provider.is_logged_in:
                print(f"Not logged in to {provider.get_provider_name()}")
                return True
            
            success = provider.logout()
            if success:
                print(f"Successfully logged out from {provider.get_provider_name()}")
            
            return success
            
        except Exception as e:
            print(f"Error during logout: {str(e)}")
            return False
    
    def get_suggestions(self, partial_instruction: str) -> List[str]:
        """Get suggestions for completing a partial instruction."""
        return self.llm.get_suggestions(partial_instruction)
    
    def test_provider_connection(self, provider_type: ProviderType) -> bool:
        """Test connection to a specific provider."""
        try:
            if provider_type not in self.providers:
                print(f"Provider {provider_type} not available")
                return False
            
            provider = self.providers[provider_type]
            
            # Try to navigate to the main URL
            provider.driver.get(provider.get_main_url())
            time.sleep(3)
            
            # Check if we can access the page
            if provider_type == ProviderType.GMAIL:
                success = "mail.google.com" in provider.driver.current_url
            elif provider_type == ProviderType.OUTLOOK:
                success = "outlook.live.com" in provider.driver.current_url
            else:
                success = True
            
            if success:
                print(f"Connection test successful for {provider.get_provider_name()}")
            else:
                print(f"Connection test failed for {provider.get_provider_name()}")
            
            return success
            
        except Exception as e:
            print(f"Error testing provider connection: {str(e)}")
            return False
    
    def close_all_providers(self):
        """Close all provider adapters and clean up resources."""
        for provider_type, provider in self.providers.items():
            try:
                provider.close()
                print(f"Closed {provider.get_provider_name()} provider")
            except Exception as e:
                print(f"Error closing {provider.get_provider_name()}: {str(e)}")
        
        self.providers.clear()
        self.current_provider = None
    
    def __enter__(self):
        """Context manager entry."""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.close_all_providers()

