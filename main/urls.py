from django.urls import path

from .views import *

urlpatterns = [
    path("home/", HomeView.as_view(), name = 'home'),
    path("login/", LoginViews.as_view, name = 'login'),
    path("logout/", LogoutViews.as_view(), name = 'logout'),
    path("employee-detail/<int:pk>/", EmployeeDetailView.as_view(), name = 'employee-detail'),
    path("employee-create/", EmployeeCreateView.as_view(), name = 'employee-create'),
]
