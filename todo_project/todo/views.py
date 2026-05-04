from django.shortcuts import render, redirect, get_object_or_404
from .models import Todo


def todo_list(request):
    todos = Todo.objects.all()

    if request.method == "POST":

        if "add_task" in request.POST:
            title = request.POST.get("title")
            if title:
                Todo.objects.create(title=title)

        elif "edit_task" in request.POST:
            task_id = request.POST.get("task_id")
            new_title = request.POST.get("new_title")

            if task_id and new_title:
                todo = get_object_or_404(Todo, id=task_id)
                todo.title = new_title
                todo.save()

        elif "toggle_complete" in request.POST:
            task_id = request.POST.get("task_id")

            if task_id:
                todo = get_object_or_404(Todo, id=task_id)
                todo.completed = not todo.completed  # ✅ toggle
                todo.save()

            return redirect("todo_list")

        elif "delete_task" in request.POST:
            task_id = request.POST.get("task_id")
            if task_id:
                todo = get_object_or_404(Todo, id=task_id)
                todo.delete()

        elif "clear_all" in request.POST:
            Todo.objects.all().delete()

        return redirect("todo_list")

    return render(request, "todo/list.html", {
        "todos": todos,
        "task_count": todos.count()
    })