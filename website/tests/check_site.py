from pathlib import Path
p=Path('website/_build')
for route in ['index.html','registry/index.html','records/index.html']:
 assert (p/route).is_file(), route
assert 'unknown' in (p/'registry/index.html').read_text()
assert 'arb' in (p/'index.html').read_text()
print('Site routes and registry verified')
