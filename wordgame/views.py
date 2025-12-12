from django.shortcuts import render, redirect
from .logic import generate_scrambled_word, can_form_word, is_valid_guess
from .models import PlayerScore

MAX_LIVES = 3  # Number of lives

def play_game(request):
    base_word, scrambled = generate_scrambled_word()

    # Initialize session variables
    request.session["base_word"] = base_word
    request.session["scrambled"] = scrambled
    request.session["used_words"] = []
    request.session["score"] = 0
    request.session["lives"] = MAX_LIVES

    return render(request, "play.html", {
        "scrambled": scrambled,
        "lives": MAX_LIVES,
        "life_lost": False,
        "game_over": False
    })

def submit_word(request):
    guess = request.POST.get("guess", "").lower().strip()
    base_word = request.session.get("base_word")
    used_words = request.session.get("used_words", [])
    score = request.session.get("score", 0)
    lives = request.session.get("lives", MAX_LIVES)

    message = ""
    game_over = False

    if not guess:
        message = "Enter a word!"
    elif guess in used_words:
        message = "You already used that word!"
    elif not can_form_word(guess, base_word) or not is_valid_guess(guess):
        lives -= 1
        if lives > 0:
            message = "Wrong guess! Life lost."
        else:
            message = "Life consumed! Game over."
            game_over = True
    else:
        used_words.append(guess)
        request.session["used_words"] = used_words
        score += len(guess)
        request.session["score"] = score
        message = f"Good! +{len(guess)} points"

    # Update lives in session
    request.session["lives"] = lives

    return render(request, "play.html", {
        "scrambled": request.session.get("scrambled"),
        "message": message,
        "used_words": used_words,
        "score": score,
        "lives": lives,
        "game_over": game_over,
        "result_url": redirect("result").url
    })


def result(request):
    score = request.session.get("score", 0)
    name = request.session.get("player_name", "Unknown")
    base_word = request.session.get("base_word")
    used_words = request.session.get("used_words", [])

    # Save score
    PlayerScore.objects.create(player_name=name, score=score)

    # Top 10 scores
    top_scores = PlayerScore.objects.order_by('-score')[:10]

    # Player ranking
    higher_scores = PlayerScore.objects.filter(score__gt=score).count()
    rank = higher_scores + 1

    return render(request, "result.html", {
        "score": score,
        "used_words": used_words,
        "base_word": base_word,
        "player_name": name,
        "top_scores": top_scores,
        "rank": rank
    })

def enter_name(request):
    top_scores = PlayerScore.objects.order_by('-score')[:10]

    if request.method == "POST":
        player_name = request.POST.get("player_name")
        request.session["player_name"] = player_name
        return redirect("play")

    return render(request, "home.html", {"top_scores": top_scores})
