from django.shortcuts import render

def home(request):
    students = ["Alice", "Bob", "Charlie"]
    return render(request, "home.html", {"students": students})

def result(request, student_name):
    results = {
        "Alice": "85%",
        "Bob": "78%",
        "Charlie": "42%",
    }
    return render(
        request,
        "result.html",
        {"name": student_name, "result": results.get(student_name)}
    )
