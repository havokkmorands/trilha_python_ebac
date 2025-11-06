from django.shortcuts import render
from django.http import HttpResponse
from .models import Post

def home(request):
    return HttpResponse("<h1>Bem-vindo ao meu primeiro projeto Django!</h1>")

def listar_posts(request):
    posts = Post.objects.all()
    return render(request, 'core/lista_posts.html', {'posts': posts})
