from todos.models import Todos
from django import forms

class TodosForm(forms.ModelForm):
    class Meta:
        model = Todos
        fields = "__all__"
        # fields = ["category", "title", "description",]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs) 
        self.fields["due_date"].widget.input_type = "datetime-local"
        