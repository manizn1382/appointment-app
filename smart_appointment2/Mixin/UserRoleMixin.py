from smart_appointment2.Model.UserRole import UserRole
from smart_appointment2.Model.Role import Role


class UserRoleMixin:
    UserRole_model = UserRole

    def assignRole(self, RoleName, UserId):
        role_id = None

        match RoleName:
            case Role.RoleChoices.DOCTOR: role_id = Role.objects.get(name=RoleName).id


        self.UserRole_model.objects.create(role_id=role_id, user_id=UserId)


    def deleteRole(self, RoleName, UserId):
        role_id = None

        match RoleName:
            case Role.RoleChoices.DOCTOR: role_id = Role.objects.get(name=RoleName).id

        self.UserRole_model.objects.get(role_id=role_id, user_id=UserId).delete()
