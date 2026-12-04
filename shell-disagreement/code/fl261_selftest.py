import subprocess, sys
# Grammar-branch unit tests on the spread logic via synthetic tables:
# exercise main() verdict paths by monkeypatching excess_all.
import fl261_analyze as A
cases = [
    ({0.30:[0.5636,0.4074,0.50],0.20:[0.50,0.42,0.46],0.15:[0.47,0.44,0.45]}, "CONVERGES"),
    ({0.30:[0.5636,0.4074,0.50],0.20:[0.55,0.40,0.48],0.15:[0.56,0.39,0.47]}, "PERSISTS"),
    ({0.30:[0.9000,0.4074,0.50],0.20:[0.50,0.42,0.46],0.15:[0.47,0.44,0.45]}, "VOID (BUILD)"),
    ({0.30:[0.5636,0.4074,0.50],0.20:[0.60,0.40,0.41],0.15:[0.47,0.44,0.45]}, "MIXED"),
]
orig = A.excess_all
orig_src = A.source_all
ok = 0
for table, want in cases:
    # map dx by call order; the anchor gate reads source_all's
    # dx=0.30 row, the spread grammar reads excess_all's rows —
    # the synthetic tables carry the anchor values in the dx=0.30
    # row's first two slots, so both iterators walk the same rows.
    seq = iter([table[0.30], table[0.20], table[0.15]])
    A.excess_all = lambda s,c: next(seq)
    seq_src = iter([table[0.30], table[0.20], table[0.15]])
    A.source_all = lambda s,c: next(seq_src)
    import io, contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        A.main([("x","y")]*3)
    out = buf.getvalue()
    got = "PASS" if want in out else f"FAIL want {want}"
    print(want, "->", got); ok += (want in out)
# Feasible-ladder case (Nov 7, 2026 preflight: dx=0.15 excluded):
# two rungs present, third pair '-'; spreads 0.1562 -> 0.05,
# monotone, finest <= 0.10 -> CONVERGES on the {0.30, 0.20} ladder.
import io, contextlib
tab2 = {0.30: [0.5636, 0.4074, 0.50], 0.20: [0.50, 0.45, 0.47]}
seq = iter([tab2[0.30], tab2[0.20]])
A.excess_all = lambda s, c: next(seq)
seq_src = iter([tab2[0.30], tab2[0.20]])
A.source_all = lambda s, c: next(seq_src)
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    A.main([("x", "y"), ("x", "y"), ("-", "-")])
out2 = buf.getvalue()
got2 = "CONVERGES" in out2 and "feasible ladder" in out2
print("CONVERGES (2-rung feasible ladder) ->",
      "PASS" if got2 else f"FAIL: {out2}")
ok += got2
cases = cases + [("2-rung", None)]
A.excess_all = orig
A.source_all = orig_src
print(f"fl261_selftest: {ok}/{len(cases)} PASS")
sys.exit(0 if ok==len(cases) else 1)
