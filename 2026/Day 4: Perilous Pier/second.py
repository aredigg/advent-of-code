def solve(barcode):
    current = [(n, c) for n, c in enumerate(barcode) if c != "?"]
    for minimum in range(1, len(barcode) + 1):
        seen = {}
        for n, c in current:
            r = n % minimum
            previous = seen.get(r)
            if previous is None:
                seen[r] = c
            elif previous != c:
                break
        else:
            return minimum
    return len(barcode)


with open("puzzle_input") as barcode_file:
    barcode = "".join(l.strip() for l in barcode_file)
    count = solve(barcode.strip())
    print(count)
