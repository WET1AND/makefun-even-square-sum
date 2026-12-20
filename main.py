# Revision after big-integer check: kept.
# Even-square sum: one line of integers in
# /input/<id>.in, sum of squares of the even ones
# to /output/<id>.out. DS proposed chunked streaming;
# the whole line is at most 5 MB, so one read and one
# split is simpler and fast enough for 500k integers.
# Odd tokens are skipped by last-digit parity before
# int() ever parses them, so odd 1000-digit values
# cost almost nothing. Even values use Python exact
# integers, so squares past 64 bits stay correct.
# Negatives square away; zero adds nothing; a line
# with no even integer correctly sums to 0.
# Output name maps <id>.in to <id>.out.
import os

name = os.listdir("/input")[0]
total = 0
for tok in open("/input/" + name, "rb").read().split():
    if not tok[-1] & 1:
        x = int(tok)
        total += x * x
open("/output/" + name[:-2] + "out", "w").write(str(total))
