import random
from django.shortcuts import redirect, render
from django.http import HttpRequest, HttpResponse


SESSION_KEY_TARGET = 'guessgame_target'
SESSION_KEY_MESSAGE = 'guessgame_message'
SESSION_KEY_ATTEMPTS = 'guessgame_attempts'


MIN_NUM = 1
MAX_NUM = 100

def _ensure_target_in_session(request: HttpRequest) -> None:
    """Генерує загаданe число в сесії, якщо його ще немає."""
    if SESSION_KEY_TARGET not in request.session:
        request.session[SESSION_KEY_TARGET] = random.randint(MIN_NUM, MAX_NUM)
        request.session[SESSION_KEY_ATTEMPTS] = 0

def guess_view(request: HttpRequest) -> HttpResponse:
    """
    GET: показує форму і (flash) повідомлення.
    POST: обробляє відгадування або перезапуск, зберігає повідомлення в сесії і робить redirect (PRG).
    """
    _ensure_target_in_session(request)

    if request.method == 'POST':
       
        if 'restart' in request.POST:
            request.session[SESSION_KEY_TARGET] = random.randint(MIN_NUM, MAX_NUM)
            request.session[SESSION_KEY_ATTEMPTS] = 0
            request.session[SESSION_KEY_MESSAGE] = f"Гра перезапущена. Нове число в діапазоні {MIN_NUM}–{MAX_NUM}."
            return redirect('guess_home')

        
        guess_raw = request.POST.get('guess', '').strip()
        if not guess_raw:
            request.session[SESSION_KEY_MESSAGE] = "Введіть, будь ласка, число."
            return redirect('guess_home')

        try:
            guess = int(guess_raw)
        except ValueError:
            request.session[SESSION_KEY_MESSAGE] = "Некоректне число. Введіть ціле число."
            return redirect('guess_home')

        
        request.session[SESSION_KEY_ATTEMPTS] = int(request.session.get(SESSION_KEY_ATTEMPTS, 0)) + 1

        target = int(request.session.get(SESSION_KEY_TARGET))
        attempts = request.session.get(SESSION_KEY_ATTEMPTS, 0)

        
        if guess == target:
            request.session[SESSION_KEY_MESSAGE] = f"Вітаю! Ви вгадали число {target} за {attempts} спроб(и)."
           
            try:
                del request.session[SESSION_KEY_TARGET]
            except KeyError:
                pass
        elif guess < target:
            request.session[SESSION_KEY_MESSAGE] = "Загадане число більше за ваш варіант."
        else:
            request.session[SESSION_KEY_MESSAGE] = "Загадане число менше за ваш варіант."

        
        return redirect('guess_home')

   
    message = request.session.pop(SESSION_KEY_MESSAGE, None)
    attempts = request.session.get(SESSION_KEY_ATTEMPTS, 0)

    context = {
        'message': message,
        'min_num': MIN_NUM,
        'max_num': MAX_NUM,
        'attempts': attempts,
    }
    return render(request, 'guessgame_app/guess.html', context)
