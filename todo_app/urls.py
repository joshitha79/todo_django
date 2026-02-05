from django.urls import path, include
from rest_framework.routers import DefaultRouter
from todo_app.views import TodoViewSet, register, login_route

router = DefaultRouter()
router.register("todos", TodoViewSet, basename="todos")

urlpatterns = [
    path("auth/register/", register),
    path("auth/login/", login_route),
    path("", include(router.urls)),
]
