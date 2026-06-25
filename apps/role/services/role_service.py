from common.services import BaseCRUDService
from apps.role.models import Role


class RoleService(BaseCRUDService):
    model = Role