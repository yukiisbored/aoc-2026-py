import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    input = """
    rgbrgbrgbr
    ?rv
    o??v???y
    ??bg?v??
    ??b?????
    ???
    """.lstrip()
    return (input,)


@app.cell
def _(Optional):
    import itertools as it


    def check(pattern: str, length: int) -> Optional[str]:
        batches = (
            ''.join(x)
            for x in it.batched(pattern, n=length)
        )

        curr = ['?']*length

        for batch in batches:
            for i, p in enumerate(batch):
                if curr[i] == '?':
                    curr[i] = p

                if p == '?':
                    continue

                if curr[i] != p:
                    return None

        return curr
    

    return (check,)


@app.cell
def _(check):
    def find_min(pattern: str) -> str:
        i = 1
        while True:
            if res := check(pattern, i):
                return ''.join(res)
            i += 1

    return (find_min,)


@app.cell
def _(find_min, input):
    sum(len(find_min(x)) for x in input.splitlines())


if __name__ == "__main__":
    app.run()
