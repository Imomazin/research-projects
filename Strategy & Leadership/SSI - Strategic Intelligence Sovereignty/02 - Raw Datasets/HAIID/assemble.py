from pathlib import Path
import csv
root=Path(__file__).resolve().parent
parts=sorted(root.glob("haiid-part-*.csv"))
assert len(parts)==15
n=0
header=None
with (root/"haiid_dataset.csv").open("w",newline="",encoding="utf-8") as out:
    writer=csv.writer(out)
    for p in parts:
        with p.open(newline="",encoding="utf-8") as f:
            reader=csv.reader(f)
            h=next(reader)
            if header is None:
                header=h
                writer.writerow(h)
            assert h==header,p
            for row in reader:
                assert len(row)==len(header),(p,n)
                writer.writerow(row)
                n+=1
assert n==35670,n
print(n,"records assembled")
