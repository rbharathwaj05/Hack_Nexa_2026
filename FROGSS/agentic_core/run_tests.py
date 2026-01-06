# agentic_core/run_tests.py
"""
Test runner for agentic_core module.
Runs the agent core decision engine test suite.
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(__file__))

from tests.test_agent_core import TestAgentCore

if __name__ == "__main__":
    success = TestAgentCore.run_all_tests()
    sys.exit(0 if success else 1)
