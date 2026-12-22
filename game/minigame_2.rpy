default PROGRAMMER_JOKES = [
    "Работает? Не трогай!",
    "Это не баг, это фича.",
    "В мире есть 10 типов людей: те, кто понимает двоичный код, и те, кто нет."
]

init python:
    class SortState:
        def __init__(self, items, target, max_moves=20):
            self.items = list(items)
            self.target = list(target)
            self.moves = 0
            self.selected = None
            self.max_moves = max_moves

        def click(self, idx):
            if self.selected is None:
                self.selected = idx
            elif self.selected == idx:
                self.selected = None
            else:
                self.items[self.selected], self.items[idx] = self.items[idx], self.items[self.selected]
                self.selected = None
                self.moves += 1

        def is_win(self):
            return self.items == self.target

        def is_lose(self):
            return self.moves >= self.max_moves and not self.is_win()

        def offer_joke(self):
            return renpy.random.random() < 0.5

    SORT_ROUNDS = [
        {"start": tuple([5, 2, 8, 1]), "target": [1, 2, 5, 8]},
        {"start": tuple([9, 4, 7, 3, 6]), "target": [3, 4, 6, 7, 9]},
        {"start": tuple([12, 1, 10, 5, 8, 3]), "target": [1, 3, 5, 8, 10, 12]},
    ]

screen sort_screen(state, round_num):
    frame:
        xalign 0.5 yalign 0.5
        padding (25, 25)
        vbox:
            spacing 20
            $ total_rounds = len(SORT_ROUNDS)
            text "Раунд [round_num]/[total_rounds]" size 22
            text "Отсортируй массив по возрастанию" size 24
            text "Ходов: [state.moves]/[state.max_moves]" size 20
            hbox:
                spacing 16
                for i, val in enumerate(state.items):
                    $ is_sel = (state.selected == i)
                    textbutton str(val):
                        action Function(state.click, i)
                        xsize 90 ysize 90
                        text_color (COLOR_OK if is_sel else "#ffffff")
            textbutton "Сдаться":
                action Return("give_up")
                xsize 200

    if state.is_win():
        timer 0.3 action Return("win")
    elif state.is_lose():
        timer 0.3 action Return("lose")

label minigame_2:
    $ round_idx = 0
    while round_idx < len(SORT_ROUNDS):
        $ data = SORT_ROUNDS[round_idx]
        $ sort = SortState(data["start"], data["target"], max_moves=15)
        $ result = None

        while result is None:
            call screen sort_screen(sort, round_idx + 1)
            $ result = _return

        if result == "lose" or result == "give_up":
            $ attempts_total += 1
            if sort.offer_joke():
                teacher "Опять завалил сортировку. Ладно, расскажи анекдот — и я закрою глаза."
                menu:
                    "Рассказать анекдот":
                        $ joke = renpy.random.choice(PROGRAMMER_JOKES)
                        student "[joke]"
                        teacher "Ха-ха, ну ладно, прощаю. Продолжай."
                        $ round_idx += 1
                    "Сдаться и пересдать":
                        teacher "Ну нет так нет. Начни заново."
                        jump minigame_2
            else:
                $ _fail_res = renpy.call_screen("fail_screen", message="Слишком много ходов. Попробуй ещё раз.")
                if _fail_res == "retry":
                    jump minigame_2
                else:
                    return False
        else:
            $ round_idx += 1

    $ score_total += 1
    teacher "Ну что ж, алгоритмы ты знаешь. Проходи."
    return True