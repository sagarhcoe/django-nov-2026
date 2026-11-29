from blog.models import Blogs
from django.shortcuts import render



def home_page(request):
    return render(request, "index.html")

def contact_page(request):
    return render(request, "contact.html")

def blog_page(request):
    objects = Blogs.objects.all() # Pulls all blogs from database
    return render(request, "blog.html", {"objects": objects})

def blog_detail_page(request, pk):
    instance = Blogs.objects.get(pk=pk) # Pulls all blogs from database
    return render(request, "blog-detail.html", {"instance": instance})

def todos_page(request):
    return render(request, "todos.html")