from datetime import datetime, timezone

from sqlalchemy import (
    BigInteger,
    CheckConstraint,
    Column,
    DateTime,
    Float,
    ForeignKey,
    Index,
    Integer,
    String,
    UniqueConstraint,
    func,
    text,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import relationship

from app.database.connection import Base

ALLOWED_RISK_LEVELS = ("Low", "Medium", "High", "Critical")


class RiskAssessment(Base):
    """Combined behavioral risk assessment for an employee over a scored time window."""

    __tablename__ = "risk_assessments"
    __table_args__ = (
        # Restricts risk_level to the four supported severity tiers.
        CheckConstraint(
            "risk_level IN ('Low', 'Medium', 'High', 'Critical')",
            name="ck_risk_assessments_risk_level",
        ),
        # Keeps each normalized/combined score strictly within the 0-100 scale.
        CheckConstraint(
            "anomaly_score >= 0 AND anomaly_score <= 100",
            name="ck_risk_assessments_anomaly_score_range",
        ),
        CheckConstraint(
            "rule_score >= 0 AND rule_score <= 100",
            name="ck_risk_assessments_rule_score_range",
        ),
        CheckConstraint(
            "context_score >= 0 AND context_score <= 100",
            name="ck_risk_assessments_context_score_range",
        ),
        CheckConstraint(
            "risk_score >= 0 AND risk_score <= 100",
            name="ck_risk_assessments_risk_score_range",
        ),
        # Prevents duplicate assessments when re-running detection on the same window and model version.
        UniqueConstraint(
            "employee_id",
            "window_start",
            "window_end",
            "model_version",
            name="uq_risk_assessments_employee_window_model",
        ),
        # Index for listing and ordering the highest-risk assessment results.
        Index("ix_risk_assessments_risk_score", "risk_score"),
        # Index for time-range queries across scored activity windows.
        Index("ix_risk_assessments_window_start", "window_start"),
    )

    id = Column(BigInteger, primary_key=True)
    employee_id = Column(Integer, ForeignKey("employees.id"), nullable=False)
    # Start and end of the scored activity window, always stored in UTC.
    window_start = Column(DateTime(timezone=True), nullable=False)
    window_end = Column(DateTime(timezone=True), nullable=False)
    anomaly_score = Column(
        Float,
        nullable=False,
        default=0.0,
        server_default=text("0.0"),
    )
    rule_score = Column(
        Float,
        nullable=False,
        default=0.0,
        server_default=text("0.0"),
    )
    context_score = Column(
        Float,
        nullable=False,
        default=0.0,
        server_default=text("0.0"),
    )
    risk_score = Column(Float, nullable=False)
    risk_level = Column(String(20), nullable=False)
    evidence = Column(
        JSONB,
        nullable=False,
        default=dict,
        server_default=text("'{}'::jsonb"),
    )
    model_version = Column(String(50), nullable=True)
    created_at = Column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
        server_default=func.now(),
    )

    employee = relationship("Employee", back_populates="risk_assessments")
    alert = relationship("Alert", back_populates="assessment", uselist=False)
