# 1. Объявляем персонажей (используются в мини-играх и сюжете)
define teacher = Character("Преподаватель", color="#FFD54F")
define student = Character("Студент", color="#81D4FA")

# 2. Точка входа в игру
label start:
    # Сбрасываем счёт при новой игре
    $ score_total = 0
    $ attempts_total = 0

    # Включаем постоянную панель счёта (HUD) в углу экрана
    show screen hud_screen

    # --- НАЧАЛО СЮЖЕТА ---
    scene bg room # Замените на ваш фон (например, bg classroom)
    
    teacher "Добро пожаловать на экзамен. Чтобы получить зачёт, придётся пройти три испытания."
    student "Я готов. С чего начнём?"

    # --- ВЫЗОВ МИНИ-ИГРЫ 1 (Квиз) ---
    teacher "Сначала проверим теорию по Python."
    call minigame_1 from _call_minigame_1

    # Проверяем, прошёл ли игрок (если в fail_screen нажали «Выход», вернётся False)
    if not _return:
        jump bad_ending

    # --- СЮЖЕТ МЕЖДУ ИГРАМИ ---
    student "Фух, с вопросами разобрался..."
    teacher "Не расслабляйся. Теперь практика — разберись с алгоритмами сортировки."

    # --- ВЫЗОВ МИНИ-ИГРЫ 2 (Сортировка) ---
    call minigame_2 from _call_minigame_2
    if not _return:
        jump bad_ending

    # --- СЮЖЕТ ПЕРЕД ФИНАЛОМ ---
    teacher "Впечатляет. Осталось последнее — найти баги в коде на время."
    student "Погнали!"

    # --- ВЫЗОВ МИНИ-ИГРЫ 3 (Отладка) ---
    call minigame_3 from _call_minigame_3
    if not _return:
        jump bad_ending

    # --- ХОРОШИЙ ФИНАЛ И ЭКРАН РЕЗУЛЬТАТОВ ---
    teacher "Поздравляю! Все испытания пройдены, зачёт в кармане."
    
    # Прячем HUD перед финальным окном
    hide screen hud_screen
    
    # Вызываем экран с итогами (он сам предложит «Заново» или «Выход»)
    jump show_result

# Если игрок сдался и нажал «Выход» на экране проигрыша
label bad_ending:
    hide screen hud_screen
    teacher "Жаль, что ты сдался. Приходи на пересдачу в следующий раз."
    return
