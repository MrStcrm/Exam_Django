from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import *


class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ("Informations supplémentaires", {
            "fields": ("role", "avatar"),
        }),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Informations supplémentaires", {
            "fields": ("role", "avatar"),
        }),
    )


admin.site.register(User, CustomUserAdmin)
admin.site.register(Project)
admin.site.register(Task)