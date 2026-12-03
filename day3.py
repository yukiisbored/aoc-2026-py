import marimo

__generated_with = "0.26.0"
app = marimo.App(width="medium")


@app.cell
def _(Iterator):
    from dataclasses import dataclass

    @dataclass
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
def _(List, Point):
    def count_squares(points: List[Point], start: Point) -> int:
        line_neighbors = list(
            p
            for p in points
            if p.x > start.x and p.y == start.y
        )
        checks = list(
            [
                # top-left
                start,   
                # top-right
                p,
                # bottom-left
                Point(x=start.x,                   y=start.y + (p.x - start.x)),
                # bottom-right
                Point(x=start.x + (p.x - start.x), y=start.y + (p.x - start.x)),
            ]
            for p in line_neighbors
        )
        return sum(
            1 
            for check in checks
            if all(p in points for p in check)
        )

    return (count_squares,)


@app.cell
def _(as_points, count_squares):
    def solve(input: str) -> int:
        input = input.lstrip()
        points = as_points(input)
        points = list(points)

        return sum(count_squares(points, p) for p in points)

    return (solve,)


@app.cell
def _(solve):
    tests = [
        (
            1,
            [
                """
    #...#
    .....
    .....
    .....
    #...#
                """,
                """
    .#..#
    .....
    .....
    .#..#
    .....
                """,
                """
    .....
    .....
    .##..
    .##..
    .....
                """,
                """
    #.###
    .##.#
    ##.##
    .#.#.
    .##.#           
                """
            ]
        ),
        (
            2,
            [
                """
    #..#
    .##.
    .##.
    #..#
                """,
                """
    #...#
    .....
    ..#.#
    .....
    #.#.#
                """,
                """
    #...#..
    .......
    ..#...#
    .......
    #...#..
    .......
    ..#...#
                """,
                """
    .##..
    .##.#
    .....
    #.##.
    ..##.
                """
            
            ]
        ),
        (
            5,
            [
                """
    #.#.#
    .....
    #.#.#
    .....
    #.#.#
                """
            ]
        ),
        (
            30,
            [
                """
    #####
    #####
    #####
    #####
    #####
                """
            ]
        )
    ]

    for expected, cases in tests:
        for case in cases:
            result = solve(case)
            assert result == expected


if __name__ == "__main__":
    app.run()
