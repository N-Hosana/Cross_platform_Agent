"""
Mock LLM for instruction parsing and task decomposition.
"""

import re
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
from enum import Enum


class TaskType(Enum):
    """Types of tasks that can be performed."""
    NAVIGATE = "navigate"
    CLICK = "click"
    TYPE = "type"
    SCROLL = "scroll"
    WAIT = "wait"
    EXTRACT = "extract"
    COMPOSE = "compose"
    SEARCH = "search"
    LOGIN = "login"
    LOGOUT = "logout"


class ProviderType(Enum):
    """Supported provider types."""
    GMAIL = "gmail"
    OUTLOOK = "outlook"
    GENERIC = "generic"


@dataclass
class Task:
    """Represents a single task to be executed."""
    task_type: TaskType
    provider: ProviderType
    target: str
    value: Optional[str] = None
    parameters: Optional[Dict] = None
    priority: int = 1


@dataclass
class ParsedInstruction:
    """Result of parsing a natural language instruction."""
    provider: ProviderType
    tasks: List[Task]
    confidence: float
    raw_instruction: str


class MockLLM:
    """
    Mock LLM that simulates intelligent instruction parsing.
    
    This class provides methods to parse natural language instructions
    and convert them into executable tasks for the UI agent.
    """
    
    def __init__(self):
        """Initialize the MockLLM with predefined patterns and rules."""
        self.provider_patterns = {
            ProviderType.GMAIL: [
                r"gmail|google\s*mail|googlemail",
                r"check\s+(?:my\s+)?gmail|read\s+(?:my\s+)?gmail",
                r"send\s+(?:an\s+)?email\s+(?:via\s+)?gmail",
                r"compose\s+(?:an\s+)?email\s+(?:in\s+)?gmail"
            ],
            ProviderType.OUTLOOK: [
                r"outlook|microsoft\s*mail|hotmail|live\.com",
                r"check\s+(?:my\s+)?outlook|read\s+(?:my\s+)?outlook",
                r"send\s+(?:an\s+)?email\s+(?:via\s+)?outlook",
                r"compose\s+(?:an\s+)?email\s+(?:in\s+)?outlook"
            ]
        }
        
        self.task_patterns = {
            TaskType.LOGIN: [
                r"login|sign\s*in|log\s*in|authenticate",
                r"access\s+my\s+account|open\s+my\s+account"
            ],
            TaskType.NAVIGATE: [
                r"go\s+to|navigate\s+to|open|visit|access",
                r"check\s+inbox|read\s+emails|view\s+messages"
            ],
            TaskType.COMPOSE: [
                r"compose|write|create|draft|send\s+(?:an\s+)?email",
                r"new\s+email|new\s+message"
            ],
            TaskType.SEARCH: [
                r"search|find|look\s+for|locate",
                r"filter|sort|organize"
            ],
            TaskType.EXTRACT: [
                r"get|extract|read|copy|download",
                r"save|export|backup"
            ]
        }
    
    def parse_instruction(self, instruction: str) -> ParsedInstruction:
        """
        Parse a natural language instruction into structured tasks.
        
        Args:
            instruction: Natural language instruction from user
            
        Returns:
            ParsedInstruction object containing provider and task list
        """
        instruction = instruction.lower().strip()
        
        # Determine provider
        provider = self._detect_provider(instruction)
        
        # Parse tasks
        tasks = self._parse_tasks(instruction, provider)
        
        # Calculate confidence based on pattern matches
        confidence = self._calculate_confidence(instruction, provider, tasks)
        
        return ParsedInstruction(
            provider=provider,
            tasks=tasks,
            confidence=confidence,
            raw_instruction=instruction
        )
    
    def _detect_provider(self, instruction: str) -> ProviderType:
        """Detect which provider the instruction is targeting."""
        for provider, patterns in self.provider_patterns.items():
            for pattern in patterns:
                if re.search(pattern, instruction, re.IGNORECASE):
                    return provider
        
        # Default to generic if no specific provider detected
        return ProviderType.GENERIC
    
    def _parse_tasks(self, instruction: str, provider: ProviderType) -> List[Task]:
        """Parse the instruction into a list of executable tasks."""
        tasks = []
        
        # Detect task types
        for task_type, patterns in self.task_patterns.items():
            for pattern in patterns:
                if re.search(pattern, instruction, re.IGNORECASE):
                    task = self._create_task(task_type, instruction, provider)
                    if task:
                        tasks.append(task)
        
        # If no specific tasks detected, create a default navigation task
        if not tasks:
            tasks.append(Task(
                task_type=TaskType.NAVIGATE,
                provider=provider,
                target="main_page",
                priority=1
            ))
        
        return tasks
    
    def _create_task(self, task_type: TaskType, instruction: str, provider: ProviderType) -> Optional[Task]:
        """Create a specific task based on type and instruction."""
        if task_type == TaskType.LOGIN:
            return Task(
                task_type=task_type,
                provider=provider,
                target="login_form",
                priority=1
            )
        
        elif task_type == TaskType.NAVIGATE:
            # Extract navigation target
            if "inbox" in instruction:
                target = "inbox"
            elif "compose" in instruction or "new" in instruction:
                target = "compose_page"
            elif "sent" in instruction:
                target = "sent_items"
            else:
                target = "main_page"
            
            return Task(
                task_type=task_type,
                provider=provider,
                target=target,
                priority=1
            )
        
        elif task_type == TaskType.COMPOSE:
            # Extract email details
            to_match = re.search(r"to\s+([a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})", instruction)
            subject_match = re.search(r"subject\s+['\"]([^'\"]+)['\"]", instruction)
            body_match = re.search(r"body\s+['\"]([^'\"]+)['\"]", instruction)
            
            parameters = {}
            if to_match:
                parameters["to"] = to_match.group(1)
            if subject_match:
                parameters["subject"] = subject_match.group(1)
            if body_match:
                parameters["body"] = body_match.group(1)
            
            return Task(
                task_type=task_type,
                provider=provider,
                target="compose_form",
                parameters=parameters,
                priority=2
            )
        
        elif task_type == TaskType.SEARCH:
            # Extract search query
            search_match = re.search(r"for\s+['\"]([^'\"]+)['\"]", instruction)
            query = search_match.group(1) if search_match else "all"
            
            return Task(
                task_type=task_type,
                provider=provider,
                target="search_box",
                value=query,
                priority=2
            )
        
        return None
    
    def _calculate_confidence(self, instruction: str, provider: ProviderType, tasks: List[Task]) -> float:
        """Calculate confidence score for the parsed instruction."""
        base_confidence = 0.5
        
        # Provider confidence
        if provider != ProviderType.GENERIC:
            base_confidence += 0.2
        
        # Task confidence
        if tasks:
            base_confidence += 0.2
        
        # Pattern matching confidence
        pattern_matches = 0
        total_patterns = 0
        
        for provider_patterns in self.provider_patterns.values():
            total_patterns += len(provider_patterns)
            for pattern in provider_patterns:
                if re.search(pattern, instruction, re.IGNORECASE):
                    pattern_matches += 1
        
        for task_patterns in self.task_patterns.values():
            total_patterns += len(task_patterns)
            for pattern in task_patterns:
                if re.search(pattern, instruction, re.IGNORECASE):
                    pattern_matches += 1
        
        if total_patterns > 0:
            pattern_confidence = pattern_matches / total_patterns
            base_confidence += pattern_confidence * 0.3
        
        return min(base_confidence, 1.0)
    
    def get_suggestions(self, partial_instruction: str) -> List[str]:
        """Get suggestions for completing a partial instruction."""
        suggestions = []
        
        if "gmail" in partial_instruction.lower():
            suggestions.extend([
                "Check my Gmail inbox",
                "Send an email via Gmail",
                "Compose a new email in Gmail"
            ])
        
        if "outlook" in partial_instruction.lower():
            suggestions.extend([
                "Check my Outlook inbox",
                "Send an email via Outlook",
                "Compose a new email in Outlook"
            ])
        
        if "email" in partial_instruction.lower():
            suggestions.extend([
                "Send an email to john@example.com",
                "Check my email inbox",
                "Compose a new email"
            ])
        
        return suggestions[:5]  

