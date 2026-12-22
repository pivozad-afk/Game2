init python:
    class QuizState:
        def __init__(self, questions, max_wrong=2):
            self.questions = questions
            self.index = 0
            self.correct = 0
            self.wrong = 0
            self.max_wrong = max_wrong

        def current(self):
            if self.index >= len(self.questions):
                return None
            return self.questions[self.index]

        def answer(self, choice):
            q = self.current()
            if q is None:
                return None
            ok = (choice == q["correct"])
            if ok:
                self.correct += 1
            else:
                self.wrong += 1
            self.index += 1
            return ok

        def is_win(self):
            return self.index >= len(self.questions) and self.wrong <= self.max_wrong

        def is_lose(self):
            return self.wrong > self.max_wrong

        def progress(self):
            return f"{self.index}/{len(self.questions)}"

    QUIZ_QUESTIONS = [
        {"q": "Какой оператор сравнивает на равенство в Python?",
        "options": ["=", "==", "==="], "correct": "=="},
        {"q": "Что вернёт len([[1, 2, 3]])?",
        "options": ["2", "3", "4"], "correct": "3"},
        {"q": "Какой тип у значения 3.14?",
        "options": ["int", "float", "str"], "correct": "float"},
        {"q": "Что делает break в цикле?",
        "options": ["Пропускает итерацию", "Прерывает цикл", "Завершает программу"],
        "correct": "Прерывает цикл"},
        {"q": "Как объявить функцию в Python?",
        "options": ["func f():", "def f():", "function f():"], "correct": "def f():"},
    ]

screen quiz_screen(state):
    frame:
        xalign 0.5 yalign 0.5
        xsize 760
        padding (25, 25)
        vbox:
            spacing 18
            $ prog = state.progress()
            text "Вопрос [prog]" size 24
            text "Ошибок: [state.wrong]/[state.max_wrong]" size 20 color COLOR_FAIL
            $ q = state.current()
            if q:
                text q["q"] size 28
                for opt in q["options"]:
                    textbutton opt:
                        action Return(opt)
                        xsize 340
            else:
                text "Готово" size 28

label minigame_1:
    $ quiz = QuizState(QUIZ_QUESTIONS)
    while not quiz.is_win() and not quiz.is_lose():
        call screen quiz_screen(quiz)
        $ choice = _return
        $ ok = quiz.answer(choice)
        if ok:
            teacher "Верно."
        else:
            teacher "Мимо."

    if quiz.is_win():
        $ score_total += 1
        teacher "Ты прошел мое первое испытание, но это еще не конец."
        return True
    else:
        $ attempts_total += 1
        teacher "Ты допустил слишком много ошибок."
        $ _fail_res = renpy.call_screen("fail_screen", message="Слишком много ошибок в тесте.")
        if _fail_res == "retry":
            jump minigame_1
        else:
            return False
