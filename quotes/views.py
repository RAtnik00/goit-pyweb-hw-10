from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from .models import Author, Quote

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

def author_detail(request, author_id):
    author = get_object_or_404(Author, id=author_id)
    quotes = Quote.objects.filter(author=author)

    lines = [
        f"Author: {author.fullname}",
        f"Born: {author.born_date}, {author.born_location}",
        "",
        author.description,
        "",
        "Quotes:",
    ]

    for q in quotes:
        lines.append(f"- {q.text}")

    return HttpResponse("<br>".join(lines))
