from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404
from django.utils import timezone
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Project, Task


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dashboard_api(request):

    projects = Project.objects.all()

    data = []

    for project in projects:

        tasks = Task.objects.filter(project=project)

        data.append({
            "project": {
                "id": project.id,
                "name": project.name,
                "description": project.description
            },
            "tasks": [
                {
                    "id": t.id,
                    "title": t.title,
                    "description": t.description,
                    "status": t.status,
                    "deadline": t.deadline,
                    "assigned_to": t.assigned_to.username
                }
                for t in tasks
            ]
        })

    users = User.objects.all().values("id","username")

    return Response({
        "projects": data,
        "users": list(users)
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def projects_api(request):

    projects = Project.objects.filter(members=request.user)

    return Response([
        {
            "id": p.id,
            "name": p.name,
            "description": p.description,
            "creator": p.creator.username
        }
        for p in projects
    ])


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def add_project_api(request):

    p = Project.objects.create(
        name=request.data["name"],
        description=request.data["description"],
        creator=request.user
    )

    p.members.add(request.user)

    return Response({"message":"project created"})


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_project_api(request,id):

    p = get_object_or_404(Project,id=id)

    if p.creator == request.user:
        p.delete()

    return Response({"message":"deleted"})


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def tasks_api(request):

    tasks = Task.objects.all()

    return Response([
        {
            "id":t.id,
            "title":t.title,
            "description":t.description,
            "status":t.status,
            "deadline":t.deadline,
            "project":t.project.id,
            "assigned_to":t.assigned_to.id
        }
        for t in tasks
    ])


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def add_task_api(request):

    project = Project.objects.get(id=request.data["project"])
    user = User.objects.get(id=request.data["assigned_to"])

    Task.objects.create(
        title=request.data["title"],
        description=request.data["description"],
        deadline=request.data["deadline"],
        assigned_to=user,
        project=project,
        status="todo"
    )

    return Response({"message":"task created"})


@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_task_status(request):

    task = Task.objects.get(id=request.data["id"])

    if task.assigned_to == request.user:

        task.status = request.data["status"]

        if task.status == "done":
            task.completed_at = timezone.now()

        task.save()

    return Response({"message":"updated"})


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_task_api(request,id):

    t = Task.objects.get(id=id)

    if t.project.creator == request.user:
        t.delete()

    return Response({"message":"deleted"})


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def profile_api(request):

    u = request.user

    return Response({
        "username":u.username,
        "first_name":u.first_name,
        "email":u.email
    })


@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_profile_api(request):

    u = request.user

    u.first_name = request.data["first_name"]
    u.email = request.data["email"]

    u.save()

    return Response({"message":"profile updated"})