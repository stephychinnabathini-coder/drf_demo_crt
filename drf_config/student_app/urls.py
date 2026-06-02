from django.urls import path

from .views import student_view, update_student, delete_student, view_all_students, view_by_id

urlpatterns = [
    path("operations",student_view),
    path("update/<int:id>",update_student),
    path("delete/<int:id>",delete_student),
    path("list",view_all_students),
    path("view/",view_by_id)
]