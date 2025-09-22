from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def post_permissions(db: Session, raw_data: schemas.PostPermissions):
    resource: str = raw_data.resource
    action: str = raw_data.action
    description: str = raw_data.description

    record_to_be_added = {
        "action": action,
        "resource": resource,
        "description": description,
    }
    new_permissions = models.Permissions(**record_to_be_added)
    db.add(new_permissions)
    db.commit()
    db.refresh(new_permissions)
    permissions_inserted_record = new_permissions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"permissions_inserted_record": permissions_inserted_record},
    }
    return res


async def delete_permissions_id(db: Session, id: int):

    query = db.query(models.Permissions)
    query = query.filter(and_(models.Permissions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        permissions_deleted = record_to_delete.to_dict()
    else:
        permissions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"permissions_deleted": permissions_deleted},
    }
    return res


async def put_roles_id(db: Session, raw_data: schemas.PutRolesId):
    id: int = raw_data.id
    name: str = raw_data.name
    description: str = raw_data.description
    created_at: datetime.datetime = raw_data.created_at

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))
    roles_edited_record = query.first()

    if roles_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "created_at": created_at,
            "description": description,
        }.items():
            setattr(roles_edited_record, key, value)

        db.commit()
        db.refresh(roles_edited_record)

        roles_edited_record = (
            roles_edited_record.to_dict()
            if hasattr(roles_edited_record, "to_dict")
            else vars(roles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_edited_record": roles_edited_record},
    }
    return res


async def get_roles(db: Session):

    query = db.query(models.Roles)

    roles_all = query.all()
    roles_all = (
        [new_data.to_dict() for new_data in roles_all] if roles_all else roles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_all": roles_all},
    }
    return res


async def get_roles_id(db: Session, id: int):

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))

    roles_one = query.first()

    roles_one = (
        (roles_one.to_dict() if hasattr(roles_one, "to_dict") else vars(roles_one))
        if roles_one
        else roles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_one": roles_one},
    }
    return res


async def post_company_user_roles(db: Session, raw_data: schemas.PostCompanyUserRoles):
    role_id: int = raw_data.role_id
    assigned_at: datetime.datetime = raw_data.assigned_at

    record_to_be_added = {"role_id": role_id, "assigned_at": assigned_at}
    new_company_user_roles = models.CompanyUserRoles(**record_to_be_added)
    db.add(new_company_user_roles)
    db.commit()
    db.refresh(new_company_user_roles)
    company_user_roles_inserted_record = new_company_user_roles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "company_user_roles_inserted_record": company_user_roles_inserted_record
        },
    }
    return res


async def get_permissions(db: Session):

    query = db.query(models.Permissions)

    permissions_all = query.all()
    permissions_all = (
        [new_data.to_dict() for new_data in permissions_all]
        if permissions_all
        else permissions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"permissions_all": permissions_all},
    }
    return res


async def get_audit_logs_id(db: Session, id: int):

    query = db.query(models.AuditLogs)
    query = query.filter(and_(models.AuditLogs.id == id))

    audit_logs_one = query.first()

    audit_logs_one = (
        (
            audit_logs_one.to_dict()
            if hasattr(audit_logs_one, "to_dict")
            else vars(audit_logs_one)
        )
        if audit_logs_one
        else audit_logs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audit_logs_one": audit_logs_one},
    }
    return res


async def post_sessions(db: Session, raw_data: schemas.PostSessions):
    user_type: str = raw_data.user_type
    session_data: dict = raw_data.session_data
    issued_at: datetime.datetime = raw_data.issued_at
    expires_at: datetime.datetime = raw_data.expires_at
    revoked: bool = raw_data.revoked

    record_to_be_added = {
        "revoked": revoked,
        "issued_at": issued_at,
        "user_type": user_type,
        "expires_at": expires_at,
        "session_data": session_data,
    }
    new_sessions = models.Sessions(**record_to_be_added)
    db.add(new_sessions)
    db.commit()
    db.refresh(new_sessions)
    sessions_inserted_record = new_sessions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sessions_inserted_record": sessions_inserted_record},
    }
    return res


async def delete_company_user_roles_company_user_id(db: Session, company_user_id: int):

    query = db.query(models.CompanyUserRoles)
    query = query.filter(
        and_(models.CompanyUserRoles.company_user_id == company_user_id)
    )

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        company_user_roles_deleted = record_to_delete.to_dict()
    else:
        company_user_roles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"company_user_roles_deleted": company_user_roles_deleted},
    }
    return res


async def get_otp_tokens(db: Session):

    query = db.query(models.OtpTokens)

    otp_tokens_all = query.all()
    otp_tokens_all = (
        [new_data.to_dict() for new_data in otp_tokens_all]
        if otp_tokens_all
        else otp_tokens_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"otp_tokens_all": otp_tokens_all},
    }
    return res


async def put_criteria_id(db: Session, raw_data: schemas.PutCriteriaId):
    id: int = raw_data.id
    name: str = raw_data.name
    description: str = raw_data.description
    default_value: str = raw_data.default_value
    created_at: datetime.datetime = raw_data.created_at

    query = db.query(models.Criteria)
    query = query.filter(and_(models.Criteria.id == id))
    criteria_edited_record = query.first()

    if criteria_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "created_at": created_at,
            "description": description,
            "default_value": default_value,
        }.items():
            setattr(criteria_edited_record, key, value)

        db.commit()
        db.refresh(criteria_edited_record)

        criteria_edited_record = (
            criteria_edited_record.to_dict()
            if hasattr(criteria_edited_record, "to_dict")
            else vars(criteria_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"criteria_edited_record": criteria_edited_record},
    }
    return res


async def delete_otp_tokens_id(db: Session, id: int):

    query = db.query(models.OtpTokens)
    query = query.filter(and_(models.OtpTokens.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        otp_tokens_deleted = record_to_delete.to_dict()
    else:
        otp_tokens_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"otp_tokens_deleted": otp_tokens_deleted},
    }
    return res


async def get_audit_logs(db: Session):

    query = db.query(models.AuditLogs)

    audit_logs_all = query.all()
    audit_logs_all = (
        [new_data.to_dict() for new_data in audit_logs_all]
        if audit_logs_all
        else audit_logs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audit_logs_all": audit_logs_all},
    }
    return res


async def post_audit_logs(db: Session, raw_data: schemas.PostAuditLogs):
    actor_type: str = raw_data.actor_type
    actor_id: uuid.UUID = raw_data.actor_id
    action: str = raw_data.action
    resource_type: str = raw_data.resource_type
    resource_id: uuid.UUID = raw_data.resource_id
    before: dict = raw_data.before
    after: dict = raw_data.after
    metadata: dict = raw_data.metadata
    created_at: datetime.datetime = raw_data.created_at

    record_to_be_added = {
        "after": after,
        "action": action,
        "before": before,
        "actor_id": actor_id,
        "metadata": metadata,
        "actor_type": actor_type,
        "created_at": created_at,
        "resource_id": resource_id,
        "resource_type": resource_type,
    }
    new_audit_logs = models.AuditLogs(**record_to_be_added)
    db.add(new_audit_logs)
    db.commit()
    db.refresh(new_audit_logs)
    audit_logs_inserted_record = new_audit_logs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audit_logs_inserted_record": audit_logs_inserted_record},
    }
    return res


async def put_audit_logs_id(db: Session, raw_data: schemas.PutAuditLogsId):
    id: uuid.UUID = raw_data.id
    actor_type: str = raw_data.actor_type
    actor_id: uuid.UUID = raw_data.actor_id
    action: str = raw_data.action
    resource_type: str = raw_data.resource_type
    resource_id: uuid.UUID = raw_data.resource_id
    before: dict = raw_data.before
    after: dict = raw_data.after
    metadata: dict = raw_data.metadata
    created_at: datetime.datetime = raw_data.created_at

    query = db.query(models.AuditLogs)
    query = query.filter(and_(models.AuditLogs.id == id))
    audit_logs_edited_record = query.first()

    if audit_logs_edited_record:
        for key, value in {
            "id": id,
            "after": after,
            "action": action,
            "before": before,
            "actor_id": actor_id,
            "metadata": metadata,
            "actor_type": actor_type,
            "created_at": created_at,
            "resource_id": resource_id,
            "resource_type": resource_type,
        }.items():
            setattr(audit_logs_edited_record, key, value)

        db.commit()
        db.refresh(audit_logs_edited_record)

        audit_logs_edited_record = (
            audit_logs_edited_record.to_dict()
            if hasattr(audit_logs_edited_record, "to_dict")
            else vars(audit_logs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audit_logs_edited_record": audit_logs_edited_record},
    }
    return res


async def get_permissions_id(db: Session, id: int):

    query = db.query(models.Permissions)
    query = query.filter(and_(models.Permissions.id == id))

    permissions_one = query.first()

    permissions_one = (
        (
            permissions_one.to_dict()
            if hasattr(permissions_one, "to_dict")
            else vars(permissions_one)
        )
        if permissions_one
        else permissions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"permissions_one": permissions_one},
    }
    return res


async def delete_audit_logs_id(db: Session, id: int):

    query = db.query(models.AuditLogs)
    query = query.filter(and_(models.AuditLogs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        audit_logs_deleted = record_to_delete.to_dict()
    else:
        audit_logs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audit_logs_deleted": audit_logs_deleted},
    }
    return res


async def get_loan_journeys_id(db: Session, id: int):

    query = db.query(models.LoanJourneys)
    query = query.filter(and_(models.LoanJourneys.id == id))

    loan_journeys_one = query.first()

    loan_journeys_one = (
        (
            loan_journeys_one.to_dict()
            if hasattr(loan_journeys_one, "to_dict")
            else vars(loan_journeys_one)
        )
        if loan_journeys_one
        else loan_journeys_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_journeys_one": loan_journeys_one},
    }
    return res


async def post_loan_journeys(db: Session, raw_data: schemas.PostLoanJourneys):
    stage: str = raw_data.stage
    notes: str = raw_data.notes
    actor_type: str = raw_data.actor_type
    actor_id: uuid.UUID = raw_data.actor_id
    metadata: dict = raw_data.metadata
    created_at: datetime.datetime = raw_data.created_at

    record_to_be_added = {
        "notes": notes,
        "stage": stage,
        "actor_id": actor_id,
        "metadata": metadata,
        "actor_type": actor_type,
        "created_at": created_at,
    }
    new_loan_journeys = models.LoanJourneys(**record_to_be_added)
    db.add(new_loan_journeys)
    db.commit()
    db.refresh(new_loan_journeys)
    loan_journeys_inserted_record = new_loan_journeys.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_journeys_inserted_record": loan_journeys_inserted_record},
    }
    return res


async def get_role_permissions(db: Session):

    query = db.query(models.RolePermissions)

    role_permissions_all = query.all()
    role_permissions_all = (
        [new_data.to_dict() for new_data in role_permissions_all]
        if role_permissions_all
        else role_permissions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"role_permissions_all": role_permissions_all},
    }
    return res


async def get_role_permissions_role_id(db: Session, role_id: int):

    query = db.query(models.RolePermissions)
    query = query.filter(and_(models.RolePermissions.role_id == role_id))

    role_permissions_one = query.first()

    role_permissions_one = (
        (
            role_permissions_one.to_dict()
            if hasattr(role_permissions_one, "to_dict")
            else vars(role_permissions_one)
        )
        if role_permissions_one
        else role_permissions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"role_permissions_one": role_permissions_one},
    }
    return res


async def post_role_permissions(db: Session, raw_data: schemas.PostRolePermissions):
    role_id: int = raw_data.role_id
    permission_id: int = raw_data.permission_id

    record_to_be_added = {"role_id": role_id, "permission_id": permission_id}
    new_role_permissions = models.RolePermissions(**record_to_be_added)
    db.add(new_role_permissions)
    db.commit()
    db.refresh(new_role_permissions)
    role_permissions_inserted_record = new_role_permissions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"role_permissions_inserted_record": role_permissions_inserted_record},
    }
    return res


async def post_loans(db: Session, raw_data: schemas.PostLoans):
    product_id: uuid.UUID = raw_data.product_id
    amount: str = raw_data.amount
    tenure_months: int = raw_data.tenure_months
    status: str = raw_data.status
    application_data: dict = raw_data.application_data
    eligibility_score: str = raw_data.eligibility_score
    created_by: uuid.UUID = raw_data.created_by
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    record_to_be_added = {
        "amount": amount,
        "status": status,
        "created_at": created_at,
        "created_by": created_by,
        "product_id": product_id,
        "updated_at": updated_at,
        "tenure_months": tenure_months,
        "application_data": application_data,
        "eligibility_score": eligibility_score,
    }
    new_loans = models.Loans(**record_to_be_added)
    db.add(new_loans)
    db.commit()
    db.refresh(new_loans)
    loans_inserted_record = new_loans.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loans_inserted_record": loans_inserted_record},
    }
    return res


async def put_loans_id(db: Session, raw_data: schemas.PutLoansId):
    id: uuid.UUID = raw_data.id
    customer_id: uuid.UUID = raw_data.customer_id
    product_id: uuid.UUID = raw_data.product_id
    amount: str = raw_data.amount
    tenure_months: int = raw_data.tenure_months
    status: str = raw_data.status
    application_data: dict = raw_data.application_data
    eligibility_score: str = raw_data.eligibility_score
    created_by: uuid.UUID = raw_data.created_by
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    query = db.query(models.Loans)
    query = query.filter(and_(models.Loans.id == id))
    loans_edited_record = query.first()

    if loans_edited_record:
        for key, value in {
            "id": id,
            "amount": amount,
            "status": status,
            "created_at": created_at,
            "created_by": created_by,
            "product_id": product_id,
            "updated_at": updated_at,
            "customer_id": customer_id,
            "tenure_months": tenure_months,
            "application_data": application_data,
            "eligibility_score": eligibility_score,
        }.items():
            setattr(loans_edited_record, key, value)

        db.commit()
        db.refresh(loans_edited_record)

        loans_edited_record = (
            loans_edited_record.to_dict()
            if hasattr(loans_edited_record, "to_dict")
            else vars(loans_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loans_edited_record": loans_edited_record},
    }
    return res


async def get_loans(db: Session):

    query = db.query(models.Loans)

    loans_all = query.all()
    loans_all = (
        [new_data.to_dict() for new_data in loans_all] if loans_all else loans_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loans_all": loans_all},
    }
    return res


async def get_loans_id(db: Session, id: int):

    query = db.query(models.Loans)
    query = query.filter(and_(models.Loans.id == id))

    loans_one = query.first()

    loans_one = (
        (loans_one.to_dict() if hasattr(loans_one, "to_dict") else vars(loans_one))
        if loans_one
        else loans_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loans_one": loans_one},
    }
    return res


async def delete_loans_id(db: Session, id: int):

    query = db.query(models.Loans)
    query = query.filter(and_(models.Loans.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        loans_deleted = record_to_delete.to_dict()
    else:
        loans_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loans_deleted": loans_deleted},
    }
    return res


async def get_loan_journeys(db: Session):

    query = db.query(models.LoanJourneys)

    loan_journeys_all = query.all()
    loan_journeys_all = (
        [new_data.to_dict() for new_data in loan_journeys_all]
        if loan_journeys_all
        else loan_journeys_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_journeys_all": loan_journeys_all},
    }
    return res


async def put_app_users_id(db: Session, raw_data: schemas.PutAppUsersId):
    id: uuid.UUID = raw_data.id
    external_id: str = raw_data.external_id
    mobile: str = raw_data.mobile
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    full_name: str = raw_data.full_name
    email: str = raw_data.email
    dob: datetime.date = raw_data.dob
    customer_type: str = raw_data.customer_type
    kyc_status: str = raw_data.kyc_status
    kyc_documents: dict = raw_data.kyc_documents
    address: dict = raw_data.address
    user_metadata: dict = raw_data.user_metadata
    is_active: bool = raw_data.is_active
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at
    last_login_at: datetime.datetime = raw_data.last_login_at

    query = db.query(models.AppUsers)
    query = query.filter(and_(models.AppUsers.id == id))
    app_users_edited_record = query.first()

    if app_users_edited_record:
        for key, value in {
            "id": id,
            "dob": dob,
            "email": email,
            "mobile": mobile,
            "address": address,
            "full_name": full_name,
            "is_active": is_active,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
            "kyc_status": kyc_status,
            "updated_at": updated_at,
            "external_id": external_id,
            "customer_type": customer_type,
            "kyc_documents": kyc_documents,
            "last_login_at": last_login_at,
            "user_metadata": user_metadata,
        }.items():
            setattr(app_users_edited_record, key, value)

        db.commit()
        db.refresh(app_users_edited_record)

        app_users_edited_record = (
            app_users_edited_record.to_dict()
            if hasattr(app_users_edited_record, "to_dict")
            else vars(app_users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"app_users_edited_record": app_users_edited_record},
    }
    return res


async def delete_sessions_id(db: Session, id: int):

    query = db.query(models.Sessions)
    query = query.filter(and_(models.Sessions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        sessions_deleted = record_to_delete.to_dict()
    else:
        sessions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sessions_deleted": sessions_deleted},
    }
    return res


async def post_criteria(db: Session, raw_data: schemas.PostCriteria):
    name: str = raw_data.name
    description: str = raw_data.description
    default_value: str = raw_data.default_value
    created_at: datetime.datetime = raw_data.created_at

    record_to_be_added = {
        "name": name,
        "created_at": created_at,
        "description": description,
        "default_value": default_value,
    }
    new_criteria = models.Criteria(**record_to_be_added)
    db.add(new_criteria)
    db.commit()
    db.refresh(new_criteria)
    criteria_inserted_record = new_criteria.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"criteria_inserted_record": criteria_inserted_record},
    }
    return res


async def delete_criteria_id(db: Session, id: int):

    query = db.query(models.Criteria)
    query = query.filter(and_(models.Criteria.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        criteria_deleted = record_to_delete.to_dict()
    else:
        criteria_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"criteria_deleted": criteria_deleted},
    }
    return res


async def post_admin_users(db: Session, raw_data: schemas.PostAdminUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    full_name: str = raw_data.full_name
    is_active: bool = raw_data.is_active
    is_superuser: bool = raw_data.is_superuser
    otp_2fa_enabled: bool = raw_data.otp_2fa_enabled
    created_at: datetime.datetime = raw_data.created_at
    last_login_at: datetime.datetime = raw_data.last_login_at

    record_to_be_added = {
        "email": email,
        "full_name": full_name,
        "is_active": is_active,
        "created_at": created_at,
        "is_superuser": is_superuser,
        "last_login_at": last_login_at,
        "password_hash": password_hash,
        "otp_2fa_enabled": otp_2fa_enabled,
    }
    new_admin_users = models.AdminUsers(**record_to_be_added)
    db.add(new_admin_users)
    db.commit()
    db.refresh(new_admin_users)
    admin_users_inserted_record = new_admin_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"admin_users_inserted_record": admin_users_inserted_record},
    }
    return res


async def put_admin_users_id(db: Session, raw_data: schemas.PutAdminUsersId):
    id: uuid.UUID = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    full_name: str = raw_data.full_name
    is_active: bool = raw_data.is_active
    is_superuser: bool = raw_data.is_superuser
    otp_2fa_enabled: bool = raw_data.otp_2fa_enabled
    created_at: datetime.datetime = raw_data.created_at
    last_login_at: datetime.datetime = raw_data.last_login_at

    query = db.query(models.AdminUsers)
    query = query.filter(and_(models.AdminUsers.id == id))
    admin_users_edited_record = query.first()

    if admin_users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "full_name": full_name,
            "is_active": is_active,
            "created_at": created_at,
            "is_superuser": is_superuser,
            "last_login_at": last_login_at,
            "password_hash": password_hash,
            "otp_2fa_enabled": otp_2fa_enabled,
        }.items():
            setattr(admin_users_edited_record, key, value)

        db.commit()
        db.refresh(admin_users_edited_record)

        admin_users_edited_record = (
            admin_users_edited_record.to_dict()
            if hasattr(admin_users_edited_record, "to_dict")
            else vars(admin_users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"admin_users_edited_record": admin_users_edited_record},
    }
    return res


async def delete_admin_users_id(db: Session, id: int):

    query = db.query(models.AdminUsers)
    query = query.filter(and_(models.AdminUsers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        admin_users_deleted = record_to_delete.to_dict()
    else:
        admin_users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"admin_users_deleted": admin_users_deleted},
    }
    return res


async def put_admin_user_roles_admin_user_id(
    db: Session, raw_data: schemas.PutAdminUserRolesAdminUserId
):
    admin_user_id: uuid.UUID = raw_data.admin_user_id
    role_id: int = raw_data.role_id
    assigned_at: datetime.datetime = raw_data.assigned_at

    query = db.query(models.AdminUserRoles)
    query = query.filter(and_(models.AdminUserRoles.admin_user_id == admin_user_id))
    admin_user_roles_edited_record = query.first()

    if admin_user_roles_edited_record:
        for key, value in {
            "role_id": role_id,
            "assigned_at": assigned_at,
            "admin_user_id": admin_user_id,
        }.items():
            setattr(admin_user_roles_edited_record, key, value)

        db.commit()
        db.refresh(admin_user_roles_edited_record)

        admin_user_roles_edited_record = (
            admin_user_roles_edited_record.to_dict()
            if hasattr(admin_user_roles_edited_record, "to_dict")
            else vars(admin_user_roles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"admin_user_roles_edited_record": admin_user_roles_edited_record},
    }
    return res


async def post_app_users(db: Session, raw_data: schemas.PostAppUsers):
    external_id: str = raw_data.external_id
    mobile: str = raw_data.mobile
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    full_name: str = raw_data.full_name
    email: str = raw_data.email
    dob: datetime.date = raw_data.dob
    customer_type: str = raw_data.customer_type
    kyc_status: str = raw_data.kyc_status
    kyc_documents: dict = raw_data.kyc_documents
    address: dict = raw_data.address
    user_metadata: dict = raw_data.user_metadata
    is_active: bool = raw_data.is_active
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at
    last_login_at: datetime.datetime = raw_data.last_login_at

    record_to_be_added = {
        "dob": dob,
        "email": email,
        "mobile": mobile,
        "address": address,
        "full_name": full_name,
        "is_active": is_active,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
        "kyc_status": kyc_status,
        "updated_at": updated_at,
        "external_id": external_id,
        "customer_type": customer_type,
        "kyc_documents": kyc_documents,
        "last_login_at": last_login_at,
        "user_metadata": user_metadata,
    }
    new_app_users = models.AppUsers(**record_to_be_added)
    db.add(new_app_users)
    db.commit()
    db.refresh(new_app_users)
    app_users_inserted_record = new_app_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"app_users_inserted_record": app_users_inserted_record},
    }
    return res


async def delete_app_users_id(db: Session, id: int):

    query = db.query(models.AppUsers)
    query = query.filter(and_(models.AppUsers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        app_users_deleted = record_to_delete.to_dict()
    else:
        app_users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"app_users_deleted": app_users_deleted},
    }
    return res


async def get_admin_user_roles(db: Session):

    query = db.query(models.AdminUserRoles)

    admin_user_roles_all = query.all()
    admin_user_roles_all = (
        [new_data.to_dict() for new_data in admin_user_roles_all]
        if admin_user_roles_all
        else admin_user_roles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"admin_user_roles_all": admin_user_roles_all},
    }
    return res


async def get_admin_user_roles_admin_user_id(db: Session, admin_user_id: int):

    query = db.query(models.AdminUserRoles)
    query = query.filter(and_(models.AdminUserRoles.admin_user_id == admin_user_id))

    admin_user_roles_one = query.first()

    admin_user_roles_one = (
        (
            admin_user_roles_one.to_dict()
            if hasattr(admin_user_roles_one, "to_dict")
            else vars(admin_user_roles_one)
        )
        if admin_user_roles_one
        else admin_user_roles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"admin_user_roles_one": admin_user_roles_one},
    }
    return res


async def delete_admin_user_roles_admin_user_id(db: Session, admin_user_id: int):

    query = db.query(models.AdminUserRoles)
    query = query.filter(and_(models.AdminUserRoles.admin_user_id == admin_user_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        admin_user_roles_deleted = record_to_delete.to_dict()
    else:
        admin_user_roles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"admin_user_roles_deleted": admin_user_roles_deleted},
    }
    return res


async def get_loan_products_id(db: Session, id: int):

    query = db.query(models.LoanProducts)
    query = query.filter(and_(models.LoanProducts.id == id))

    loan_products_one = query.first()

    loan_products_one = (
        (
            loan_products_one.to_dict()
            if hasattr(loan_products_one, "to_dict")
            else vars(loan_products_one)
        )
        if loan_products_one
        else loan_products_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_products_one": loan_products_one},
    }
    return res


async def post_loan_products(db: Session, raw_data: schemas.PostLoanProducts):
    name: str = raw_data.name
    code: str = raw_data.code
    description: str = raw_data.description
    max_amount: str = raw_data.max_amount
    min_amount: str = raw_data.min_amount
    interest_rate: str = raw_data.interest_rate
    term_months: int = raw_data.term_months
    metadata: dict = raw_data.metadata
    created_at: datetime.datetime = raw_data.created_at

    record_to_be_added = {
        "code": code,
        "name": name,
        "metadata": metadata,
        "created_at": created_at,
        "max_amount": max_amount,
        "min_amount": min_amount,
        "description": description,
        "term_months": term_months,
        "interest_rate": interest_rate,
    }
    new_loan_products = models.LoanProducts(**record_to_be_added)
    db.add(new_loan_products)
    db.commit()
    db.refresh(new_loan_products)
    loan_products_inserted_record = new_loan_products.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_products_inserted_record": loan_products_inserted_record},
    }
    return res


async def get_loan_products(db: Session):

    query = db.query(models.LoanProducts)

    loan_products_all = query.all()
    loan_products_all = (
        [new_data.to_dict() for new_data in loan_products_all]
        if loan_products_all
        else loan_products_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_products_all": loan_products_all},
    }
    return res


async def put_sessions_id(db: Session, raw_data: schemas.PutSessionsId):
    id: uuid.UUID = raw_data.id
    user_type: str = raw_data.user_type
    user_id: uuid.UUID = raw_data.user_id
    session_data: dict = raw_data.session_data
    issued_at: datetime.datetime = raw_data.issued_at
    expires_at: datetime.datetime = raw_data.expires_at
    revoked: bool = raw_data.revoked

    query = db.query(models.Sessions)
    query = query.filter(and_(models.Sessions.id == id))
    sessions_edited_record = query.first()

    if sessions_edited_record:
        for key, value in {
            "id": id,
            "revoked": revoked,
            "user_id": user_id,
            "issued_at": issued_at,
            "user_type": user_type,
            "expires_at": expires_at,
            "session_data": session_data,
        }.items():
            setattr(sessions_edited_record, key, value)

        db.commit()
        db.refresh(sessions_edited_record)

        sessions_edited_record = (
            sessions_edited_record.to_dict()
            if hasattr(sessions_edited_record, "to_dict")
            else vars(sessions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sessions_edited_record": sessions_edited_record},
    }
    return res


async def put_loan_journeys_id(db: Session, raw_data: schemas.PutLoanJourneysId):
    id: uuid.UUID = raw_data.id
    loan_id: uuid.UUID = raw_data.loan_id
    stage: str = raw_data.stage
    notes: str = raw_data.notes
    actor_type: str = raw_data.actor_type
    actor_id: uuid.UUID = raw_data.actor_id
    metadata: dict = raw_data.metadata
    created_at: datetime.datetime = raw_data.created_at

    query = db.query(models.LoanJourneys)
    query = query.filter(and_(models.LoanJourneys.id == id))
    loan_journeys_edited_record = query.first()

    if loan_journeys_edited_record:
        for key, value in {
            "id": id,
            "notes": notes,
            "stage": stage,
            "loan_id": loan_id,
            "actor_id": actor_id,
            "metadata": metadata,
            "actor_type": actor_type,
            "created_at": created_at,
        }.items():
            setattr(loan_journeys_edited_record, key, value)

        db.commit()
        db.refresh(loan_journeys_edited_record)

        loan_journeys_edited_record = (
            loan_journeys_edited_record.to_dict()
            if hasattr(loan_journeys_edited_record, "to_dict")
            else vars(loan_journeys_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_journeys_edited_record": loan_journeys_edited_record},
    }
    return res


async def get_company_users_id(db: Session, id: int):

    query = db.query(models.CompanyUsers)
    query = query.filter(and_(models.CompanyUsers.id == id))

    company_users_one = query.first()

    company_users_one = (
        (
            company_users_one.to_dict()
            if hasattr(company_users_one, "to_dict")
            else vars(company_users_one)
        )
        if company_users_one
        else company_users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"company_users_one": company_users_one},
    }
    return res


async def post_company_users(db: Session, raw_data: schemas.PostCompanyUsers):
    dept_id: uuid.UUID = raw_data.dept_id
    email: str = raw_data.email
    full_name: str = raw_data.full_name
    phone: str = raw_data.phone
    is_active: bool = raw_data.is_active
    created_at: datetime.datetime = raw_data.created_at

    record_to_be_added = {
        "email": email,
        "phone": phone,
        "dept_id": dept_id,
        "full_name": full_name,
        "is_active": is_active,
        "created_at": created_at,
    }
    new_company_users = models.CompanyUsers(**record_to_be_added)
    db.add(new_company_users)
    db.commit()
    db.refresh(new_company_users)
    company_users_inserted_record = new_company_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"company_users_inserted_record": company_users_inserted_record},
    }
    return res


async def put_company_users_id(db: Session, raw_data: schemas.PutCompanyUsersId):
    id: uuid.UUID = raw_data.id
    dept_id: uuid.UUID = raw_data.dept_id
    email: str = raw_data.email
    full_name: str = raw_data.full_name
    phone: str = raw_data.phone
    is_active: bool = raw_data.is_active
    created_at: datetime.datetime = raw_data.created_at

    query = db.query(models.CompanyUsers)
    query = query.filter(and_(models.CompanyUsers.id == id))
    company_users_edited_record = query.first()

    if company_users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "phone": phone,
            "dept_id": dept_id,
            "full_name": full_name,
            "is_active": is_active,
            "created_at": created_at,
        }.items():
            setattr(company_users_edited_record, key, value)

        db.commit()
        db.refresh(company_users_edited_record)

        company_users_edited_record = (
            company_users_edited_record.to_dict()
            if hasattr(company_users_edited_record, "to_dict")
            else vars(company_users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"company_users_edited_record": company_users_edited_record},
    }
    return res


async def delete_company_users_id(db: Session, id: int):

    query = db.query(models.CompanyUsers)
    query = query.filter(and_(models.CompanyUsers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        company_users_deleted = record_to_delete.to_dict()
    else:
        company_users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"company_users_deleted": company_users_deleted},
    }
    return res


async def get_loan_product_criteria_id(db: Session, id: int):

    query = db.query(models.LoanProductCriteria)
    query = query.filter(and_(models.LoanProductCriteria.id == id))

    loan_product_criteria_one = query.first()

    loan_product_criteria_one = (
        (
            loan_product_criteria_one.to_dict()
            if hasattr(loan_product_criteria_one, "to_dict")
            else vars(loan_product_criteria_one)
        )
        if loan_product_criteria_one
        else loan_product_criteria_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_product_criteria_one": loan_product_criteria_one},
    }
    return res


async def post_loan_product_criteria(
    db: Session, raw_data: schemas.PostLoanProductCriteria
):
    criteria_id: int = raw_data.criteria_id
    criteria_value: str = raw_data.criteria_value
    criteria_min_value: str = raw_data.criteria_min_value
    criteria_max_value: str = raw_data.criteria_max_value
    is_visible: bool = raw_data.is_visible
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    record_to_be_added = {
        "created_at": created_at,
        "is_visible": is_visible,
        "updated_at": updated_at,
        "criteria_id": criteria_id,
        "criteria_value": criteria_value,
        "criteria_max_value": criteria_max_value,
        "criteria_min_value": criteria_min_value,
    }
    new_loan_product_criteria = models.LoanProductCriteria(**record_to_be_added)
    db.add(new_loan_product_criteria)
    db.commit()
    db.refresh(new_loan_product_criteria)
    loan_product_criteria_inserted_record = new_loan_product_criteria.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "loan_product_criteria_inserted_record": loan_product_criteria_inserted_record
        },
    }
    return res


async def put_loan_product_criteria_id(
    db: Session, raw_data: schemas.PutLoanProductCriteriaId
):
    id: int = raw_data.id
    product_id: uuid.UUID = raw_data.product_id
    criteria_id: int = raw_data.criteria_id
    criteria_value: str = raw_data.criteria_value
    criteria_min_value: str = raw_data.criteria_min_value
    criteria_max_value: str = raw_data.criteria_max_value
    is_visible: bool = raw_data.is_visible
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    query = db.query(models.LoanProductCriteria)
    query = query.filter(and_(models.LoanProductCriteria.id == id))
    loan_product_criteria_edited_record = query.first()

    if loan_product_criteria_edited_record:
        for key, value in {
            "id": id,
            "created_at": created_at,
            "is_visible": is_visible,
            "product_id": product_id,
            "updated_at": updated_at,
            "criteria_id": criteria_id,
            "criteria_value": criteria_value,
            "criteria_max_value": criteria_max_value,
            "criteria_min_value": criteria_min_value,
        }.items():
            setattr(loan_product_criteria_edited_record, key, value)

        db.commit()
        db.refresh(loan_product_criteria_edited_record)

        loan_product_criteria_edited_record = (
            loan_product_criteria_edited_record.to_dict()
            if hasattr(loan_product_criteria_edited_record, "to_dict")
            else vars(loan_product_criteria_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "loan_product_criteria_edited_record": loan_product_criteria_edited_record
        },
    }
    return res


async def post_departments(db: Session, raw_data: schemas.PostDepartments):
    name: str = raw_data.name
    code: str = raw_data.code
    created_at: datetime.datetime = raw_data.created_at

    record_to_be_added = {"code": code, "name": name, "created_at": created_at}
    new_departments = models.Departments(**record_to_be_added)
    db.add(new_departments)
    db.commit()
    db.refresh(new_departments)
    departments_inserted_record = new_departments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"departments_inserted_record": departments_inserted_record},
    }
    return res


async def delete_departments_id(db: Session, id: int):

    query = db.query(models.Departments)
    query = query.filter(and_(models.Departments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        departments_deleted = record_to_delete.to_dict()
    else:
        departments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"departments_deleted": departments_deleted},
    }
    return res


async def get_app_users(db: Session):

    query = db.query(models.AppUsers)

    app_users_all = query.all()
    app_users_all = (
        [new_data.to_dict() for new_data in app_users_all]
        if app_users_all
        else app_users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"app_users_all": app_users_all},
    }
    return res


async def get_app_users_id(db: Session, id: int):

    query = db.query(models.AppUsers)
    query = query.filter(and_(models.AppUsers.id == id))

    app_users_one = query.first()

    app_users_one = (
        (
            app_users_one.to_dict()
            if hasattr(app_users_one, "to_dict")
            else vars(app_users_one)
        )
        if app_users_one
        else app_users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"app_users_one": app_users_one},
    }
    return res


async def delete_loan_product_criteria_id(db: Session, id: int):

    query = db.query(models.LoanProductCriteria)
    query = query.filter(and_(models.LoanProductCriteria.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        loan_product_criteria_deleted = record_to_delete.to_dict()
    else:
        loan_product_criteria_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_product_criteria_deleted": loan_product_criteria_deleted},
    }
    return res


async def get_criteria(db: Session):

    query = db.query(models.Criteria)

    criteria_all = query.all()
    criteria_all = (
        [new_data.to_dict() for new_data in criteria_all]
        if criteria_all
        else criteria_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"criteria_all": criteria_all},
    }
    return res


async def get_criteria_id(db: Session, id: int):

    query = db.query(models.Criteria)
    query = query.filter(and_(models.Criteria.id == id))

    criteria_one = query.first()

    criteria_one = (
        (
            criteria_one.to_dict()
            if hasattr(criteria_one, "to_dict")
            else vars(criteria_one)
        )
        if criteria_one
        else criteria_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"criteria_one": criteria_one},
    }
    return res


async def get_loan_product_criteria(db: Session):

    query = db.query(models.LoanProductCriteria)

    loan_product_criteria_all = query.all()
    loan_product_criteria_all = (
        [new_data.to_dict() for new_data in loan_product_criteria_all]
        if loan_product_criteria_all
        else loan_product_criteria_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_product_criteria_all": loan_product_criteria_all},
    }
    return res


async def get_sessions_id(db: Session, id: int):

    query = db.query(models.Sessions)
    query = query.filter(and_(models.Sessions.id == id))

    sessions_one = query.first()

    sessions_one = (
        (
            sessions_one.to_dict()
            if hasattr(sessions_one, "to_dict")
            else vars(sessions_one)
        )
        if sessions_one
        else sessions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sessions_one": sessions_one},
    }
    return res


async def get_admin_users(db: Session):

    query = db.query(models.AdminUsers)

    admin_users_all = query.all()
    admin_users_all = (
        [new_data.to_dict() for new_data in admin_users_all]
        if admin_users_all
        else admin_users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"admin_users_all": admin_users_all},
    }
    return res


async def get_admin_users_id(db: Session, id: int):

    query = db.query(models.AdminUsers)
    query = query.filter(and_(models.AdminUsers.id == id))

    admin_users_one = query.first()

    admin_users_one = (
        (
            admin_users_one.to_dict()
            if hasattr(admin_users_one, "to_dict")
            else vars(admin_users_one)
        )
        if admin_users_one
        else admin_users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"admin_users_one": admin_users_one},
    }
    return res


async def delete_roles_id(db: Session, id: int):

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        roles_deleted = record_to_delete.to_dict()
    else:
        roles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_deleted": roles_deleted},
    }
    return res


async def get_departments(db: Session):

    query = db.query(models.Departments)

    departments_all = query.all()
    departments_all = (
        [new_data.to_dict() for new_data in departments_all]
        if departments_all
        else departments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"departments_all": departments_all},
    }
    return res


async def get_departments_id(db: Session, id: int):

    query = db.query(models.Departments)
    query = query.filter(and_(models.Departments.id == id))

    departments_one = query.first()

    departments_one = (
        (
            departments_one.to_dict()
            if hasattr(departments_one, "to_dict")
            else vars(departments_one)
        )
        if departments_one
        else departments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"departments_one": departments_one},
    }
    return res


async def put_departments_id(db: Session, raw_data: schemas.PutDepartmentsId):
    id: uuid.UUID = raw_data.id
    name: str = raw_data.name
    code: str = raw_data.code
    created_at: datetime.datetime = raw_data.created_at

    query = db.query(models.Departments)
    query = query.filter(and_(models.Departments.id == id))
    departments_edited_record = query.first()

    if departments_edited_record:
        for key, value in {
            "id": id,
            "code": code,
            "name": name,
            "created_at": created_at,
        }.items():
            setattr(departments_edited_record, key, value)

        db.commit()
        db.refresh(departments_edited_record)

        departments_edited_record = (
            departments_edited_record.to_dict()
            if hasattr(departments_edited_record, "to_dict")
            else vars(departments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"departments_edited_record": departments_edited_record},
    }
    return res


async def post_roles(db: Session, raw_data: schemas.PostRoles):
    name: str = raw_data.name
    description: str = raw_data.description
    created_at: datetime.datetime = raw_data.created_at

    record_to_be_added = {
        "name": name,
        "created_at": created_at,
        "description": description,
    }
    new_roles = models.Roles(**record_to_be_added)
    db.add(new_roles)
    db.commit()
    db.refresh(new_roles)
    roles_inserted_record = new_roles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_inserted_record": roles_inserted_record},
    }
    return res


async def post_otp_tokens(db: Session, raw_data: schemas.PostOtpTokens):
    purpose: str = raw_data.purpose
    target: str = raw_data.target
    code: str = raw_data.code
    meta: dict = raw_data.meta
    consumed: bool = raw_data.consumed
    expires_at: datetime.datetime = raw_data.expires_at
    created_at: datetime.datetime = raw_data.created_at
    created_by: uuid.UUID = raw_data.created_by

    record_to_be_added = {
        "code": code,
        "meta": meta,
        "target": target,
        "purpose": purpose,
        "consumed": consumed,
        "created_at": created_at,
        "created_by": created_by,
        "expires_at": expires_at,
    }
    new_otp_tokens = models.OtpTokens(**record_to_be_added)
    db.add(new_otp_tokens)
    db.commit()
    db.refresh(new_otp_tokens)
    otp_tokens_inserted_record = new_otp_tokens.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"otp_tokens_inserted_record": otp_tokens_inserted_record},
    }
    return res


async def delete_role_permissions_role_id(db: Session, role_id: int):

    query = db.query(models.RolePermissions)
    query = query.filter(and_(models.RolePermissions.role_id == role_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        role_permissions_deleted = record_to_delete.to_dict()
    else:
        role_permissions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"role_permissions_deleted": role_permissions_deleted},
    }
    return res


async def get_company_user_roles(db: Session):

    query = db.query(models.CompanyUserRoles)

    company_user_roles_all = query.all()
    company_user_roles_all = (
        [new_data.to_dict() for new_data in company_user_roles_all]
        if company_user_roles_all
        else company_user_roles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"company_user_roles_all": company_user_roles_all},
    }
    return res


async def get_company_users(db: Session):

    query = db.query(models.CompanyUsers)

    company_users_all = query.all()
    company_users_all = (
        [new_data.to_dict() for new_data in company_users_all]
        if company_users_all
        else company_users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"company_users_all": company_users_all},
    }
    return res


async def post_admin_user_roles(db: Session, raw_data: schemas.PostAdminUserRoles):
    role_id: int = raw_data.role_id
    assigned_at: datetime.datetime = raw_data.assigned_at

    record_to_be_added = {"role_id": role_id, "assigned_at": assigned_at}
    new_admin_user_roles = models.AdminUserRoles(**record_to_be_added)
    db.add(new_admin_user_roles)
    db.commit()
    db.refresh(new_admin_user_roles)
    admin_user_roles_inserted_record = new_admin_user_roles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"admin_user_roles_inserted_record": admin_user_roles_inserted_record},
    }
    return res


async def put_loan_products_id(db: Session, raw_data: schemas.PutLoanProductsId):
    id: uuid.UUID = raw_data.id
    name: str = raw_data.name
    code: str = raw_data.code
    description: str = raw_data.description
    max_amount: str = raw_data.max_amount
    min_amount: str = raw_data.min_amount
    interest_rate: str = raw_data.interest_rate
    term_months: int = raw_data.term_months
    metadata: dict = raw_data.metadata
    created_at: datetime.datetime = raw_data.created_at

    query = db.query(models.LoanProducts)
    query = query.filter(and_(models.LoanProducts.id == id))
    loan_products_edited_record = query.first()

    if loan_products_edited_record:
        for key, value in {
            "id": id,
            "code": code,
            "name": name,
            "metadata": metadata,
            "created_at": created_at,
            "max_amount": max_amount,
            "min_amount": min_amount,
            "description": description,
            "term_months": term_months,
            "interest_rate": interest_rate,
        }.items():
            setattr(loan_products_edited_record, key, value)

        db.commit()
        db.refresh(loan_products_edited_record)

        loan_products_edited_record = (
            loan_products_edited_record.to_dict()
            if hasattr(loan_products_edited_record, "to_dict")
            else vars(loan_products_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_products_edited_record": loan_products_edited_record},
    }
    return res


async def delete_loan_journeys_id(db: Session, id: int):

    query = db.query(models.LoanJourneys)
    query = query.filter(and_(models.LoanJourneys.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        loan_journeys_deleted = record_to_delete.to_dict()
    else:
        loan_journeys_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_journeys_deleted": loan_journeys_deleted},
    }
    return res


async def get_sessions(db: Session):

    query = db.query(models.Sessions)

    sessions_all = query.all()
    sessions_all = (
        [new_data.to_dict() for new_data in sessions_all]
        if sessions_all
        else sessions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sessions_all": sessions_all},
    }
    return res


async def get_otp_tokens_id(db: Session, id: int):

    query = db.query(models.OtpTokens)
    query = query.filter(and_(models.OtpTokens.id == id))

    otp_tokens_one = query.first()

    otp_tokens_one = (
        (
            otp_tokens_one.to_dict()
            if hasattr(otp_tokens_one, "to_dict")
            else vars(otp_tokens_one)
        )
        if otp_tokens_one
        else otp_tokens_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"otp_tokens_one": otp_tokens_one},
    }
    return res


async def put_permissions_id(db: Session, raw_data: schemas.PutPermissionsId):
    id: int = raw_data.id
    resource: str = raw_data.resource
    action: str = raw_data.action
    description: str = raw_data.description

    query = db.query(models.Permissions)
    query = query.filter(and_(models.Permissions.id == id))
    permissions_edited_record = query.first()

    if permissions_edited_record:
        for key, value in {
            "id": id,
            "action": action,
            "resource": resource,
            "description": description,
        }.items():
            setattr(permissions_edited_record, key, value)

        db.commit()
        db.refresh(permissions_edited_record)

        permissions_edited_record = (
            permissions_edited_record.to_dict()
            if hasattr(permissions_edited_record, "to_dict")
            else vars(permissions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"permissions_edited_record": permissions_edited_record},
    }
    return res


async def get_company_user_roles_company_user_id(db: Session, company_user_id: int):

    query = db.query(models.CompanyUserRoles)
    query = query.filter(
        and_(models.CompanyUserRoles.company_user_id == company_user_id)
    )

    company_user_roles_one = query.first()

    company_user_roles_one = (
        (
            company_user_roles_one.to_dict()
            if hasattr(company_user_roles_one, "to_dict")
            else vars(company_user_roles_one)
        )
        if company_user_roles_one
        else company_user_roles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"company_user_roles_one": company_user_roles_one},
    }
    return res


async def delete_loan_products_id(db: Session, id: int):

    query = db.query(models.LoanProducts)
    query = query.filter(and_(models.LoanProducts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        loan_products_deleted = record_to_delete.to_dict()
    else:
        loan_products_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_products_deleted": loan_products_deleted},
    }
    return res


async def put_role_permissions_role_id(
    db: Session, raw_data: schemas.PutRolePermissionsRoleId
):
    role_id: int = raw_data.role_id
    permission_id: int = raw_data.permission_id

    query = db.query(models.RolePermissions)
    query = query.filter(and_(models.RolePermissions.role_id == role_id))
    role_permissions_edited_record = query.first()

    if role_permissions_edited_record:
        for key, value in {"role_id": role_id, "permission_id": permission_id}.items():
            setattr(role_permissions_edited_record, key, value)

        db.commit()
        db.refresh(role_permissions_edited_record)

        role_permissions_edited_record = (
            role_permissions_edited_record.to_dict()
            if hasattr(role_permissions_edited_record, "to_dict")
            else vars(role_permissions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"role_permissions_edited_record": role_permissions_edited_record},
    }
    return res


async def put_otp_tokens_id(db: Session, raw_data: schemas.PutOtpTokensId):
    id: uuid.UUID = raw_data.id
    purpose: str = raw_data.purpose
    target: str = raw_data.target
    code: str = raw_data.code
    meta: dict = raw_data.meta
    consumed: bool = raw_data.consumed
    expires_at: datetime.datetime = raw_data.expires_at
    created_at: datetime.datetime = raw_data.created_at
    created_by: uuid.UUID = raw_data.created_by

    query = db.query(models.OtpTokens)
    query = query.filter(and_(models.OtpTokens.id == id))
    otp_tokens_edited_record = query.first()

    if otp_tokens_edited_record:
        for key, value in {
            "id": id,
            "code": code,
            "meta": meta,
            "target": target,
            "purpose": purpose,
            "consumed": consumed,
            "created_at": created_at,
            "created_by": created_by,
            "expires_at": expires_at,
        }.items():
            setattr(otp_tokens_edited_record, key, value)

        db.commit()
        db.refresh(otp_tokens_edited_record)

        otp_tokens_edited_record = (
            otp_tokens_edited_record.to_dict()
            if hasattr(otp_tokens_edited_record, "to_dict")
            else vars(otp_tokens_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"otp_tokens_edited_record": otp_tokens_edited_record},
    }
    return res


async def put_company_user_roles_company_user_id(
    db: Session, raw_data: schemas.PutCompanyUserRolesCompanyUserId
):
    company_user_id: uuid.UUID = raw_data.company_user_id
    role_id: int = raw_data.role_id
    assigned_at: datetime.datetime = raw_data.assigned_at

    query = db.query(models.CompanyUserRoles)
    query = query.filter(
        and_(models.CompanyUserRoles.company_user_id == company_user_id)
    )
    company_user_roles_edited_record = query.first()

    if company_user_roles_edited_record:
        for key, value in {
            "role_id": role_id,
            "assigned_at": assigned_at,
            "company_user_id": company_user_id,
        }.items():
            setattr(company_user_roles_edited_record, key, value)

        db.commit()
        db.refresh(company_user_roles_edited_record)

        company_user_roles_edited_record = (
            company_user_roles_edited_record.to_dict()
            if hasattr(company_user_roles_edited_record, "to_dict")
            else vars(company_user_roles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"company_user_roles_edited_record": company_user_roles_edited_record},
    }
    return res
