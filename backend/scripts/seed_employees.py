from app.database.connection import SessionLocal
from app.models import Employee

FIRST_NAMES = [
    "Aarav",
    "Priya",
    "Rohan",
    "Ananya",
    "Vikram",
    "Neha",
    "Siddharth",
    "Kavya",
    "Arjun",
    "Meera",
]

LAST_NAMES = [
    "Sharma",
    "Patel",
    "Nair",
    "Kulkarni",
    "Reddy",
    "Verma",
    "Iyer",
    "Menon",
    "Joshi",
    "Desai",
    "Kapoor",
]

DEPARTMENT_ROLES = [
    (
        "Retail Banking",
        [
            "Teller",
            "Relationship Manager",
            "Branch Operations Officer",
            "Branch Supervisor",
        ],
    ),
    (
        "Loans and Credit",
        [
            "Loan Officer",
            "Credit Analyst",
            "Underwriter",
            "Senior Loan Specialist",
        ],
    ),
    (
        "Finance and Accounts",
        [
            "Accountant",
            "Payroll Specialist",
            "Financial Controller",
            "Treasury Analyst",
        ],
    ),
    (
        "Customer Support",
        [
            "Support Agent",
            "Complaints Handler",
            "Support Team Lead",
            "Client Onboarding Specialist",
        ],
    ),
    (
        "IT Administration",
        [
            "System Administrator",
            "Database Administrator",
            "Security Analyst",
            "Network Engineer",
        ],
    ),
]

EMPLOYEES_PER_DEPARTMENT = 10

EMPLOYEES_DATA = [
    {
        "employee_code": f"EMP{dept_idx * EMPLOYEES_PER_DEPARTMENT + offset + 1:03d}",
        "full_name": (
            f"{FIRST_NAMES[(dept_idx * EMPLOYEES_PER_DEPARTMENT + offset) % len(FIRST_NAMES)]} "
            f"{LAST_NAMES[(dept_idx * EMPLOYEES_PER_DEPARTMENT + offset) % len(LAST_NAMES)]}"
        ),
        "department": department,
        "job_role": roles[offset % len(roles)],
    }
    for dept_idx, (department, roles) in enumerate(DEPARTMENT_ROLES)
    for offset in range(EMPLOYEES_PER_DEPARTMENT)
]


def seed_employees() -> tuple[int, int]:
    """Insert simulated employees idempotently and return (created, skipped) counts."""
    session = SessionLocal()
    created_count = 0
    skipped_count = 0

    try:
        existing_codes = {
            code for (code,) in session.query(Employee.employee_code).all()
        }

        for entry in EMPLOYEES_DATA:
            if entry["employee_code"] in existing_codes:
                skipped_count += 1
                continue

            session.add(
                Employee(
                    employee_code=entry["employee_code"],
                    full_name=entry["full_name"],
                    department=entry["department"],
                    job_role=entry["job_role"],
                    is_active=True,
                )
            )
            existing_codes.add(entry["employee_code"])
            created_count += 1

        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()

    print(
        f"Employee seeding complete: {created_count} created, {skipped_count} skipped."
    )
    return created_count, skipped_count


if __name__ == "__main__":
    seed_employees()
