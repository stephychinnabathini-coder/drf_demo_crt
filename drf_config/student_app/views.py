from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import StudentModel

from .student_serializer import StudentSerializer
# Create your views here.



@api_view(['POST','GET','PUT','DELETE'])
def student_view(request):
    if request.method == 'POST':
        data=request.data
        student_serializer=StudentSerializer(data=data)
        if student_serializer.is_valid():
            student_serializer.save()
            return Response(student_serializer.data)
        else:
            return Response(student_serializer.errors)
@api_view(['PUT'])
def update_student(request,id):
    student_object=StudentModel.objects.get(id=id)
    student_serializer=StudentSerializer(
        student_object,request.data)
    if student_serializer.is_valid():
        student_serializer.save()
        return Response({"message":"data Updated Successfully",
                         "new data":student_serializer.data})
    return Response(student_serializer.errors)

@api_view(['DELETE'])
def delete_student(request,id):
    student_object = StudentModel.objects.get(id=id)
    if student_object is not None:
        student_object.delete()
        return Response({"message":"Student deleted successfully"})
    return Response({"message":"Invalid Student ID"})

@api_view(['GET'])
def view_all_students(request):
    students_list= StudentModel.objects.all()
    serializer = StudentSerializer(students_list, many=True)
    return Response(serializer.data)


#using custom exception
class StudentNotFoundException:
    pass


@api_view(['GET'])
def view_by_id(request,id):
    try:                                       #Gobal try
        try:                                   #Local try
            data = StudentModel.objects.get(id=id)  # or data=Student.objects.filter(id=id).values()
            if data.id != id:
                raise StudentNotFoundException()
        except StudentNotFoundException as e:
            return Response({"message": e.default_detail})
        if data is not None:
            serializer = StudentSerializer(data)
            return Response(serializer.data)
        return Response({"message": "Something went wrong"})
    except StudentNotFoundException as e:
        return Response(e.default_detail)

    except Exception as e:
        raise StudentNotFoundException()