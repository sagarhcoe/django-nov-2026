from todos.models import Todos
from todos.forms import TodosForm
from django.shortcuts import render, redirect

# Create your views here.

def todos_page(request):
    objects = Todos.objects.all()
    return render(request, "todos.html", {"objects": objects})


def todos_create_page(request):
    if request.method == "POST":
        data = request.POST
        form = TodosForm(data=data)

        if form.is_valid():
            form.save()
            return redirect("todos")
        
    else:
        form = TodosForm()
    
    return render(request, "dynamic-form.html", {"form":form, "title":"Add New Task / Todo"})