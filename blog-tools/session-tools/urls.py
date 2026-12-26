"""urls.py <batch>: γράφει batches/<b>/urls.json από τις ζωντανές αναρτήσεις του new-content.json"""
import json,sys;sys.path.insert(0,'.')
import bl
from concurrent.futures import ThreadPoolExecutor as T
b=sys.argv[1];N=json.load(open(f'batches/{b}/new-content.json'));o=open(f'batches/{b}/ids.txt').read().split()
with T(6) as t: D=list(t.map(bl.get,[i for i in o if i in N]))
json.dump([d['url'] for d in D],open(f'batches/{b}/urls.json','w'));print(len(D))
