"""Verify and decompress the archived tables, without changing compressed originals."""
from pathlib import Path
import gzip, shutil, hashlib
p=Path('.')
for row in (p/'SHA256SUMS').read_text().splitlines():
    h,n=row.split('  ',1)
    assert hashlib.sha256(Path(n).read_bytes()).hexdigest()==h,n
for f in p.rglob('*.csv.gz'):
    q=f.with_suffix('')
    raw=gzip.decompress(f.read_bytes())
    if q.exists():
        assert q.read_bytes()==raw, f'Existing file differs: {q}'
    else:q.write_bytes(raw)
print('Verified release and unpacked CSV files.')
# Reassemble verified plaintext aggregate table parts in original order.
d=p/'revision/deep_results'
for folder, name, expected in [
    ('stress_attacks','stress_attacks.csv','829cbb9a4394a4c33f708cb5fc66e19517b4d51c335298b09653e176f9a0ddfc'),
    ('bank_B','independent_attacks_bank_B.csv','caab918f0d9ba817fd9233d8f02ae44c00e731f8bbb125a15ab470075f94b282')]:
    parts=sorted((d/folder).glob('part_*.csv'))
    assert parts,folder
    blocks=[f.read_bytes().splitlines(keepends=True) for f in parts]
    assert all(b[0]==blocks[0][0] for b in blocks)
    joined=blocks[0][0]+b''.join(row for block in blocks for row in block[1:])
    assert hashlib.sha256(joined).hexdigest()==expected
    q=d/name
    if q.exists():assert q.read_bytes()==joined
    else:q.write_bytes(joined)
# The large attack table is stored as three independently browsable/downloadable
# bank shards. Reassemble the byte-identical complete table in original order.
d=p/'revision/deep_results'
parts=[d/f'independent_attacks_bank_{bank}.csv' for bank in ('A','B','AB')]
if all(f.exists() for f in parts):
    blocks=[f.read_bytes().splitlines(keepends=True) for f in parts]
    assert all(b[0]==blocks[0][0] for b in blocks)
    joined=blocks[0][0]+b''.join(row for block in blocks for row in block[1:])
    q=d/'independent_attacks.csv'
    if q.exists():assert q.read_bytes()==joined
    else:q.write_bytes(joined)
