from todos.views import  todos_page, todos_create_page, todos_edit_page, todos_delete_page
from django.urls import path

urlpatterns = [   
    path('', todos_page, name="todos"),   
    path('create/', todos_create_page, name="todos-add"),   
    path('edit/<str:pk>/', todos_edit_page, name="todos-edit"),   
    path('delete/<str:pk>/', todos_delete_page, name="todos-delete"),   
]