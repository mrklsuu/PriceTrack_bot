from sqlalchemy import String, Integer, Float, Column, ForeignKey, VARCHAR, Text
from database.connectiondb import Base


class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    user_id = Column(VARCHAR(255), unique=True, nullable=False)


class Products(Base):
    __tablename__ = 'products'
    id = Column(Integer, primary_key=True)
    user_id = Column(VARCHAR(255), ForeignKey('users.user_id'), nullable=False, index=True)
    product = Column(VARCHAR(255))
    url = Column(Text)
    new_price = Column(Float)
    last_price = Column(Float)

