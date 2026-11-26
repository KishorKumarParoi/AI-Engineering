import uuid
from datetime import date, datetime, timezone
from sqlalchemy import Column, String, Float, Integer, Boolean, ForeignKey, Date, DateTime, JSON
from sqlalchemy.orm import relationship
from app.db.session import Base


class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    full_name = Column(String, nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    profile = relationship("Profile", back_populates="user", uselist=False, cascade="all, delete-orphan")
    meals = relationship("MealLog", back_populates="user", cascade="all, delete-orphan")
    daily_targets = relationship("DailyTarget", back_populates="user", cascade="all, delete-orphan")


class Profile(Base):
    __tablename__ = "profiles"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False)
    age = Column(Integer, nullable=False)
    gender = Column(String, nullable=False)
    height_cm = Column(Float, nullable=False)
    weight_kg = Column(Float, nullable=False)
    body_fat_percentage = Column(Float, nullable=True)
    activity_level = Column(String, default="moderate")
    goal = Column(String, default="fat_loss_moderate")
    training_days_per_week = Column(Integer, default=4)
    target_calories = Column(Integer, nullable=False)
    target_protein_g = Column(Float, nullable=False)
    target_carbs_g = Column(Float, nullable=False)
    target_fats_g = Column(Float, nullable=False)
    target_fiber_g = Column(Float, nullable=False)
    target_water_liters = Column(Float, nullable=False)
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))

    user = relationship("User", back_populates="profile")


class MealLog(Base):
    __tablename__ = "meal_logs"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    log_date = Column(Date, default=date.today, index=True)
    meal_type = Column(String, nullable=False)  # breakfast, lunch, dinner, snack
    title = Column(String, nullable=False)
    calories = Column(Integer, nullable=False)
    protein_g = Column(Float, default=0.0)
    carbs_g = Column(Float, default=0.0)
    fats_g = Column(Float, default=0.0)
    fiber_g = Column(Float, default=0.0)
    image_url = Column(String, nullable=True)
    detected_items = Column(JSON, nullable=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    user = relationship("User", back_populates="meals")


class DailyTarget(Base):
    __tablename__ = "daily_targets"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    target_date = Column(Date, default=date.today, index=True)
    consumed_calories = Column(Integer, default=0)
    consumed_protein_g = Column(Float, default=0.0)
    consumed_carbs_g = Column(Float, default=0.0)
    consumed_fats_g = Column(Float, default=0.0)
    consumed_water_ml = Column(Integer, default=0)
    burned_calories = Column(Integer, default=0)
    streak_days = Column(Integer, default=1)

    user = relationship("User", back_populates="daily_targets")
