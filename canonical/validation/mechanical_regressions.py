"""Independent mechanical regression cases shared by migration and ongoing validation."""
from collections import Counter
from fractions import Fraction
from math import ceil, floor
import re, unicodedata, yaml

def run(r, eq):
    ROOT=r.root
    def norm(s):return re.sub(r'\s+',' ',str(s)).strip()
    def name(s):return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKC',s.casefold()))
    def stat(typ,title):
        matches=[m for m in r.meta.values() if m['type']==typ and name(m['title'])==name(title)]
        if len(matches)!=1:raise ValueError((typ,title,len(matches)))
        return matches[0]['stats']
    # Mechanical reference evaluator: explicit expected cases in independently authored YAML.
    def test_roll(dice,minimums=(),pp=0,tn=7,grant=0,kind='action',blaze=False,automatic=False):
        if automatic:return [tn,True,0,False,0]
        faces=[x[1] for x in dice];natural=sum(faces)
        from itertools import permutations
        mins=sorted(minimums,reverse=True)[:2]+[0,0]
        score=max(sum(max(face,min(mx,m)) if face!=1 else 1 for (mx,face),m in zip(dice,p)) for p in permutations(mins[:max(len(dice),2)])) if dice else 0
        score+=pp//2
        if blaze:score=max(score,tn)
        critical=len(dice)==2 and all(mx==face for mx,face in dice)
        trigger=natural in range(3,25,3) or critical
        sp=min(10,(1 if len(dice)==1 else ceil(min(faces)/2))+grant) if trigger and kind in ('action','reaction') else 0
        return [score,score>=tn,sp,critical and score>=tn and kind in ('action','reaction'),faces.count(1) if kind in ('action','reaction') else 0]
    def injury(damage,major=15,severe=30,massive=False,hit=True):
        return 1 if not hit else 4 if massive and damage>=2*severe else 3 if damage>=severe else 2 if damage>=major else 1
    def absorb(marks,protection):
        remain=marks;out=[]
        for p in protection:
            used=min(p,remain);out.append(p-used);remain-=used
        return out+[remain]
    def emp(susceptible,person,reaction=False,repair=False):
        if not susceptible:return ['none',0,'none']
        if person:return ['none',0,'none'] if reaction else ['Impaired',2,'end of target turn']
        return ['none',0,'none'] if repair else ['Inoperative',0,'end of following round']
    def recovery(cap,marks,tier):return max(0,marks-min(marks,{'limited':1,'basic':2,'standard':ceil(cap/2),'full':cap}[tier]))
    def overflow(stress,wounds,capacity,stress_added,wounds_added):
        total=stress+stress_added
        return [min(total,capacity),wounds+wounds_added+max(0,total-capacity)]
    def pp_purchase(pp):return [[12,2*(pp-6)] if pp>6 else [2*pp],pp]
    def disadvantage(n):return [ceil(n/2),-n]
    def hypothesis(minimum,found,total):return 7 if found==total else None if found<minimum else max(9,15-2*(found-minimum))
    def step_cost(start,end,base):return sum(base*(2 if i>6 else 1) for i in range(start+1,end+1))
    def inherent(damage_steps,surcharge):return 7*(damage_steps+surcharge) if 1<=damage_steps<=3 and 0<=surcharge<=2 else None
    def salvo(total,bonuses,defense,major,severe,shields,hull):
        marks=[injury(total+b,major,severe) for b in bonuses if total>=defense] or [1]
        for m in marks:
            shields,remain=absorb(m,[shields]);hull-=remain
        return [shields,hull]
    def round_favor(n,d,benefits_hero):return ceil(Fraction(n,d)) if benefits_hero else floor(Fraction(n,d))
    def adjust_pool(dice,penalty):
        dice=list(dice)
        for _ in range(penalty):
            if not dice:break
            i=dice.index(max(dice));dice[i]-=2
            if dice[i]==0:dice.pop(i)
        return sorted(dice,reverse=True)
    def defense(agility):return min(20,6+agility)
    def stunt_distribution(die):
        c=Counter(test_roll([[die,a],[die,b]],tn=7)[2] for a in range(1,die+1) for b in range(1,die+1))
        return [c[i] for i in range(1,die//2+1)]
    def repair_ship(success,emergency=False):
        hull=2 if success else 1
        return [hull+int(emergency),2*hull+2*int(emergency)]
    def injury_choices(stress,wounds,capacity,stress_added,wounds_added,blaze=False):
        s,w=overflow(stress,wounds,capacity,stress_added,wounds_added)
        if w>=capacity and blaze:return ['Wounds','stop tracking']
        return (['Wounds'] if w>=capacity else [])+(['Stress'] if s>=capacity and stress<capacity else [])
    def interrupt(used,opposition_activated,eligible):
        return eligible and (not used or opposition_activated)
    def synthetic_recover(nonhealing,track,technical,tools,marks):
        restricted=nonhealing>=8 and track=='Wounds' or nonhealing>=12 and track=='Stress'
        if technical and not tools or restricted and not technical:return marks
        return max(0,marks-1)
    def weapon_attack(weapon,total,defense,trained,blind=False,major=15,severe=30,mitigate=False):
        s=stat('weapon',weapon);hit=total>=defense
        marks=injury(total+s['trained_damage' if trained else 'basic_damage'],major,severe,hit=hit) if hit or not blind else 0
        return [hit,max(0,marks-int(mitigate))]

    funcs={x.__name__:x for x in [test_roll,injury,absorb,emp,recovery,overflow,pp_purchase,disadvantage,hypothesis,step_cost,inherent,salvo,round_favor,adjust_pool,defense,stunt_distribution,repair_ship,injury_choices,interrupt,synthetic_recover,weapon_attack]}
    fixture=yaml.safe_load((ROOT/'validation/phase4-fixtures.yaml').read_text())
    for case in fixture['cases']:
        eq('mechanical fixtures',case['id'],funcs[case['procedure']](**case['inputs']),case['expected'])
    for record,phrases in fixture['rule_guards'].items():
        rendered=norm(r.render(record))
        for phrase in phrases:eq('rule guards',record+': '+phrase,norm(phrase) in rendered,True)
    # Pinned scene bodies are independently checked by Phase 1 (five Bestiary)
    # and Phase 3 baseline (both Foundations scenes plus all indexed records).
    for i in fixture['practice_scenes']:
        eq('practice scenes',i,i in r.index,True)
        if i in r.index:eq('practice scenes',i+' nonempty',len(r.render(i))>500,True)
