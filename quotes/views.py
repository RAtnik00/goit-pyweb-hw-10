from django.shortcuts import render
from django.http import HttpResponse
from .models import Quote

def index(request):
    quotes = Quote.objects.all().select_related("author").all()
    if not quotes:
        return HttpResponse("No quotes yet")

    lines = []

    for q in quotes:
        line = f"{q.text} - {q.author.fullname}"
        lines.append(line)

    result = "\n\n".join(lines)
    return HttpResponse(result)