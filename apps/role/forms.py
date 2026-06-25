from apps.role.models import Role
from common.forms.base_form import BootstrapModelForm


class RoleForm(BootstrapModelForm):
    class Meta:
        model = Role
        fields = ["name", "description", "is_active"]
