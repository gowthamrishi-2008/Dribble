from django.shortcuts import render
from .models import DesignShot

SAMPLE_SHOTS = [
    {
        "title": "Creative dashboard",
        "designer": "Alex Morgan",
        "likes": 248,
        "image_url": "https://images.unsplash.com/photo-1460925895917-afdab827c52f?w=900",
    },
    {
        "title": "Mobile app concept",
        "designer": "Mia Chen",
        "likes": 186,
        "image_url": "https://images.unsplash.com/photo-1512941937669-90a1b58e7e9?w=900",
    },
    {
        "title": "Brand identity",
        "designer": "Noah Williams",
        "likes": 321,
        "image_url": "https://images.unsplash.com/photo-1558655146-9f40138edfeb?w=900",
    },
    {
        "title": "Workspace inspiration",
        "designer": "Olivia Lee",
        "likes": 154,
        "image_url": "https://images.unsplash.com/photo-1498050108023-c5249f4df085?w=900",
    },
    {
        "title": "Web design layout",
        "designer": "Ethan Davis",
        "likes": 209,
        "image_url": "https://images.unsplash.com/photo-1547658719-da2b51169166?w=900",
    },
    {
        "title": "Colorful interface",
        "designer": "Ava Patel",
        "likes": 275,
        "image_url": "https://images.unsplash.com/photo-1558655146-d09347e92766?w=900",
    },
]

def home(request):
    query = request.GET.get("q", "").strip()
    database_shots = list(DesignShot.objects.all())
    shots = database_shots if database_shots else SAMPLE_SHOTS

    if query:
        shots = [
            shot for shot in shots
            if query.lower() in (
                shot["title"] if isinstance(shot, dict) else shot.title
            ).lower()
        ]

    return render(request, "gallery/home.html", {"shots": shots, "query": query})
