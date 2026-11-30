
from django.urls import path
from . import views

urlpatterns = [
    path('', views.workshop_list, name='workshop_list'),
    path('create/', views.workshop_create, name='workshop_create'),
    path('edit/<int:workshop_id>/', views.workshop_update, name='workshop_update'),
    path('delete/<int:workshop_id>/', views.workshop_delete, name='workshop_delete'),

    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile_view, name='profile'),
]
