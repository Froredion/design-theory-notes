## Designing Fun Combat: Goals, Intentions, Constraints, and Urgency

### Core Idea
Fun combat emerges when players can pursue multiple valid intentions toward a goal, with the viability of those intentions dynamically shaped by constraints (goal, environment, opponent) and, in some games, urgency. This design rewards experience without bloating systems with unused mechanics.

---

## Player Action Framework (Mike Birkhead)
- **Step 1: Goal** — What the player wants to achieve.
- **Step 2: Intention** — The plan for achieving that goal.
- **Step 3: Action Sequence** — The concrete actions to enact the intention.

Example:
- Goal: Kill an opponent.
- Intention: Use a sword.
- Action sequence: Draw sword → approach → attack repeatedly.

If combat always follows the same goal–intention–action pattern, it becomes repetitive. Depth comes from enabling multiple valid intentions and making their viability depend on context.

---

## Depth vs. Bloat
- **Depth**: Provide several viable intentions for the same goal; players choose based on context.
- **Bloat**: Adding mechanics without meaningful situational value (i.e., options that rarely alter outcomes).
- **Solution**: Use constraints to shift which intentions are likely to succeed.

---

## Constraint Types
Constraints strategically limit viable intentions in a given situation:

1. **Goal Constraints**
   - The specific objective (e.g., survive, burst, control space) changes which intentions are optimal.

2. **Environmental Constraints**
   - Map layout, line of sight (LoS), elevation, obstacles, cover, and distance influence action feasibility and risk.

3. **Opponent Constraints**
   - Enemy class, tools, counters, movement, and tempo can invalidate or favor certain intentions (e.g., dispels vs. damage-over-time).

4. **Urgency (Temporal Constraint)**
   - Time-critical windows and speed requirements alter priorities (when acting fast matters more than perfect positioning).

---

## Examples

### World of Warcraft — Warlock
- High-level intentions:
  - **Damage-over-time (DoT)/kiting** using instant-cast spells.
  - **Direct burst damage** with heavy-hitting casts.

- Versus Warrior (Opponent + Environment constraints):
  - Optimal intention: DoT while maintaining distance; kite to avoid melee.
  - If on a ledge (environmental advantage), freely cast direct damage—warrior can’t close distance.

- Versus Mage (Opponent + Environment constraints):
  - DoTs are weaker due to dispels; intention shifts to direct burst damage.
  - In obstacle-dense terrain, Warlock’s instant casts enable pop-out actions; Mage’s slow casts are hindered by LoS.

Insight: The opponent’s toolkit and the environment reshape intention viability, even with the same player class.

---

### Rocket League — Goal, Environment, and Urgency
- Overall goal is simple: score more goals than the opponent.
- The immediate goal and intention change constantly based on:
  - Teammate proximity and positioning.
  - Opponent positioning.
  - Your position relative to the ball.

- Urgency is central:
  - Many situations are time-sensitive (e.g., converting a pass).
  - Decisions depend on ball speed/direction and available boost.
  - Some goals are less urgent (e.g., rotating to defense while collecting boost).

Insight: Depth is created not by many opponent types/abilities, but by dynamic goals, environment, and urgency.

---

### Shooters — Environmental Constraints
- If an opponent is likely around a corner: throw a flashbang before peeking.
- If a sniper is present: avoid open areas; use cover and alternative routes.

Insight: Environment shapes risk and intention selection (utility use, pathing, timing).

---

## Skill Expression and Accessibility
- **Strength**: Systems that leverage constraints reward experienced players’ ability to read context and choose effective intentions.
- **Weakness**: Steep learning curve for new players who lack knowledge of classes, abilities, counters, and map dynamics.
- **Examples**:
  - Dota/LoL: High complexity can be frustrating for novices but highly rewarding for veterans.
  - Some newer games (e.g., Rocket League) focus on goal/environment/urgency over large ability sets to create approachable yet deep combat.

---

## Design Guidelines

### Provide Multiple Valid Intentions
- Ensure at least two to three viable approaches per common goal (e.g., burst, attrition, control, utility).
- Avoid “trap” options that are rarely competitive.

### Shape Viability with Constraints
- Design opponents, goals, and environments that make different intentions best in different contexts.
- Encourage players to read the situation rather than memorize a single optimal strategy.

### Leverage Environment and Urgency
- Use LoS, elevation, choke points, and cover to vary intention viability.
- Introduce time-sensitive windows to demand quick evaluation and execution.

### Support Onboarding
- Teach how constraints affect intentions (tutorials, tooltips, telegraphs, practice modes).
- Provide readable feedback so players understand why a choice worked or failed.

### Prevent Bloat
- For every mechanic, identify where it’s optimal and how constraints surface its value.
- Retire or rework mechanics that rarely change player decisions.

---

## Practical Tools

### Decision Loop (pseudo)
```
while (in_combat):
  goal = assess_objective()
  context = scan(goal, environment, opponents, urgency)
  intentions = shortlist_viable_options(context)
  choice = select_intention(intentions, risk/skill/tempo)
  actions = generate_sequence(choice)
  execute(actions)
  observe_outcome_and_update_model()
```

### Combat Design Checklist
- Goals
  - Are there multiple intentions to achieve each goal?
  - Do goals shift mid-encounter (e.g., from attack to survive/escape)?
- Constraints
  - Environment: What features (LoS, elevation, obstacles) change intention viability?
  - Opponents: Which abilities/counters force intention switches?
  - Urgency: Where do time-critical moments occur, and how are they signaled?
- Mechanics
  - Does each mechanic shine under identifiable constraints?
  - Can players perceive why an intention is better “now”?
- Skill and Onboarding
  - Are there clear cues and feedback for intention selection?
  - Can new players learn the constraint-intention mapping progressively?

---

## Key Takeaways
- Use the Goal → Intention → Action framework to analyze and design combat.
- Create depth by offering multiple valid intentions, then let constraints determine which is best in the moment.
- Balance complexity and accessibility: reward expertise without overwhelming newcomers.
- Favor meaningful mechanics over sheer quantity; avoid bloat by ensuring context-driven viability.
- Leverage environment and urgency to generate dynamic, interesting decision-making.

---

## Meta and Feedback
- The content focuses on design rather than technical implementation.
- The creator invites feedback on the format and suggestions for improvement, and welcomes comments and ideas on making combat fun.