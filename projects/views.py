from django.http import HttpResponse


def home(request):
    return HttpResponse(
        "<h1>Welcome to ASTRYX</h1>"
        "<p>Navigate the Cosmos. ASTRYX is an all-in-one platform that helps you "
        "plan, build, and launch your projects at stellar speed.</p>"
    )
