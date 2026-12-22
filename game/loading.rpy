image kraz_anim:
    "images/kraz_1.png"
    pause 0.05
    "images/kraz_2.png"
    pause 4.00
    "images/kraz_3.png"
    pause 0.50
    "images/kraz_2.png"
    repeat

screen team_screen():
    add "images/Shrek_fon.png" xysize (config.screen_width, config.screen_height)

    hbox:
        align (0.5, 0.35)
        spacing 120
        add "images/Hori.png" xysize (220, 220)
        add "images/Rem.png" xysize (220, 220)
        add "images/skelet.png" xysize (220, 220)

    text "Team Cyberpunks":
        align (0.5, 0.68)
        size 65
        color "#ffffff"

screen loading_screen():
    add "images/fon2.png" xysize (config.screen_width, config.screen_height)
    add "kraz_anim" align (0.5, 0.35)
  
    vbox:
        align (0.5, 0.78)
        spacing 15

        bar:
            value AnimatedValue(1.0, 1.0, 8.0, 0.0)
            left_bar "#ffffff"
            right_bar "#333333"
            xalign 0.5
            xsize 600
            ysize 30

        text "Загрузка...":
            font "DejaVuSans.ttf"
            xalign 0.5
            size 32
            color "#ffffff"

label splashscreen:
    show screen team_screen with dissolve
    $ renpy.pause(2.5, hard=True)
    hide screen team_screen with dissolve

    play sound "audio/kraz_chelik.mp3"
    show screen loading_screen with dissolve
    $ renpy.pause(8.0)
    hide screen loading_screen with dissolve
    return