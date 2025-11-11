# lucky/forms.py

from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.core.exceptions import ValidationError

# Ensure you have a 'Task' model defined in lucky/models.py
from .models import Task 

# ----------------------------------------------------------------------
# 1. Custom Sign Up Form (NEW)
# ----------------------------------------------------------------------

class CustomUserCreationForm(UserCreationForm):
    """
    Custom form for user registration (Sign Up) to add clear placeholders
    and custom styling, aligning with the UserCreationForm fields.
    """
    class Meta(UserCreationForm.Meta):
        # The fields inherited from UserCreationForm are 'username', 'password', 'password2'
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Choose a Username',  # <--- Placeholder added
            }),
            # Django automatically handles password field types, we just add the class/placeholder
            'password': forms.PasswordInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Password',    # <--- Placeholder added
            }),
            'password2': forms.PasswordInput(attrs={
                'class': 'form-control',
                'placeholder': 'Confirm Password',  # <--- Placeholder added
            }),
        }


# ----------------------------------------------------------------------
# 2. Custom Login Form (Existing)
# ----------------------------------------------------------------------

class CustomAuthenticationForm(AuthenticationForm):
    """
    Custom authentication form that correctly inherits Django's auth logic
    but adds client-side styling and custom server-side username validation.
    """
    username = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Username',
            'autocomplete': 'off'
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Password'
        })
    )

    def clean_username(self):
        """Adds custom validation specifically to the username field."""
        username = self.cleaned_data.get('username')
        
        # Custom validation check: Username must be at least 3 characters long.
        if username and len(username) < 3:
            raise ValidationError("Username must be at least 3 characters long.")
            
        return username

    def clean(self):
        # IMPORTANT: Call the parent's clean method to handle the actual 
        # authentication (checking if the username/password pair is valid).
        return super().clean() 

# ----------------------------------------------------------------------
# 3. Task Form (Updated)
# ----------------------------------------------------------------------

class TaskForm(forms.ModelForm):
    """
    Form for creating and editing grocery list items.
    """
    class Meta:
        model = Task
        # Ensure your Task model in models.py has 'title', 'quantity', 'price', and 'notes'
        fields = ['title', 'quantity', 'price', 'notes'] # <--- Added 'price' here
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter item name (e.g., Milk)'
            }),
            'quantity': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '1',
                'placeholder': 'Qty' # <--- Placeholder added
            }),
            'price': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '0',
                'step': '0.01',
                'placeholder': 'Price (e.g., 2.50)' # <--- Placeholder added
            }),
            'notes': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Add any notes about this item'
            })
        }