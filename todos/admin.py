from todos.models import TodoCategory, Todos
from django.contrib import admin

# Register your models here.
admin.site.register([TodoCategory, Todos])