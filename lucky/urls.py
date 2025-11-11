# lucky/urls.py

from django.urls import path

from .views import (
    CustomLoginView, 
    CustomLogoutView, # <--- Imported
    signup, 
    task_list 
)

app_name = 'lucky'

urlpatterns = [
    path('', CustomLoginView.as_view(), name='login'),
    path('logout/', CustomLogoutView.as_view(), name='logout'), 
    path('signup/', signup, name='signup'),
    path('tasks/', task_list, name='task_list'),
]