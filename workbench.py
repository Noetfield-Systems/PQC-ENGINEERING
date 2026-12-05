"""Evidence analysis, not a production service."""
import json,sys
from pathlib import Path
def evaluate(d):
    """Compare independently labeled and detected cryptographic uses."""
    def normalize(rows):
        out=set()
        for r in rows:
            key=tuple(r[k].strip() for k in ("path","purpose","algorithm"))
            if not all(key) or key in out: raise ValueError("empty or duplicate use")
            out.add((key[0],key[1],key[2].upper()))
        if len(out)!=len(rows): raise ValueError("duplicate normalized use")
        return out
    truth=normalize(d["expected"]); actual=normalize(d["detected"])
    tp=len(truth&actual); fp=len(actual-truth); fn=len(truth-actual)
    return {"tp":tp,"fp":fp,"fn":fn,"precision":tp/(tp+fp) if tp+fp else None,"recall":tp/(tp+fn) if tp+fn else None,"missed":[list(x) for x in sorted(truth-actual)],"unexpected":[list(x) for x in sorted(actual-truth)],"scope":"caller-labeled corpus, not discovery or certification"}

if __name__=="__main__":
    print(json.dumps(evaluate(json.loads(Path(sys.argv[1]).read_text())),indent=2,sort_keys=True))
