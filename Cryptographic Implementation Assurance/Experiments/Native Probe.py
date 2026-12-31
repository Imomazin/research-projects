"""Local positive-control ElGamal primitives. Synthetic test values, no stored keys.
No OpenPGP messages are produced, no protocol conformance or leakage is inferred.
"""
import ctypes as C, ctypes.util, csv, time, pathlib, argparse
from datetime import datetime, timezone
p=C.c_void_p
lib=C.CDLL(ctypes.util.find_library('gcrypt') or 'libgcrypt.so.20')
def bind(n, args, ret):
 f=getattr(lib,n); f.argtypes=args; f.restype=ret; return f
version=bind('gcry_check_version',[C.c_char_p],C.c_char_p)(None).decode()
new=bind('gcry_sexp_new',[C.POINTER(p),C.c_void_p,C.c_size_t,C.c_int],C.c_uint)
find=bind('gcry_sexp_find_token',[p,C.c_char_p,C.c_size_t],p)
release=bind('gcry_sexp_release',[p],None)
gen=bind('gcry_pk_genkey',[C.POINTER(p),p],C.c_uint)
enc=bind('gcry_pk_encrypt',[C.POINTER(p),p,p],C.c_uint)
dec=bind('gcry_pk_decrypt',[C.POINTER(p),p,p],C.c_uint)
test=bind('gcry_pk_testkey',[p],C.c_uint)
nth=bind('gcry_sexp_nth_data',[p,C.c_int,C.POINTER(C.c_size_t)],p)
err=bind('gcry_strerror',[C.c_uint],C.c_char_p)
def ok(code):
 if code: raise RuntimeError(err(code).decode())
def sexp(data):
 z=p(); ok(new(C.byref(z), C.c_char_p(data),len(data),1)); return z
def atom(z, i):
 length=C.c_size_t(); ptr=nth(z,i,C.byref(length)); return C.string_at(ptr,length.value) if ptr else b''
def run(bits, key_trials, messages):
 rows=[]
 for trial in range(1,key_trials+1):
  args=sexp(f'(genkey (elg (nbits {len(str(bits))}:{bits})))'.encode())
  key=p(); start=time.perf_counter_ns(); ok(gen(C.byref(key),args)); key_ms=(time.perf_counter_ns()-start)/1e6
  release(args)
  pub=find(key,b'public-key',0); sec=find(key,b'private-key',0)
  if not pub or not sec: raise RuntimeError('key expression unavailable')
  ok(test(sec))
  for msg in range(1,messages+1):
   # Distinct harmless small MPI test values; these are not deployment messages.
   m=32768+trial*messages+msg
   payload=sexp( ('(data (flags raw) (value #%04x#))'%m).encode() )
   cipher=p(); plain=p()
   start=time.perf_counter_ns(); ok(enc(C.byref(cipher),payload,pub)); enc_ms=(time.perf_counter_ns()-start)/1e6
   start=time.perf_counter_ns(); ok(dec(C.byref(plain),cipher,sec)); dec_ms=(time.perf_counter_ns()-start)/1e6
   a=atom(plain,0); b=atom(plain,1)
   recovered=b if a==b'value' else a
   equal=int.from_bytes(recovered,'big')==m
   rows.append({'backend':'Libgcrypt','version':version,'algorithm':'ElGamal raw MPI','bits':bits,'key_trial':trial,'message_trial':msg,'key_generation_ms':round(key_ms,6),'encrypt_ms':round(enc_ms,6),'decrypt_ms':round(dec_ms,6),'roundtrip_match':int(equal),'backend_success':1,'test_key_valid':1,'run_utc':datetime.now(timezone.utc).isoformat()})
   for z in (payload,cipher,plain): release(z)
   if not equal: raise RuntimeError('roundtrip mismatch')
  for z in (pub,sec,key): release(z)
  print('completed key',trial,'of',key_trials,'at',bits,'bits',flush=True)
 return rows
if __name__=='__main__':
 ap=argparse.ArgumentParser(); ap.add_argument('--keys',type=int,default=5);ap.add_argument('--messages',type=int,default=20);ap.add_argument('--bits',type=int,nargs='+',default=[2048,3072]);ap.add_argument('--output',type=pathlib.Path,default=pathlib.Path(__file__).resolve().parents[1]/'Results'/'Native ElGamal Observations.csv')
 args=ap.parse_args(); rows=[]
 for bits in args.bits: rows.extend(run(bits,args.keys,args.messages))
 args.output.parent.mkdir(parents=True,exist_ok=True)
 with args.output.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
 print('observations',len(rows))
