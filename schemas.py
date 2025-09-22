from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Roles(BaseModel):
    name: str
    description: Optional[str]=None
    created_at: Optional[datetime.time]=None


class ReadRoles(BaseModel):
    name: str
    description: Optional[str]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class RolePermissions(BaseModel):
    role_id: int
    permission_id: int


class ReadRolePermissions(BaseModel):
    role_id: int
    permission_id: int
    class Config:
        from_attributes = True


class Permissions(BaseModel):
    resource: str
    action: str
    description: Optional[str]=None


class ReadPermissions(BaseModel):
    resource: str
    action: str
    description: Optional[str]=None
    class Config:
        from_attributes = True


class AdminUsers(BaseModel):
    id: uuid.UUID
    email: Any
    password_hash: str
    full_name: Optional[str]=None
    is_active: Optional[bool]=None
    is_superuser: Optional[bool]=None
    otp_2fa_enabled: Optional[bool]=None
    created_at: Optional[datetime.time]=None
    last_login_at: Optional[datetime.time]=None


class ReadAdminUsers(BaseModel):
    id: uuid.UUID
    email: Any
    password_hash: str
    full_name: Optional[str]=None
    is_active: Optional[bool]=None
    is_superuser: Optional[bool]=None
    otp_2fa_enabled: Optional[bool]=None
    created_at: Optional[datetime.time]=None
    last_login_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class AdminUserRoles(BaseModel):
    admin_user_id: uuid.UUID
    role_id: int
    assigned_at: Optional[datetime.time]=None


class ReadAdminUserRoles(BaseModel):
    admin_user_id: uuid.UUID
    role_id: int
    assigned_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class Departments(BaseModel):
    id: uuid.UUID
    name: str
    code: Optional[str]=None
    created_at: Optional[datetime.time]=None


class ReadDepartments(BaseModel):
    id: uuid.UUID
    name: str
    code: Optional[str]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class CompanyUsers(BaseModel):
    id: uuid.UUID
    dept_id: Optional[uuid.UUID]=None
    email: Any
    full_name: Optional[str]=None
    phone: Optional[str]=None
    is_active: Optional[bool]=None
    created_at: Optional[datetime.time]=None


class ReadCompanyUsers(BaseModel):
    id: uuid.UUID
    dept_id: Optional[uuid.UUID]=None
    email: Any
    full_name: Optional[str]=None
    phone: Optional[str]=None
    is_active: Optional[bool]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class CompanyUserRoles(BaseModel):
    company_user_id: uuid.UUID
    role_id: int
    assigned_at: Optional[datetime.time]=None


class ReadCompanyUserRoles(BaseModel):
    company_user_id: uuid.UUID
    role_id: int
    assigned_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class LoanProducts(BaseModel):
    id: uuid.UUID
    name: str
    code: Optional[str]=None
    description: Optional[str]=None
    max_amount: Optional[Any]=None
    min_amount: Optional[Any]=None
    interest_rate: Optional[Any]=None
    term_months: Optional[int]=None
    metadata: Optional[Dict]=None
    created_at: Optional[datetime.time]=None


class ReadLoanProducts(BaseModel):
    id: uuid.UUID
    name: str
    code: Optional[str]=None
    description: Optional[str]=None
    max_amount: Optional[Any]=None
    min_amount: Optional[Any]=None
    interest_rate: Optional[Any]=None
    term_months: Optional[int]=None
    metadata: Optional[Dict]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class LoanProductCriteria(BaseModel):
    product_id: uuid.UUID
    criteria_id: int
    criteria_value: Optional[str]=None
    criteria_min_value: Optional[Any]=None
    criteria_max_value: Optional[Any]=None
    is_visible: Optional[bool]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None


class ReadLoanProductCriteria(BaseModel):
    product_id: uuid.UUID
    criteria_id: int
    criteria_value: Optional[str]=None
    criteria_min_value: Optional[Any]=None
    criteria_max_value: Optional[Any]=None
    is_visible: Optional[bool]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class Criteria(BaseModel):
    name: str
    description: Optional[str]=None
    default_value: Optional[str]=None
    created_at: Optional[datetime.time]=None


class ReadCriteria(BaseModel):
    name: str
    description: Optional[str]=None
    default_value: Optional[str]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class AppUsers(BaseModel):
    id: uuid.UUID
    external_id: Optional[str]=None
    mobile: str
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    full_name: Optional[str]=None
    email: Optional[Any]=None
    dob: Optional[datetime.date]=None
    customer_type: str
    kyc_status: Optional[str]=None
    kyc_documents: Optional[Dict]=None
    address: Optional[Dict]=None
    user_metadata: Optional[Dict]=None
    is_active: Optional[bool]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None
    last_login_at: Optional[datetime.time]=None


class ReadAppUsers(BaseModel):
    id: uuid.UUID
    external_id: Optional[str]=None
    mobile: str
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    full_name: Optional[str]=None
    email: Optional[Any]=None
    dob: Optional[datetime.date]=None
    customer_type: str
    kyc_status: Optional[str]=None
    kyc_documents: Optional[Dict]=None
    address: Optional[Dict]=None
    user_metadata: Optional[Dict]=None
    is_active: Optional[bool]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None
    last_login_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class Loans(BaseModel):
    id: uuid.UUID
    customer_id: uuid.UUID
    product_id: Optional[uuid.UUID]=None
    amount: Any
    tenure_months: Optional[int]=None
    status: Optional[str]=None
    application_data: Optional[Dict]=None
    eligibility_score: Optional[Any]=None
    created_by: Optional[uuid.UUID]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None


class ReadLoans(BaseModel):
    id: uuid.UUID
    customer_id: uuid.UUID
    product_id: Optional[uuid.UUID]=None
    amount: Any
    tenure_months: Optional[int]=None
    status: Optional[str]=None
    application_data: Optional[Dict]=None
    eligibility_score: Optional[Any]=None
    created_by: Optional[uuid.UUID]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class LoanJourneys(BaseModel):
    id: uuid.UUID
    loan_id: uuid.UUID
    stage: str
    notes: Optional[str]=None
    actor_type: Optional[str]=None
    actor_id: Optional[uuid.UUID]=None
    metadata: Optional[Dict]=None
    created_at: Optional[datetime.time]=None


class ReadLoanJourneys(BaseModel):
    id: uuid.UUID
    loan_id: uuid.UUID
    stage: str
    notes: Optional[str]=None
    actor_type: Optional[str]=None
    actor_id: Optional[uuid.UUID]=None
    metadata: Optional[Dict]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class OtpTokens(BaseModel):
    id: uuid.UUID
    purpose: str
    target: str
    code: str
    meta: Optional[Dict]=None
    consumed: Optional[bool]=None
    expires_at: datetime.time
    created_at: Optional[datetime.time]=None
    created_by: Optional[uuid.UUID]=None


class ReadOtpTokens(BaseModel):
    id: uuid.UUID
    purpose: str
    target: str
    code: str
    meta: Optional[Dict]=None
    consumed: Optional[bool]=None
    expires_at: datetime.time
    created_at: Optional[datetime.time]=None
    created_by: Optional[uuid.UUID]=None
    class Config:
        from_attributes = True


class Sessions(BaseModel):
    id: uuid.UUID
    user_type: str
    user_id: uuid.UUID
    session_data: Optional[Dict]=None
    issued_at: Optional[datetime.time]=None
    expires_at: Optional[datetime.time]=None
    revoked: Optional[bool]=None


class ReadSessions(BaseModel):
    id: uuid.UUID
    user_type: str
    user_id: uuid.UUID
    session_data: Optional[Dict]=None
    issued_at: Optional[datetime.time]=None
    expires_at: Optional[datetime.time]=None
    revoked: Optional[bool]=None
    class Config:
        from_attributes = True


class AuditLogs(BaseModel):
    id: uuid.UUID
    actor_type: Optional[str]=None
    actor_id: Optional[uuid.UUID]=None
    action: str
    resource_type: Optional[str]=None
    resource_id: Optional[uuid.UUID]=None
    before: Optional[Dict]=None
    after: Optional[Dict]=None
    metadata: Optional[Dict]=None
    created_at: Optional[datetime.time]=None


class ReadAuditLogs(BaseModel):
    id: uuid.UUID
    actor_type: Optional[str]=None
    actor_id: Optional[uuid.UUID]=None
    action: str
    resource_type: Optional[str]=None
    resource_id: Optional[uuid.UUID]=None
    before: Optional[Dict]=None
    after: Optional[Dict]=None
    metadata: Optional[Dict]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True




class PostPermissions(BaseModel):
    resource: Optional[str]=None
    action: Optional[str]=None
    description: Optional[str]=None

    class Config:
        from_attributes = True



class PutRolesId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostCompanyUserRoles(BaseModel):
    role_id: Optional[int]=None
    assigned_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostSessions(BaseModel):
    user_type: Optional[str]=None
    session_data: Optional[Any]=None
    issued_at: Optional[Any]=None
    expires_at: Optional[Any]=None
    revoked: Optional[bool]=None

    class Config:
        from_attributes = True



class PutCriteriaId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    default_value: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostAuditLogs(BaseModel):
    actor_type: Optional[str]=None
    actor_id: Optional[Any]=None
    action: Optional[str]=None
    resource_type: Optional[str]=None
    resource_id: Optional[Any]=None
    before: Optional[Any]=None
    after: Optional[Any]=None
    metadata: Optional[Any]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutAuditLogsId(BaseModel):
    id: Optional[Any]=None
    actor_type: Optional[str]=None
    actor_id: Optional[Any]=None
    action: Optional[str]=None
    resource_type: Optional[str]=None
    resource_id: Optional[Any]=None
    before: Optional[Any]=None
    after: Optional[Any]=None
    metadata: Optional[Any]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostLoanJourneys(BaseModel):
    stage: Optional[str]=None
    notes: Optional[str]=None
    actor_type: Optional[str]=None
    actor_id: Optional[Any]=None
    metadata: Optional[Any]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostRolePermissions(BaseModel):
    role_id: Optional[int]=None
    permission_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostLoans(BaseModel):
    product_id: Optional[Any]=None
    amount: Optional[str]=None
    tenure_months: Optional[int]=None
    status: Optional[str]=None
    application_data: Optional[Any]=None
    eligibility_score: Optional[str]=None
    created_by: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutLoansId(BaseModel):
    id: Optional[Any]=None
    customer_id: Optional[Any]=None
    product_id: Optional[Any]=None
    amount: Optional[str]=None
    tenure_months: Optional[int]=None
    status: Optional[str]=None
    application_data: Optional[Any]=None
    eligibility_score: Optional[str]=None
    created_by: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutAppUsersId(BaseModel):
    id: Optional[Any]=None
    external_id: Optional[str]=None
    mobile: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    full_name: Optional[str]=None
    email: Optional[str]=None
    dob: Optional[Any]=None
    customer_type: Optional[str]=None
    kyc_status: Optional[str]=None
    kyc_documents: Optional[Any]=None
    address: Optional[Any]=None
    user_metadata: Optional[Any]=None
    is_active: Optional[bool]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    last_login_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostCriteria(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    default_value: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostAdminUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    is_active: Optional[bool]=None
    is_superuser: Optional[bool]=None
    otp_2fa_enabled: Optional[bool]=None
    created_at: Optional[Any]=None
    last_login_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutAdminUsersId(BaseModel):
    id: Optional[Any]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    is_active: Optional[bool]=None
    is_superuser: Optional[bool]=None
    otp_2fa_enabled: Optional[bool]=None
    created_at: Optional[Any]=None
    last_login_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutAdminUserRolesAdminUserId(BaseModel):
    admin_user_id: Optional[Any]=None
    role_id: Optional[int]=None
    assigned_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostAppUsers(BaseModel):
    external_id: Optional[str]=None
    mobile: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    full_name: Optional[str]=None
    email: Optional[str]=None
    dob: Optional[Any]=None
    customer_type: Optional[str]=None
    kyc_status: Optional[str]=None
    kyc_documents: Optional[Any]=None
    address: Optional[Any]=None
    user_metadata: Optional[Any]=None
    is_active: Optional[bool]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    last_login_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostLoanProducts(BaseModel):
    name: Optional[str]=None
    code: Optional[str]=None
    description: Optional[str]=None
    max_amount: Optional[str]=None
    min_amount: Optional[str]=None
    interest_rate: Optional[str]=None
    term_months: Optional[int]=None
    metadata: Optional[Any]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutSessionsId(BaseModel):
    id: Optional[Any]=None
    user_type: Optional[str]=None
    user_id: Optional[Any]=None
    session_data: Optional[Any]=None
    issued_at: Optional[Any]=None
    expires_at: Optional[Any]=None
    revoked: Optional[bool]=None

    class Config:
        from_attributes = True



class PutLoanJourneysId(BaseModel):
    id: Optional[Any]=None
    loan_id: Optional[Any]=None
    stage: Optional[str]=None
    notes: Optional[str]=None
    actor_type: Optional[str]=None
    actor_id: Optional[Any]=None
    metadata: Optional[Any]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostCompanyUsers(BaseModel):
    dept_id: Optional[Any]=None
    email: Optional[str]=None
    full_name: Optional[str]=None
    phone: Optional[str]=None
    is_active: Optional[bool]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutCompanyUsersId(BaseModel):
    id: Optional[Any]=None
    dept_id: Optional[Any]=None
    email: Optional[str]=None
    full_name: Optional[str]=None
    phone: Optional[str]=None
    is_active: Optional[bool]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostLoanProductCriteria(BaseModel):
    criteria_id: Optional[int]=None
    criteria_value: Optional[str]=None
    criteria_min_value: Optional[str]=None
    criteria_max_value: Optional[str]=None
    is_visible: Optional[bool]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutLoanProductCriteriaId(BaseModel):
    id: Optional[int]=None
    product_id: Optional[Any]=None
    criteria_id: Optional[int]=None
    criteria_value: Optional[str]=None
    criteria_min_value: Optional[str]=None
    criteria_max_value: Optional[str]=None
    is_visible: Optional[bool]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostDepartments(BaseModel):
    name: Optional[str]=None
    code: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutDepartmentsId(BaseModel):
    id: Optional[Any]=None
    name: Optional[str]=None
    code: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostRoles(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostOtpTokens(BaseModel):
    purpose: Optional[str]=None
    target: Optional[str]=None
    code: Optional[str]=None
    meta: Optional[Any]=None
    consumed: Optional[bool]=None
    expires_at: Optional[Any]=None
    created_at: Optional[Any]=None
    created_by: Optional[Any]=None

    class Config:
        from_attributes = True



class PostAdminUserRoles(BaseModel):
    role_id: Optional[int]=None
    assigned_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutLoanProductsId(BaseModel):
    id: Optional[Any]=None
    name: Optional[str]=None
    code: Optional[str]=None
    description: Optional[str]=None
    max_amount: Optional[str]=None
    min_amount: Optional[str]=None
    interest_rate: Optional[str]=None
    term_months: Optional[int]=None
    metadata: Optional[Any]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutPermissionsId(BaseModel):
    id: Optional[int]=None
    resource: Optional[str]=None
    action: Optional[str]=None
    description: Optional[str]=None

    class Config:
        from_attributes = True



class PutRolePermissionsRoleId(BaseModel):
    role_id: Optional[int]=None
    permission_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutOtpTokensId(BaseModel):
    id: Optional[Any]=None
    purpose: Optional[str]=None
    target: Optional[str]=None
    code: Optional[str]=None
    meta: Optional[Any]=None
    consumed: Optional[bool]=None
    expires_at: Optional[Any]=None
    created_at: Optional[Any]=None
    created_by: Optional[Any]=None

    class Config:
        from_attributes = True



class PutCompanyUserRolesCompanyUserId(BaseModel):
    company_user_id: Optional[Any]=None
    role_id: Optional[int]=None
    assigned_at: Optional[Any]=None

    class Config:
        from_attributes = True

