from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from .views import *

urlpatterns = [

path('', auth_views.LoginView.as_view(template_name='gestion/login.html'), name='home'),
path('register/', views.register, name='register'),

path('login/', auth_views.LoginView.as_view(template_name='gestion/login.html'), name='login'),
path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),

path('dashboard/', views.dashboard, name='dashboard'),


path('projects/', views.project_index, name='project_index'),
path('addProject', views.addProject, name='addProject'),
path('supprimerProject/<int:id>', views.deleteProject, name='supprimerProject'),
path('modifierProject/<int:id>', views.modifProject, name='modifierProject'),
path('updateProject/', views.updateProject, name='updateProject'),


path('project/<int:project_id>/', views.project_detail, name='project_detail'),


path('addTask/<int:project_id>/', views.addTask, name='addTask'),
path('deleteTask/<int:id>/', views.deleteTask, name='deleteTask'),
path('modifierTask/<int:id>/', views.modifTask, name='modifierTask'),
path('updateTask/', views.updateTask, name='updateTask'),

path('modifierTaskByCreator/<int:id>/', views.modifTaskByCreator, name='modifierTaskByCreator'),
path('updateTaskByCreator/', views.updateTaskByCreator, name='updateTaskByCreator'),


path('profile/', views.profile, name='profile'),


path(
    'password-change/',
    auth_views.PasswordChangeView.as_view(template_name='gestion/password_change.html'),
    name='password_change'
),

path(
    'password-change-done/',
    auth_views.PasswordChangeDoneView.as_view(template_name='gestion/password_change_done.html'),
    name='password_change_done'
),

path('stats/', views.stats, name='stats'),


path('api/login/', api_login),
path('api/register/', api_register),

path('api/dashboard/', api_dashboard),
path('api/projects/', api_projects),
path('api/tasks/', api_tasks),

path('api/projects/create/', api_create_project),
path('api/projects/delete/<int:id>/', api_delete_project),

path('api/tasks/create/', api_create_task),
path('api/tasks/delete/<int:id>/', api_delete_task),

path('api/profile/', api_profile),
path('api/profile/update/', api_update_profile),

path('api/users/', api_users),

path('api/stats/', stats_api),

]