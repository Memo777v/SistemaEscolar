from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from .views.bootstrap import VersionView
from .views.users import *
from .views.auth import *

#vistas
from .views import bootstrap
from .views import auth as auth_views
from .views import users as user_views
from dev_sistema_escolar_api.views import alumnos as alumno_views
from .views import maestros as maestro_views    

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api-auth/", include("rest_framework.urls")),
    path("api/version/", VersionView.as_view(), name="api-version"),

     # Autenticación
    path('token/', auth_views.CustomAuthToken.as_view(), name='api_token_auth'),
    path('logout/', auth_views.Logout.as_view(), name='logout'),
    
    # Usuarios
    path('user/me/', user_views.Userme.as_view(), name='user_me'),
    
    # Administradores
    path('admin-user/', user_views.AdminView.as_view(), name='admin_create'),
    
    # Alumnos
    path('alumno/', alumno_views.AlumnoView.as_view(), name='alumno_create'),
    
    # Maestros
    path('maestro/', maestro_views.MaestroView.as_view(), name='maestro_create'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
