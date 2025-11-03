// --- Clean database ---
MATCH (n) DETACH DELETE n;

// --- Constraints (avoid duplicates) ---
CREATE CONSTRAINT category_id IF NOT EXISTS FOR (c:Category) REQUIRE c.id IS UNIQUE;
CREATE CONSTRAINT product_id IF NOT EXISTS FOR (p:Product) REQUIRE p.id IS UNIQUE;
CREATE CONSTRAINT customer_id IF NOT EXISTS FOR (c:Customer) REQUIRE c.id IS UNIQUE;
CREATE CONSTRAINT order_id IF NOT EXISTS FOR (o:Order) REQUIRE o.id IS UNIQUE;

// --- Indexes for faster lookups ---
CREATE INDEX category_name IF NOT EXISTS FOR (c:Category) ON (c.name);
CREATE INDEX product_name IF NOT EXISTS FOR (p:Product) ON (p.name);
CREATE INDEX customer_name IF NOT EXISTS FOR (c:Customer) ON (c.name);

// --- Sample relationships structure (to validate schema) ---
MERGE (testCat:Category {id: 'C0', name: 'Demo Category'});
MERGE (testProd:Product {id: 'P0', name: 'Demo Product', price: 9.99});
MERGE (testCust:Customer {id: 'U0', name: 'Demo User', join_date: date('2024-01-01')});
MERGE (testOrder:Order {id: 'O0', date: date('2024-01-02')});

MERGE (testProd)-[:IN_CATEGORY]->(testCat);
MERGE (testCust)-[:PLACED]->(testOrder);
MERGE (testOrder)-[:CONTAINS {quantity: 1}]->(testProd);
