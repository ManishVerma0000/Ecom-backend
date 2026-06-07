""""
This controller is for the prodcut management have all the controller related to products like crud operatons
"""
from fastapi import FastAPI, HTTPException, status, Depends
# from schema import product

class ProductController :
    def __init__(self,app):
        """
        Passed any comment here
        """
        self.app=app
        self.register_routes()
    
    def register_routes(self):
        self.app.post("/register")(self.register)

    async def register(self):
        """
        Register the new product here
        """
        try:
            print('inside the function for register')
        except Exception as e:
            print(e)

    
