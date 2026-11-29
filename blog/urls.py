from blog.views import home_page, contact_page, todos_page, blog_page, blog_detail_page
from django.urls import path

urlpatterns = [
    path('', home_page, name="home"),   
    path('contact/', contact_page, name="contact"),   
    path('todos/', todos_page, name="todos"),   
    path('blogs/', blog_page, name="blogs"),   
    path('blogs/<str:pk>/', blog_detail_page, name="blog-detail"),   
]