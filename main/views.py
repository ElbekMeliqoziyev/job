from django.shortcuts import render, redirect
from django.views import View
from django.views.generic import TemplateView, DetailView, CreateView, ListView
from django.contrib.auth.views import LogoutView, LoginView as Login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy

from .models import Employees, Company


class HomeView(LoginRequiredMixin,ListView):
    model = Employees 
    template_name = 'main/index.html'
    context_object_name = 'employees'
    paginate_by = 10 
    login_url ='login'
    

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['company'] = Company.objects.all()
        context['name'] = "companies city!!!"
        return context

    
    
class EmployeeDetailView(DetailView):
    template_name = 'main/detail.html'
    model = Employees
    context_object_name = 'employee'
      


class EmployeeCreateView(CreateView):
    template_name = 'main/create.html'
    model = Employees
    fields = ['fullname', 'company','position', 'salary']

class LoginViews(Login):
    template_name = 'main/login.html'
    redirect_authenticated_user = True
    success_url = reverse_lazy('home')

    def get_success_url(self):
        return reverse_lazy('home')
  
class LogoutViews(LogoutView):
    next_page = 'login'

