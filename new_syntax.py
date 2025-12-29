from datetime import datetime, timezone
from typing import Optional
from sqlalchemy import create_engine, String, Text, select, ForeignKey
from sqlalchemy.orm import DeclarativeBase, Session, mapped_column, Mapped, Session, relationship

engine = create_engine("sqlite:///db.sqlite")

class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = "user"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(30))
    last_login: Mapped[Optional[datetime]] # nullable would become True, as it is False by default
    
    posts: Mapped[list["Post"]] = relationship(back_populates="author")
    
class Post(Base):
    __tablename__ = "post"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(50), default="Untitled Post")
    content: Mapped[str] = mapped_column(Text) # as many characters as you need
    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"))
    
    user: Mapped["User"] = relationship(back_populates="posts")

Base.metadata.create_all(engine)

with Session(engine) as session:
    anthony = User(name="Anthony")
    kim = User(name="Kim", last_login=datetime.now(timezone.utc))
    session.add(anthony)
    session.add(kim)
    
    post1 = Post(title="First Post", content="This is my first post!")
    post2 = Post(title="Second Post", content="This is my second post!")
    post3 = Post(title="Third Post", content="This is my third post!")
    post4 = Post(title="Fourth Post", content="This is my fourth post!")
    post5 = Post(title="Fifth Post", content="This is my fifth post!")
    
    anthony.posts.append(post1)
    anthony.posts.append(post2)
    anthony.posts.append(post3)
    kim.posts.append(post4)
    kim.posts.append(post5)
    
    session.commit()
    
    stmt = select(User).where(User.name == "Anthony")
    users = session.scalars(stmt).all()
    for user in users:
        print(user)
        for post in user.posts:
            print(f" - {post.title}: {post.content}")
    
    anthony = session.get(User, 1) # user where PK is 1
    if anthony:
        print(f"User found: {anthony.name}")
    
    stmt = select(User).where(User.name == "Kim")
    kim = session.scalars(stmt).first()
    if kim:
        print(f"User found: {kim.name}")
    
    stmt = select(Post).where(Post.user == anthony).order_by(Post.id.desc()) # descending order
    posts = session.scalars(stmt).all()
    for post in posts:
        print(f"{post.title}: {post.content}")