from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    hashed_password: Optional[str]=None
    age: Optional[int]=None
    interest_ids: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    hashed_password: Optional[str]=None
    age: Optional[int]=None
    interest_ids: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Photos(BaseModel):
    user_id: Optional[int]=None
    url: Optional[str]=None
    display_order: Optional[int]=None
    is_verified_photo: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadPhotos(BaseModel):
    user_id: Optional[int]=None
    url: Optional[str]=None
    display_order: Optional[int]=None
    is_verified_photo: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Interests(BaseModel):
    name: Optional[str]=None
    category: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadInterests(BaseModel):
    name: Optional[str]=None
    category: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Matches(BaseModel):
    initiator_user_id: Optional[int]=None
    target_user_id: Optional[int]=None
    status: Optional[str]=None
    matched_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadMatches(BaseModel):
    initiator_user_id: Optional[int]=None
    target_user_id: Optional[int]=None
    status: Optional[str]=None
    matched_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Messages(BaseModel):
    match_id: Optional[int]=None
    sender_user_id: Optional[int]=None
    content: Optional[str]=None
    sent_at_dt: Optional[Any]=None


class ReadMessages(BaseModel):
    match_id: Optional[int]=None
    sender_user_id: Optional[int]=None
    content: Optional[str]=None
    sent_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPhotos(BaseModel):
    user_id: Optional[int]=None
    url: Optional[str]=None
    display_order: Optional[int]=None
    is_verified_photo: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    hashed_password: Optional[str]=None
    age: Optional[int]=None
    interest_ids: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    hashed_password: Optional[str]=None
    age: Optional[int]=None
    interest_ids: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostInterests(BaseModel):
    name: Optional[str]=None
    category: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutInterestsId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    category: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMessages(BaseModel):
    match_id: Optional[int]=None
    sender_user_id: Optional[int]=None
    content: Optional[str]=None
    sent_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPhotosId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    url: Optional[str]=None
    display_order: Optional[int]=None
    is_verified_photo: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMessagesId(BaseModel):
    id: int = Field(...)
    match_id: Optional[int]=None
    sender_user_id: Optional[int]=None
    content: Optional[str]=None
    sent_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMatches(BaseModel):
    initiator_user_id: Optional[int]=None
    target_user_id: Optional[int]=None
    status: Optional[str]=None
    matched_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMatchesId(BaseModel):
    id: int = Field(...)
    initiator_user_id: Optional[int]=None
    target_user_id: Optional[int]=None
    status: Optional[str]=None
    matched_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetPhotosIdQueryParams(BaseModel):
    """Query parameter validation for get_photos_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMessagesIdQueryParams(BaseModel):
    """Query parameter validation for get_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteInterestsIdQueryParams(BaseModel):
    """Query parameter validation for delete_interests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePhotosIdQueryParams(BaseModel):
    """Query parameter validation for delete_photos_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMessagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMatchesIdQueryParams(BaseModel):
    """Query parameter validation for get_matches_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMatchesIdQueryParams(BaseModel):
    """Query parameter validation for delete_matches_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetInterestsIdQueryParams(BaseModel):
    """Query parameter validation for get_interests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
