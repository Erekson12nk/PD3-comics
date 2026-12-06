from django.conf import settings
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, render

from .models import BoardGame


def similar_games(game, limit=4):
    """Похожие игры: тот же жанр и подходящее число игроков."""
    return list(BoardGame.objects.filter(is_expansion=False, genre=game.genre,
                                         players_max__gte=game.players_min,
                                         players_min__lte=game.players_max)
                .exclude(pk=game.pk)[:limit])


def catalog(request):
    """Каталог настольных игр с поиском и фильтрами."""
    games = BoardGame.objects.all()
    if getattr(settings, "STATIC_DEMO", False):
        # демо-версия без сервера: выводятся все игры, поиск и фильтры работают в браузере (JavaScript)
        return render(request, "games/catalog.html", {
            "games": games.order_by("title"), "total": games.filter(is_expansion=False).count(),
            "genres": games.exclude(genre="").values_list("genre", flat=True).distinct().order_by("genre"),
        })
    q = request.GET.get("q", "").strip()
    genre = request.GET.get("genre", "")
    players = request.GET.get("players", "")
    sort = request.GET.get("sort", "title")
    with_expansions = request.GET.get("exp") == "1"
    if not with_expansions and genre != "дополнение":
        games = games.filter(is_expansion=False)
    if q:
        games = games.filter(Q(title__icontains=q) | Q(description__icontains=q))
    if genre:
        games = games.filter(genre=genre)
    if players.isdigit():
        games = games.filter(players_min__lte=int(players), players_max__gte=int(players))
    games = games.order_by({"price": "price", "time": "play_time"}.get(sort, "title"))
    page = Paginator(games, 24).get_page(request.GET.get("page"))
    params = request.GET.copy()
    params.pop("page", None)
    return render(request, "games/catalog.html", {
        "games": page, "page": page, "query": params.urlencode(), "total": page.paginator.count,
        "q": q, "genre": genre, "players": players, "sort": sort, "with_expansions": with_expansions,
        "genres": BoardGame.objects.exclude(genre="").values_list("genre", flat=True).distinct().order_by("genre"),
    })


def detail(request, pk):
    game = get_object_or_404(BoardGame, pk=pk)
    return render(request, "games/detail.html", {"game": game, "similar": similar_games(game)})
