from sqlalchemy import Column, Integer, String, Float
from setup import Base

class Product(Base):
    __tablename__ = "products"
#engine = create_engine("sqlite:///products.db", echo=True)
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)
    price = Column(Float)