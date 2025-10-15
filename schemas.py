from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class ContactSubmissions(BaseModel):
    name: str
    email: str
    subject: Optional[str]=None
    message: str
    submitted_at: Optional[datetime.time]=None


class ReadContactSubmissions(BaseModel):
    name: str
    email: str
    subject: Optional[str]=None
    message: str
    submitted_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class Test(BaseModel):
    test2: Optional[datetime.time]=None
    test3: Optional[datetime.time]=None
    test4: Optional[str]=None
    test5: Optional[int]=None
    test6: Optional[Any]=None
    test8: Optional[str]=None
    test9: Optional[Any]=None
    test10: Optional[Any]=None
    test11: Optional[str]=None


class ReadTest(BaseModel):
    test2: Optional[datetime.time]=None
    test3: Optional[datetime.time]=None
    test4: Optional[str]=None
    test5: Optional[int]=None
    test6: Optional[Any]=None
    test8: Optional[str]=None
    test9: Optional[Any]=None
    test10: Optional[Any]=None
    test11: Optional[str]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    updated_at: Optional[datetime.time]=None
    age: Optional[int]=None
    file_data: Optional[Any]=None
    created_at: Optional[datetime.time]=None
    is_active: Optional[Any]=None
    description: Optional[str]=None
    rating: Optional[Any]=None
    reference_id: Optional[str]=None


class ReadUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    updated_at: Optional[datetime.time]=None
    age: Optional[int]=None
    file_data: Optional[Any]=None
    created_at: Optional[datetime.time]=None
    is_active: Optional[Any]=None
    description: Optional[str]=None
    rating: Optional[Any]=None
    reference_id: Optional[str]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    updated_at: Optional[Any]=None
    age: Optional[int]=None
    file_data: Optional[str]=None
    created_at: Optional[Any]=None
    is_active: Optional[str]=None
    description: Optional[str]=None
    rating: Optional[str]=None
    reference_id: Optional[str]=None

    class Config:
        from_attributes = True



class PostContactSubmissions(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    subject: Optional[str]=None
    message: Optional[str]=None
    submitted_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    username: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    updated_at: Optional[Any]=None
    age: Optional[int]=None
    file_data: Optional[str]=None
    created_at: Optional[Any]=None
    is_active: Optional[str]=None
    description: Optional[str]=None
    rating: Optional[str]=None
    reference_id: Optional[str]=None

    class Config:
        from_attributes = True



class PutTestId(BaseModel):
    id: Optional[int]=None
    test2: Optional[Any]=None
    test3: Optional[Any]=None
    test4: Optional[str]=None
    test5: Optional[int]=None
    test6: Optional[str]=None
    test8: Optional[str]=None
    test9: Optional[str]=None
    test10: Optional[str]=None
    test11: Optional[str]=None

    class Config:
        from_attributes = True



class PutContactSubmissionsId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    email: Optional[str]=None
    subject: Optional[str]=None
    message: Optional[str]=None
    submitted_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostTest(BaseModel):
    test2: Optional[str]=None
    test3: Optional[str]=None
    test4: Optional[str]=None
    test5: Optional[int]=None
    test6: Optional[str]=None
    test8: Optional[str]=None
    test9: Optional[str]=None
    test10: Optional[str]=None
    test11: Optional[str]=None

    class Config:
        from_attributes = True

