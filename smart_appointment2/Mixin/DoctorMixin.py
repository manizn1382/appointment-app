


from smart_appointment2.Model.Doctor import Doctor
from rest_framework.exceptions import ValidationError


class DoctorFindMixin:

    model = Doctor
    lookup_param = "user_id"
    lookup_field = "user_id"

    def FindByParam(self, request, lookup_param="user_id"):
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
                f"doctor doesn't exist with this {self.lookup_param}"
            )

    def FindByField(self, request, lookup_field="user_id"):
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
                f"doctor doesn't exist with this {self.lookup_field}"
            )