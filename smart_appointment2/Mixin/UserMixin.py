
from smart_appointment2.Model.Profile import User
from rest_framework.exceptions import ValidationError


class UserFindMixin:

    model = User
    lookup_param = "id"
    lookup_field = "username"

    def userFindParam(self, request, lookup_param="id"):
        self.lookup_param = lookup_param
        paramValue = request.query_params.get(self.lookup_param)

        if not paramValue:
            raise ValidationError(
                f"parameter {lookup_param} is required."
            )

        try:
            return self.model.objects.get(
                **{self.lookup_param: paramValue}
            )
        except:
            raise ValidationError(
                f"user doesn't exist with this {self.lookup_param}"
            )

    def userFindField(self, request, lookup_field="username"):
        self.lookup_field = lookup_field
        paramValue = request.data.get(self.lookup_field)

        if not paramValue:
            raise ValidationError(
                f"parameter {lookup_field} is required."
            )

        try:
            return self.model.objects.get(
                **{self.lookup_field: paramValue}
            )
        except:
            raise ValidationError(
                f"user doesn't exist with this {self.lookup_field}"
            )