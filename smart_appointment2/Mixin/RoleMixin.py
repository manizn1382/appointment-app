


from smart_appointment2.Model.Role import Role
from rest_framework.exceptions import ValidationError


class RoleFindMixin:

    Role_model = Role
    lookup_param = "id"
    lookup_field = "name"

    def FindByParam(self, request, lookup_param="id"):
        self.lookup_param = lookup_param
        paramValue = request.query_params.get(self.lookup_param)

        if not paramValue:
            raise ValidationError(
                f"parameter {lookup_param} is required."
            )


        try:
            return self.Role_model.objects.get(
                **{self.lookup_param: paramValue}
            )
        except:
            raise ValidationError(
                f"role doesn't exist with this {self.lookup_param}"
            )

    def FindByField(self, request, lookup_field="name"):
        self.lookup_field = lookup_field
        paramValue = request.data.get(self.lookup_field)

        if not paramValue:
            raise ValidationError(
                f"parameter {lookup_field} is required."
            )

        try:
            return self.Role_model.objects.get(
                **{self.lookup_field: paramValue}
            )
        except:
            raise ValidationError(
                f"role doesn't exist with this {self.lookup_field}"
            )
