from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView, TemplateView
from django.shortcuts import redirect
from .forms import *
from .models import *

class HomeView(TemplateView):
    template_name = "index.html"

class MyRegistrationView(CreateView):
    form_class = UserCreationForm
    template_name = "registartion.html"
    success_url = reverse_lazy('login')

class TransportListView(ListView):
    model = Transport
    template_name = "transport.html"
    context_object_name = "transports"
    paginate_by = 2

class ApplicationView(CreateView):
    model = Application
    form_class = ApplicationForm
    template_name = "application.html"
    success_url = reverse_lazy('application')

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.user.is_staff:
            context['application'] = Application.objects.all().order_by('-id')
        else:
            context['application'] = Application.objects.filter(user=self.request.user).order_by('-id')
        return context