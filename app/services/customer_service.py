from fastapi import HTTPException
from typing import List, Dict
from app.models.customer import Customer
from app.repositories.customer_repository import CustomerRepository


class CustomerService:
    def __init__(self):
        self.repo = CustomerRepository()

    def get_all(self) -> List[Customer]:
        try:
            data = self.repo.get_all()
            return [Customer(**item) for item in data]
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    def get_by_id(self, customerNumber: int) -> Customer:
        try:
            data = self.repo.get_by_id(customerNumber)
            if not data:
                raise HTTPException(status_code=404, detail="Customer not found")
            return Customer(**data)
        except HTTPException:
            raise
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    def create(self, customer: Customer) -> Customer:
        try:
            data = self.repo.create(customer)
            return Customer(**data)
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    def update(self, customerNumber: int, customer: Customer) -> Customer:
        if customer.customerNumber != customerNumber:
            raise HTTPException(status_code=400, detail="customerNumber mismatch")

        try:
            data = self.repo.update(customer)
            if not data:
                raise HTTPException(status_code=404, detail="Customer not found")
            return Customer(**data)
        except HTTPException:
            raise
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    def delete(self, customerNumber: int) -> Dict[str, str]:
        try:
            data = self.repo.delete(customerNumber)
            if not data:
                raise HTTPException(status_code=404, detail="Customer not found")
            return {"message": f"Customer with customerNumber {customerNumber} deleted successfully"}
        except HTTPException:
            raise
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
