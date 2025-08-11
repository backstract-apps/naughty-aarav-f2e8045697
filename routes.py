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

@router.get('/users/')
async def get_users(db: Session = Depends(get_db)):
    try:
        return await service.get_users(db)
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

@router.get('/users/id')
async def get_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/users/')
async def post_users(raw_data: schemas.PostUsers, db: Session = Depends(get_db)):
    try:
        return await service.post_users(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/users/id/')
async def put_users_id(raw_data: schemas.PutUsersId, db: Session = Depends(get_db)):
    try:
        return await service.put_users_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/users/id')
async def delete_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/user_roles/')
async def get_user_roles(db: Session = Depends(get_db)):
    try:
        return await service.get_user_roles(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/user_roles/user_id')
async def get_user_roles_user_id(user_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_user_roles_user_id(db, user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/roles/id')
async def get_roles_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_roles_id(db, id)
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

@router.put('/roles/id/')
async def put_roles_id(raw_data: schemas.PutRolesId, db: Session = Depends(get_db)):
    try:
        return await service.put_roles_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/roles/id')
async def delete_roles_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_roles_id(db, id)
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

@router.post('/user_roles/')
async def post_user_roles(raw_data: schemas.PostUserRoles, db: Session = Depends(get_db)):
    try:
        return await service.post_user_roles(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/user_roles/user_id/')
async def put_user_roles_user_id(raw_data: schemas.PutUserRolesUserId, db: Session = Depends(get_db)):
    try:
        return await service.put_user_roles_user_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/user_roles/user_id')
async def delete_user_roles_user_id(user_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_user_roles_user_id(db, user_id)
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

@router.get('/permissions/id')
async def get_permissions_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_permissions_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/role_permissions/role_id')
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

@router.put('/role_permissions/role_id/')
async def put_role_permissions_role_id(raw_data: schemas.PutRolePermissionsRoleId, db: Session = Depends(get_db)):
    try:
        return await service.put_role_permissions_role_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/role_permissions/role_id')
async def delete_role_permissions_role_id(role_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_role_permissions_role_id(db, role_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/permissions/')
async def post_permissions(raw_data: schemas.PostPermissions, db: Session = Depends(get_db)):
    try:
        return await service.post_permissions(db, raw_data)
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

@router.delete('/permissions/id')
async def delete_permissions_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_permissions_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

