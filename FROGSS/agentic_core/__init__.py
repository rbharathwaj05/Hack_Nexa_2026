# agentic_core/__init__.py
"""
Agentic Core Module
Decision engine with deterministic rules, validation, and explainability.
"""

__version__ = "1.0.0"
__all__ = ["agent", "contracts", "rules", "agent_core", "validate_input", "agent_decide"]

from agentic_core.agent.agent_core import agent_decide, validate_input

