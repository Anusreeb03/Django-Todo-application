from django import forms
from .models import Task

class TaskForm(forms.ModelForm):
    # ModelForm automatically creates form fields from a Django model.
    class Meta:
        model = Task
        fields ='__all__' #['title','description','completed']
        #Custom error messages
        error_messages = {
            'title': {
                'required': 'Title is required!',
            },
        }
        # Optional UI 
        widgets = {
            'description': forms.Textarea(attrs={'rows': 20,'cols':50}),
        }
        # Field-level validation
    def clean_title(self):
        title = self.cleaned_data.get('title')
        if len(title) < 5:
            raise forms.ValidationError("Title must be at least 5 characters long.")
        return title
    
     # Field-level validation
    def clean_content(self):
        description = self.cleaned_data.get('description')
        if len(description) < 10:
            raise forms.ValidationError("Description must be at least 10 characters.")
        return description
    
    # Form-level validation
    def clean(self):#clean() is a predefined (built-in) method in Django’s:Form,ModelForm
        cleaned_data = super().clean()# Calls the original built-in clean()
        title = cleaned_data.get('title')
        description = cleaned_data.get('description')
        if title and description:
            if title == description:
                raise forms.ValidationError(
                    "Title and content should not be the same."
                )
        return cleaned_data

'''
Meta is an inner configuration class.
Used to tell Django:
which model to use
which fields to include
extra options
'''