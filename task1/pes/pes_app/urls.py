from django.urls import path
from . import views

urlpatterns=[
   # path("",views.index,name="index"),
    path("",views.uploadplik,name="uploadplik"),
    path("render_file/<int:id>",views.render_file,name="render_file")
]