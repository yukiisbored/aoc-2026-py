import marimo

__generated_with = "0.26.0"
app = marimo.App(width="medium")


@app.cell
def _():
    pattern = "roygbv"
    table = {x: i for i, x in enumerate(pattern)}
    rev_table = {i: x for i, x in enumerate(pattern)}

    {"table": table, "rev_table": rev_table}
    return pattern, table


@app.cell
def _(pattern):
    def steps_to(pos, ins):
        rel = pos % len(pattern)
        res = (ins - rel) % len(pattern)
        if res == 0:
            return 6
        return res

    return (steps_to,)


@app.cell
def _(steps_to, table):
    def p1(instructions):
        pos = 0
        for ins in instructions:
            pos += steps_to(pos, table[ins])
        return pos

    return (p1,)


@app.cell
def _(p1):
    p1("obbvb")


@app.cell
def _(p1):
    p1("vbgyor")


@app.cell
def _(steps_to, table):
    def p2(instructions):
        pos = 0
        while instructions:
            possibilities = ((ins, steps_to(pos, table[ins])) for ins in set(instructions))
            choice = max(possibilities, key=lambda x: x[1])
            pos += choice[1]
            instructions = instructions.replace(choice[0], "", 1)
        return pos

    return (p2,)


@app.cell
def _(p2):
    p2("rybryb")


@app.cell
def _(p2):
    p2("vrvbvg")


@app.cell
def _(p2):
    p2("groovyyoyo")


if __name__ == "__main__":
    app.run()
