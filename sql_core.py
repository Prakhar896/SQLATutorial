from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, insert, Float, ForeignKey, func

engine = create_engine("sqlite:///example.db", echo=True)  # echo=True enables SQL query logging

meta = MetaData()

people = Table(
    "people",
    meta,
    Column("id", Integer, primary_key=True),
    Column("name", String, nullable=False),
    Column("age", Integer)
)

things = Table(
    "things",
    meta,
    Column("id", Integer, primary_key=True),
    Column("description", String, nullable=False),
    Column("value", Float),
    Column("owner", Integer, ForeignKey("people.id"))
)

meta.create_all(engine)  # Creates the table in the database if it doesn't exist

conn = engine.connect()

# Insert data

# insert_stmt = people.insert().values(name='Mike', age=30) # same as [sqlalchemy.]insert(people).values(...)
# result = conn.execute(insert_stmt)

# conn.commit()

# Select data

# select_stmt = people.select().where(people.c.age >= 30)
# result = conn.execute(select_stmt)
# conn.commit()
# for row in result.all():
#     print(row)

# Update data

# update_stmt = people.update().where(people.c.name == "Mike").values(age=31)
# result = conn.execute(update_stmt)

# Delete data

# delete_stmt = people.delete().where(people.c.name == "Mike")
# result = conn.execute(delete_stmt)
# print(result.rowcount)

# conn.commit()

insert_people = people.insert().values([
    {'name': 'Mike', 'age': 30},
    {'name': 'Bob', 'age': 35},
    {'name': 'Anna', 'age': 38},
    {'name': 'John', 'age': 50},
    {'name': 'Clara', 'age': 42},
])

insert_things = things.insert().values([
    {'owner': 2, 'description': 'Laptop', "value": 800.00},
    {'owner': 2, 'description': 'Mouse', "value": 50.00},
    {'owner': 2, 'description': 'Keyboard', "value": 100.00},
    {'owner': 3, 'description': 'Book', "value": 20.00},
    {'owner': 4, 'description': 'Bottle', "value": 10.50},
    {'owner': 5, 'description': 'Speakers', "value": 80.50},
])

# Adding both inserts in the same transaction
# conn.execute(insert_people)
# # conn.execute(insert_things) # this wont work as things references people, which dont exist yet because they are in the same transaction and have not been committed
# conn.commit()

# conn.execute(insert_things)
# conn.commit()

# JOINs
# join_statement = people.join(things, people.c.id == things.c.owner) # or .outerjoin(...) for LEFT JOIN
# select_stmt = people.select().with_only_columns(people.c.name, things.c.description).select_from(join_statement)

# result = conn.execute(select_stmt)
# for row in result.all():
#     print(row)

# GROUP BY and HAVING
group_by_stmt = things.select().with_only_columns(things.c.owner, func.sum(things.c.value)).group_by(things.c.owner).having(func.sum(things.c.value) >= 50)
result = conn.execute(group_by_stmt)
for row in result.all():
    print(row)
