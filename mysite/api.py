from typing import Optional
from django.http import HttpRequest
from ninja import NinjaAPI, Schema
from apps.core.api import router as core_router

api = NinjaAPI()


class UserPostSchema(Schema):
    username: str
    password: str
    email: Optional[str] = None


@api.post("/users")
def user_create(request: HttpRequest, rdata: UserPostSchema):
    data = {"code": 200}
    return data


# class UserPutSchema(Schema):
#     id: int
#     username: str
#     email: Optional[str] = None


# @api.put("/users")
# def user_update(request: HttpRequest, reqdata: UserPutSchema):
#     data = {"code": 200}

#     return data


api.add_router("", core_router)
