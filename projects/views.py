from django.http import HttpResponse, Http404


def home(request):
    return HttpResponse(
        "<h1>Welcome to ASTRYX</h1>"
        "<p>Navigate the Cosmos. ASTRYX is an all-in-one platform that helps you "
        "plan, build, and launch your projects at stellar speed.</p>"
    )


def about(request):
    return HttpResponse(
        "<h1>About ASTRYX</h1>"
        "<p>ASTRYX is a project workspace made by Group 5 for CIT 511. "
        "It keeps your projects organized in one place so your team can move "
        "from idea to launch without the extra hassle.</p>"
    )


def detail(request, item_id):
    if item_id > 100:
        raise Http404("Project number " + str(item_id) + " does not exist. We only have up to 100 for now.")
    return HttpResponse(f"<h1>Item number {item_id}</h1><p>This is the page for project #{item_id} in ASTRYX.</p>")
