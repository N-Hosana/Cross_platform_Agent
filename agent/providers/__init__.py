"""
Provider adapters for different web applications.

This module contains adapter classes that implement the interface
for specific web applications like Gmail, Outlook, etc.
"""

from .base_adapter import BaseProviderAdapter
from .gmail_adapter import GmailAdapter
from .outlook_adapter import OutlookAdapter

__all__ = ["BaseProviderAdapter", "GmailAdapter", "OutlookAdapter"]

