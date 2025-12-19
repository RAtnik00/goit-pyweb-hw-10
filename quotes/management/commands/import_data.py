import json
from django.core.management.base import BaseCommand
from quotes.models import Author, Quote, Tag


class Command(BaseCommand):
    help = "Import authors and quotes from JSON files"

    def handle(self, *args, **options):
        # -------- AUTHORS --------
        with open("authors.json", encoding="utf-8") as f:
            authors = json.load(f)

        for a in authors:
            Author.objects.get_or_create(
                fullname=a["fullname"],
                defaults={
                    "born_date": a.get("born_date", ""),
                    "born_location": a.get("born_location", ""),
                    "description": a.get("description", ""),
                },
            )

        self.stdout.write(self.style.SUCCESS("Authors imported"))

        # -------- QUOTES + TAGS --------
        with open("quotes.json", encoding="utf-8") as f:
            quotes = json.load(f)

        for q in quotes:
            author, _ = Author.objects.get_or_create(
                fullname=q["author"].strip()
            )

            quote = Quote.objects.create(
                text=q["quote"],
                author=author,
            )

            for tag_name in q["tags"]:
                tag, _ = Tag.objects.get_or_create(name=tag_name)
                quote.tags.add(tag)

        self.stdout.write(self.style.SUCCESS("Quotes imported"))
