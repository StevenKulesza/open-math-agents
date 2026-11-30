"""Check accelerated odd Collatz edges from the same two published abc tables."""
from hashlib import sha256
from pathlib import Path
from sys import argv

from beal_tables import TABLES


def odd_step(n):
    value = 3 * n + 1
    return value // (value & -value)


def sources(path, expected_count, expected_hash):
    out = set()
    digest = sha256()
    rows = 0
    with path.open('rb') as table:
        for row in table:
            digest.update(row)
            if row.startswith(b'#'):
                continue
            rows += 1
            _, a, plus, b, equals, c, _ = row.split()
            if a != b'1':
                continue
            b, c = int(b), int(c)
            assert b + 1 == c and plus == b'+' and equals == b'='
            if b % 6 == 3:
                u = b // 3
                assert odd_step(u) == c // (c & -c)
                assert u not in out
                out.add(u)
    assert rows == expected_count and digest.hexdigest() == expected_hash
    return out


def summarize(starts):
    longest = (0, 1)
    largest = 1
    for start in starts:
        seen = set()
        u = start
        while u != 1:
            assert u not in seen
            seen.add(u)
            largest = max(largest, u)
            u = odd_step(u)
        longest = max(longest, (len(seen), start))
    return dict(sources=len(starts), largest_source=max(starts),
                max_odd_steps=longest[0], witness=longest[1], peak_odd=largest)


if __name__ == '__main__':
    if len(argv) != 3:
        raise SystemExit('Pass paths to the first-16-prime table and the radical table.')
    smooth, radical = [sources(Path(name), *spec) for name, spec in zip(argv[1:], TABLES)]
    for label, starts in [('53-smooth', smooth), ('small radical', radical),
                          ('union', smooth | radical)]:
        print(label, summarize(starts))
