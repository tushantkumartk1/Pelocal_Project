from django.urls import path

from tasks import views as task_views
from tasks.api import TaskListCreateAPIView, TaskDetailAPIView


urlpatterns = [
    path("", task_views.task_list_page, name="task_list_page"),
    path("tasks/new/", task_views.task_new_page, name="task_new_page"),

    path("api/tasks/", TaskListCreateAPIView.as_view(), name="api_task_list_create"),
    path("api/tasks/<int:task_id>/", TaskDetailAPIView.as_view(), name="api_task_detail"),
]
