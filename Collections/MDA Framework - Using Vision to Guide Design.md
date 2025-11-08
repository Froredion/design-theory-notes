## MDA Framework: Using Vision to Guide Design

Core thesis: Borrowing mechanics from other games is fine—but only if you understand why they work in their original context and how they affect player behavior and feelings in yours. The MDA framework (Mechanics, Dynamics, Aesthetics) is a practical tool to predict those effects and align every design choice with your game's intended experience.

---

## Case Study: Alien: Isolation — Why Checkpoint Saves Failed
- Early design used automatic, invisible checkpoints because it was simple and common.
- Problem: Players knew death only cost a few minutes, so they moved carelessly—undermining horror.
- Resulting behavior: Players would beeline toward the next checkpoint, die, and respawn safely (a degenerate strategy).
- Fix: Manual save stations with activation delay (and risk of the alien attacking mid-save).
- Outcome (Gary Napper, Design Director):
  - “Saving became tense. Looking for a save became tense.”
  - The mechanic now supported the game’s core aesthetics: terror, tension, isolation.

---

## The MDA Framework (2004)
Three linked layers that describe how game code becomes player emotion:
- Mechanics (code, rules, systems, inputs, stats)
  - Example: “Max ammo = very high” vs “Max ammo = very low.”
- Dynamics (behavior emerging from mechanics)
  - Includes how players act/react and system-level consequences/emergence.
- Aesthetics (emotional responses)
  - Not graphics; the felt experience (e.g., powerful, tense, sneaky).

Causal chain:
```
Mechanics (code) → Dynamics (player/system behavior) → Aesthetics (feelings)
```

Designers can’t directly change feelings, but they can change code (mechanics), which predictably shifts behavior and emotion.

---

## Illustrative Examples

### Ammo Tuning
- High ammo → reckless, aggressive play → feelings of power and dominance.
- Low ammo → cautious, deliberate play; resource scavenging → fear, vulnerability, tension.

### Zelda: Breath of the Wild — Weapon Durability
- Mechanics: Weapons break.
- Dynamics: Players sneak more, ambush creatively, rotate weapons, keep searching for gear; dramatic mid-fight breaks.
- Aesthetics: Underpowered yet crafty; sense of a decaying world; exploratory mindset.

---

## Borrowing Mechanics Responsibly
- It’s fine to remix mechanics, but first answer:
  1. How does this mechanic change player behavior (dynamics)?
  2. How will that behavior feel (aesthetics)?
- Example: Flower (Jenova Chen)
  - Initially included level-ups, spells, resource management, and time limits (borrowed from other games).
  - Removed because they clashed with the intended feelings: relaxation, calm, peace.
  - Insight: “Fun” is not always aligned with the emotion you want to deliver.

---

## Vision: Your North Star
A clear vision makes it easier to accept/reject mechanics:
- Types of vision:
  - Single phrase: Subnautica — “Thrill of the unknown.”
  - Design banner: Resident Evil Village — “Struggle to survive.”
    - Used as a lodestar to rebalance “messy combat” despite playtester complaints.
  - Fantasy/identity: “Feel like Batman,” “be an assassin,” “lead a nation.”
  - Specific experience: FTL — “Recreate the atmosphere of commanding a starship.”
- Use the vision to ensure chosen mechanics create aligned emotions (fear, dread, isolation for horror; empowerment for hero fantasies, etc.).

---

## Non-Mechanical Levers Also Shape Aesthetics
- Visuals, music, animation, narrative, color, camera framing—these create feelings too (without the dynamics layer).
- Example: Dead Space (Jason Graves)
  - EA asked for a predictable sci-fi (electronic/drums) score.
  - Playtests found it felt heroic, not scary.
  - Music direction changed to reinforce horror.

---

## Cohesive Design in Practice: DOOM (2016)
- Vision: “Push-forward combat.”
- Mechanics: Fast movement, glory kill health pickups, demons that retreat.
- Aesthetics: Predatory momentum, relentless aggression.
- Reinforced by non-mechanical elements: heavy metal soundtrack, brutal animations, Doom Slayer’s visual identity.

---

## Practical Complexities and Caveats
- Many mechanics, many interactions:
  - A single character can be defined by dozens of stats (see “Platformer Toolkit”): small changes can radically shift feel.
- Conflicting mechanics:
  - The Callisto Protocol: low ammo (fear) vs. one-button stealth insta-kills (power fantasy) → mixed/confused emotions.
- You don’t fully know until you test:
  - Players may misunderstand, ignore, or exploit mechanics.
  - Emergence can help (Rocket League flying cars fit the fantasy) or hurt (Alien: Isolation checkpoint rushing).
- Emotional pacing over time:
  - If your narrative moves from naïveté to mastery, mechanics should evolve to reflect that arc.
- Subjectivity and skill differences:
  - Scoring can motivate one player and repel another.
  - Time pressure thrills some, stresses others.
  - Hi-Fi Rush aims to make you feel like a rock star; players without musical skill may feel clumsy instead.
  - See guidance on delivering a consistent fantasy across varied player abilities.

---

## Alien: Isolation—Revisited (Outcome)
- Swapping checkpoints for risky, manual saves transformed dynamics and aesthetics:
  - Players moved cautiously, valued progress, and felt genuine dread around saving.
  - The save mechanic itself became a source of tension, directly supporting horror.

---

## Actionable Checklist: Using MDA to Vet Mechanics
1. Define the vision:
   - What specific emotions/experiences must the player have?
2. Map candidate mechanics with MDA:
   - Mechanic → expected player/system behaviors → target feelings.
3. Check for alignment and conflicts:
   - Remove or retune mechanics that produce clashing emotions.
4. Align non-mechanical elements:
   - Ensure art, audio, narrative, and UI “sing the same notes.”
5. Playtest early and often:
   - Observe real behaviors, find emergent play, identify degeneracies.
6. Iterate:
   - Tune variables, rework systems, or redesign features to maintain emotional coherence.
7. Support different skill levels:
   - Consider accessibility, optional assists, and adaptive systems to preserve the fantasy.

---

## Key Quotes and Principles
- Gary Napper (Alien: Isolation): Manual saves made “saving tense,” reinforcing terror and isolation.
- Jenova Chen (Flower): “Fun” isn’t always the right goal; all elements must support the intended emotion.
- Jason Graves (Dead Space): Music made players feel heroic; to be scary, the score had to change.
- DOOM (2016): “Push-forward combat” guided mechanics and aesthetics for total cohesion.
- Yacht Club Games (Shovel Knight): “It depends on the game you are trying to create, the emotions you’re trying to evoke, and the experience you want your players to have.”

---

## Summary in One Line
Use MDA to ensure every mechanic (and every non-mechanical element) reliably produces player behaviors and feelings that serve your game’s vision—and cut anything that doesn’t.