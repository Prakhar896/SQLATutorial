from sqlalchemy import create_engine, Integer, String, Float, Column, ForeignKey, func
from sqlalchemy.orm import declarative_base, sessionmaker, relationship

engine = create_engine('sqlite:///example.db', echo=True)

Base = declarative_base()

class Person(Base):
    __tablename__ = 'people'
    
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    age = Column(Integer)
    
    things = relationship("Thing", back_populates="person")

class Thing(Base):
    __tablename__ = 'things'
    
    id = Column(Integer, primary_key=True)
    description = Column(String, nullable=False)
    value = Column(Float)
    owner = Column(Integer, ForeignKey('people.id'))
    
    person = relationship("Person", back_populates="things")

# Create tables
Base.metadata.create_all(engine)

# Create a new session and add a person
Session = sessionmaker(bind=engine)
session = Session()

# Adding a relational record example
# new_person = Person(name="Hannah", age=70)
# session.add(new_person)
# session.flush()  # Ensure new_person.id is populated. Changes not permanent until committed.

# new_thing = Thing(description="Camera", value=550.50, owner=new_person.id)
# session.add(new_thing)

# session.commit()

# print([t.description for t in new_person.things])
# print(new_thing.person.name)

# Querying example
# result = session.query(Person).all() # Person.name, Person.age = tuples returned. just Person = Person objects returned
# print([p.name for p in result])

# Query with filter
# result = session.query(Thing).filter(Thing.value < 5000).all()
# print([t.description for t in result])

# Query and delete
# result = session.query(Thing).filter(Thing.value < 5000).delete()
# session.commit()

# result = session.query(Thing).all()
# print([t.description for t in result])

# Update example
# session.query(Person).filter(Person.name == "Charlie").update({"name": "Charles"})
# session.commit()

# result = session.query(Person).all()
# print([p.name for p in result])

# Join example
# result = session.query(Person.name, Thing.description).join(Thing).all()
# print(result)

# Group by and aggregate example
result = session.query(Thing.owner, func.sum(Thing.value)).group_by(Thing.owner).having(func.sum(Thing.value) > 550).all()
print(result)

session.close() # Close the session when done.