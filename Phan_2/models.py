from sqlalchemy import Column, String, Integer, Float
from sqlalchemy.orm import relationship
from database import Base

class Category(Base):
    __tablename__ = 'categories'

    id = Column(Integer, nullable=False)
    name = Column(String, nullable=False)

class Dish(Base):
    __tablename__ = 'dishes'

    id = Column(Integer, nullable=False)
    name = Column(String, nullable=False)
    price = Column(Float, nullable=False)
    category_id = Column(Integer, nullable=False)