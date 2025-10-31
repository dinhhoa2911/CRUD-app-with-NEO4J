from typing import List, Optional, Dict, Any
from app import config
from app.models.customer import Customer


class CustomerRepository:
    def get_all(self) -> List[Dict[str, Any]]:
        if config.driver is None:
            raise Exception("Neo4j driver is not connected")

        query = "MATCH (n:Customer) RETURN n"
        with config.driver.session(database=config.db_name) as session:
            result = session.run(query)
            data = []
            for record in result:
                node = record["n"]
                data.append({k: v for k, v in node.items()})
            return data

    def get_by_id(self, customerNumber: int) -> Optional[Dict[str, Any]]:
        if config.driver is None:
            raise Exception("Neo4j driver is not connected")

        query = "MATCH (n:Customer {customerNumber: $customerNumber}) RETURN n"
        with config.driver.session(database=config.db_name) as session:
            result = session.run(query, {"customerNumber": customerNumber})
            record = result.single()
            if not record:
                return None
            node = record["n"]
            return {k: v for k, v in node.items()}

    def create(self, customer: Customer) -> Dict[str, Any]:
        if config.driver is None:
            raise Exception("Neo4j driver is not connected")

        data = customer.dict()
        query = """
        CREATE (n:Customer {
            customerNumber: $customerNumber,
            customerName: $customerName,
            contactLastName: $contactLastName,
            contactFirstName: $contactFirstName,
            phone: $phone,
            addressLine1: $addressLine1,
            addressLine2: $addressLine2,
            city: $city,
            state: $state,
            postalCode: $postalCode,
            country: $country,
            salesRepEmployeeNumber: $salesRepEmployeeNumber,
            creditLimit: $creditLimit
        })
        RETURN n
        """
        with config.driver.session(database=config.db_name) as session:
            record = session.run(query, data).single()
            node = record["n"]
            return {k: v for k, v in node.items()}

    def update(self, customer: Customer) -> Optional[Dict[str, Any]]:
        if config.driver is None:
            raise Exception("Neo4j driver is not connected")

        data = customer.dict()
        query = """
        MATCH (n:Customer {customerNumber: $customerNumber})
        SET n.customerName = $customerName,
            n.contactLastName = $contactLastName,
            n.contactFirstName = $contactFirstName,
            n.phone = $phone,
            n.addressLine1 = $addressLine1,
            n.addressLine2 = $addressLine2,
            n.city = $city,
            n.state = $state,
            n.postalCode = $postalCode,
            n.country = $country,
            n.salesRepEmployeeNumber = $salesRepEmployeeNumber,
            n.creditLimit = $creditLimit
        RETURN n
        """
        with config.driver.session(database=config.db_name) as session:
            record = session.run(query, data).single()
            if not record:
                return None
            node = record["n"]
            return {k: v for k, v in node.items()}

    def delete(self, customerNumber: int) -> Optional[Dict[str, Any]]:
        if config.driver is None:
            raise Exception("Neo4j driver is not connected")

        query = """
        MATCH (n:Customer {customerNumber: $customerNumber})
        WITH n, properties(n) AS props
        DELETE n
        RETURN props
        """
        with config.driver.session(database=config.db_name) as session:
            record = session.run(query, {"customerNumber": customerNumber}).single()
            if not record:
                return None
            return record["props"]
