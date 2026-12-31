---
id: species.vulcan
type: species
title: Vulcan
summary: An ancient people with rich traditions of logic, self-discipline, and mental exploration.
source: Foundations §§12.4, 12.6
audience: both
glossary: false
stats:
  attributes:
    agility:
      minimum: d4
      maximum: d12
    strength:
      minimum: d6
      maximum: d12+d4
    vitality:
      minimum: d4
      maximum: d12+d2
    alertness:
      minimum: d4
      maximum: d12
    intelligence:
      minimum: d4
      maximum: d12+d2
    willpower:
      minimum: d4
      maximum: d12+d4
  included_traits:
  - name: Touch Telepathy
    rating: d4
    trait_ref: asset.touch-telepathy
  package_ap: 118
  remaining_ap_at_280: 162
  optional_rated_traits:
  - name: Mind Meld
    trait_ref: asset.mind-meld
    ratings:
    - d6
    - d8
    - d10
    - d12
  - name: Vulcan Resilience
    trait_ref: asset.vulcan-resilience
    ratings:
    - d6
    - d12
  - name: Pon Farr
    trait_ref: complication.pon-farr
    ratings:
    - d4
  additional_traits:
  - trait_ref: asset.enhanced-senses
    parameters:
      sense: hearing
  - trait_ref: asset.hardy-constitution
  - trait_ref: asset.environmental-adaptation
    parameters:
      environment: heat
  - trait_ref: complication.sensory-sensitivity
    parameters:
      sense: hearing
  - trait_ref: complication.telepathic-sensitivity
  learned_traits:
  - trait_ref: asset.nerve-pinch
  - trait_ref: asset.katric-transfer
  recommended_traits:
  - trait_ref: asset.steady-calm
  recommended_skills:
  - skill_ref: skill.discipline
    specialties:
    - Emotional Control
    - Meditation
  - skill_ref: skill.knowledge
    specialties:
    - Philosophy
related:
- rule.foundation-8-1-build-a-hero
- rule.foundation-12-2-package-design-advanced-guidance-for-creating-species
- rule.foundation-12-3-mixed-ancestry-optional-advanced-rule
- rule.foundation-10-1-acquisition-and-availability
- rule.foundation-8-2-price-every-step
- rule.foundation-12-5-shared-expressions-and-cultural-choices
- rule.recovery
- rule.foundation-12-7-granted-stunts-from-traits
- skill.discipline
- skill.knowledge
---

# Vulcan

*An ancient people whose traditions of logic, self-discipline, and the exploration of the mind have profoundly shaped the Federation.*

Vulcan is a world of red deserts, rugged mountains, and settlements shaped by an unforgiving environment. Its people have developed a remarkable understanding of the mind, a rich philosophical tradition, and a long history of scientific inquiry. Their influence extends far beyond their homeworld: Vulcans helped make contact between Earth and the wider galaxy possible, and their descendants, diplomats, explorers, and scholars have helped shape the Federation.

To understand Vulcans, it helps to understand what logic means to them. Vulcans experience emotions, and sometimes intensely. The discipline for which many are known is a practice learned over a lifetime. Their relationships with it are as personal as anyone else's relationship with their beliefs and upbringing.

## Species profile {#profile}

**Package cost:** {{value:species.vulcan::/stats/package_ap}} AP. **Remaining from 280 AP:** {{value:species.vulcan::/stats/remaining_ap_at_280}} AP.

{{value:species.vulcan::/stats/attributes::species-attribute-table}}

Your package includes the minimum attribute ratings and Touch Telepathy d4. Pay only the difference when advancing included ratings. Other traits and learned abilities are optional. Vulcan strength, hearing, heat tolerance, and the possession of a katra are part of ordinary physiology; they do not independently provide extra mechanical benefits or trained techniques. <!-- owned:b-327eba9fdf7768 -->

### Included trait {#included}

{{value:species.vulcan::/stats/included_traits::species-trait-table}}

### Optional species expressions {#optional-expressions}

{{value:species.vulcan::/stats/optional_rated_traits::species-trait-table}}

### Other physiological options {#physiological-options}

{{value:species.vulcan::/stats/additional_traits::species-trait-table}}

### Learned abilities {#learned-abilities}

{{value:species.vulcan::/stats/learned_traits::species-trait-table}}

### Cultural and personal choices {#culture-choices}

{{value:species.vulcan::/stats/recommended_traits::species-trait-table}}

{{value:species.vulcan::/stats/recommended_skills::species-skill-recommendations}} No cultural Skill, Specialty, Asset, or Complication is mandatory solely because you are Vulcan.

**Mixed ancestry:** If using the optional [mixed ancestry rules](ref:rule.foundation-12-3-mixed-ancestry-optional-advanced-rule), inheriting Touch Telepathy d4 allows the full Mind Meld progression with normal training. Follow the shared rules for physiology, package cost, and favored ancestry.

## A body adapted to Vulcan

Vulcans are recognizable by their pointed ears and upswept eyebrows. Their copper-based blood is green, and their physiology is suited to the heat of their homeworld. They are generally stronger than humans and have keen hearing. Their long lives can give them a very different sense of time: a scientific investigation, an old friendship, or a disagreement within a family might span generations by human standards.

Vulcan physiology also includes an unusual capacity for telepathy. Through physical contact, a Vulcan can experience impressions of another person's emotional state. Mind melds take this ability further, opening a way for trained practitioners to communicate directly with another mind. At their most extraordinary, trained practitioners may access memories, attempt mental restoration, or raise questions about where one person's identity ends and another's begins. A mind meld is an intimate encounter, and its significance depends as much on the people involved as on the technique itself.

Vulcans are also subject to *pon farr*, a recurring reproductive cycle associated with intense physical and emotional distress. It is traditionally considered a deeply private matter, and experiences and responses to it vary. Meditation, ritual, intimate relationships, and medical care all figure in different stories about how individuals confront the cycle.

## A civilization built on a choice

Vulcan's past was marked by bitter conflict and devastating wars. The philosopher Surak taught that reason and mastery of emotion offered an alternative to violence. His teachings became a foundation of Vulcan civilization in the period known as the Time of Awakening.

The realization of that ideal has never been simple. Vulcans can disagree about the evidence, the principles behind a decision, or what obligations they have toward others. In the twenty-second century, the followers of Surak known as the Syrrannites challenged the interpretations enforced by Vulcan's leadership. The rediscovery of the Kir'Shara, which contained Surak's original teachings, led to major reforms. Their history is a useful reminder that an institution can claim to embody logic and still be mistaken.

One of Vulcan's best-known ideals is Infinite Diversity in Infinite Combinations (IDIC). It offers a particularly interesting way to think about cooperation: different experiences and perspectives can reveal things that no single person would discover alone. The ideal is easy to admire and sometimes difficult to live up to.

## Life, mind, and spirit

Meditation, study, and contemplation have important places in many Vulcan traditions. Institutions such as the Vulcan Science Academy have a long-standing reputation for research and education. Vulcan society is also home to families, artists, religious traditions, and communities with their own ways of interpreting the past. Science and spiritual belief can coexist.

The *katra* is regarded as the essence of a person's mind or spirit. Vulcan traditions teach that it can survive bodily death through extraordinary means, and Star Trek depicts remarkable instances of katras being transferred and preserved. Vulcans themselves disagree about the nature and permanence of the katra. Even among accomplished practitioners, preserving or restoring one is a very different undertaking from an ordinary mind meld.

Vulcan customs around family and partnership can be especially meaningful. Childhood betrothals and ceremonial bonds appear in several stories, but those traditions do not mean every family or relationship follows the same path. Personal affection, respect, duty, and disagreements can have a quiet but profound place in a Vulcan's life.

## A place among the stars

In 2063, a Vulcan ship made first contact with humanity following Zefram Cochrane's first warp flight. The relationship between the two peoples evolved from cautious guidance and occasional frustration into a partnership. Vulcan became one of the founding members of the United Federation of Planets, alongside Earth, Andoria, and Tellar.

An older relationship is considerably more complicated. Romulans descend from ancient Vulcans who departed their ancestral world, apparently during the era of Surak's reforms. The two peoples developed distinct societies, and the history and exact timing of their separation remain uncertain. Although their governments have often been at odds, movements for reconciliation and reunification have sought to reconnect them.

*Era note:* In the far future depicted in *Star Trek: Discovery*, Vulcan and Romulan communities share their ancestral world under the name Ni'Var. Campaigns set earlier in the timeline should not assume that reunification has already happened.

## Playing a Vulcan

Think about how your character came to their own philosophy. A Vulcan raised in a traditional household on Vulcan may have spent years studying, meditating, and learning to regulate emotion. A Vulcan raised elsewhere might approach those practices quite differently, or have an entirely different set of beliefs. None of those paths determines their profession, sense of humor, loyalties, or friendships.

Logic provides a wonderful roleplaying tool. Your character may be the first to ask what the crew actually knows about an artifact, distinguish a witness's conclusions from their observations, or look for evidence that contradicts a promising hypothesis. They can also disagree with someone they respect without turning the disagreement into a rivalry. They might be very affectionate in private, find meaning in music or craftsmanship, or recognize a useful intuition long before they can explain it.

Think of restraint as a matter of expression. Your character's devotion to a friend might show in the time they spend helping them, the effort they make to understand them, or the precision with which they remember what matters to them. A Vulcan can be warm, stubborn, curious, reckless, funny, conservative, unconventional, or anything in between. The important question is what this particular person values.
