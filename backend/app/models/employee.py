from datetime import datetime, timezone

from sqlalchemy import Boolean, CheckConstraint, Column, DateTime, Integer, String, func, text
from sqlalchemy.orm import relationship

from app.database.connection import Base

ALLOWED_DEPARTMENTS = (
    "Retail Banking",
    "Loans and Credit",
    "Finance and Accounts",
    "Customer Support",
    "IT Administration",
)


class Employee(Base):
    """Monitored employee profile within the simulated financial institution."""

    __tablename__ = "employees"
    __table_args__ = (
        CheckConstraint(
            "department IN ("
            "'Retail Banking', "
            "'Loans and Credit', "
            "'Finance and Accounts', "
            "'Customer Support', "
            "'IT Administration'"
            ")",
            name="ck_employees_department",
        ),
    )

    id = Column(Integer, primary_key=True)
    # Indexed for fast lookups by employee_code during activity ingestion and risk profiling.
    employee_code = Column(String(64), unique=True, index=True, nullable=False)
    full_name = Column(String(255), nullable=False)
    department = Column(String(100), nullable=False)
    job_role = Column(String(100), nullable=False)
    is_active = Column(
        Boolean,
        nullable=False,
        default=True,
        server_default=text("true"),
    )
    created_at = Column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
        server_default=func.now(),
    )

    activity_logs = relationship("ActivityLog", back_populates="employee")
    behavior_profiles = relationship("BehaviorProfile", back_populates="employee")
    risk_assessments = relationship("RiskAssessment", back_populates="employee")
