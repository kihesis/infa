def f(x, y, h):
    if h == 3 and x + y >= 68:
        return 1
    elif h == 3 and x + y < 68:
        return 0
    elif x + y >= 68 and h < 3:
        return 0
    else:
        if h % 2 == 0:
            return f(x + 1, y, h + 1) or f(x, y + 1, h + 1) or f(x * 3, y, h + 1) or f(x, y * 3,
                                                                                       h + 1)  # стратегия победителя
        else:
            return f(x + 1, y, h + 1) or f(x, y + 1, h + 1) or f(x * 3, y, h + 1) or f(x, y * 3,
                                                                                       h + 1)  # стратегия проигравшего(неудачный ход)


for x in range(1, 62):
    if f(x, 6, 1) == 1:
        print(x)
        break