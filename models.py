from sqlalchemy import MetaData, Table, Column, Integer, String, DateTime, Text, ForeignKey, insert, select
from datetime import datetime
from db import engine

# 1. Setup Engine and Metadata
# Metadata holds the collection of Table objects and their associated schema
metadata = MetaData()

# 2. Define Tables (Core Style)
# ---------------- USER ----------------
users = Table(
    'user', metadata,
    Column('id', Integer, primary_key=True),
    Column('username', String(100), unique=True, nullable=False),
    Column('email', String(120), unique=True, nullable=False),
    Column('password', String(255), nullable=False),
    Column('phone', String(20)),
    Column('age', Integer),
    Column('major', String(100)),
    Column('created_at', DateTime, default=datetime.utcnow)
)

# ---------------- SKILL ----------------
skills = Table(
    'skill', metadata,
    Column('id', Integer, primary_key=True),
    Column('name', String(100), unique=True)
)

# ---------------- USER SKILL ----------------
user_skills = Table(
    'user_skill', metadata,
    Column('id', Integer, primary_key=True),
    Column('user_id', Integer, ForeignKey('user.id')),
    Column('skill_id', Integer, ForeignKey('skill.id')),
    Column('proficiency', String(50))
)

# ---------------- COURSE ----------------
courses = Table(
    'course', metadata,
    Column('id', Integer, primary_key=True),
    Column('title', String(200)),
    Column('description', Text),
    Column('instructor', String(100)),
    Column('skill_requirements', Text)
)

# 3. Create Tables in the Database
metadata.create_all(engine)