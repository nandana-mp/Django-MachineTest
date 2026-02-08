from django.urls import path
from . import views

urlpatterns = [
    
    path('index/',views.index),
    path('',views.user_register, name='registration'),
    path('login/',views.user_login , name='user_login'),
    path('view_user/',views.view_user , name='view_user'),
    path('edit_user/<int:id>/',views.edit_user, name='edit_user'),
    path('delete_user/<int:id>/',views.delete_user, name='delete_user')
]
