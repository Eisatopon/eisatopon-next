import json as _j
SKIP={0: 'Διπλότυπο της 7674021849326218271 (th1 #45, θεώρημα της Noether· το βίντεο μεταφέρθηκε εκεί)', 10: 'Διπλότυπο της 625163452085775721 (θεώρημα του Πτολεμαίου)', 14: 'Διπλότυπο των 5899657383375616467 και 7780851832199317139 (th1 #17, #28, τριχωτή σφαίρα)'}
DRAFT={}
EXTDEL={'6702775379657343345': 'Διπλότυπο της th2 #28 (πυθαγόρειες τριάδες)'}
_K=(2,28)
IMGFIX={k:f'fix_th2_{k}.jpg' for k in _K}
_A=_j.load(open('/home/user/eisatopon-next/blog-tools/batches/th2/build/alts.json'));ALT={k:_A[str(k)] for k in _K}
NEWT={}
OVR={}
