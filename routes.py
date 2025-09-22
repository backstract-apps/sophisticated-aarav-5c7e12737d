from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post('/permissions/')
async def post_permissions(raw_data: schemas.PostPermissions, db: Session = Depends(get_db)):
    try:
        return await service.post_permissions(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/permissions/id/')
async def delete_permissions_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_permissions_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/roles/id/')
async def put_roles_id(raw_data: schemas.PutRolesId, db: Session = Depends(get_db)):
    try:
        return await service.put_roles_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/roles/')
async def get_roles(db: Session = Depends(get_db)):
    try:
        return await service.get_roles(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/roles/id/')
async def get_roles_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_roles_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/company_user_roles/')
async def post_company_user_roles(raw_data: schemas.PostCompanyUserRoles, db: Session = Depends(get_db)):
    try:
        return await service.post_company_user_roles(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/permissions/')
async def get_permissions(db: Session = Depends(get_db)):
    try:
        return await service.get_permissions(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/audit_logs/id/')
async def get_audit_logs_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_audit_logs_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/sessions/')
async def post_sessions(raw_data: schemas.PostSessions, db: Session = Depends(get_db)):
    try:
        return await service.post_sessions(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/company_user_roles/company_user_id/')
async def delete_company_user_roles_company_user_id(company_user_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_company_user_roles_company_user_id(db, company_user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/otp_tokens/')
async def get_otp_tokens(db: Session = Depends(get_db)):
    try:
        return await service.get_otp_tokens(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/criteria/id/')
async def put_criteria_id(raw_data: schemas.PutCriteriaId, db: Session = Depends(get_db)):
    try:
        return await service.put_criteria_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/otp_tokens/id/')
async def delete_otp_tokens_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_otp_tokens_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/audit_logs/')
async def get_audit_logs(db: Session = Depends(get_db)):
    try:
        return await service.get_audit_logs(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/audit_logs/')
async def post_audit_logs(raw_data: schemas.PostAuditLogs, db: Session = Depends(get_db)):
    try:
        return await service.post_audit_logs(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/audit_logs/id/')
async def put_audit_logs_id(raw_data: schemas.PutAuditLogsId, db: Session = Depends(get_db)):
    try:
        return await service.put_audit_logs_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/permissions/id/')
async def get_permissions_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_permissions_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/audit_logs/id/')
async def delete_audit_logs_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_audit_logs_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/loan_journeys/id/')
async def get_loan_journeys_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_loan_journeys_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/loan_journeys/')
async def post_loan_journeys(raw_data: schemas.PostLoanJourneys, db: Session = Depends(get_db)):
    try:
        return await service.post_loan_journeys(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/role_permissions/')
async def get_role_permissions(db: Session = Depends(get_db)):
    try:
        return await service.get_role_permissions(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/role_permissions/role_id/')
async def get_role_permissions_role_id(role_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_role_permissions_role_id(db, role_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/role_permissions/')
async def post_role_permissions(raw_data: schemas.PostRolePermissions, db: Session = Depends(get_db)):
    try:
        return await service.post_role_permissions(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/loans/')
async def post_loans(raw_data: schemas.PostLoans, db: Session = Depends(get_db)):
    try:
        return await service.post_loans(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/loans/id/')
async def put_loans_id(raw_data: schemas.PutLoansId, db: Session = Depends(get_db)):
    try:
        return await service.put_loans_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/loans/')
async def get_loans(db: Session = Depends(get_db)):
    try:
        return await service.get_loans(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/loans/id/')
async def get_loans_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_loans_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/loans/id/')
async def delete_loans_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_loans_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/loan_journeys/')
async def get_loan_journeys(db: Session = Depends(get_db)):
    try:
        return await service.get_loan_journeys(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/app_users/id/')
async def put_app_users_id(raw_data: schemas.PutAppUsersId, db: Session = Depends(get_db)):
    try:
        return await service.put_app_users_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/sessions/id/')
async def delete_sessions_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_sessions_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/criteria/')
async def post_criteria(raw_data: schemas.PostCriteria, db: Session = Depends(get_db)):
    try:
        return await service.post_criteria(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/criteria/id/')
async def delete_criteria_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_criteria_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/admin_users/')
async def post_admin_users(raw_data: schemas.PostAdminUsers, db: Session = Depends(get_db)):
    try:
        return await service.post_admin_users(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/admin_users/id/')
async def put_admin_users_id(raw_data: schemas.PutAdminUsersId, db: Session = Depends(get_db)):
    try:
        return await service.put_admin_users_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/admin_users/id/')
async def delete_admin_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_admin_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/admin_user_roles/admin_user_id/')
async def put_admin_user_roles_admin_user_id(raw_data: schemas.PutAdminUserRolesAdminUserId, db: Session = Depends(get_db)):
    try:
        return await service.put_admin_user_roles_admin_user_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/app_users/')
async def post_app_users(raw_data: schemas.PostAppUsers, db: Session = Depends(get_db)):
    try:
        return await service.post_app_users(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/app_users/id/')
async def delete_app_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_app_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/admin_user_roles/')
async def get_admin_user_roles(db: Session = Depends(get_db)):
    try:
        return await service.get_admin_user_roles(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/admin_user_roles/admin_user_id/')
async def get_admin_user_roles_admin_user_id(admin_user_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_admin_user_roles_admin_user_id(db, admin_user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/admin_user_roles/admin_user_id/')
async def delete_admin_user_roles_admin_user_id(admin_user_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_admin_user_roles_admin_user_id(db, admin_user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/loan_products/id/')
async def get_loan_products_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_loan_products_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/loan_products/')
async def post_loan_products(raw_data: schemas.PostLoanProducts, db: Session = Depends(get_db)):
    try:
        return await service.post_loan_products(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/loan_products/')
async def get_loan_products(db: Session = Depends(get_db)):
    try:
        return await service.get_loan_products(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/sessions/id/')
async def put_sessions_id(raw_data: schemas.PutSessionsId, db: Session = Depends(get_db)):
    try:
        return await service.put_sessions_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/loan_journeys/id/')
async def put_loan_journeys_id(raw_data: schemas.PutLoanJourneysId, db: Session = Depends(get_db)):
    try:
        return await service.put_loan_journeys_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/company_users/id/')
async def get_company_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_company_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/company_users/')
async def post_company_users(raw_data: schemas.PostCompanyUsers, db: Session = Depends(get_db)):
    try:
        return await service.post_company_users(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/company_users/id/')
async def put_company_users_id(raw_data: schemas.PutCompanyUsersId, db: Session = Depends(get_db)):
    try:
        return await service.put_company_users_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/company_users/id/')
async def delete_company_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_company_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/loan_product_criteria/id/')
async def get_loan_product_criteria_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_loan_product_criteria_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/loan_product_criteria/')
async def post_loan_product_criteria(raw_data: schemas.PostLoanProductCriteria, db: Session = Depends(get_db)):
    try:
        return await service.post_loan_product_criteria(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/loan_product_criteria/id/')
async def put_loan_product_criteria_id(raw_data: schemas.PutLoanProductCriteriaId, db: Session = Depends(get_db)):
    try:
        return await service.put_loan_product_criteria_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/departments/')
async def post_departments(raw_data: schemas.PostDepartments, db: Session = Depends(get_db)):
    try:
        return await service.post_departments(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/departments/id/')
async def delete_departments_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_departments_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/app_users/')
async def get_app_users(db: Session = Depends(get_db)):
    try:
        return await service.get_app_users(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/app_users/id/')
async def get_app_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_app_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/loan_product_criteria/id/')
async def delete_loan_product_criteria_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_loan_product_criteria_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/criteria/')
async def get_criteria(db: Session = Depends(get_db)):
    try:
        return await service.get_criteria(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/criteria/id/')
async def get_criteria_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_criteria_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/loan_product_criteria/')
async def get_loan_product_criteria(db: Session = Depends(get_db)):
    try:
        return await service.get_loan_product_criteria(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/sessions/id/')
async def get_sessions_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_sessions_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/admin_users/')
async def get_admin_users(db: Session = Depends(get_db)):
    try:
        return await service.get_admin_users(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/admin_users/id/')
async def get_admin_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_admin_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/roles/id/')
async def delete_roles_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_roles_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/departments/')
async def get_departments(db: Session = Depends(get_db)):
    try:
        return await service.get_departments(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/departments/id/')
async def get_departments_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_departments_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/departments/id/')
async def put_departments_id(raw_data: schemas.PutDepartmentsId, db: Session = Depends(get_db)):
    try:
        return await service.put_departments_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/roles/')
async def post_roles(raw_data: schemas.PostRoles, db: Session = Depends(get_db)):
    try:
        return await service.post_roles(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/otp_tokens/')
async def post_otp_tokens(raw_data: schemas.PostOtpTokens, db: Session = Depends(get_db)):
    try:
        return await service.post_otp_tokens(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/role_permissions/role_id/')
async def delete_role_permissions_role_id(role_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_role_permissions_role_id(db, role_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/company_user_roles/')
async def get_company_user_roles(db: Session = Depends(get_db)):
    try:
        return await service.get_company_user_roles(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/company_users/')
async def get_company_users(db: Session = Depends(get_db)):
    try:
        return await service.get_company_users(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/admin_user_roles/')
async def post_admin_user_roles(raw_data: schemas.PostAdminUserRoles, db: Session = Depends(get_db)):
    try:
        return await service.post_admin_user_roles(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/loan_products/id/')
async def put_loan_products_id(raw_data: schemas.PutLoanProductsId, db: Session = Depends(get_db)):
    try:
        return await service.put_loan_products_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/loan_journeys/id/')
async def delete_loan_journeys_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_loan_journeys_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/sessions/')
async def get_sessions(db: Session = Depends(get_db)):
    try:
        return await service.get_sessions(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/otp_tokens/id/')
async def get_otp_tokens_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_otp_tokens_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/permissions/id/')
async def put_permissions_id(raw_data: schemas.PutPermissionsId, db: Session = Depends(get_db)):
    try:
        return await service.put_permissions_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/company_user_roles/company_user_id/')
async def get_company_user_roles_company_user_id(company_user_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_company_user_roles_company_user_id(db, company_user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/loan_products/id/')
async def delete_loan_products_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_loan_products_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/role_permissions/role_id/')
async def put_role_permissions_role_id(raw_data: schemas.PutRolePermissionsRoleId, db: Session = Depends(get_db)):
    try:
        return await service.put_role_permissions_role_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/otp_tokens/id/')
async def put_otp_tokens_id(raw_data: schemas.PutOtpTokensId, db: Session = Depends(get_db)):
    try:
        return await service.put_otp_tokens_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/company_user_roles/company_user_id/')
async def put_company_user_roles_company_user_id(raw_data: schemas.PutCompanyUserRolesCompanyUserId, db: Session = Depends(get_db)):
    try:
        return await service.put_company_user_roles_company_user_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

