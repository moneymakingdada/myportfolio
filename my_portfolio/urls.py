from django.urls import path
from . import views

urlpatterns =[
    path('main/', views.main_page, name='main'),
    path('projects/', views.projects_page, name='projects'),
    path('about/', views.about_page, name='about'),
    path('resume/', views.resume_page, name='resume'),
    path('contact/', views.contact_page, name='contact'),
    path('download/<str:resume_pic>/', views.download_resume, name='download_resume')
]