from django.shortcuts import render


def task_list_page(request):
    return render(request, "tasks/tasks.html")


def task_new_page(request):
    return render(request, "tasks/task_new.html")
