from todos.views import  todos_page, todos_create_page
from django.urls import path

urlpatterns = [   
    path('', todos_page, name="todos"),   
    path('create/', todos_create_page, name="todos-add"),   
]