"""Build matlas metadata pages; staging and Zensical deployment transferred from automata-theory."""
import csv
import json
from pathlib import Path
import shutil
import subprocess
import re

SITE = Path(__file__).resolve().parent
ROOT = SITE.parent
STAGE = SITE / '_stage'
DOCS = STAGE / 'docs'
KINDS = {'new result', 'formalisation of an existing result', 'refutation', 'literature identification', 'other'}

def safe(value):
    return str(value).replace('|', '&#124;').replace('\n', ' ').replace('<', '&lt;').replace('>', '&gt;')

def main():
    rows = list(csv.DictReader((ROOT/'sources/registry.tsv').open(), delimiter='\t'))
    assert len({r['id'] for r in rows}) == len(rows)
    for row in rows:
        assert row['interpretation'] and row['licence'] and row['availability']
        assert row['revision'] == 'unknown' or re.fullmatch(r'[a-f0-9]{40}|[a-f0-9]{64}', row['revision'])
    records=[]
    for p in sorted((ROOT/'library/records').glob('*.json')):
        record=json.loads(p.read_text())
        assert set(['id','kind','statement','field','dates','locators','status_claims','identities','interpretation']) <= record.keys(), p
        for key in ['kind','statement','field','dates']:
            assert isinstance(record[key],dict) and {'value','interpretation'} <= record[key].keys(), (p,key)
        assert record['kind']['value'] in KINDS
        assert record['locators'] and record['status_claims']
        for key in ['locators','status_claims','identities']:
            assert all('interpretation' in v for v in record[key]), (p,key)
        records.append(record)
    assert len({r['id'] for r in records}) == len(records)
    if STAGE.exists(): shutil.rmtree(STAGE)
    DOCS.mkdir(parents=True)
    shutil.copytree(SITE/'docs/assets', DOCS/'assets')
    (DOCS/'index.md').write_text('# arb⠶mat\n\nAn atlas of AI-produced mathematical developments, recording what catalogues claim. Sources remain with their publishers.\n\n[Browse the registry](registry.md) · [Development records](records.md)\n\nUnknown means unverified. A formalisation link is not an independent referee verdict. Refutation claims retain their attribution and caveats.\n\nPublication '+(SITE/'publish.txt').read_text().strip()+'\n')
    columns=list(rows[0])
    text='# Catalogue registry\n\nThis finite registry includes commissioned leads awaiting verification. Counts are local to pinned snapshots, never completeness denominators.\n\n'
    text+='| '+' | '.join(columns)+' |\n|'+'|'.join(['---']*len(columns))+'|\n'
    for row in rows:text+='| '+' | '.join(safe(row[c]) for c in columns)+' |\n'
    (DOCS/'registry.md').write_text(text)
    text='# Development records\n\nStatements are summaries in our own words. Every status remains an attributed claim.\n\n'
    for record in records:
        text+='## '+safe(record['id'])+'\n\n'
        for key,value in record.items():
            text+='**'+key.replace('_',' ')+'**\n\n'
            if isinstance(value,dict):text+=safe(value['value'])+' — '+safe(value['interpretation'])+'\n\n'
            elif isinstance(value,list):
                for item in value:text+='- '+safe(json.dumps(item,ensure_ascii=False))+'\n'
                text+='\n'
            else:text+=safe(value)+'\n\n'
    if not records:text+='First metadata records are pending.\n'
    (DOCS/'records.md').write_text(text)
    (STAGE/'zensical.toml').write_text((ROOT/'zensical.toml').read_text())
    subprocess.run(['zensical','build','-f',str(STAGE/'zensical.toml'),'--clean','--strict'],cwd=ROOT,check=True)
    output=SITE/'_build'
    if output.exists():shutil.rmtree(output)
    (STAGE/'public').rename(output)
    print(f'Published {len(rows)} registry rows and {len(records)} records')

if __name__=='__main__':main()
