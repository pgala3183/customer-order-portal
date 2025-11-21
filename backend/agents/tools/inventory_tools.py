from langchain.tools import tool
import httpx
import os

INVENTORY_SERVICE_URL = "http://localhost:8003/api/inventory"

@tool
async def check_inventory(product_id: int) -> dict:
    """
    Checks the inventory status for a given product ID.
    Returns the quantity available and warehouse location.
    """
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(f"{INVENTORY_SERVICE_URL}/{product_id}")
            if response.status_code == 200:
                return response.json()
            else:
                return {"error": "Product not found"}
        except Exception as e:
            return {"error": str(e)}

@tool
async def update_inventory(product_id: int, quantity_change: int) -> dict:
    """
    Updates the inventory count for a product.
    Use negative quantity_change to decrease stock (e.g. for orders).
    """
    async with httpx.AsyncClient() as client:
        try:
            response = await client.put(
                f"{INVENTORY_SERVICE_URL}/{product_id}/stock",
                json={"quantity": quantity_change}
            )
            if response.status_code == 200:
                return response.json()
            else:
                return {"error": "Failed to update inventory"}
        except Exception as e:
            return {"error": str(e)}
