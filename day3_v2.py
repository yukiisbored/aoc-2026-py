import marimo

__generated_with = "0.26.0"
app = marimo.App(width="medium")


@app.cell
def _(Iterator):
    from dataclasses import dataclass

    @dataclass(frozen=True)
    class Point:
        x: int
        y: int

    def as_points(field: str) -> Iterator[Point]:
        y = 0
        x = 0
        for n in field:
            match n:
                case '#':
                    yield Point(x=x, y=y)
                case '\n':
                    y += 1
                    x = 0
                    continue
            x += 1

    return Point, as_points


@app.cell
def _(Point):
    def square_points(p: Point, q: Point) -> frozenset[Point]:
        d = Point(x=q.x - p.x, y=q.y - p.y)
        n = Point(x=d.y * -1,  y=d.x)
        return frozenset([
            p,
            q,
            Point(x=p.x + n.x, y=p.y + n.y), 
            Point(x=q.x + n.x, y=q.y + n.y),
        ])

    return (square_points,)


@app.cell
def _(Point, square_points):
    square_points(Point(x=1, y=2), Point(x=4, y=6))


@app.cell
def _(as_points):
    input = """
    #.###
    .##.#
    ##.##
    .#.#.
    .##.#
    """.lstrip()

    points = list(as_points(input))
    return (points,)


@app.cell
def _(points, square_points):
    import itertools as it

    res = frozenset(
        square_points(ps[0], ps[1]) 
        for ps in it.permutations(points, 2)
    )
    res = sum(
        1
        for ps in res 
        if all(p in points for p in ps)
    )
    res


if __name__ == "__main__":
    app.run()
