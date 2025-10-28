from django.urls import re_path
from . import views

urlpatterns = [
    re_path(r'^usuario/(?P<nome>[a-z]+)/(?P<idade>\d{1,2})/$', views.usuario, name='usuario'),
]
