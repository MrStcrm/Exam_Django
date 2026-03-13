from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import *
from django.contrib import messages
from .forms import CustomUserCreationForm
from django.contrib.auth import login
from django.utils import timezone
from datetime import timedelta
from django.contrib.auth import authenticate
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.contrib.auth import logout
from django.shortcuts import redirect
from .serializers import UserSerializer, ProjectSerializer, TaskSerializer
# Create your views here.

@login_required
def dashboard(request):
    user = request.user
    projects = Project.objects.all()

    tasks = Task.objects.all()

    status = request.GET.get('status')
    if status:
        tasks = tasks.filter(status=status)

    user_filter = request.GET.get('user')
    if user_filter:
        tasks = tasks.filter(assigned_to__id=user_filter)

    project_tasks = {}
    for project in projects:
        visible_tasks = tasks.filter(project=project).filter(
            assigned_to=user
        ) | tasks.filter(project=project, project__creator=user)

        project_tasks[project] = visible_tasks

    return render(request, 'gestion/dashboard.html', {
        'project_tasks': project_tasks,
        'users': User.objects.all()
    })

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def addTask(request, project_id):
    project = get_object_or_404(Project, id=project_id)

    if project.creator != request.user:
        return redirect('project_index')

    if request.method == 'POST':
        title = request.POST['title']
        description = request.POST['description']
        deadline = request.POST['deadline']
        assigned_id = request.POST['assigned_to']

        assigned_user = get_object_or_404(User, id=assigned_id)

        if request.user.role == 'student' and assigned_user.role == 'teacher':
            return redirect('project_detail', project_id=project.id)

        Task.objects.create(
            project=project,
            title=title,
            description=description,
            deadline=deadline,
            assigned_to=assigned_user,
            status='todo'
        )

    return redirect('project_detail', project_id=project.id)

@login_required
def project_detail(request, project_id):
    project = get_object_or_404(Project, id=project_id)
    tasks = Task.objects.filter(project=project)

    if request.user.role.lower() == 'student':
        users = User.objects.filter(role__iexact='student').exclude(id=request.user.id)
    else:
        users = User.objects.exclude(id=request.user.id)

    return render(request, 'gestion/project_detail.html', {
        'project': project,
        'tasks': tasks,
        'users': users
    })

@login_required
def deleteTask(request, id):
    task = get_object_or_404(Task, id=id)

    if task.project.creator == request.user:
        task.delete()

    return redirect('project_detail', project_id=task.project.id)

@login_required
def modifTask(request, id):
    task = get_object_or_404(Task, id=id)

    if task.assigned_to != request.user:
        return redirect('project_index')

    return render(request, 'gestion/task_update.html', {'t': task})

@login_required
def updateTask(request):
    if request.method == 'POST':
        task = get_object_or_404(Task, id=request.POST['id'])

        if task.assigned_to != request.user:
            return redirect('dashboard')

        task.status = request.POST['status']

        if task.status == 'done':
            from django.utils import timezone
            task.completed_at = timezone.now()

        task.save()

        return redirect('dashboard')

    return redirect('dashboard')

@login_required
def modifTaskByCreator(request, id):
    task = get_object_or_404(Task, id=id)

    if task.project.creator != request.user:
        return redirect('dashboard')

    users = User.objects.exclude(id=request.user.id)

    return render(request, 'gestion/task_update_creator.html', {
        't': task,
        'users': users
    })

@login_required
def updateTaskByCreator(request):
    if request.method == 'POST':
        task = get_object_or_404(Task, id=request.POST['id'])

        if task.project.creator != request.user:
            return redirect('dashboard')

        task.title = request.POST['title']
        task.description = request.POST['description']
        task.deadline = request.POST['deadline']
        task.assigned_to_id = request.POST['assigned_to']

        task.save()

        return redirect('dashboard')

    return redirect('dashboard')

@login_required
def project_index(request):
    projects = Project.objects.filter(members=request.user)

    return render(request, 'gestion/project_index.html', {
        'projects': projects
    })

@login_required
def addProject(request):
    if request.method == 'POST':
        name = request.POST['name']
        description = request.POST['description']

        project = Project.objects.create(
            name=name,
            description=description,
            creator=request.user
        )

        project.members.add(request.user)

    return redirect('project_index')

@login_required
def deleteProject(request, id):
    project = get_object_or_404(Project, id=id)

    if project.creator == request.user:
        project.delete()

    return redirect('project_index')

@login_required
def modifProject(request, id):
    project = get_object_or_404(Project, id=id)

    if project.creator != request.user:
        return redirect('project_index')

    return render(request, 'gestion/project_update.html', {'p': project})

@login_required
def updateProject(request):
    if request.method == 'POST':
        project = get_object_or_404(Project, id=request.POST['id'])

        if project.creator == request.user:
            project.name = request.POST['name']
            project.description = request.POST['description']
            project.save()

    return redirect('project_index')

def register(request):

    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')

    else:
        form = CustomUserCreationForm()

    return render(request, 'gestion/register.html', {'form': form})

@login_required
def profile(request):

    if request.method == 'POST':
        user = request.user
        user.first_name = request.POST.get('first_name')
        user.email = request.POST.get('email')

        if 'avatar' in request.FILES:
            user.avatar = request.FILES['avatar']

        user.save()
        messages.success(request, "Profil mis à jour")

        return redirect('profile')

    return render(request, 'gestion/profile.html')

@login_required
def stats(request):

    now = timezone.now()
    three_months_ago = now - timedelta(days=90)
    one_year_ago = now - timedelta(days=365)

    teachers = User.objects.filter(role__iexact='Teacher')

    results = []

    for teacher in teachers:

        tasks_year = Task.objects.filter(
            assigned_to=teacher,
            status='done',
            completed_at__gte=one_year_ago
        )

        tasks_quarter = Task.objects.filter(
            assigned_to=teacher,
            status='done',
            completed_at__gte=three_months_ago
        )

        total = tasks_year.count()

        on_time = 0
        for task in tasks_year:
            if task.completed_at and task.deadline and task.completed_at.date() <= task.deadline:
                on_time += 1

        percent = (on_time / total * 100) if total > 0 else 0

        bonus = 0
        if percent == 100:
            bonus = 100000
        elif percent >= 90:
            bonus = 30000

        results.append({
            "teacher": teacher,
            "tasks_year": total,
            "tasks_quarter": tasks_quarter.count(),
            "percent": round(percent, 2),
            "bonus": bonus
        })

    return render(request, "gestion/stats.html", {"results": results})

@api_view(['POST'])
def api_login(request):

    username = request.data.get('username')
    password = request.data.get('password')

    user = authenticate(username=username,password=password)

    if user:

        return Response({
            "success":True,
            "username":user.username,
            "role":user.role
        })

    return Response({"success":False})

@api_view(['POST'])
def api_register(request):

    user = User.objects.create_user(

        username=request.data.get('username'),
        email=request.data.get('email'),
        password=request.data.get('password'),
        role=request.data.get('role')

    )

    serializer = UserSerializer(user)

    return Response(serializer.data)

@api_view(['GET'])
def api_dashboard(request):

    return Response({

        "projects": Project.objects.count(),
        "tasks": Task.objects.count(),
        "users": User.objects.count()

    })

@api_view(['GET'])
def api_projects(request):

    projects = Project.objects.all()

    serializer = ProjectSerializer(projects,many=True)

    return Response(serializer.data)


@api_view(['POST'])
def api_create_project(request):

    project = Project.objects.create(

        name=request.data.get('name'),
        description=request.data.get('description'),
        creator=request.user

    )

    project.members.add(request.user)

    serializer = ProjectSerializer(project)

    return Response(serializer.data)


@api_view(['DELETE'])
def api_delete_project(request,id):

    project = Project.objects.get(id=id)

    project.delete()

    return Response({"deleted":True})


@api_view(['GET'])
def api_tasks(request):

    tasks = Task.objects.all()

    serializer = TaskSerializer(tasks,many=True)

    return Response(serializer.data)


@api_view(['POST'])
def api_create_task(request):

    task = Task.objects.create(

        title=request.data.get('title'),
        description=request.data.get('description'),
        deadline=request.data.get('deadline'),
        project_id=request.data.get('project'),
        assigned_to_id=request.data.get('assigned_to'),
        status='todo'

    )

    serializer = TaskSerializer(task)

    return Response(serializer.data)


@api_view(['DELETE'])
def api_delete_task(request,id):

    task = Task.objects.get(id=id)

    task.delete()

    return Response({"deleted":True})

@api_view(['GET'])
def api_users(request):

    users = User.objects.all()

    serializer = UserSerializer(users,many=True)

    return Response(serializer.data)

@api_view(['GET'])
def api_profile(request):

    user = request.user

    serializer = UserSerializer(user)

    return Response(serializer.data)


@api_view(['PUT'])
def api_update_profile(request):

    user = request.user

    user.username = request.data.get('username')
    user.email = request.data.get('email')

    user.save()

    serializer = UserSerializer(user)

    return Response(serializer.data)

@api_view(['GET'])
def stats_api(request):

    now = timezone.now()
    three_months_ago = now - timedelta(days=90)
    one_year_ago = now - timedelta(days=365)

    teachers = User.objects.filter(role__iexact='Teacher')

    results = []

    for teacher in teachers:

        tasks_year = Task.objects.filter(
            assigned_to=teacher,
            completed_at__gte=one_year_ago
        )

        tasks_quarter = Task.objects.filter(
            assigned_to=teacher,
            completed_at__gte=three_months_ago
        )

        total = tasks_year.count()

        on_time = 0

        for task in tasks_year:

            if task.completed_at and task.deadline:

                if task.completed_at.date() <= task.deadline:
                    on_time += 1

        percent = 0

        if total > 0:
            percent = (on_time / total) * 100

        bonus = 0

        if percent >= 100:
            bonus = 100000
        elif percent >= 90:
            bonus = 30000

        results.append({

            "teacher": teacher.username,
            "tasks_year": total,
            "tasks_quarter": tasks_quarter.count(),
            "percent": round(percent,2),
            "bonus": bonus

        })

    return Response(results)