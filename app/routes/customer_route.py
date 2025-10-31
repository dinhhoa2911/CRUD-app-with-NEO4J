from fastapi import APIRouter
from typing import List
from app.models.customer import Customer
from app.services.customer_service import CustomerService

router = APIRouter(prefix="/customers", tags=["Customers"])
customer_service = CustomerService()

@router.get("/", response_model=List[Customer])
def list_customers():
    return customer_service.get_all()

@router.get("/{customerNumber}", response_model=Customer)
def get_customer(customerNumber: int):
    return customer_service.get_by_id(customerNumber)

@router.post("/", response_model=Customer)
def create_customer(customer: Customer):
    return customer_service.create(customer)

@router.put("/{customerNumber}", response_model=Customer)
def update_customer(customerNumber: int, customer: Customer):
    return customer_service.update(customerNumber, customer)

@router.delete("/{customerNumber}")
def delete_customer(customerNumber: int):
    return customer_service.delete(customerNumber)