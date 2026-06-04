# Create your views here.
from rest_framework import viewsets
from .models import Student
from .serializers import StudentSerializer


class StudentViewSet(viewsets.ModelViewSet):

    serializer_class = StudentSerializer

    def get_queryset(self): # ye function decide kry ga k viewset ko database sy konsa data lana hay.
        queryset = Student.objects.all()

        name = self.request.query_params.get("name")
        age = self.request.query_params.get("age")

        if name:
            queryset = queryset.filter(name__icontains=name) # jesy WHERE name LIKE '%ali%'


        if age:
            queryset = queryset.filter(age=age) #WHERE age = 20


        return queryset
