from django.urls import path
from .views import register_user,login,is_authenticated
urlpatterns=[
    path('register/',register_user),
    path('login/',login),
    path('is_authenticate',is_authenticated)

]