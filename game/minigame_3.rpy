init python:
    class DebugState:
        def __init__(self, rounds, time_limit=10.0):
            self.rounds = rounds
            self.index = 0
            self.time_limit = time_limit
            self.time_left = time_limit
            self.over = False
            self.victory = False

        def current(self):
            if self.index >= len(self.rounds):
                return None
            return self.rounds[self.index]

        def tick(self, dt):
            if self.over:
                return
            self.time_left -= dt
            if self.time_left <= 0:
                self.time_left = 0
                self.over = True
                self.victory = False

        def answer(self, choice):
            if self.over:
                return None
            q = self.current()
            if q is None:
                return None
            ok = (choice == q["fix"])
            self.over = True
            self.victory = ok
            return ok

        def next_round(self):
            self.index += 1
            self.time_left = self.time_limit
            self.over = False
            self.victory = False

        def is_win(self):
            return self.index >= len(self.rounds)

        def progress(self):
            return f"{self.index + 1}/{len(self.rounds)}"

    DEBUG_ROUNDS = [
        {
            "code": "if x = 5:\n    print(x)",
            "fix": "if x == 5:",
            "options": ["if x == 5:", "if x != 5:", "if x := 5:"]
        },
        {
            "code": "for i in range(10)\n    print(i)",
            "fix": "for i in range(10):",
            "options": ["for i in range(10):", "for i in range(10);", "for (i in range(10)):"]
        },
        {
            "code": "def f()\n    return 1",
            "fix": "def f():",
            "options": ["def f():", "def f():;", "function f():"]
        },
    ]

screen debug_screen(state):
    if not state.over:
        timer 0.05 repeat True action Function(state.tick, 0.05)

    frame:
        xalign 0.5 yalign 0.5
        xsize 800
        padding (25, 25)
        vbox:
            spacing 18

            $ prog = state.progress()
            text "Раунд [prog]" size 22
            text "Осталось: [state.time_left:.1f]с" size 22 color COLOR_FAIL

            $ q = state.current()

            if q and not state.over:
                text q["code"] size 26
                for opt in q["options"]:
                    textbutton opt:
                        action Function(state.answer, opt)
                        xsize 400

            elif state.over:
                if state.victory:
                    text "Верно!" size 28 color COLOR_OK
                else:
                    text "Ошибка!" size 28 color COLOR_FAIL
                textbutton "Далее":
                    action Return(None)
                    xsize 200

label minigame_3:
    $ dbg = DebugState(DEBUG_ROUNDS)

    while not dbg.is_win():
        call screen debug_screen(dbg)
        if not dbg.victory:
            $ attempts_total += 1
            teacher "Ошибка не найдена. Попробуй раунд ещё раз."
            $ dbg.time_left = dbg.time_limit
            $ dbg.over = False
        else:
            $ dbg.next_round()

    $ score_total += 1
    teacher "Отладка — твой конёк."
    return True