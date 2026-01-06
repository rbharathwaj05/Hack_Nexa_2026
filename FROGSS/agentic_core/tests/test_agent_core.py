# agentic_core/tests/test_agent_core.py
"""
Unit tests for Agent Core decision engine.
Tests determinism, rule ordering, and safe fallback behavior.
"""

import sys
import os
from datetime import datetime

# Add parent directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from agentic_core.agent.agent_core import agent_decide, validate_input
from agentic_core.agent.contracts import VALID_ACTIONS


class TestAgentCore:
    """Test suite for agent core logic"""
    
    @staticmethod
    def test_valid_input():
        """Test that valid input is accepted"""
        valid_input = {
            "timestamp": datetime.utcnow().isoformat(),
            "customer_id": "cust_001",
            "message": "Where is my order?",
            "nlp": {
                "intent": "TRACK_ORDER",
                "confidence": 0.95,
                "entities": {"order_id": "ORD_123"},
                "text": "Where is my order?"
            },
            "business_state": {
                "active_orders": 5,
                "total_revenue": 10000.0,
                "product_inventory": {"SKU_001": 50},
                "customer_sla_status": "ACTIVE",
                "recent_complaints": []
            },
            "analytics_events": []
        }
        is_valid, msg = validate_input(valid_input)
        assert is_valid, f"Valid input rejected: {msg}"
        print("✓ Valid input accepted")
    
    @staticmethod
    def test_missing_fields():
        """Test that missing fields are caught"""
        invalid_input = {
            "timestamp": datetime.utcnow().isoformat(),
            "customer_id": "cust_001",
            # Missing required fields
        }
        is_valid, msg = validate_input(invalid_input)
        assert not is_valid, "Invalid input should be rejected"
        assert "Missing fields" in msg, "Error message should mention missing fields"
        print("✓ Missing fields detected")
    
    @staticmethod
    def test_sla_breach_rule():
        """Test SLA breach rule has highest priority"""
        input_data = {
            "timestamp": datetime.utcnow().isoformat(),
            "customer_id": "cust_001",
            "message": "My order is late",
            "nlp": {
                "intent": "COMPLAINT",
                "confidence": 0.9,
                "entities": {},
                "text": "My order is late"
            },
            "business_state": {
                "active_orders": 1,
                "total_revenue": 500.0,
                "product_inventory": {"SKU_001": 100},
                "customer_sla_status": "BREACHED",  # SLA is breached
                "recent_complaints": []
            },
            "analytics_events": []
        }
        
        decision = agent_decide(input_data)
        assert decision["action"] == "ESCALATE_TO_SUPPORT", f"Expected ESCALATE_TO_SUPPORT, got {decision['action']}"
        assert decision["priority"] == 1, "SLA breach should be priority 1"
        print("✓ SLA breach rule matches correctly")
    
    @staticmethod
    def test_refund_request_rule():
        """Test refund request rule"""
        input_data = {
            "timestamp": datetime.utcnow().isoformat(),
            "customer_id": "cust_002",
            "message": "I want a refund",
            "nlp": {
                "intent": "REFUND_REQUEST",
                "confidence": 0.85,
                "entities": {"order_id": "ORD_456"},
                "text": "I want a refund"
            },
            "business_state": {
                "active_orders": 2,
                "total_revenue": 1000.0,
                "product_inventory": {"SKU_001": 50},
                "customer_sla_status": "ACTIVE",
                "recent_complaints": []
            },
            "analytics_events": []
        }
        
        decision = agent_decide(input_data)
        assert decision["action"] == "REFUND_ORDER", f"Expected REFUND_ORDER, got {decision['action']}"
        assert "ORD_456" in decision["reason"], "Decision should mention the order ID"
        print("✓ Refund request rule matches correctly")
    
    @staticmethod
    def test_track_order_rule():
        """Test track order rule"""
        input_data = {
            "timestamp": datetime.utcnow().isoformat(),
            "customer_id": "cust_003",
            "message": "Track my order",
            "nlp": {
                "intent": "TRACK_ORDER",
                "confidence": 0.92,
                "entities": {"order_id": "ORD_789"},
                "text": "Track my order"
            },
            "business_state": {
                "active_orders": 1,
                "total_revenue": 750.0,
                "product_inventory": {"SKU_001": 100},
                "customer_sla_status": "ACTIVE",
                "recent_complaints": []
            },
            "analytics_events": []
        }
        
        decision = agent_decide(input_data)
        assert decision["action"] == "TRACK_ORDER", f"Expected TRACK_ORDER, got {decision['action']}"
        assert "ORD_789" in decision["reason"], "Decision should mention the order ID"
        print("✓ Track order rule matches correctly")
    
    @staticmethod
    def test_low_confidence_fallback():
        """Test low confidence triggers escalation"""
        input_data = {
            "timestamp": datetime.utcnow().isoformat(),
            "customer_id": "cust_004",
            "message": "blah blah blah unclear message",
            "nlp": {
                "intent": "UNKNOWN",
                "confidence": 0.15,  # Very low confidence
                "entities": {},
                "text": "blah blah blah unclear message"
            },
            "business_state": {
                "active_orders": 0,
                "total_revenue": 0.0,
                "product_inventory": {"SKU_001": 100},
                "customer_sla_status": "ACTIVE",
                "recent_complaints": []
            },
            "analytics_events": []
        }
        
        decision = agent_decide(input_data)
        assert decision["action"] == "ESCALATE_TO_SUPPORT", f"Expected ESCALATE_TO_SUPPORT, got {decision['action']}"
        assert "Low confidence" in decision["reason"], "Reason should mention low confidence"
        print("✓ Low confidence escalation works")
    
    @staticmethod
    def test_determinism():
        """Test that same input always produces same output"""
        input_data = {
            "timestamp": "2025-01-05T10:00:00",
            "customer_id": "cust_005",
            "message": "Where is my package?",
            "nlp": {
                "intent": "TRACK_ORDER",
                "confidence": 0.9,
                "entities": {"order_id": "ORD_100"},
                "text": "Where is my package?"
            },
            "business_state": {
                "active_orders": 1,
                "total_revenue": 500.0,
                "product_inventory": {"SKU_001": 100},
                "customer_sla_status": "ACTIVE",
                "recent_complaints": []
            },
            "analytics_events": []
        }
        
        # Run multiple times
        decision1 = agent_decide(input_data)
        decision2 = agent_decide(input_data)
        decision3 = agent_decide(input_data)
        
        assert decision1["action"] == decision2["action"] == decision3["action"], \
            "Same input should produce same action"
        assert decision1["reason"] == decision2["reason"] == decision3["reason"], \
            "Same input should produce same reason"
        print("✓ Determinism verified")
    
    @staticmethod
    def test_no_op_fallback():
        """Test fallback to NO_OP when no rule matches"""
        input_data = {
            "timestamp": datetime.utcnow().isoformat(),
            "customer_id": "cust_006",
            "message": "Hello",
            "nlp": {
                "intent": "GENERAL_INQUIRY",
                "confidence": 0.7,
                "entities": {},
                "text": "Hello"
            },
            "business_state": {
                "active_orders": 0,
                "total_revenue": 0.0,
                "product_inventory": {"SKU_001": 100},
                "customer_sla_status": "ACTIVE",
                "recent_complaints": []
            },
            "analytics_events": []
        }
        
        decision = agent_decide(input_data)
        assert decision["action"] == "NO_OP", f"Expected NO_OP, got {decision['action']}"
        print("✓ NO_OP fallback works")
    
    @staticmethod
    def test_action_validity():
        """Test that all returned actions are valid"""
        test_inputs = [
            {
                "timestamp": datetime.utcnow().isoformat(),
                "customer_id": f"cust_{i:03d}",
                "message": f"Test message {i}",
                "nlp": {
                    "intent": "TRACK_ORDER",
                    "confidence": 0.8 + (i * 0.01),
                    "entities": {"order_id": f"ORD_{i}"},
                    "text": f"Test message {i}"
                },
                "business_state": {
                    "active_orders": i % 3,
                    "total_revenue": i * 100.0,
                    "product_inventory": {"SKU_001": 100},
                    "customer_sla_status": "ACTIVE" if i % 2 == 0 else "BREACHED",
                    "recent_complaints": []
                },
                "analytics_events": []
            }
            for i in range(5)
        ]
        
        for test_input in test_inputs:
            decision = agent_decide(test_input)
            assert decision["action"] in VALID_ACTIONS, \
                f"Action {decision['action']} not in VALID_ACTIONS"
        
        print("✓ All returned actions are valid")
    
    @staticmethod
    def run_all_tests():
        """Run all test cases"""
        print("\n" + "="*60)
        print("RUNNING AGENT CORE TEST SUITE")
        print("="*60 + "\n")
        
        tests = [
            TestAgentCore.test_valid_input,
            TestAgentCore.test_missing_fields,
            TestAgentCore.test_sla_breach_rule,
            TestAgentCore.test_refund_request_rule,
            TestAgentCore.test_track_order_rule,
            TestAgentCore.test_low_confidence_fallback,
            TestAgentCore.test_determinism,
            TestAgentCore.test_no_op_fallback,
            TestAgentCore.test_action_validity,
        ]
        
        passed = 0
        failed = 0
        
        for test in tests:
            try:
                test()
                passed += 1
            except AssertionError as e:
                print(f"✗ {test.__name__}: {e}")
                failed += 1
            except Exception as e:
                print(f"✗ {test.__name__}: Unexpected error: {e}")
                failed += 1
        
        print("\n" + "="*60)
        print(f"RESULTS: {passed} passed, {failed} failed")
        print("="*60 + "\n")
        
        return failed == 0


if __name__ == "__main__":
    success = TestAgentCore.run_all_tests()
    sys.exit(0 if success else 1)
