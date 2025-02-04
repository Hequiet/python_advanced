from sqlalchemy import create_engine, Column, Integer, String, Date
from sqlalchemy.orm import declarative_base, sessionmaker

engine = create_engine('sqlite:///library.db', echo=False)
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()

class Email(Base):
    __tablename__ = 'email'
    id = Column(Integer, primary_key=True)
    email = Column(String(255), unique=True, nullable=False)
    data_to_subscribe = Column(Date, nullable=False)

    def __repr__(self):
        return {'email' : self.email, 'Date to subscribe' : self.data_to_subscribe}