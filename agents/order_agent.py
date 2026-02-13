from config import settings
import random

class OrderAgent:
    def __init__(self):
        # Mock database of orders
        self.mock_orders = {
            "1001": {"status": "Shipped", "delivery_date": "2023-10-25", "items": ["Wireless Headphones"]},
            "1002": {"status": "Processing", "delivery_date": "2023-10-28", "items": ["Gaming Mouse", "Keyboard"]},
            "1003": {"status": "Delivered", "delivery_date": "2023-10-20", "items": ["Monitor Stand"]},
        }

    def handle(self, user_input, user_context=None):
        # Simple extraction of order ID (looking for 4-digit numbers)
        import re
        order_match = re.search(r"\b(100[0-9])\b", user_input)
        
        if order_match:
            order_id = order_match.group(1)
            return self.get_order_status(order_id)
        else:
            return "Could you please provide your 4-digit Order ID (e.g., 1001)?"

    def get_order_status(self, order_id):
        order = self.mock_orders.get(order_id)
        if order:
            return (f"Order #{order_id} is currently **{order['status']}**. "
                    f"It includes: {', '.join(order['items'])}. "
                    f"Estimated delivery: {order['delivery_date']}.")
        else:
            return f"I couldn't find an order with ID #{order_id}. Please check specifically for 1001, 1002, or 1003."
