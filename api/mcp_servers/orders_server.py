# Postgres

import psycopg
from fastmcp import FastMCP


mcp = FastMCP(name="orders-server")
DATABASE_URI = "postgresql://postgres:Bilal%2007@localhost:5432/test"


@mcp.tool
def get_order(order_id: str) -> None:
    "Get order status of one order by its order number, like Scom20261001"
    with psycopg.connect(conninfo=DATABASE_URI) as conn:
        row = conn.execute(
            query="SELECT * FROM orders WHERE id = %s", params=(order_id,)
        ).fetchone()

        if row is None:
            return{"error": "order not found"}
        return{"order_id": row[0], "order_status": row[1]}
        

@mcp.tool
def cancel_order() -> None:
    pass

if __name__ == "__main__":
    mcp.run()