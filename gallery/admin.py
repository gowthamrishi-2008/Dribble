from django.contrib import admin
from .models import DesignShot

@admin.register(DesignShot)
class DesignShotAdmin(admin.ModelAdmin):
    list_display = ("title", "designer", "likes")
    search_fields = ("title", "designer")
