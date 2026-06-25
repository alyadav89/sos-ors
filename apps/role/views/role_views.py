from django.urls import reverse_lazy

from apps.role.forms import RoleForm
from apps.role.models import Role
from common.views.base_crud_views import (
    BaseCreateView,
    BaseDeleteView,
    BaseListView,
    BaseUpdateView,
)


class RoleListView(BaseListView):
    model = Role
    template_name = "role_list.html"
    context_object_name = "roles"


class RoleCreateView(BaseCreateView):
    model = Role
    form_class = RoleForm
    template_name = "role_form.html"
    success_url = reverse_lazy("role:list")
    success_message = "Role created successfully."


class RoleUpdateView(BaseUpdateView):
    model = Role
    form_class = RoleForm
    template_name = "role_form.html"
    success_url = reverse_lazy("role:list")
    success_message = "Role updated successfully."


class RoleDeleteView(BaseDeleteView):
    model = Role
    template_name = "role_confirm_delete.html"
    success_url = reverse_lazy("role:list")
    success_message = "Role deleted successfully."