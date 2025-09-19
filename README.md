# About django-ninja path

This is a DEMO Project!

## About BUG's description

1. Install Pkgs:

```
pip install django django-ninja
```

2. Create Django Project:

```bash
django-admin startproject mysite
```

3. Create a module "apps.core":

In Windows:

```cmd
mkdir apps\core

python manage.py startapp core apps/core

```

Create a Ninja router:

`apps/core/api.py`:

```python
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

```

4. Create mysite/api.py:

```python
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

```

5. Start Project:

```cmd
python manage.py runserver

```

6. Visit API:

POST /api/users  ----------  It's OK.

![post-user](./imgs/post.png)


PUT /api/users   ----------  But, it's error.

![put-user](./imgs/put.png)


