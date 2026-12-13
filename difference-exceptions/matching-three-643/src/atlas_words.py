# The eight.py graph enumeration works identically for smaller pure cores.
import sys,contextlib
from pathlib import Path
k=int(sys.argv[1]);assert 5<=k<=8
source=Path('src/eight.py').read_text().split('def classify')[0].replace('K=8',f'K={k}')
exec(source)
with contextlib.redirect_stdout(sys.stderr):words=list(enumerate_graphs())
for w in words:print(''.join(map(str,w)))
