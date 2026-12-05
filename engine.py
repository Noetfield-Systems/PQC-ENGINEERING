"""Bounded specialist reference instrument. Local explicit inputs only."""
import json
import sys
from pathlib import Path

def analyze(data):
    assets=data["assets"]
    expected=data["expected_count"]
    if type(expected) is not int or expected<1 or not isinstance(assets,list):
        raise ValueError("positive inventory population required")
    classical={"signature":{"RSA","ECDSA","ED25519","SCHNORR"},"key_establishment":{"RSA","ECDH","X25519"}}
    pqc={"signature":{"ML-DSA-44","ML-DSA-65","ML-DSA-87"},"key_establishment":{"ML-KEM-512","ML-KEM-768","ML-KEM-1024"}}
    seen=set(); rows=[]
    for a in assets:
        if any(not isinstance(a[k],str) or not a[k].strip() for k in ("id","purpose","algorithm","evidence")):
            raise ValueError("evidence and asset required")
        purpose=a["purpose"]; alg=a["algorithm"].upper()
        key=(a["id"],purpose,alg)
        if key in seen: raise ValueError("duplicate cryptographic use")
        seen.add(key)
        status="migration_candidate" if alg in classical.get(purpose,set()) else "standard_candidate" if alg in pqc.get(purpose,set()) else "manual_review"
        rows.append(dict(a,status=status))
    return {"findings":rows,"count_matches":len(rows)==expected,"coverage_independently_verified":False,"certification":False}

if __name__ == "__main__":
    if len(sys.argv)!=2: raise SystemExit("usage: python engine.py input.json")
    result=analyze(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")))
    print(json.dumps(result,indent=2,sort_keys=True))
