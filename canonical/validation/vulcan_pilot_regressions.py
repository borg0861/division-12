"""Targeted fixtures for the owner-approved Vulcan pilot, separate from frozen migration checks."""
def run_vulcan(r,eq):
    def expect(label,actual,expected):eq('Vulcan pilot regressions',label,actual,expected)
    def stats(i):return r.meta[i]['stats']
    def text(i):return r.render(i)
    v=stats('species.vulcan')
    expect('all six unchanged Attribute ranges',v['attributes'],{
        'agility':{'minimum':'d4','maximum':'d12'},'strength':{'minimum':'d6','maximum':'d12+d4'},
        'vitality':{'minimum':'d4','maximum':'d12+d2'},'alertness':{'minimum':'d4','maximum':'d12'},
        'intelligence':{'minimum':'d4','maximum':'d12+d2'},'willpower':{'minimum':'d4','maximum':'d12+d4'}})
    expect('package and remaining AP', [v['package_ap'],v['remaining_ap_at_280']], [118,162])
    expect('package cost from 13 minimum attribute steps plus Touch Telepathy d4',sum(int(x['minimum'][1:])//2*8 for x in v['attributes'].values())+14,118)
    expect('included touch trait',v['included_traits'],[{'name':'Touch Telepathy','rating':'d4','trait_ref':'asset.touch-telepathy'}])
    expect('optional rated choices',[(a['trait_ref'],a['ratings']) for a in v['optional_rated_traits']],[('asset.mind-meld',['d6','d8','d10','d12']),('asset.vulcan-resilience',['d6','d12']),('complication.pon-farr',['d4'])])
    expect('Mind Meld advancement',stats('asset.mind-meld')['advances_from'],{'trait_ref':'asset.touch-telepathy','minimum_rating':'d4','cost':'difference','replaces':True})
    expect('Mind Meld step costs from included d4',[7*((n-4)//2) for n in stats('asset.mind-meld')['rating_progression']['values']],[7,14,21,28])
    expect('physical contact required',stats('asset.mind-meld')['requirements']['physical_contact'],True)
    expect('Pon Farr fixed d4',stats('complication.pon-farr')['rating_progression'],{'mode':'discrete','values':[4]})
    expect('Pon Farr refund 7 AP per step',int(stats('complication.pon-farr')['ratings'][1:])//2*7,14)
    expect('enhanced hearing uses shared Asset',v['additional_traits'][0],{'trait_ref':'asset.enhanced-senses','parameters':{'sense':'hearing'}})
    expect('Vulcan heat uses shared Asset',v['additional_traits'][2],{'trait_ref':'asset.environmental-adaptation','parameters':{'environment':'heat'}})
    expect('auditory sensitivity uses shared Complication',v['additional_traits'][3],{'trait_ref':'complication.sensory-sensitivity','parameters':{'sense':'hearing'}})
    expect('Katric Transfer requirements',stats('asset.katric-transfer')['requirements'],{'trait_ref':'asset.mind-meld','minimum_rating':'d8','training':True,'gm_approval':True})
    expect('Nerve Pinch grant',stats('asset.nerve-pinch')['granted_stunts'],[{'stunt':'stunt.nerve-pinch','minimum_rating':'d6'}])
    expect('Nerve Pinch SP cost',stats('stunt.nerve-pinch')['sp'],'4')
    expect('Nerve Pinch effect',stats('stunt.nerve-pinch')['effect'],'Unarmed hit against a susceptible target. Inflict Incapacitated through the end of the target’s turn.')
    expect('Nerve Pinch critical',stats('stunt.nerve-pinch')['critical'],'Replace the duration with Save Ends, Vitality, Tenacity 3.')
    guards={
      'asset.touch-telepathy':['Physical contact is required','At d4, you can sense emotions, distress, and mental impressions','Romulan Latent Telepathy d4 uses the same touch-based expression'],
      'asset.mind-meld':['requires physical contact at every rating','| d6 | Willingly exchange thoughts. |','| d8 | Access memories or unresponsive minds','| d10 | Navigate mental barriers or suppressed memories. |','| d12 | Attempt exceptional mental restoration or transfer complex impressions. |','the trained rating replaces the inherited rating'],
      'asset.vulcan-resilience':['Once per session during a breather','replaces the breather’s ordinary Limited recovery','| d6 | Receive Standard Wound recovery. |','| d12 | Receive Full Wound recovery instead. |'],
      'complication.pon-farr':['14 AP when you take the Trait','Either the GM or the player may invoke pon farr','must satisfy all requirements','mandatory side quest','suffer the narrative consequences'],
      'asset.environmental-adaptation':['ignore the first applicable Deprivation consequence while still filling that segment','resets after returning to a normal environment'],
      'complication.telepathic-sensitivity':['Impaired 1 at d4 or Impaired 2 at d8','If that reaction fails, roll the Trait die and suffer Stress equal to its result','Leave or isolate yourself to clear the condition'],
      'complication.sensory-sensitivity':['Apply Disadvantage to relevant reactions','Excessive stimuli can cause Impaired or suppress the affected sense'],
      'asset.katric-transfer':['willing individual’s katra','suitable recipient or receptacle','no automatic access to its owner’s Attributes, Skills, or Traits','Restoration requires a suitable body and extraordinary circumstances'],
      'rule.foundation-12-5-shared-expressions-and-cultural-choices':['physical contact is still required','resets after returning to a normal environment','suffer Stress equal to its result'],
    }
    for i,phrases in guards.items():
        for phrase in phrases:expect(i+' '+phrase,phrase in text(i),True)
    expect('Emotional Repression absent from current rendered rules',any('Emotional Repression' in text(i) for i in r.index),False)
    vtext=text('species.vulcan')
    expect('mechanics before detailed description',vtext.index('## Species profile')<vtext.index('## A body adapted to Vulcan'),True)
    expect('no governing rules heading on Vulcan profile','## Governing rules' in vtext,False)
    expect('no duplicate separate Touch Telepathy grants','## Species profile' in vtext and len(r.resolve_species_associations('species.vulcan')['included_traits'])==1,True)
