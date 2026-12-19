
from django.urls import path
from . import views

urlpatterns = [

    # Home and Projects
    path('', views.home, name='home'),
    path('explore/', views.explore, name='explore'),
    path('upload/', views.upload, name='upload'),
    path('detail/<int:id>/', views.detail, name='detail'),

    # Authentication
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),

    # Dashboards
    path('dashboard/', views.dashboard, name='dashboard'),
    path('creator-dashboard/', views.creator_dashboard, name='creator_dashboard'),
    path('buyer-dashboard/', views.buyer_dashboard, name='buyer_dashboard'),

    # Creator Project Management
    path('my-projects/', views.my_projects, name='my_projects'),
    path('edit-project/<int:id>/', views.edit_project, name='edit_project'),
    path('delete-project/<int:id>/', views.delete_project, name='delete_project'),

]
