
from .base_adapter import BaseProviderAdapter

class GmailAdapter(BaseProviderAdapter):
    """Gmail provider adapter - Implementation pending"""
    
    def get_provider_name(self) -> str:
        return "Gmail"
    
    def get_login_url(self) -> str:
        return "https://mail.google.com"
    
    def get_main_url(self) -> str:
        return "https://mail.google.com/mail/u/0/#inbox"
    
    def login(self, username: str, password: str) -> bool:
        raise NotImplementedError("Gmail adapter not implemented yet")
    
    def logout(self) -> bool:
        raise NotImplementedError("Gmail adapter not implemented yet")