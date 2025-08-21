from .base_adapter import BaseProviderAdapter

class OutlookAdapter(BaseProviderAdapter):
    """Outlook provider adapter - Implementation pending"""
    
    def get_provider_name(self) -> str:
        return "Outlook"
    
    def get_login_url(self) -> str:
        return "https://outlook.live.com"
    
    def get_main_url(self) -> str:
        return "https://outlook.live.com/mail/inbox"
    
    def login(self, username: str, password: str) -> bool:
        raise NotImplementedError("Outlook adapter not implemented yet")
    
    def logout(self) -> bool:
        raise NotImplementedError("Outlook adapter not implemented yet")
