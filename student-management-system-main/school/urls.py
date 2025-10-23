from django.contrib import admin
from django.views.generic import RedirectView

from django.urls import path,include
from . import views

urlpatterns = [
   path('',views.index, name="index"),
   path('dashboard/', views.dashboard, name='dashboard'), 

    path('dashboard/student-dashboard.html', RedirectView.as_view(url='/dashboard/', permanent=False)),

   path('notification/mark-as-read/', views.mark_notification_as_read, name='mark_notifications_as_read'),
   path('notification/clear-all', views.clear_all_notification, name="clear_all_notifications"),

   

]
