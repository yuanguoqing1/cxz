from django.contrib import admin

from .models import Cluster, DatabaseInstance, Department

admin.site.register(Department)
admin.site.register(Cluster)
admin.site.register(DatabaseInstance)
