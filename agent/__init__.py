"""
Cross-Platform UI Agent
"""
__version__ = "0.1.0"
__author__ = "Cross-Platform UI Agent Team"
__description__ = "Intelligent web automation agent with LLM-driven task execution"
from .generic_agent import GenericUIAgent
from .llm_mock import MockLLM
__all__ = ["GenericUIAgent", "MockLLM"]

