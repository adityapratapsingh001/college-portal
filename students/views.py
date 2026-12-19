from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
# Create your views here.
from django.http import HttpResponse
from django.shortcuts import render

# def home(request):
#     return HttpResponse("welcome to college portal")
def about(request):
    return HttpResponse("this is about page")
def contact(request):
    return HttpResponse("contact us")
def courses(request):
    return HttpResponse(
        "Available Courses:<br>"
        "1. BCA<br>"
        "2. MCA<br>"
        "3. B.Tech"
    ),
def student_search(request):
    # if request.method == "GET":
    #     return HttpResponse("GET Request")
    # return HttpResponse("Invalid Request")
    name = request.GET.get('name','Guest')
    return HttpResponse(f"Welcome {name}"),
@csrf_exempt
def student_register(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        course = request.POST.get('course')
        return HttpResponse(f'Student name:{name}<br>Course:{course}')
    return HttpResponse("""
        <form method="post">
            <input name="name" placeholder="Name">
            <input name="course" placeholder="Course">
            <button type="submit">Register</button>
            </form>
"""),
def student_details(request,student_id):
    return HttpResponse(f"Student id:{student_id}")

def home(request):
    context = {
        'college_name':'ABC Engineering College',
        'department' : 'Computer Science',
        'total_students': 450
    }
    return render(request,'students/home.html',context),
def student_list(request):
    students = [
         {'id': 101, 'name': 'Aditya', 'marks': 85},
        {'id': 102, 'name': 'Rahul', 'marks': 72},
        {'id': 103, 'name': 'Aman', 'marks': 91},
        {'id': 104, 'name': 'Rohit', 'marks': 38},
    ]
    return render(request,'students/student_list.html',{'student':students})
