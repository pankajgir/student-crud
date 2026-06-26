from django.urls import path
from . import views

urlpatterns = [
    
    path('',views.student_list,name='student-list'),
    path('add/',views.student_create,name='student-create'),
    path('details/<int:pk>/',views.student_details,name='student-details'),
    path('student-edit/<int:pk>/',views.student_edit,name='student-edit'),
    path('student-delete/<int:pk>/',views.student_delete,name='student-delete'),
]
