from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Roles(Base):
    __tablename__ = 'roles'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    created_at = Column(Time, primary_key=False )


class RolePermissions(Base):
    __tablename__ = 'role_permissions'
    role_id = Column(Integer, primary_key=True )
    permission_id = Column(Integer, primary_key=True )


class Permissions(Base):
    __tablename__ = 'permissions'
    id = Column(Integer, primary_key=True, autoincrement=True )
    resource = Column(String, primary_key=False )
    action = Column(String, primary_key=False )
    description = Column(String, primary_key=False )


class AdminUsers(Base):
    __tablename__ = 'admin_users'
    id = Column(UUID, primary_key=True , server_default=text("gen_random_uuid()"))
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    full_name = Column(String, primary_key=False )
    is_active = Column(Boolean, primary_key=False )
    is_superuser = Column(Boolean, primary_key=False )
    otp_2fa_enabled = Column(Boolean, primary_key=False )
    created_at = Column(Time, primary_key=False )
    last_login_at = Column(Time, primary_key=False )


class AdminUserRoles(Base):
    __tablename__ = 'admin_user_roles'
    admin_user_id = Column(UUID, primary_key=True , server_default=text("gen_random_uuid()"))
    role_id = Column(Integer, primary_key=True )
    assigned_at = Column(Time, primary_key=False )


class Departments(Base):
    __tablename__ = 'departments'
    id = Column(UUID, primary_key=True , server_default=text("gen_random_uuid()"))
    name = Column(String, primary_key=False )
    code = Column(String, primary_key=False )
    created_at = Column(Time, primary_key=False )


class CompanyUsers(Base):
    __tablename__ = 'company_users'
    id = Column(UUID, primary_key=True , server_default=text("gen_random_uuid()"))
    dept_id = Column(UUID, primary_key=False )
    email = Column(String, primary_key=False )
    full_name = Column(String, primary_key=False )
    phone = Column(String, primary_key=False )
    is_active = Column(Boolean, primary_key=False )
    created_at = Column(Time, primary_key=False )


class CompanyUserRoles(Base):
    __tablename__ = 'company_user_roles'
    company_user_id = Column(UUID, primary_key=True , server_default=text("gen_random_uuid()"))
    role_id = Column(Integer, primary_key=True )
    assigned_at = Column(Time, primary_key=False )


class LoanProducts(Base):
    __tablename__ = 'loan_products'
    id = Column(UUID, primary_key=True , server_default=text("gen_random_uuid()"))
    name = Column(String, primary_key=False )
    code = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    max_amount = Column(String, primary_key=False )
    min_amount = Column(String, primary_key=False )
    interest_rate = Column(String, primary_key=False )
    term_months = Column(Integer, primary_key=False )
    metadata = Column(JSON, primary_key=False )
    created_at = Column(Time, primary_key=False )


class LoanProductCriteria(Base):
    __tablename__ = 'loan_product_criteria'
    id = Column(Integer, primary_key=True, autoincrement=True )
    product_id = Column(UUID, primary_key=False , server_default=text("gen_random_uuid()"))
    criteria_id = Column(Integer, primary_key=False )
    criteria_value = Column(String, primary_key=False )
    criteria_min_value = Column(String, primary_key=False )
    criteria_max_value = Column(String, primary_key=False )
    is_visible = Column(Boolean, primary_key=False )
    created_at = Column(Time, primary_key=False )
    updated_at = Column(Time, primary_key=False )


class Criteria(Base):
    __tablename__ = 'criteria'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    default_value = Column(String, primary_key=False )
    created_at = Column(Time, primary_key=False )


class AppUsers(Base):
    __tablename__ = 'app_users'
    id = Column(UUID, primary_key=True , server_default=text("gen_random_uuid()"))
    external_id = Column(String, primary_key=False )
    mobile = Column(String, primary_key=False )
    first_name = Column(String, primary_key=False )
    last_name = Column(String, primary_key=False )
    full_name = Column(String, primary_key=False )
    email = Column(String, primary_key=False )
    dob = Column(Date, primary_key=False )
    customer_type = Column(String, primary_key=False )
    kyc_status = Column(String, primary_key=False )
    kyc_documents = Column(JSON, primary_key=False )
    address = Column(JSON, primary_key=False )
    user_metadata = Column(JSON, primary_key=False )
    is_active = Column(Boolean, primary_key=False )
    created_at = Column(Time, primary_key=False )
    updated_at = Column(Time, primary_key=False )
    last_login_at = Column(Time, primary_key=False )


class Loans(Base):
    __tablename__ = 'loans'
    id = Column(UUID, primary_key=True , server_default=text("gen_random_uuid()"))
    customer_id = Column(UUID, primary_key=False , server_default=text("gen_random_uuid()"))
    product_id = Column(UUID, primary_key=False )
    amount = Column(String, primary_key=False )
    tenure_months = Column(Integer, primary_key=False )
    status = Column(String, primary_key=False )
    application_data = Column(JSON, primary_key=False )
    eligibility_score = Column(String, primary_key=False )
    created_by = Column(UUID, primary_key=False )
    created_at = Column(Time, primary_key=False )
    updated_at = Column(Time, primary_key=False )


class LoanJourneys(Base):
    __tablename__ = 'loan_journeys'
    id = Column(UUID, primary_key=True , server_default=text("gen_random_uuid()"))
    loan_id = Column(UUID, primary_key=False , server_default=text("gen_random_uuid()"))
    stage = Column(String, primary_key=False )
    notes = Column(String, primary_key=False )
    actor_type = Column(String, primary_key=False )
    actor_id = Column(UUID, primary_key=False )
    metadata = Column(JSON, primary_key=False )
    created_at = Column(Time, primary_key=False )


class OtpTokens(Base):
    __tablename__ = 'otp_tokens'
    id = Column(UUID, primary_key=True , server_default=text("gen_random_uuid()"))
    purpose = Column(String, primary_key=False )
    target = Column(String, primary_key=False )
    code = Column(String, primary_key=False )
    meta = Column(JSON, primary_key=False )
    consumed = Column(Boolean, primary_key=False )
    expires_at = Column(Time, primary_key=False )
    created_at = Column(Time, primary_key=False )
    created_by = Column(UUID, primary_key=False )


class Sessions(Base):
    __tablename__ = 'sessions'
    id = Column(UUID, primary_key=True , server_default=text("gen_random_uuid()"))
    user_type = Column(String, primary_key=False )
    user_id = Column(UUID, primary_key=False , server_default=text("gen_random_uuid()"))
    session_data = Column(JSON, primary_key=False )
    issued_at = Column(Time, primary_key=False )
    expires_at = Column(Time, primary_key=False )
    revoked = Column(Boolean, primary_key=False )


class AuditLogs(Base):
    __tablename__ = 'audit_logs'
    id = Column(UUID, primary_key=True , server_default=text("gen_random_uuid()"))
    actor_type = Column(String, primary_key=False )
    actor_id = Column(UUID, primary_key=False )
    action = Column(String, primary_key=False )
    resource_type = Column(String, primary_key=False )
    resource_id = Column(UUID, primary_key=False )
    before = Column(JSON, primary_key=False )
    after = Column(JSON, primary_key=False )
    metadata = Column(JSON, primary_key=False )
    created_at = Column(Time, primary_key=False )


