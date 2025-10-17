from django.http import HttpResponse

def index(request):
    return HttpResponse("Hello, polls! 드디어짜짠")