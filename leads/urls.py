from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('login/',  auth_views.LoginView.as_view(template_name='auth/login.html'), name='login'),
    path('logout/', views.logout_view, name='logout'),

    path('dashboard/', views.dashboard,   name='dashboard'),

    path('leads/',              views.lead_list,   name='lead_list'),
    path('leads/add/',          views.lead_add,    name='lead_add'),
    path('leads/<int:pk>/',     views.lead_detail, name='lead_detail'),
    path('leads/<int:pk>/edit/',   views.lead_edit,   name='lead_edit'),
    path('leads/<int:pk>/delete/', views.lead_delete, name='lead_delete'),

    path('notes/<int:pk>/delete/', views.note_delete, name='note_delete'),
]