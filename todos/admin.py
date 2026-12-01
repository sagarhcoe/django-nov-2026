from todos.models import TodoCategory, Todos
from django.contrib import admin

# Register your models here.
# admin.site.register([TodoCategory, Todos])

@admin.register(TodoCategory)
class TodoCategoryAdmin(admin.ModelAdmin):
    list_display = ["name", "priority"]
    list_filter = ["priority"]
    search_fields = ["name"]


@admin.register(Todos)
class TodoAdmin(admin.ModelAdmin):
    list_display = ["title", "priority", "category"]
    list_filter = ["priority"]
    search_fields = ["title"]

    # def get_actions(self, *args, **kwargs):
    #     # actions =  super().get_actions(*args, **kwargs)
    #     return {}

    def has_delete_permission(self, *args, **kwargs): return False
    def has_change_permission(self, *args, **kwargs): return False
    def has_add_permission(self, *args, **kwargs): return False