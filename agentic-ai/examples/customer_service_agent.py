#!/usr/bin/env python3
"""
Customer Service Agent Example
A complete example of an agentic AI system for customer service
"""

from typing import Dict, List, Any, Optional
from datetime import datetime
import json

class CustomerServiceAgent:
    """A customer service agent that can handle inquiries"""
    
    def __init__(self):
        """Initialize customer service agent"""
        self.name = "CustomerServiceBot"
        self.knowledge_base = {
            'products': ['Product A', 'Product B', 'Product C'],
            'pricing': {
                'Product A': 99.99,
                'Product B': 149.99,
                'Product C': 199.99
            },
            'support_hours': '9 AM - 5 PM EST',
            'contact_email': 'support@example.com'
        }
        self.conversation_history = []
        
    def understand_intent(self, message: str) -> str:
        """Understand user intent"""
        message_lower = message.lower()
        
        if any(word in message_lower for word in ['price', 'cost', 'how much']):
            return 'pricing_inquiry'
        elif any(word in message_lower for word in ['product', 'item', 'what do you']):
            return 'product_inquiry'
        elif any(word in message_lower for word in ['help', 'support', 'issue', 'problem']):
            return 'support_request'
        elif any(word in message_lower for word in ['order', 'purchase', 'buy']):
            return 'purchase_intent'
        else:
            return 'general_inquiry'
    
    def handle_pricing_inquiry(self, message: str) -> str:
        """Handle pricing questions"""
        for product in self.knowledge_base['products']:
            if product.lower() in message.lower():
                price = self.knowledge_base['pricing'][product]
                return f"{product} costs ${price:.2f}"
        
        return "Here are our product prices:\n" + "\n".join([
            f"{p}: ${self.knowledge_base['pricing'][p]:.2f}"
            for p in self.knowledge_base['products']
        ])
    
    def handle_product_inquiry(self, message: str) -> str:
        """Handle product questions"""
        products_list = ", ".join(self.knowledge_base['products'])
        return f"We offer the following products: {products_list}. Would you like more information about any specific product?"
    
    def handle_support_request(self, message: str) -> str:
        """Handle support requests"""
        return f"Our support team is available {self.knowledge_base['support_hours']}. You can reach us at {self.knowledge_base['contact_email']}. How can I help you today?"
    
    def handle_purchase_intent(self, message: str) -> str:
        """Handle purchase requests"""
        return "I'd be happy to help you make a purchase! Which product are you interested in?"
    
    def handle_general_inquiry(self, message: str) -> str:
        """Handle general inquiries"""
        return "I'm here to help! I can assist with product information, pricing, support, or purchases. What would you like to know?"
    
    def process_message(self, user_message: str) -> Dict[str, Any]:
        """Process a user message and generate response"""
        # Store conversation
        self.conversation_history.append({
            'role': 'user',
            'message': user_message,
            'timestamp': datetime.now().isoformat()
        })
        
        # Understand intent
        intent = self.understand_intent(user_message)
        
        # Generate response based on intent
        handlers = {
            'pricing_inquiry': self.handle_pricing_inquiry,
            'product_inquiry': self.handle_product_inquiry,
            'support_request': self.handle_support_request,
            'purchase_intent': self.handle_purchase_intent,
            'general_inquiry': self.handle_general_inquiry
        }
        
        response = handlers[intent](user_message)
        
        # Store response
        self.conversation_history.append({
            'role': 'agent',
            'message': response,
            'intent': intent,
            'timestamp': datetime.now().isoformat()
        })
        
        return {
            'intent': intent,
            'response': response,
            'timestamp': datetime.now().isoformat()
        }
    
    def get_conversation_summary(self) -> Dict[str, Any]:
        """Get summary of conversation"""
        return {
            'total_messages': len(self.conversation_history),
            'user_messages': len([m for m in self.conversation_history if m['role'] == 'user']),
            'agent_messages': len([m for m in self.conversation_history if m['role'] == 'agent']),
            'intents_detected': [
                m.get('intent') for m in self.conversation_history
                if m.get('intent')
            ]
        }

def main():
    """Example customer service agent"""
    print("=" * 60)
    print("Customer Service Agent Example")
    print("=" * 60)
    
    # Create agent
    agent = CustomerServiceAgent()
    
    # Simulate conversation
    print("\n" + "=" * 60)
    print("Customer Service Conversation")
    print("=" * 60)
    
    messages = [
        "Hello, I need help",
        "What products do you have?",
        "How much does Product A cost?",
        "I want to buy Product B",
        "What are your support hours?"
    ]
    
    for message in messages:
        print(f"\nCustomer: {message}")
        result = agent.process_message(message)
        print(f"Agent: {result['response']}")
        print(f"[Intent: {result['intent']}]")
    
    # Show conversation summary
    print("\n" + "=" * 60)
    print("Conversation Summary")
    print("=" * 60)
    summary = agent.get_conversation_summary()
    print(json.dumps(summary, indent=2))

if __name__ == "__main__":
    main()
