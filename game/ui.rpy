# Безопасная инициализация базовых переменных и цветов
default score_total = 0
default attempts_total = 0

define COLOR_OK = "#4CAF50"
define COLOR_FAIL = "#F44336"

# HUD — постоянная панель счёта
screen hud_screen():
    zorder 50
    frame:
        xalign 0.98
        yalign 0.02
        xsize 220
        padding (12, 8)
        vbox:
            spacing 4
            text "Пройдено: [score_total]" size 18 color COLOR_OK
            text "Попыток: [attempts_total]" size 18 color COLOR_FAIL

# Экран результата (финал игры)
screen result_screen(score, attempts):
    modal True
    frame:
        xalign 0.5 yalign 0.5
        xsize 600
        padding (30, 30)
        vbox:
            spacing 20
            xalign 0.5

            text "Игра завершена" size 32 xalign 0.5
            text "Пройдено мини-игр: [score]" size 24 xalign 0.5 color COLOR_OK
            text "Всего попыток: [attempts]" size 24 xalign 0.5 color COLOR_FAIL

            null height 10

            textbutton "Заново":
                action Return("restart")
                xsize 260
                xalign 0.5

            textbutton "Выход":
                action Return("quit")
                xsize 260
                xalign 0.5

# Экран проигрыша (если мини-игра провалена)
screen fail_screen(message="Попробуй ещё раз."):
    modal True
    frame:
        xalign 0.5 yalign 0.5
        xsize 600
        padding (30, 30)
        vbox:
            spacing 20
            xalign 0.5

            text "Неудача" size 32 xalign 0.5 color COLOR_FAIL
            text message size 22 xalign 0.5 text_align 0.5

            null height 10

            textbutton "Повторить":
                action Return("retry")
                xsize 260
                xalign 0.5

            textbutton "Выход":
                action Return("quit")
                xsize 260
                xalign 0.5

# Для финала
label show_result:
    $ _res = renpy.call_screen("result_screen", score=score_total, attempts=attempts_total)
    if _res == "restart":
        $ score_total = 0
        $ attempts_total = 0
        jump start
    else:
        return
