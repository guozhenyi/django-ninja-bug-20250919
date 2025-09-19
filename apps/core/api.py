from typing import Optional
from django.http import HttpRequest
from ninja import Router, Schema

router = Router()


class UserPutSchema(Schema):
    id: int
    username: str
    email: Optional[str] = None


@router.put("/users")
def user_update(request: HttpRequest, rdata: UserPutSchema):
    data = {"code": 200}

    return data
