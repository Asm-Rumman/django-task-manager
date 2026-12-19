from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Task


@login_required
def task_list(request):
    """Show the signed-in user's tasks, optionally filtered by ?status=todo|done."""
    tasks = Task.objects.filter(owner=request.user)
    status = request.GET.get("status")
    if status in Task.Status.values:
        tasks = tasks.filter(status=status)
    return render(request, "tasks/list.html", {"tasks": tasks, "status": status})


@login_required
@require_POST
def task_add(request):
    title = request.POST.get("title", "").strip()
    if title:
        Task.objects.create(owner=request.user, title=title)
    return redirect("tasks:list")


@login_required
@require_POST
def task_toggle(request, pk):
    task = get_object_or_404(Task, pk=pk, owner=request.user)
    task.status = Task.Status.TODO if task.status == Task.Status.DONE else Task.Status.DONE
    task.save(update_fields=["status"])
    return redirect("tasks:list")


@login_required
@require_POST
def task_delete(request, pk):
    get_object_or_404(Task, pk=pk, owner=request.user).delete()
    return redirect("tasks:list")
