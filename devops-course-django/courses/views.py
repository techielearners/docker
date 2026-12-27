from django.shortcuts import render
def home(request):
    return render(request, "courses/home.html", {
        "topics": ["Linux", "Git", "Jenkins", "Docker", "K8s", "AWS"]
    })
