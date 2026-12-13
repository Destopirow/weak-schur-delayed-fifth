"""Remove repeated literals inside clauses without reordering or renumbering clauses."""
from pathlib import Path
import sys

def main(source,destination):
    count=0
    with Path(source).open(encoding="ascii") as fi, Path(destination).open("w",encoding="ascii",newline="\n") as fo:
        for line in fi:
            if not line.strip() or line.startswith(("p","c")):
                fo.write(line)
                continue
            old=line.split()
            if old[-1]!="0" or "0" in old[:-1]:
                raise ValueError("Expected one complete DIMACS clause per line")
            clause=list(dict.fromkeys(old))
            count+=len(old)-len(clause)
            print(*clause,file=fo)
    print(f"Removed {count} repeated literals; clause order and numbering unchanged")

if __name__=="__main__":
    if len(sys.argv)!=3:
        raise SystemExit("Usage: normalize_dimacs.py INPUT.cnf NORMALIZED.cnf")
    main(*sys.argv[1:])
