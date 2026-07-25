import turtle

def main():
    while True:
        try:
            level = int(input("Enter recursion level (0-6): "))
            if 0 <= level <= 6:
                break
            print("Please enter a number from 0 to 6.")
        except ValueError:
            print("Please enter an integer.")
    length = 300
    t = turtle.Turtle()
    t.speed(0)
    t.hideturtle()
    try:
        koch_snowflake(t, length, level)
        turtle.done()
    except turtle.Terminator:
        print("Drawing was interrupted.")


def koch_line(t, length, level):
    """
    Draws a Koch curve segment recursively.

    The recursion stops when the level reaches zero, where a straight
    line is drawn. Otherwise, the current segment is divided into
    smaller segments that form the characteristic Koch pattern.
    """
    if level == 0:
        t.forward(length)
    else:
        segment = length / 3
        koch_line(t, segment, level - 1)
        t.left(60)
        koch_line(t, segment, level - 1)
        t.right(120)
        koch_line(t, segment, level - 1)
        t.left(60)
        koch_line(t, segment, level - 1)


def koch_snowflake(t, length, level):
    """
    Draws a full Koch snowflake by drawing three Koch curves,
    each rotated by 120 degrees to form a closed triangular shape.
    """
    for _ in range(3):
        koch_line(t, length, level)
        t.right(120)


if __name__ == "__main__":
    main()