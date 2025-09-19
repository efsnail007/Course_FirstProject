from django.shortcuts import redirect, render


def index(request):
    return render(request, "blog/index.html", context={"site": "mysite.com"})


def contact(request):
    return redirect("blog:about")
