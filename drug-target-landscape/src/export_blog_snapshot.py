"""Build portfolio dashboard aggregates from the blog's FDA-updated payload."""
import argparse
import json
from collections import defaultdict
from pathlib import Path


def export(source, out):
    data=json.loads(source.read_text(encoding='utf8'))
    drugs={d['id']:d for d in data['drugs']}; targets={t['id']:t for t in data['targets']}
    groups=defaultdict(set); selected=[]
    for link in data['links']:
        if link['clinical']:
            groups[link['t']].add(link['d']);selected.append(link)
    ranking=[]
    for tid,ids in groups.items():
        t=targets[tid]
        ranking.append({'target_id':tid,'target_name':t['name'],'gene_symbol':t.get('gene',''),
          'target_category':t['category'],'linked_drugs':len(ids),
          'reported_approved':sum(bool(drugs[did]['approved']) for did in ids)})
    ranking.sort(key=lambda r:(-r['linked_drugs'],r['gene_symbol'] or r['target_name'],r['target_id']))
    manifest={'scope':'clinical','database_sha256':data['meta']['database_sha256'],
      'target_count':len(groups),'drug_count':len({x['d'] for x in selected}),'relationship_count':len(selected),
      'fda_2026_overlay':data['meta']['fda_2026_overlay'],
      'limits':['Source-reported approval may be non-US and is a drug-level claim.',
                'FDA 2026 identity matches do not verify which target mediates the approved use.',
                'The source coverage is incomplete; do not infer failure or clinical success rates.']}
    result={'manifest':manifest,'targets':ranking[:50]}
    out.write_text('window.LANDSCAPE_DATA = '+json.dumps(result,ensure_ascii=True,indent=2)+';\n',encoding='utf8')
    print(json.dumps(manifest,indent=2))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--payload',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    a=p.parse_args();export(a.payload,a.out)
