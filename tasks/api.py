import logging

from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .repository import list_tasks, get_task, create_task, update_task, delete_task
from .serializers import TaskSerializer, TaskCreateSerializer, TaskUpdateSerializer

logger = logging.getLogger(__name__)


@method_decorator(csrf_exempt, name='dispatch')
class TaskListCreateAPIView(APIView):
    authentication_classes = []
    permission_classes = []

    def get(self, request):
        tasks = list_tasks()
        return Response(TaskSerializer(tasks, many=True).data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = TaskCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            task = create_task(serializer.validated_data)
        except Exception:
            logger.exception("Failed to create task")
            return Response({"detail": "Failed to create task"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        return Response(TaskSerializer(task).data, status=status.HTTP_201_CREATED)


@method_decorator(csrf_exempt, name='dispatch')
class TaskDetailAPIView(APIView):
    authentication_classes = []
    permission_classes = []

    def get(self, request, task_id: int):
        task = get_task(task_id)
        if task is None:
            return Response({"detail": "Task not found"}, status=status.HTTP_404_NOT_FOUND)
        return Response(TaskSerializer(task).data, status=status.HTTP_200_OK)

    def put(self, request, task_id: int):
        serializer = TaskUpdateSerializer(data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)

        try:
            task = update_task(task_id, serializer.validated_data)
        except Exception:
            logger.exception("Failed to update task")
            return Response({"detail": "Failed to update task"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        if task is None:
            return Response({"detail": "Task not found"}, status=status.HTTP_404_NOT_FOUND)

        return Response(TaskSerializer(task).data, status=status.HTTP_200_OK)

    def delete(self, request, task_id: int):
        try:
            deleted = delete_task(task_id)
        except Exception:
            logger.exception("Failed to delete task")
            return Response({"detail": "Failed to delete task"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        if not deleted:
            return Response({"detail": "Task not found"}, status=status.HTTP_404_NOT_FOUND)

        return Response(status=status.HTTP_204_NO_CONTENT)
