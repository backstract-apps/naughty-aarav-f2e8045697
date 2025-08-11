from sqlalchemy.orm import Session, aliased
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


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )
    res = {
        "users_all": users_all,
    }
    return res


async def get_roles(db: Session):

    query = db.query(models.Roles)

    roles_all = query.all()
    roles_all = (
        [new_data.to_dict() for new_data in roles_all] if roles_all else roles_all
    )
    res = {
        "roles_all": roles_all,
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "users_one": users_one,
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    created_at: datetime.datetime = raw_data.created_at

    record_to_be_added = {
        "email": email,
        "username": username,
        "created_at": created_at,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "users_inserted_record": users_inserted_record,
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    created_at: datetime.datetime = raw_data.created_at

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "username": username,
            "created_at": created_at,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )
    res = {
        "users_edited_record": users_edited_record,
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete
    res = {
        "users_deleted": users_deleted,
    }
    return res


async def get_user_roles(db: Session):

    query = db.query(models.UserRoles)

    user_roles_all = query.all()
    user_roles_all = (
        [new_data.to_dict() for new_data in user_roles_all]
        if user_roles_all
        else user_roles_all
    )
    res = {
        "user_roles_all": user_roles_all,
    }
    return res


async def get_user_roles_user_id(db: Session, user_id: int):

    query = db.query(models.UserRoles)
    query = query.filter(and_(models.UserRoles.user_id == user_id))

    user_roles_one = query.first()

    user_roles_one = (
        (
            user_roles_one.to_dict()
            if hasattr(user_roles_one, "to_dict")
            else vars(user_roles_one)
        )
        if user_roles_one
        else user_roles_one
    )

    res = {
        "user_roles_one": user_roles_one,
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
        "roles_one": roles_one,
    }
    return res


async def post_roles(db: Session, raw_data: schemas.PostRoles):
    role_name: str = raw_data.role_name
    description: str = raw_data.description

    record_to_be_added = {"role_name": role_name, "description": description}
    new_roles = models.Roles(**record_to_be_added)
    db.add(new_roles)
    db.commit()
    db.refresh(new_roles)
    roles_inserted_record = new_roles.to_dict()

    res = {
        "roles_inserted_record": roles_inserted_record,
    }
    return res


async def put_roles_id(db: Session, raw_data: schemas.PutRolesId):
    id: int = raw_data.id
    role_name: str = raw_data.role_name
    description: str = raw_data.description

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))
    roles_edited_record = query.first()

    if roles_edited_record:
        for key, value in {
            "id": id,
            "role_name": role_name,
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
        "roles_edited_record": roles_edited_record,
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
        "roles_deleted": roles_deleted,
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
        "role_permissions_all": role_permissions_all,
    }
    return res


async def post_user_roles(db: Session, raw_data: schemas.PostUserRoles):
    user_id: int = raw_data.user_id
    role_id: int = raw_data.role_id

    record_to_be_added = {"role_id": role_id, "user_id": user_id}
    new_user_roles = models.UserRoles(**record_to_be_added)
    db.add(new_user_roles)
    db.commit()
    db.refresh(new_user_roles)
    user_roles_inserted_record = new_user_roles.to_dict()

    res = {
        "user_roles_inserted_record": user_roles_inserted_record,
    }
    return res


async def put_user_roles_user_id(db: Session, raw_data: schemas.PutUserRolesUserId):
    user_id: int = raw_data.user_id
    role_id: int = raw_data.role_id

    query = db.query(models.UserRoles)
    query = query.filter(and_(models.UserRoles.user_id == user_id))
    user_roles_edited_record = query.first()

    if user_roles_edited_record:
        for key, value in {"role_id": role_id, "user_id": user_id}.items():
            setattr(user_roles_edited_record, key, value)

        db.commit()
        db.refresh(user_roles_edited_record)

        user_roles_edited_record = (
            user_roles_edited_record.to_dict()
            if hasattr(user_roles_edited_record, "to_dict")
            else vars(user_roles_edited_record)
        )
    res = {
        "user_roles_edited_record": user_roles_edited_record,
    }
    return res


async def delete_user_roles_user_id(db: Session, user_id: int):

    query = db.query(models.UserRoles)
    query = query.filter(and_(models.UserRoles.user_id == user_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_roles_deleted = record_to_delete.to_dict()
    else:
        user_roles_deleted = record_to_delete
    res = {
        "user_roles_deleted": user_roles_deleted,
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
        "permissions_all": permissions_all,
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
        "permissions_one": permissions_one,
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
        "role_permissions_one": role_permissions_one,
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
        "role_permissions_inserted_record": role_permissions_inserted_record,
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
        "role_permissions_edited_record": role_permissions_edited_record,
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
        "role_permissions_deleted": role_permissions_deleted,
    }
    return res


async def post_permissions(db: Session, raw_data: schemas.PostPermissions):
    permission_name: str = raw_data.permission_name
    description: str = raw_data.description

    record_to_be_added = {
        "description": description,
        "permission_name": permission_name,
    }
    new_permissions = models.Permissions(**record_to_be_added)
    db.add(new_permissions)
    db.commit()
    db.refresh(new_permissions)
    permissions_inserted_record = new_permissions.to_dict()

    res = {
        "permissions_inserted_record": permissions_inserted_record,
    }
    return res


async def put_permissions_id(db: Session, raw_data: schemas.PutPermissionsId):
    id: int = raw_data.id
    permission_name: str = raw_data.permission_name
    description: str = raw_data.description

    query = db.query(models.Permissions)
    query = query.filter(and_(models.Permissions.id == id))
    permissions_edited_record = query.first()

    if permissions_edited_record:
        for key, value in {
            "id": id,
            "description": description,
            "permission_name": permission_name,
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
        "permissions_edited_record": permissions_edited_record,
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
        "permissions_deleted": permissions_deleted,
    }
    return res
