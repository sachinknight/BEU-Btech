from django.urls import path
from . import views

urlpatterns = [

    path('', views.pyq_home, name='pyq_home'),

    path(
        '<str:branch_name>/',
        views.semester_list,
        name='semester_list'
    ),

    path(
        '<str:branch_name>/<int:semester_number>/',
        views.subject_list,
        name='subject_list'
    ),

    path(
        '<str:branch_name>/<int:semester_number>/<int:subject_id>/',
        views.subject_detail,
        name='subject_detail'
    ),

]