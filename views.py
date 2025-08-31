from django.shortcuts import render ,redirect , get_list_or_404 ,get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt 
import json
from .models import Todo ,Coment
from django.contrib.auth.decorators import login_required 
from django.contrib.auth.views import LoginView
from django.contrib.auth import login ,logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class CustomLoginView(LoginView):
    template_name = "todos/login.html"

@login_required
def home(request):
   todo= Todo.objects.all()
   return render(request, "todos/home.html",{"todo" :todo})

@login_required
def add_todo(request):
   if  request.method=="POST":
      todo_text=request.POST.get("todo")
      todo_images=request.FILES.get("image")
      Todo.objects.create(todo=todo_text,image=todo_images,user=request.user)
   return redirect("home")



def delete_todo(request,todo_id):
   todo= get_object_or_404(Todo, id=todo_id, user=request.user) 
   todo.delete()
   return redirect("home")

def register(request):
   if request.method=="POST":
      form=UserCreationForm(request.POST)
      if form.is_valid():
         user=form.save()
         login(request,user)
         return redirect("home")
   else:
      form=UserCreationForm
   return render(request, "todos/register.html", {"form": form})

def custom_logout(request):
   logout(request)
   return redirect('login')

@login_required
def like_post(request , todo_id):
      post=get_object_or_404(Todo,id=todo_id)
      if request.method=="POST":
        if request.user in post.liked_by.all():
         post.liked_by.remove(request.user)
        else:
           post.liked_by.add(request.user)
      return redirect("home")

@login_required
def coment_add(request,todo_id):

   post=get_object_or_404(Todo , id=todo_id)

   if request.method=="POST":
      text=request.POST.get("text")
      if text.strip():
          Coment.objects.create(post=post,user = request.user,text=text)
   return redirect("home") 