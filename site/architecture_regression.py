"""Approved website architecture and rules-alignment regressions."""
import argparse
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'design-system/components'))
from adapter import Export
from architecture import load
p=argparse.ArgumentParser();p.add_argument('--export',required=True);a=p.parse_args()
e=Export(a.export);m,review=load(e)
assert len(m['parts'])==6
steps=m['parts'][1]['chapters'][0]['sections']
assert [x['id'] for x in steps]==['expectations','concept','species','attributes','traits','skills','career','finishing','development']
gm=[x['id'] for x in m['parts'][-1]['chapters']]
assert gm.index('running-artifacts')==gm.index('adventures')+1
_,body=e.read('rule.foundation-8-1-build-a-hero')
assert body.index('Establish expectations')<body.index('Imagine your PC')<body.index('Select a [species]')<body.index('Raise attributes')<body.index('Choose assets and complications')<body.index('Choose skills and specialties')
assert '280 Advancement Points' in body and 'same balance and purchase prices' in body
_,skills=e.read('rule.foundation-9-1-training-and-scope')
assert 'recommendations, not requirements' in skills and 'retain their specific prerequisites' in skills
_,prices=e.read('rule.foundation-8-2-price-every-step')
assert 'at character creation and during play' in prices
assert len(e.records)==761 and len(e.navigation['field_guide']['sections'])==10 and len(e.navigation['glossary'])==215
print('Architecture mapping, guided sequence, artifact placement, AP and division recommendation regressions passed.')
