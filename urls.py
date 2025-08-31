from django.urls import path
from django.contrib.auth.views import LogoutView
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("login/", views.CustomLoginView.as_view(), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),  # shu qo‘shildi
    path("register/", views.register, name="register"),
    path("add/", views.add_todo, name="add_todo"),
    path("delete/<int:todo_id>/", views.delete_todo, name="delete_todo"),
    path("like/<int:todo_id>/",views.like_post,name="like_post"),
    path("comment/<int:todo_id>/",views.coment_add,name="coment_add"),

]
