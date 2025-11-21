import asyncio
import sys
import os

# Add the parent directory to sys.path to allow imports from backend
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.shared.database import AsyncSessionLocal, engine, Base
from backend.services.order_service.models import Order, OrderItem, OrderStatus
from backend.services.inventory_service.models import Inventory
from backend.services.customer_service.models import CustomerTicket, TicketStatus, TicketPriority

async def seed_data():
    async with AsyncSessionLocal() as db:
        print("Seeding data...")

        # Seed Inventory
        inventory_items = [
            Inventory(name="Wireless Headphones", sku="WH-001", stock=45, price=129.99),
            Inventory(name="Ergonomic Office Chair", sku="EC-042", stock=12, price=249.50),
            Inventory(name="Mechanical Keyboard", sku="MK-108", stock=8, price=89.99),
            Inventory(name="USB-C Docking Station", sku="DS-007", stock=150, price=75.00),
            Inventory(name="27\" 4K Monitor", sku="MN-400", stock=0, price=399.99),
        ]
        db.add_all(inventory_items)
        await db.commit()
        print("Inventory seeded.")

        # Seed Orders
        orders = [
            Order(user_id=1, status=OrderStatus.DELIVERED, total_amount=129.99),
            Order(user_id=2, status=OrderStatus.PROCESSING, total_amount=249.50),
            Order(user_id=1, status=OrderStatus.PENDING, total_amount=89.99),
        ]
        db.add_all(orders)
        await db.commit()
        print("Orders seeded.")

        # Seed Tickets
        tickets = [
            CustomerTicket(customer_id=1, subject="Return Request", description="Headphones stopped working", status=TicketStatus.OPEN, priority=TicketPriority.HIGH),
            CustomerTicket(customer_id=2, subject="Shipping Inquiry", description="Where is my chair?", status=TicketStatus.IN_PROGRESS, priority=TicketPriority.MEDIUM),
        ]
        db.add_all(tickets)
        await db.commit()
        print("Tickets seeded.")

if __name__ == "__main__":
    asyncio.run(seed_data())
