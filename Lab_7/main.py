from sqlalchemy import create_engine, Column, Integer, String, Numeric, ForeignKey
from sqlalchemy.orm import relationship, declarative_base, sessionmaker
from sqlalchemy.engine import URL
from getpass import getpass

Base = declarative_base()

class Category(Base):
    __tablename__ = "categories"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    products = relationship("Product", back_populates="category", cascade="all, delete")

class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    price = Column(Numeric(10, 2), nullable=False)
    category_id = Column(Integer, ForeignKey("categories.id"), nullable=False)
    category = relationship("Category", back_populates="products")

url = URL.create(
    "postgresql+psycopg2",
    username="lab7_user",
    password=getpass("Database password: "),
    host="localhost",
    port=5432,
    database="lab7db"
)

engine = create_engine(url)
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

# Create
category1 = Category(name="Accessories")
category2 = Category(name="Electronics")

product1 = Product(name="Floor mats", price=3000, category=category1)
product2 = Product(name="Dash camera", price=6000, category=category1)
product3 = Product(name="Battery", price=8000, category=category2)

session.add_all([category1, category2, product1, product2, product3])
session.commit()

print("CREATE: categories and products created")

# Read
print("\nREAD:")

for category in [category1, category2]:
    print(category.name)
    products = session.query(Product).filter_by(category_id=category.id).order_by(Product.id).all()
    for product in products:
        print(product.name, product.price)

# Update
print("\nUPDATE:")

product2.category = category2
session.commit()

print(product2.name, "->", product2.category.name)

# Delete
print("\nDELETE:")

category_id = category1.id
session.delete(category1)
session.commit()

print("Category deleted:", session.query(Category).filter_by(id=category_id).first() is None)
print("Related products:", session.query(Product).filter_by(category_id=category_id).count())

print("Remaining products in", category2.name)

for product in category2.products:
    print(product.name, product.price)

session.close()