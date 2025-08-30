from django.urls import path
from . import views

urlpatterns = [
    path('', views.redirect_user, name='redirect_user'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin-dashboard/generate/', views.generate_timetable, name='generate_timetable'),
    path('admin-dashboard/manage/', views.manage_timetable, name='manage_timetable'),
    path('admin-dashboard/edit/<int:pk>/', views.edit_timetable_entry, name='edit_timetable_entry'),
    path('admin-dashboard/delete/<int:pk>/', views.delete_timetable_entry, name='delete_timetable_entry'),
    path('view-timetable/', views.view_timetable, name='view_timetable'),
]
