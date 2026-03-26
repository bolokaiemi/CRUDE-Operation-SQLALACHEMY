from setup import engine, SessionLocal, Base
from products import Product



session = SessionLocal()

products = session.query(Product).all()

print("\nProducts in database:")
for product in products:
    print(f"ID: {product.id}, Name: {product.name}, Price: {product.price}")

session.close()

# create table
Base.metadata.create_all(engine)

# create session
session = SessionLocal()

# 1 Add products
product1 = Product(name="Laptop", price=1200.0)
product2 = Product(name="Phone", price=800.0)
product3 = Product(name="Headphones", price=150.0)

session.add_all([product1, product2, product3])
session.commit()

# 2  Query all products
products = session.query(Product).all()
print("\nAll Products:")
for product in products:
    print(product.id, product.name, product.price)

# 3️ Update product price
product_to_update = session.query(Product).filter_by(name="Phone").first()
if product_to_update:
    product_to_update.price = 750.0
    session.commit()

# 4️ Delete a product
product_to_delete = session.query(Product).filter_by(name="Headphones").first()
if product_to_delete:
    session.delete(product_to_delete)
    session.commit()

# 5️ Show final state
print("\nAfter Update & Delete:")
products = session.query(Product).all()
for p in products:
    print(p.id, p.name, p.price)

session.close()

# https://vine-magpie-c6a.notion.site/Exercise-CRUD-Operations-with-Products-1bb5a252276880c1a6b1c694115906de