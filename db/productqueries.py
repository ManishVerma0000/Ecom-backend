import asyncio
import json
from db import conn


class ProductRepository:
    """Repository for product database operations"""

    def __init__(self):
        self.conn_manager = conn

    async def create_product(
        self,
        id: str,
        name: str,
        slug: str,
        description: str,
        price: float,
        discount_price: float,
        sku: str,
        stock_quantity: int,
        is_in_stock: bool,
        category_id: str,
        brand_id: str,
        images: list,
        status: str,
    ) -> dict:
        """
        Create a new product
        """

        loop = asyncio.get_event_loop()
        connection = await self.conn_manager.get_connection()

        if connection is None:
            raise ValueError("Failed to connect to database")

        cursor = connection.cursor()

        def execute_query():
            cursor.execute(
                """
                INSERT INTO products (
                    id,
                    name,
                    slug,
                    description,
                    price,
                    discount_price,
                    sku,
                    stock_quantity,
                    is_in_stock,
                    category_id,
                    brand_id,
                    images,
                    status
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """,
                (
                    id,
                    name,
                    slug,
                    description,
                    price,
                    discount_price,
                    sku,
                    stock_quantity,
                    is_in_stock,
                    category_id,
                    brand_id,
                    json.dumps(images),
                    status,
                ),
            )
            connection.commit()

        try:
            await loop.run_in_executor(None, execute_query)

            return {
                "message": "Product created successfully",
                "product_id": id,
            }

        except Exception as e:
            raise e

        finally:
            cursor.close()
            connection.close()

    async def get_product_by_id(self, product_id: str) -> dict | None:
        """
        Get product by id
        """
        connection = await self.conn_manager.get_connection()
        if connection is None:
            raise ValueError("Failed to connect to database")
        cursor = connection.cursor()
        try:
            cursor.execute(
                """
                SELECT
                    id,
                    name,
                    slug,
                    description,
                    price,
                    discount_price,
                    sku,
                    stock_quantity,
                    is_in_stock,
                    category_id,
                    brand_id,
                    images,
                    status
                FROM products
                WHERE id = %s
                """,
                (product_id,),
            )
            row = cursor.fetchone()
            if row:
                return {
                    "id": row[0],
                    "name": row[1],
                    "slug": row[2],
                    "description": row[3],
                    "price": row[4],
                    "discount_price": row[5],
                    "sku": row[6],
                    "stock_quantity": row[7],
                    "is_in_stock": row[8],
                    "category_id": row[9],
                    "brand_id": row[10],
                    "images": json.loads(row[11]) if row[11] else [],
                    "status": row[12],
                }
            return None
        except Exception as e:
            raise e
        finally:
            cursor.close()
            connection.close()
    async def get_all_products(self) -> list:
        """
        Get all products
        """
        connection = await self.conn_manager.get_connection()
        if connection is None:
            raise ValueError("Failed to connect to database")
        cursor = connection.cursor()
        try:
            cursor.execute(
                """
                SELECT
                    id,
                    name,
                    slug,
                    price,
                    discount_price,
                    stock_quantity,
                    status
                FROM products
                """
            )
            rows = cursor.fetchall()
            products = []
            for row in rows:
                products.append(
                    {
                        "id": row[0],
                        "name": row[1],
                        "slug": row[2],
                        "price": row[3],
                        "discount_price": row[4],
                        "stock_quantity": row[5],
                        "status": row[6],
                    }
                )
            return products
        except Exception as e:
            raise e

        finally:
            cursor.close()
            connection.close()

    async def product_exists(self, slug: str) -> bool:
        """
        Check whether product exists
        """
        connection = await self.conn_manager.get_connection()
        if connection is None:
            raise ValueError("Failed to connect to database")
        cursor = connection.cursor()
        try:
            cursor.execute(
                "SELECT id FROM products WHERE slug = %s",
                (slug,),
            )
            return cursor.fetchone() is not None
        finally:
            cursor.close()
            connection.close()