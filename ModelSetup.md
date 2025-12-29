# Modern SQLAlchemy 2.0 Syntax

Old:

```python
class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    name = Column(String(50))
```

New (2.0+):

```python
from sqlalchemy.orm import Mapped, mapped_column

class User(Base):
    __tablename__ = 'users'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50))
```

# Relationships

## One to Many

```python
from typing import List
from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

class Base(DeclarativeBase):
    pass

class Author(Base):
    __tablename__ = 'authors'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    
    # Type hint tells you it's a list of Book objects
    books: Mapped[List["Book"]] = relationship(back_populates="author")

class Book(Base):
    __tablename__ = 'books'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200))
    author_id: Mapped[int] = mapped_column(ForeignKey('authors.id'))
    
    # Type hint tells you it's a single Author object
    author: Mapped["Author"] = relationship(back_populates="books")
```

## One to One

```python
from typing import Optional

class User(Base):
    __tablename__ = 'users'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(50), unique=True)
    
    # Optional because user might not have a profile yet
    profile: Mapped[Optional["Profile"]] = relationship(
        back_populates="user",
        uselist=False
    )

class Profile(Base):
    __tablename__ = 'profiles'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    bio: Mapped[str] = mapped_column(String(500))
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id'), unique=True)
    
    user: Mapped["User"] = relationship(back_populates="profile")
```

## Many to Many (simple)

```python
from sqlalchemy import Table, Column, Integer, ForeignKey

# Junction table (still uses Table for simple M-M)
student_course = Table(
    'student_course',
    Base.metadata,
    Column('student_id', Integer, ForeignKey('students.id'), primary_key=True),
    Column('course_id', Integer, ForeignKey('courses.id'), primary_key=True)
)

class Student(Base):
    __tablename__ = 'students'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    
    courses: Mapped[List["Course"]] = relationship(
        secondary=student_course,
        back_populates="students"
    )

class Course(Base):
    __tablename__ = 'courses'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(100))
    
    students: Mapped[List["Student"]] = relationship(
        secondary=student_course,
        back_populates="courses"
    )
```

## Many to Many with Junction Table

```python
from datetime import datetime

class Enrollment(Base):
    __tablename__ = 'enrollments'
    
    student_id: Mapped[int] = mapped_column(
        ForeignKey('students.id'),
        primary_key=True
    )
    course_id: Mapped[int] = mapped_column(
        ForeignKey('courses.id'),
        primary_key=True
    )
    enrolled_date: Mapped[datetime] = mapped_column(default=datetime.utcnow)
    grade: Mapped[Optional[str]] = mapped_column(String(2))
    
    student: Mapped["Student"] = relationship(back_populates="enrollments")
    course: Mapped["Course"] = relationship(back_populates="enrollments")

class Student(Base):
    __tablename__ = 'students'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    
    enrollments: Mapped[List["Enrollment"]] = relationship(back_populates="student")

class Course(Base):
    __tablename__ = 'courses'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(100))
    
    enrollments: Mapped[List["Enrollment"]] = relationship(back_populates="course")
```

# Nullable vs Required Fields

```python
class Product(Base):
    __tablename__ = 'products'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    
    # Required (NOT NULL)
    name: Mapped[str] = mapped_column(String(100))
    
    # Optional (NULL allowed)
    description: Mapped[Optional[str]] = mapped_column(String(500))
    
    # With default value
    price: Mapped[float] = mapped_column(default=0.0)
    
    # Server-side default
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
```

# Mapped Column Options

```python
from sqlalchemy import String, Index

class Article(Base):
    __tablename__ = 'articles'
    
    # Auto-increment primary key
    id: Mapped[int] = mapped_column(primary_key=True)
    
    # Unique constraint
    slug: Mapped[str] = mapped_column(String(100), unique=True)
    
    # Indexed column
    title: Mapped[str] = mapped_column(String(200), index=True)
    
    # Not nullable with default
    status: Mapped[str] = mapped_column(String(20), default='draft')
    
    # Nullable with explicit type
    published_at: Mapped[Optional[datetime]] = mapped_column()
```

# Cascade Operations

```python
class Department(Base):
    __tablename__ = 'departments'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    
    # Delete all employees when department is deleted
    employees: Mapped[List["Employee"]] = relationship(
        back_populates="department",
        cascade="all, delete-orphan"
    )

class Employee(Base):
    __tablename__ = 'employees'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    department_id: Mapped[int] = mapped_column(ForeignKey('departments.id'))
    
    department: Mapped["Department"] = relationship(back_populates="employees")
```

---

Bonus - MappedAsDataClass for automatic `__init__`:

```python
from sqlalchemy.orm import MappedAsDataclass

class Base(DeclarativeBase, MappedAsDataclass):
    pass

class Author(Base):
    __tablename__ = 'authors'
    
    # init=False for auto-generated fields
    id: Mapped[int] = mapped_column(primary_key=True, init=False)
    
    # Required parameter in __init__
    name: Mapped[str] = mapped_column(String(100))
    
    # Optional parameter with default
    email: Mapped[Optional[str]] = mapped_column(default=None)
    
    books: Mapped[List["Book"]] = relationship(
        back_populates="author",
        default_factory=list
    )

# Now you can instantiate like a dataclass
author = Author(name="Tolkien", email="tolkien@lotr.com")
```