from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    username: str
    email: str
    password_hash: str
    created_at: Optional[datetime.time]=None


class ReadUsers(BaseModel):
    username: str
    email: str
    password_hash: str
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class Roles(BaseModel):
    role_name: str
    description: Optional[str]=None


class ReadRoles(BaseModel):
    role_name: str
    description: Optional[str]=None
    class Config:
        from_attributes = True


class UserRoles(BaseModel):
    user_id: int
    role_id: int


class ReadUserRoles(BaseModel):
    user_id: int
    role_id: int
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
    permission_name: str
    description: Optional[str]=None


class ReadPermissions(BaseModel):
    permission_name: str
    description: Optional[str]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostRoles(BaseModel):
    role_name: Optional[str]=None
    description: Optional[str]=None

    class Config:
        from_attributes = True



class PutRolesId(BaseModel):
    id: Optional[int]=None
    role_name: Optional[str]=None
    description: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserRoles(BaseModel):
    user_id: Optional[int]=None
    role_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutUserRolesUserId(BaseModel):
    user_id: Optional[int]=None
    role_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostRolePermissions(BaseModel):
    role_id: Optional[int]=None
    permission_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutRolePermissionsRoleId(BaseModel):
    role_id: Optional[int]=None
    permission_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostPermissions(BaseModel):
    permission_name: Optional[str]=None
    description: Optional[str]=None

    class Config:
        from_attributes = True



class PutPermissionsId(BaseModel):
    id: Optional[int]=None
    permission_name: Optional[str]=None
    description: Optional[str]=None

    class Config:
        from_attributes = True

