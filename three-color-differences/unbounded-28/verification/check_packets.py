"""Require complete clean terminal summaries for one to three chains."""
import re
from pathlib import Path
def read(s):
    return Path('logs', s).read_text().splitlines()
one = read('tenchain')
assert len(one)==23 and [int(s.split()[0]) for s in one] == list(range(31,54))
assert max(int(s.split()[3]) for s in one) == 13
for s in one:
    assert int(s.split()[3]) <= 13
two = [s for s in read('packetpairs') if s.startswith('cases ')]
assert [int(s.split()[1]) for s in two]==list(range(10,31))
for s in two:
    body=re.search(r'Counter\(\{(.*?)\}\)',s)
    assert body is not None
    assert all(int(n)<15 for n in re.findall(r'([0-9]+):',body[1]))
three=read('packetline')
assert not any('OPEN' in s for s in three)
assert sorted(int(s.split()[0]) for s in three)==list(range(2,10))
assert all(s.split()[-1]=='0' for s in three)
