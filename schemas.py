from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    display_name: Optional[str]=None
    phone_number: Optional[str]=None
    status_message: Optional[str]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    display_name: Optional[str]=None
    phone_number: Optional[str]=None
    status_message: Optional[str]=None
    class Config:
        from_attributes = True


class Conversations(BaseModel):
    type: Optional[str]=None
    name: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadConversations(BaseModel):
    type: Optional[str]=None
    name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ConversationParticipants(BaseModel):
    conversation_id: int
    user_id: int
    joined_at_dt: Optional[Any]=None


class ReadConversationParticipants(BaseModel):
    conversation_id: int
    user_id: int
    joined_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Messages(BaseModel):
    conversation_id: Optional[Union[int, float]]=None
    sender_id: Optional[Union[int, float]]=None
    content: Optional[str]=None
    media_url: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadMessages(BaseModel):
    conversation_id: Optional[Union[int, float]]=None
    sender_id: Optional[Union[int, float]]=None
    content: Optional[str]=None
    media_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMessages(BaseModel):
    conversation_id: Optional[Union[int, float]]=None
    sender_id: Optional[Union[int, float]]=None
    content: Optional[str]=None
    media_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMessagesId(BaseModel):
    id: Union[int, float] = Field(...)
    conversation_id: Optional[Union[int, float]]=None
    sender_id: Optional[Union[int, float]]=None
    content: Optional[str]=None
    media_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostConversationParticipants(BaseModel):
    conversation_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    joined_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutConversationParticipantsConversationId(BaseModel):
    conversation_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    joined_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostConversations(BaseModel):
    type: Optional[str]=None
    name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutConversationsId(BaseModel):
    id: int = Field(...)
    type: Optional[str]=None
    name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[int]=None
    display_name: Optional[str]=None
    phone_number: Optional[str]=None
    status_message: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    display_name: Optional[str]=None
    phone_number: Optional[str]=None
    status_message: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetConversationParticipantsConversationIdQueryParams(BaseModel):
    """Query parameter validation for get_conversation_participants_conversation_id"""
    conversation_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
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


class DeleteConversationParticipantsConversationIdQueryParams(BaseModel):
    """Query parameter validation for delete_conversation_participants_conversation_id"""
    conversation_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMessagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetConversationsIdQueryParams(BaseModel):
    """Query parameter validation for get_conversations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteConversationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_conversations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
