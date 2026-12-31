"""Independent Libgcrypt and Python/OpenSSL X25519 positive-control exchanges.
Only transient synthetic secrets; no keys, shared secrets, or ciphertexts logged.
The Libgcrypt caller's exact-length check is an explicit wrapper, not a native check.
"""
import argparse, csv, os, pathlib, time, ctypes as C, ctypes.util
from datetime import datetime, timezone
import cryptography
from cryptography.hazmat.primitives.asymmetric import x25519
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.backends.openssl.backend import backend
ROOT=pathlib.Path(__file__).resolve().parent
lib=C.CDLL(ctypes.util.find_library('gcrypt') or 'libgcrypt.so.20')
lib.gcry_check_version.argtypes=[C.c_char_p];lib.gcry_check_version.restype=C.c_char_p
gcrypt_version=lib.gcry_check_version(None).decode()
lib.gcry_ecc_get_algo_keylen.argtypes=[C.c_int];lib.gcry_ecc_get_algo_keylen.restype=C.c_uint
lib.gcry_ecc_mul_point.argtypes=[C.c_int,C.c_void_p,C.c_void_p,C.c_void_p];lib.gcry_ecc_mul_point.restype=C.c_uint
CURVE=1
assert lib.gcry_ecc_get_algo_keylen(CURVE)==32
def multiply(scalar, point=None):
 if len(scalar)!=32 or (point is not None and len(point)!=32): raise ValueError('exactly 32 bytes required by local wrapper')
 a=(C.c_ubyte*32).from_buffer_copy(scalar); b=None if point is None else (C.c_ubyte*32).from_buffer_copy(point)
 result=(C.c_ubyte*32)()
 rc=lib.gcry_ecc_mul_point(CURVE,result,a,b)
 if rc: raise RuntimeError(f'Libgcrypt result {rc}')
 return bytes(result)
def run(valid, invalid):
 rows=[]
 py_version=f'cryptography {cryptography.__version__}; {backend.openssl_version_text()}'
 for i in range(1,valid+1):
  left=x25519.X25519PrivateKey.generate(); right=os.urandom(32)
  lp=left.public_key().public_bytes(serialization.Encoding.Raw,serialization.PublicFormat.Raw)
  start=time.perf_counter_ns()
  rp=multiply(right)
  ls=left.exchange(x25519.X25519PublicKey.from_public_bytes(rp))
  rs=multiply(right,lp)
  match=ls==rs and any(ls)
  elapsed=(time.perf_counter_ns()-start)/1e6
  rows.append(dict(case_family='valid independent backend exchange',trial=i,interface='Python/OpenSSL and Libgcrypt',input_bytes=32,expected='accept',observed='accept' if match else 'failure',agreement=int(match),elapsed_ms=round(elapsed,6),python_backend=py_version,gcrypt_backend=gcrypt_version,run_utc=datetime.now(timezone.utc).isoformat()))
 for size in [0,31,33]:
  for j in range(1,invalid+1):
   data=os.urandom(size)
   start=time.perf_counter_ns()
   try:x25519.X25519PublicKey.from_public_bytes(data);py='accept'
   except ValueError:py='reject'
   ms=(time.perf_counter_ns()-start)/1e6
   rows.append(dict(case_family='malformed public encoding length',trial=j,interface='Python native constructor',input_bytes=size,expected='reject',observed=py,agreement='',elapsed_ms=round(ms,6),python_backend=py_version,gcrypt_backend=gcrypt_version,run_utc=datetime.now(timezone.utc).isoformat()))
   start=time.perf_counter_ns()
   try:multiply(os.urandom(32),data);g='accept'
   except ValueError:g='reject'
   ms=(time.perf_counter_ns()-start)/1e6
   rows.append(dict(case_family='malformed public encoding length',trial=j,interface='Libgcrypt exact-length wrapper',input_bytes=size,expected='reject',observed=g,agreement='',elapsed_ms=round(ms,6),python_backend=py_version,gcrypt_backend=gcrypt_version,run_utc=datetime.now(timezone.utc).isoformat()))
 return rows
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--valid',type=int,default=100);ap.add_argument('--invalid-per-length',type=int,default=10)
 ap.add_argument('--output',type=pathlib.Path,default=ROOT.parent/'Results'/'Curve Interoperability Observations.csv')
 a=ap.parse_args();rows=run(a.valid,a.invalid_per_length)
 a.output.parent.mkdir(parents=True,exist_ok=True)
 with a.output.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
 print('observations:',len(rows),'expected outcome matches:',sum(r['expected']==r['observed'] for r in rows))
