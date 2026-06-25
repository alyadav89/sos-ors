from django.urls import reverse_lazy

from apps.accounts.forms import UserCreateForm, UserUpdateForm
from apps.accounts.models import User
from common.views.base_crud_views import (
    BaseCreateView,
    BaseDeleteView,
    BaseListView,
    BaseUpdateView,
)


class UserListView(BaseListView):
    model = User
    template_name = "accounts/user_list.html"
    context_object_name = "users"


class UserCreateView(BaseCreateView):
    model = User
    form_class = UserCreateForm
    template_name = "accounts/user_form.html"
    success_url = reverse_lazy("accounts:user_list")
    success_message = "User created successfully."


class UserUpdateView(BaseUpdateView):
    model = User
    form_class = UserUpdateForm
    template_name = "accounts/user_form.html"
    success_url = reverse_lazy("accounts:user_list")
    success_message = "User updated successfully."


class UserDeleteView(BaseDeleteView):
    model = User
    template_name = "accounts/user_confirm_delete.html"
    success_url = reverse_lazy("accounts:user_list")
    success_message = "User deleted successfully."