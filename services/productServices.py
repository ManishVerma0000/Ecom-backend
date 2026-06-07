"""
This services contains all the activity related to product
"""

from schema.user import Product
from db.productqueries import ProductRepository

class ProductService:
    def __init__(self,product_repository:ProductRepository=None):
        """
        All the code of the constructor will come here
        """
        self.repository = product_repository or ProductRepository()
    
    async def createProduct(self, request_body) -> dict:
        """
        Create product
        """
        result = await self.repository.create_product(
            id=request_body.id,
            name=request_body.name,
            slug=request_body.slug,
            description=request_body.description,
            price=request_body.price,
            discount_price=request_body.discountPrice,
            sku=request_body.sku,
            stock_quantity=request_body.stockQuantity,
            is_in_stock=request_body.isInStock,
            category_id=request_body.categoryId,
            brand_id=request_body.brandId,
            images=request_body.images,
            status=request_body.status
        )
        return result
