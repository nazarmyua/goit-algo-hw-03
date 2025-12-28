import turtle


def validate(order):
    if order < 0:
        raise ValueError("Order must be >= 0")
    return True


def koch_curve(t, order, size):
    if order == 0:
        t.forward(size)
    else:
        for angle in [60, -120, 60, 0]:
            koch_curve(t, order - 1, size / 3)
            t.left(angle)


def snowflake_curve(t, order, size):
    for _ in range(3):
        koch_curve(t, order, size)
        t.right(120)

    t.done()


def draw_koch_snowflake(order, size=300):
    validate(order)
    window = turtle.Screen()
    window.bgcolor("white")

    t = turtle.Turtle()
    t.speed(0)
    t.penup()
    t.goto(-size / 2, size / 2)
    t.pendown()

    snowflake_curve(t, order, size)

    window.mainloop()


# Виклик функції
draw_koch_snowflake(3)
