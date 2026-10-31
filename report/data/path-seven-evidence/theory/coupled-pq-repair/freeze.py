from pathlib import Path
import hashlib,json
O=Path(__file__).resolve().parent
files={str(p.relative_to(O)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(O.rglob('*')) if p.is_file() and 'reviews' not in p.relative_to(O).parts[:1] and p.name not in {'payload-manifest.json','seal.json'} and '__pycache__' not in p.parts}
m={'topic':'BT05','scope':'entire authored exposition/checkers/source/cost packet; review receipts and seal are noncircular outer attestations','files':files}
p=O/'payload-manifest.json';p.write_text(json.dumps(m,indent=2,sort_keys=True)+'\n');print(hashlib.sha256(p.read_bytes()).hexdigest(),len(files))
