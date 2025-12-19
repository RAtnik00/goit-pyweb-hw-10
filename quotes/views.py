from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from django.db.models import Count
from .models import Author, Quote, Tag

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

def tag_detail(request, tag_name):
    tag = get_object_or_404(Tag, name=tag_name)
    quotes = Quote.objects.filter(tags=tag).select_related("author")

    if not quotes:
        return HttpResponse(f"No quotes for tag: {tag_name}")

    lines = [f"Tag: {tag.name}", ""]
    for q in quotes:
        lines.append(f"{q.text} - {q.author.fullname}")

    return HttpResponse("<br>".join(lines))

def top_tags(request):
    tags = (
        Tag.objects
        .annotate(num_quotes=Count("quote"))
        .order_by("-num_quotes", "name")[:10]
    )

    if not tags.exists():
        return HttpResponse("No tags yet")

    lines = []
    for tag in tags:
        lines.append(f"{tag.name} ({tag.num_quotes})")

    return HttpResponse("<br>".join(lines))