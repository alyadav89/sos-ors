from django.urls import path

from apps.role.views.role_views import (
    RoleCreateView,
    RoleDeleteView,
    RoleListView,
    RoleUpdateView,
)

app_name = "role"

urlpatterns = [
    path("", RoleListView.as_view(), name="list"),
    path("create/", RoleCreateView.as_view(), name="create"),
    path("<int:pk>/edit/", RoleUpdateView.as_view(), name="edit"),
    path("<int:pk>/delete/", RoleDeleteView.as_view(), name="delete"),
]