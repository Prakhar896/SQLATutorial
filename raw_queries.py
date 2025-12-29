from sqlalchemy import create_engine, text

engine = create_engine("sqlite:///example.db", echo=True) # echo=True enables SQL query logging

# conn = engine.connect()

# conn.execute(text("CREATE TABLE IF NOT EXISTS people (name str, age int)"))

# conn.commit()

from sqlalchemy.orm import Session # SQLAlchemy Core you are working on connections directly, but for ORM you use sessions

session = Session(engine)

# session.execute(text("INSERT INTO people (name, age) VALUES ('Mike', 30);"))

# session.commit()