from todos.models import Todos
from django import forms

class TodosForm(forms.ModelForm):
    class Meta:
        model = Todos
        fields = "__all__"
        # fields = ["category", "title", "description",]