# lucky/views.py

from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.contrib.auth import login
# ESSENTIAL: Import the Django built-in classes
from django.contrib.auth.views import LoginView, LogoutView 
from django.contrib.auth.forms import UserCreationForm
# Import your custom form
from .forms import CustomAuthenticationForm 

# --- Custom Login View ---
class CustomLoginView(LoginView):
    authentication_form = CustomAuthenticationForm
    template_name = 'login.html' 
    redirect_authenticated_user = True
    def get_success_url(self):
        return reverse_lazy('lucky:task_list') 

# lucky/views.py

from django.contrib.auth.views import LogoutView # <-- Ensure this is imported

class CustomLogoutView(LogoutView):
    # This method allows Django to process the logout logic 
    # even if the browser sends a GET request (when clicking a simple link).
    def dispatch(self, request, *args, **kwargs):
        # The super().dispatch() handles the actual logout and redirection.
        return super().dispatch(request, *args, **kwargs)
# --- Signup Function ---
def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('lucky:task_list') 
    else:
        form = UserCreationForm()
    return render(request, 'signup.html', {'form': form, 'title': 'Sign Up'})

# --- Task List Function ---
def task_list(request):
    # Security check (should redirect to login if not authenticated)
    if not request.user.is_authenticated:
        return redirect('lucky:login')
    
    context = {
        'tasks': [], 
        'title': 'My Grocery List'
    }
    # Using your 'lucky/list.html' path
    return render(request, 'list.html', context)