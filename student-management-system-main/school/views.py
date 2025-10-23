from django.http import HttpResponse, JsonResponse, HttpResponseForbidden
from django.shortcuts import render
from django.http import JsonResponse
from .models import Notification

# Create your views here.

def index(request):
    return render(request, "authentication/login.html")

def dashboard(request):
    # Fetch unread notifications for the logged-in user
    unread_notifications = Notification.objects.filter(user=request.user, is_read=False)
    unread_count = unread_notifications.count()

    context = {
        'unread_notifications': unread_notifications,
        'unread_count': unread_count,
    }

    # Pass the context to the template
    return render(request, "students/student-dashboard.html", context)

def mark_notification_as_read(request):
    if request.method == 'POST':
        notification = Notification.objects.filter(user=request.user, is_read=False)
        notification.update(is_read=True)
        return JsonResponse({'status': 'success'})
    return HttpResponseForbidden()

def clear_all_notification(request):
    if request.method == "POST":
        notification = Notification.objects.filter(user=request.user)
        notification.delete()
        return JsonResponse({'status': 'success'})
    return HttpResponseForbidden