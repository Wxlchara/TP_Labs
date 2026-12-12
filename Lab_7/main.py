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

category1 = Category(name="Exterior")
category2 = Category(name="Lighting")

product1 = Product(name="Front bumper", price=25000, category=category1)
product2 = Product(name="Side mirror", price=12000, category=category1)
product3 = Product(name="Fog lights", price=8000, category=category1)
product4 = Product(name="Headlights", price=45000, category=category2)

session.add_all([category1, category2, product1, product2, product3, product4])
session.commit()

print("CREATE: categories and products created")

print("\nREAD:")

for category in [category1, category2]:
    print(category.name)
    products = session.query(Product).filter_by(category_id=category.id).order_by(Product.id).all()
    for product in products:
        print(product.name, product.price)

print("\nUPDATE:")

product3.category = category2
session.commit()

print(product3.name, "->", product3.category.name)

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
