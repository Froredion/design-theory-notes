## MIT: Meaningful Decisions, Visibility, Mapping, Affordances

### Course Scope Notes

We'll be playing several student-designed games from last year (mostly 4-week final projects). These show the class's scope but aren't templates we must copy.

Not constrained to "board-like" games:
- Pure card games and live-action games are welcome
- Strong caution: avoid live digital components (e.g., writing code) in early projects. A simple phone timer is fine; custom software increases scope and runtime failure risk

---

## Core Principle: Player Primacy

The most important person in a game experience is the player, not the designer.

Players will interpret, adapt, or even repurpose your game (e.g., turning a strategy game into a party game). That's their prerogative. It's valid for players to dislike a game for experiential reasons (e.g., "this made me hate the people around the table").

---

## Meaningful Decisions in Games

Sid Meier's line: "Games are a series of interesting decisions." Class discussion focused on what makes decisions meaningful.
- What makes a decision meaningful?
  - It changes the game state and can affect outcomes.
  - It yields recognizable rewards (quantitative like money/points; qualitative like “awesomeness” or kudos).
  - It presents meaningful alternatives (including the option not to act).
- Decision vs. event:
  - A die roll usually changes game state (meaningful), but it’s not necessarily a decision if you’re forced to roll (e.g., Monopoly).
  - When rolling is optional or which die to roll matters (e.g., Yahtzee-like choices), rolling becomes a meaningful decision.
- Edge cases:
  - War and Candy Land contain few or no meaningful decisions. They’re still games but often less compelling for older players.
  - They can serve other purposes: teaching turn-taking, equalizing chances between kids and adults, or even historical public-health aims (Candy Land was created in the polio era to keep kids occupied indoors).

---

## Feedback, consequences, and player perception
- Visibility of outcomes matters:
  - If players can’t see how their decision changed the state, they may feel choices don’t matter.
  - For “deep” games, hidden or subtle feedback can be acceptable; for casual games, provide clearer, immediate feedback.
- Immediate vs. delayed consequences:
  - Immediate feedback clarifies causality.
  - Delayed feedback can be powerful (e.g., story beats where ignoring an NPC leads to major changes later), but risks frustration if not signposted.
- Complexity and mental models:
  - Overly complex or opaque systems prevent players from forming good mental models, undermining planning and creating frustration.
  - Success can also be bewildering if players don’t understand why they did well or poorly.
- Partial information as design:
  - Games like StarCraft (fog-of-war) and deduction/hidden-movement games rely on limited information and inference.
  - Designer’s task: let players make inferences without feeling lost.

---

## Digital randomness and “save scumming”
- “Save scumming”: players reload a save until a probabilistic action succeeds.
- Design response: some games save the RNG seed with the save file, making outcomes repeat on reload.
  - Expect support complaints (“90% should succeed!”). Many players interpret high probability as near certainty.
  - Case in point: XCOM’s hit chances frequently trigger these expectations.

---

## Reading 2: Don Norman’s The Design of Everyday Things (Ch. 1)
- Terminology and concepts for interaction design that apply directly to games:
  - Visibility: The interface shows available actions aligned with user intent (e.g., an item that clearly says “+1 Attack”).
  - Mapping: The relationship between controls, system representations, and outcomes. Natural mapping uses direct spatial/physical analogies (e.g., steering wheel left makes car go left).
  - Affordances: Perceived possibilities for action (a chair invites sitting; a door handle invites grasping; an outlet invites plugging).
  - Constraints: Limit inappropriate actions (physical, logical, or cultural).
  - Feedback: Timely, meaningful system responses that show the effect of actions.
  - Conceptual (mental) models: Users’ internal explanations for system behavior; designs should support accurate models.
  - Single control, single function: Avoid overloading controls; it preserves clarity.
- Why good design is hard:
  - Designers communicate indirectly through artifacts; misunderstandings surface only in use.
  - Market forces drive feature creep, increasing complexity.
  - Good products often need several iterations to get right; many never get enough cycles.

---

## Component affordances and constraints: Hands-on examples

### The bell in Pit
- Affordances:
  - Loud, percussive signaling—great for marking the start/end of phases or achievements.
  - Attracts attention; desirability when there’s only one.
  - Sits on a table; easy to pass around when needed.
- Design use:
  - Provides clear, immediate auditory feedback tied to milestones.

### Cards
- Affordances:
  - Easy to hold/fan; light and exchangeable; dealable; flippable (face-up/face-down).
  - Two-sided with a common back: supports secrecy and shuffling.
  - Easy randomization by shuffling; pattern recognition via layout/colors.
  - Durable; can be laid out on a table and organized into sets.
- Constraints:
  - Thin and unstable when upright—promotes face-up/face-down states over 3D building.
  - Rounded corners improve handling; uneven corners can unintentionally mark cards.
  - During prototyping, avoid time-consuming corner rounding; inconsistent corners can leak information.

### Carcassonne (tiles, meeples, scoring track)
- Tile affordances:
  - Square tiles suggest grid placement, matching edges, and rotation.
  - Identical backs enable random draws (a bag works well).
- Tile constraints:
  - Thick and unwieldy—discourage holding many or manual shuffling; reinforce “draw-one, place-one” flow.
- Meeples:
  - Afford claiming features on tiles and marking score.
  - Overloading one piece for multiple functions can confuse; distinct score markers might be clearer.
- Score track:
  - Visualizes progress; looping track indicates adding a fixed amount each lap (e.g., +50 per loop).
- Design issue:
  - Scoring can be math-heavy; mapping from board features to points isn’t immediately clear.

---

## Mapping and metaphors in games
- Spatial metaphors: board positions, tracks, and part-to-whole assembly (e.g., tile-laying).
- Bodily/cultural metaphors: “up” often reads as good; “down” as bad—conventions you can leverage or subvert.

---

## Feedback modalities in board and social games
- Visual:
  - Piece counts and visible infrastructure (Risk armies, Monopoly houses, Catan roads/settlements) signal advantage.
  - Physical fit/misfit of pieces can signal legality/compatibility.
- Auditory:
  - Bells, timers, or other sound cues mark state changes.
- Social:
  - Other players as the feedback system: Mao (rule enforcement), Poker (opponents’ folds/calls as feedback on your bet), Mafia (host mediation), Pictionary/Charades (opponents enforce constraints), Battleship (opponent confirms hit/miss), Headbands games (others’ answers reveal your state).
  - Hidden-movement/deduction (Scotland Yard/Mastermind-like): feedback is partial and time-dependent.

---

## Design implications and advice
- Choose components whose affordances match your intended actions and whose constraints discourage undesired ones.
- Ensure players can see or infer the impact of their decisions; decide how immediate or delayed consequences should be and how you’ll signal them.
- Support clear mental models; avoid opaque complexity that undermines perceived agency.
- Distinguish functions with distinct components (e.g., separate score markers vs. on-map pieces) to reduce confusion.
- Be explicit about probabilities; consider how your RNG/save mechanics align with player expectations.
- Tailor feedback depth and complexity to your audience’s engagement level.
- Iterate: plan for multiple cycles of testing and refinement.
- For class projects: avoid live code; a simple digital timer is acceptable. Live-action and card games are viable directions.

---

## Class flow and next steps
- Today: brief break, then play last year’s games (~1 hour).
- After: begin brainstorming teams and concepts.
- Upcoming session: prototyping techniques and materials.

---

## Key terms (quick reference)
- Meaningful decision: A choice among alternatives that changes the game state and has perceivable or eventual impact.
- Game state: The current configuration of all relevant variables in the game.
- Feedback: Information returned to the player about the effects of their actions.
- Visibility: How clearly possible actions and their effects are presented.
- Mapping: The relationship between controls/representations and their effects on the system.
- Affordance: A design feature that suggests how an object can be used.
- Constraint: A limitation that prevents or discourages certain actions.
- Conceptual (mental) model: The player’s internal understanding of how the game/system works.
- Save scumming: Repeatedly reloading to manipulate probabilistic outcomes.
- Natural mapping: Intuitive alignment of control and effect (often spatial/physical).