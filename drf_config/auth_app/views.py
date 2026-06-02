import jwt
from django.shortcuts import render

# Create your views here.
from django.db.migrations import serializer
from django.shortcuts import render
from django.http import HttpResponse, request
from .models import UserModel
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .user_serializer import UserSerializer
SECRET_KEY = 'django-insecure-$bcan9)ep86uf=rt0nchw_u6ca25$9-5)q54wj_fy1(g-q*o7%'
# Create your views here.

def is_authenticated(func):
    def wrapper(request):
        auth_header=request.headers.get("authorization")
        if auth_header is None:
            return Response({"message":"token is missing"})
        else:
            token=auth_header.split(" ")[1]
            decoded_token=jwt.decode(token,SECRET_KEY,algorithms='HS256')
            print(decoded_token)
            user=UserModel.objects.filter(email=decoded_token["email"])
            if user.exists():
                return func(request)
    return wrapper
@api_view(['POST'])
@is_authenticated
def register_user(request):
    try:
        serializer=UserSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors)
    except Exception as e:
        return Response(e)

@api_view(['POST'])
def login(request):
    check_email=UserModel.objects.filter(email=request.data['email'])
    if not check_email.exists():
        return Response({"messsage":"Email doesn't exist"})
    if check_email.first().password==request.data['password']:
        payload={
            "email":check_email.first().email,
            "phone":check_email.first().phone,
        }
        token=jwt.encode(
            payload,
            SECRET_KEY,
            algorithm='HS256'
        )
        return Response({
            "message":"User logged in successfully",
            "token":token,
        })
    return Response({
        "message":"Given Password is wrong"
    })

