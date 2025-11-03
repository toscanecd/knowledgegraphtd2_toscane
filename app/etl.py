from pathlib import Path
import pandas as pd
import time
import psycopg2
from neo4j import GraphDatabase


# Helper functions


def wait_for_postgres(host="postgres", user="app", password="app", db="shop", timeout=60):
    print("Waiting for PostgreSQL...")
    start = time.time()
    while True:
        try:
            conn = psycopg2.connect(host=host, user=user, password=password, dbname=db)
            conn.close()
            print("PostgreSQL ready!")
            break
        except Exception:
            if time.time() - start > timeout:
                raise TimeoutError("PostgreSQL not ready after 60s")
            time.sleep(2)

def wait_for_neo4j(uri="bolt://neo4j:7687", user="neo4j", password="password", timeout=60):
    print("⏳ Waiting for Neo4j...")
    start = time.time()
    while True:
        try:
            driver = GraphDatabase.driver(uri, auth=(user, password))
            with driver.session() as session:
                session.run("RETURN 1")
            driver.close()
            print("Neo4j ready!")
            break
        except Exception:
            if time.time() - start > timeout:
                raise TimeoutError("Neo4j not ready after 60s")
            time.sleep(2)

def run_cypher(session, query, parameters=None):
    """Execute a single Cypher query"""
    session.run(query, parameters or {})

def run_cypher_file(session, file_path):
    """Execute all Cypher statements from a .cypher file"""
    with open(file_path, "r") as f:
        queries = f.read().split(";")
        for query in queries:
            if query.strip():
                session.run(query.strip())


# Main ETL


def etl():
    print("Starting ETL process...")

    # Wait for dependencies
    wait_for_postgres()
    wait_for_neo4j()

    # Connect to PostgreSQL
    conn = psycopg2.connect(
        host="postgres",
        user="app",
        password="app",
        dbname="shop"
    )

    # Connect to Neo4j
    driver = GraphDatabase.driver("bolt://neo4j:7687", auth=("neo4j", "password"))

    # Load initial schema
    queries_path = Path(__file__).with_name("queries.cypher")
    with driver.session() as session:
        print(f"📂 Running Cypher file: {queries_path}")
        run_cypher_file(session, queries_path)
        print("Cypher file executed.")

        # Extract data from Postgres
 
        categories = pd.read_sql("SELECT * FROM categories;", conn)
        products = pd.read_sql("SELECT * FROM products;", conn)
        customers = pd.read_sql("SELECT * FROM customers;", conn)
        orders = pd.read_sql("SELECT * FROM orders;", conn)
        order_items = pd.read_sql("SELECT * FROM order_items;", conn)
        print("📦 Data extracted from PostgreSQL.")


        # Load into Neo4j


        # 1️⃣ Categories
        for _, row in categories.iterrows():
            run_cypher(session, """
                MERGE (c:Category {category_id: $category_id})
                SET c.name = $name
                """, {
                    "category_id": row["id"],
                    "name": row["name"]
                })

        # 2️⃣ Products
        for _, row in products.iterrows():
            run_cypher(session, """
                MERGE (p:Product {product_id: $product_id})
                SET p.name = $name, p.price = $price
                WITH p
                MATCH (c:Category {category_id: $category_id})
                MERGE (p)-[:IN_CATEGORY]->(c)
                """, {
                    "product_id": row["id"],        
                    "name": row["name"],
                    "price": row["price"],
                    "category_id": row["category_id"]
                })

            

        # 3️⃣ Customers
        for _, row in customers.iterrows():
            run_cypher(session, """
                MERGE (c:Customer {customer_id: $customer_id})
                SET c.name = $name, c.join_date = $join_date
                """, {
                    "customer_id": row["id"],  
                    "name": row["name"],
                    "join_date": row["join_date"]
                })


        # 4️⃣ Orders
        for _, row in orders.iterrows():
            run_cypher(session, """
                MERGE (o:Order {order_id: $order_id})
                SET o.order_date = $order_date
                WITH o
                MATCH (cust:Customer {customer_id: $customer_id})
                MERGE (cust)-[:PLACED]->(o)
                """, {
                    "order_id": row["id"],
                    "order_date": row["ts"],
                    "customer_id": row["customer_id"]
                })

        # 5️⃣ Order items (relations Products <-> Orders)
        for _, row in order_items.iterrows():
            run_cypher(session, """
                MATCH (o:Order {order_id: $order_id})
                MATCH (p:Product {product_id: $product_id})
                MERGE (o)-[r:CONTAINS]->(p)
                SET r.quantity = $quantity
                """, {
                    "order_id": row["order_id"],
                    "product_id": row["product_id"],
                    "quantity": row["quantity"]
                })

        print("Data loaded into Neo4j successfully!")

    conn.close()
    driver.close()
    print("🏁 ETL completed successfully.")


# Run if executed directly

if __name__ == "__main__":
    etl()
