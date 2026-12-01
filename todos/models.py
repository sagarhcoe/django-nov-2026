from django.db import models

# Create your models here.

class TodoCategory(models.Model):
    name = models.CharField(max_length=100)
    priority = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = "todos_category"

    def __str__(self):
        return self.name

class Todos(models.Model):
    PRIORITIES = (
        ("LOW", "LOW"),
        ("MEDIUM", "MEDIUM"),
        ("HIGH", "HIGH"),
        ("URGENT", "URGENT"),
    )
    category = models.ForeignKey(TodoCategory, on_delete=models.CASCADE, related_name="todos")

    title = models.CharField(max_length=255)
    description = models.TextField()
    priority = models.CharField(max_length = 6, choices=PRIORITIES)
    due_date = models.DateTimeField()



    class Meta:
        db_table = "todos"

    def __str__(self):
        return self.title