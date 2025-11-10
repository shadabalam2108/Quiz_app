from django.urls import path,include
from myapp import views

urlpatterns = [
    path("hello/",views.fun)

]