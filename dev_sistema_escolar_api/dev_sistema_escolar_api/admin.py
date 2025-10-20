from django.contrib import admin
from django.utils.html import format_html
from dev_sistema_escolar_api.models import *


@admin.register(Administradores)
class ProfilesAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "creation", "update")
    search_fields = ("user__username", "user__email", "user__first_name", "user__last_name")

@admin.register(Alumnos)
class AlumnoAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "matricula", "curp", "creation", "update")
    search_fields = ("user_username", "useremail", "userfirst_name", "user_last_name", "matricula", "curp")

@admin.register(Maestros)
class MaestroAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "id_trabajador", "area_investigacion", "creation", "update")
    search_fields = ("user_username", "useremail", "userfirst_name", "user_last_name", "id_trabajador")