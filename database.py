from sqlmodel import SQLModel, create_engine

#create engine, the DB

engine = create_engine('sqlite:///database.db')

def createDB():
    SQLModel.metadata.create_all(engine)