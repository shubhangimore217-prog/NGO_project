from django.urls import path
from . import views


urlpatterns = [

    path('', views.admin_login, name='home'),

    path('about/', views.about, name='about'),

    path('vision/', views.Vision, name='vision'),

    path('activities/', views.activities, name='activities'),

    path('team/', views.team, name='team'),

    path('projects/', views.projects, name='projects'),

    path('events/', views.Upcoming_events, name='events'),

    path('gallery/', views.gallery, name='gallery'),

    path('donate/', views.donate, name='donate'),

    path('volunteer/', views.volunteer, name='volunteer'),

    path('news/', views.news, name='news'),

    path('contact/', views.contact, name='contact'),

    path('certificate/', views.certificate, name='certificate'),

    path('privacy/', views.privacy, name='privacy'),

    path('terms/', views.terms, name='terms'),

    path('dashboard/', views.dashboard, name='dashboard'),

    path('donations/',views.donations_page, name='donations_page'),

    # Donation
    path('edit-donation/<int:id>/', views.edit_donation, name='edit_donation'),
    path('delete-donation/<int:id>/', views.delete_donation, name='delete_donation'),

    # Volunteer
    path('edit-volunteer/<int:id>/', views.edit_volunteer, name='edit_volunteer'),
    path('delete-volunteer/<int:id>/', views.delete_volunteer, name='delete_volunteer'),

    # Contact Message
    path('edit-message/<int:id>/', views.edit_message, name='edit_message'),
    path('delete-message/<int:id>/', views.delete_message, name='delete_message'),

    path('admin-login/', views.admin_login, name='admin_login'),

    path('admin-logout/', views.admin_logout, name='admin_logout'),

    path('home/', views.home, name='home_page'),

]

