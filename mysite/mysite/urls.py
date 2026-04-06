"""
URL configuration for mysite project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from core.views import index
from aluno.views import list_alunos, delete_alunos, create_alunos, update_alunos


urlpatterns = [
    path('', index, name='index'),
    path('list_alunos/' , list_alunos, name='list_alunos'),
    path('delete_alunos/<int:id>', delete_alunos, name='delete_alunos'),
    # pode ser id ou pk
    path('create_alunos/', create_alunos, name='create_alunos'),
    path('update_alunos/<int:id>', update_alunos, name='update_alunos'),

    path('admin/', admin.site.urls),
]
