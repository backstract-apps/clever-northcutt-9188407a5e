from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_interests(db: Session):

    query = db.query(models.Interests)

    interests_all = query.all()
    interests_all = (
        [new_data.to_dict() for new_data in interests_all]
        if interests_all
        else interests_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interests_all": interests_all},
    }
    return res


async def get_photos_id(db: Session, id: int):

    query = db.query(models.Photos)
    query = query.filter(and_(models.Photos.id == id))

    photos_one = query.first()

    photos_one = (
        (photos_one.to_dict() if hasattr(photos_one, "to_dict") else vars(photos_one))
        if photos_one
        else photos_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"photos_one": photos_one},
    }
    return res


async def post_photos(db: Session, raw_data: schemas.PostPhotos):
    user_id: int = raw_data.user_id
    url: str = raw_data.url
    display_order: int = raw_data.display_order
    is_verified_photo: int = raw_data.is_verified_photo
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "url": url,
        "user_id": user_id,
        "created_at_dt": created_at_dt,
        "display_order": display_order,
        "is_verified_photo": is_verified_photo,
    }
    new_photos = models.Photos(**record_to_be_added)
    db.add(new_photos)
    db.commit()
    # db.refresh(new_photos)
    photos_inserted_record = new_photos.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"photos_inserted_record": photos_inserted_record},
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
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    hashed_password: str = raw_data.hashed_password
    age: int = raw_data.age
    interest_ids: str = raw_data.interest_ids
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "age": age,
        "email": email,
        "interest_ids": interest_ids,
        "created_at_dt": created_at_dt,
        "hashed_password": hashed_password,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    hashed_password: str = raw_data.hashed_password
    age: int = raw_data.age
    interest_ids: str = raw_data.interest_ids
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "age": age,
            "email": email,
            "interest_ids": interest_ids,
            "created_at_dt": created_at_dt,
            "hashed_password": hashed_password,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def get_messages_id(db: Session, id: int):

    query = db.query(models.Messages)
    query = query.filter(and_(models.Messages.id == id))

    messages_one = query.first()

    messages_one = (
        (
            messages_one.to_dict()
            if hasattr(messages_one, "to_dict")
            else vars(messages_one)
        )
        if messages_one
        else messages_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"messages_one": messages_one},
    }
    return res


async def get_photos(db: Session):

    query = db.query(models.Photos)

    photos_all = query.all()
    photos_all = (
        [new_data.to_dict() for new_data in photos_all] if photos_all else photos_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"photos_all": photos_all},
    }
    return res


async def post_interests(db: Session, raw_data: schemas.PostInterests):
    name: str = raw_data.name
    category: str = raw_data.category
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "category": category,
        "created_at_dt": created_at_dt,
    }
    new_interests = models.Interests(**record_to_be_added)
    db.add(new_interests)
    db.commit()
    # db.refresh(new_interests)
    interests_inserted_record = new_interests.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interests_inserted_record": interests_inserted_record},
    }
    return res


async def put_interests_id(db: Session, raw_data: schemas.PutInterestsId):
    id: int = raw_data.id
    name: str = raw_data.name
    category: str = raw_data.category
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Interests)
    query = query.filter(and_(models.Interests.id == id))
    interests_edited_record = query.first()

    if interests_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "category": category,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(interests_edited_record, key, value)

        db.commit()

        # db.refresh(interests_edited_record)

        interests_edited_record = (
            interests_edited_record.to_dict()
            if hasattr(interests_edited_record, "to_dict")
            else vars(interests_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interests_edited_record": interests_edited_record},
    }
    return res


async def delete_interests_id(db: Session, id: int):

    query = db.query(models.Interests)
    query = query.filter(and_(models.Interests.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        interests_deleted = record_to_delete.to_dict()
    else:
        interests_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interests_deleted": interests_deleted},
    }
    return res


async def get_matches(db: Session):

    query = db.query(models.Matches)

    matches_all = query.all()
    matches_all = (
        [new_data.to_dict() for new_data in matches_all] if matches_all else matches_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"matches_all": matches_all},
    }
    return res


async def post_messages(db: Session, raw_data: schemas.PostMessages):
    match_id: int = raw_data.match_id
    sender_user_id: int = raw_data.sender_user_id
    content: str = raw_data.content
    sent_at_dt: str = convert_to_datetime(raw_data.sent_at_dt)

    record_to_be_added = {
        "content": content,
        "match_id": match_id,
        "sent_at_dt": sent_at_dt,
        "sender_user_id": sender_user_id,
    }
    new_messages = models.Messages(**record_to_be_added)
    db.add(new_messages)
    db.commit()
    # db.refresh(new_messages)
    messages_inserted_record = new_messages.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"messages_inserted_record": messages_inserted_record},
    }
    return res


async def put_photos_id(db: Session, raw_data: schemas.PutPhotosId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    url: str = raw_data.url
    display_order: int = raw_data.display_order
    is_verified_photo: int = raw_data.is_verified_photo
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Photos)
    query = query.filter(and_(models.Photos.id == id))
    photos_edited_record = query.first()

    if photos_edited_record:
        for key, value in {
            "id": id,
            "url": url,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
            "display_order": display_order,
            "is_verified_photo": is_verified_photo,
        }.items():
            setattr(photos_edited_record, key, value)

        db.commit()

        # db.refresh(photos_edited_record)

        photos_edited_record = (
            photos_edited_record.to_dict()
            if hasattr(photos_edited_record, "to_dict")
            else vars(photos_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"photos_edited_record": photos_edited_record},
    }
    return res


async def delete_photos_id(db: Session, id: int):

    query = db.query(models.Photos)
    query = query.filter(and_(models.Photos.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        photos_deleted = record_to_delete.to_dict()
    else:
        photos_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"photos_deleted": photos_deleted},
    }
    return res


async def get_messages(db: Session):

    query = db.query(models.Messages)

    messages_all = query.all()
    messages_all = (
        [new_data.to_dict() for new_data in messages_all]
        if messages_all
        else messages_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"messages_all": messages_all},
    }
    return res


async def put_messages_id(db: Session, raw_data: schemas.PutMessagesId):
    id: int = raw_data.id
    match_id: int = raw_data.match_id
    sender_user_id: int = raw_data.sender_user_id
    content: str = raw_data.content
    sent_at_dt: str = convert_to_datetime(raw_data.sent_at_dt)

    query = db.query(models.Messages)
    query = query.filter(and_(models.Messages.id == id))
    messages_edited_record = query.first()

    if messages_edited_record:
        for key, value in {
            "id": id,
            "content": content,
            "match_id": match_id,
            "sent_at_dt": sent_at_dt,
            "sender_user_id": sender_user_id,
        }.items():
            setattr(messages_edited_record, key, value)

        db.commit()

        # db.refresh(messages_edited_record)

        messages_edited_record = (
            messages_edited_record.to_dict()
            if hasattr(messages_edited_record, "to_dict")
            else vars(messages_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"messages_edited_record": messages_edited_record},
    }
    return res


async def delete_messages_id(db: Session, id: int):

    query = db.query(models.Messages)
    query = query.filter(and_(models.Messages.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        messages_deleted = record_to_delete.to_dict()
    else:
        messages_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"messages_deleted": messages_deleted},
    }
    return res


async def get_matches_id(db: Session, id: int):

    query = db.query(models.Matches)
    query = query.filter(and_(models.Matches.id == id))

    matches_one = query.first()

    matches_one = (
        (
            matches_one.to_dict()
            if hasattr(matches_one, "to_dict")
            else vars(matches_one)
        )
        if matches_one
        else matches_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"matches_one": matches_one},
    }
    return res


async def post_matches(db: Session, raw_data: schemas.PostMatches):
    initiator_user_id: int = raw_data.initiator_user_id
    target_user_id: int = raw_data.target_user_id
    status: str = raw_data.status
    matched_at_dt: str = convert_to_datetime(raw_data.matched_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "created_at_dt": created_at_dt,
        "matched_at_dt": matched_at_dt,
        "target_user_id": target_user_id,
        "initiator_user_id": initiator_user_id,
    }
    new_matches = models.Matches(**record_to_be_added)
    db.add(new_matches)
    db.commit()
    # db.refresh(new_matches)
    matches_inserted_record = new_matches.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"matches_inserted_record": matches_inserted_record},
    }
    return res


async def put_matches_id(db: Session, raw_data: schemas.PutMatchesId):
    id: int = raw_data.id
    initiator_user_id: int = raw_data.initiator_user_id
    target_user_id: int = raw_data.target_user_id
    status: str = raw_data.status
    matched_at_dt: str = convert_to_datetime(raw_data.matched_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Matches)
    query = query.filter(and_(models.Matches.id == id))
    matches_edited_record = query.first()

    if matches_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "created_at_dt": created_at_dt,
            "matched_at_dt": matched_at_dt,
            "target_user_id": target_user_id,
            "initiator_user_id": initiator_user_id,
        }.items():
            setattr(matches_edited_record, key, value)

        db.commit()

        # db.refresh(matches_edited_record)

        matches_edited_record = (
            matches_edited_record.to_dict()
            if hasattr(matches_edited_record, "to_dict")
            else vars(matches_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"matches_edited_record": matches_edited_record},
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
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def delete_matches_id(db: Session, id: int):

    query = db.query(models.Matches)
    query = query.filter(and_(models.Matches.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        matches_deleted = record_to_delete.to_dict()
    else:
        matches_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"matches_deleted": matches_deleted},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_interests_id(db: Session, id: int):

    query = db.query(models.Interests)
    query = query.filter(and_(models.Interests.id == id))

    interests_one = query.first()

    interests_one = (
        (
            interests_one.to_dict()
            if hasattr(interests_one, "to_dict")
            else vars(interests_one)
        )
        if interests_one
        else interests_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interests_one": interests_one},
    }
    return res
