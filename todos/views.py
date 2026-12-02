from todos.models import Todos
from todos.forms import TodosForm
from django.shortcuts import render, redirect

from django.contrib import messages
# Create your views here.

def todos_page(request):
    objects = Todos.objects.all().select_related("category")
    return render(request, "todos.html", {"objects": objects})


def todos_create_page(request):
    if request.method == "POST":
        data = request.POST
        form = TodosForm(data=data) # For creating new instance

        if form.is_valid():
            form.save()
            messages.info(request, "Todo Created Successfully!", extra_tags="success")
            return redirect("todos")
        
    else:
        form = TodosForm()
    
    return render(request, "dynamic-form.html", {"form":form, "title":"Add New Task / Todo"})

def todos_edit_page(request, pk):
    try:
        object = Todos.objects.get(pk=pk) # SELECT * from todos where pk=1;

        if request.method == "POST":
            data = request.POST
            form = TodosForm(instance=object, data=data) # For updating instance

            if form.is_valid():
                form.save()
                messages.info(request, "Todo Updated Successfully!", extra_tags="success")
                return redirect("todos")
            
        else:
            form = TodosForm(instance=object)
    except Exception as e:
        messages.info(request, e.args[0], extra_tags="danger")
        return redirect("todos")

    return render(request, "dynamic-form.html", {"form":form, "title":"Edit Task / Todo"})


def todos_delete_page(request, pk):
    try:
        object = Todos.objects.get(pk=pk)

        if request.method == "POST":
            # Delete action
            object.delete() # Executes Delete Query # DELETE from todos where pk = 1;
            messages.info(request, "Todo Deleted Successfully!", extra_tags="success")
            return redirect("todos")
    except Exception as e:
        messages.info(request, e.args[0], extra_tags="danger")
        return redirect("todos")
    
    return render(request, "dynamic-form.html", {"form":None, "title":f"Delete Task - {object.title}"})

