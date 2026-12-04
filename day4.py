def min_instructions(code: str) -> int:
    n = len(code)
    for p in range(1, n + 1):
        ok = True
        for i in range(n):
            for j in range(n):
                if i % p == j % p and code[i] != '?' and code[j] != '?' and code[i] != code[j]:
                    ok = False
        if ok:
            return p
    return 1

with open("day4_input.txt") as f:
    print(sum(min_instructions(l.strip()) for l in f if l.strip()))