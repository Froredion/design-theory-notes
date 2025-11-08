## MIT: Usability and Norman's Seven Stages

### Course Logistics Notes

**Change Log Format:**
- Word table preferred for readability, but a Word "journal" (converted table-to-text) is acceptable
- Key requirement: Ensure the history of the game and reasons for changes are traceable

**Deadlines and Grading:**
- One-page write-up due Monday (check syllabus)
- Instructor traveling; Rick will handle Monday and Wednesday classes
- Grading may be slightly delayed

**Submission Channels:**
- Upload document to Stellar (course site)
- For group assignments: upload digitally + provide hard copy for the instructor, the game itself must be a hard copy, include a printed change log

**Materials:**
- Wednesday: Instructor bringing empty Amazon boxes so teams can package games appropriately
- After the talk: 1.5–2 hours of in-class work time; prototyping cases provided

---

## Usability & Design (The Design of Everyday Things)

Reading: Norman's book (skipped to Chapter 4, which summarizes Ch. 2–3)  
Today's emphasis: Details from Chapters 2–3 not fully covered in Ch. 4

---

## Norman’s Seven Stages of Action (Human Decision Loop)
Humans cycle through these steps when interacting with any system (chair, car, program, microwave, game). All seven occur in the human; the “system” executes in between and provides feedback.

1. Form goal (e.g., “I want to eat”).
2. Form intention (e.g., “Heat the TV dinner”).
3. Specify a plan of action (e.g., open packaging, place in microwave).
4. Execute the action(s) (e.g., peel film, press buttons).
5. Perceive the system state (e.g., display shows 30:00).
6. Interpret the state (e.g., that means 30 minutes).
7. Evaluate the outcome vs. goal (e.g., wrong; I intended 30 seconds—correct it).

Key insight: Every step is a failure point.

---

## Applying the Model to Games
- Goals: Win; avoid losing.
- Options: Visible via cards, repeated choices per turn, or state-dependent options.
- Execution: Perform moves (place cards, flick tokens, select actions).
- System/Game reaction: Board updates, other players respond, or AI resolves.
- Perceive → Interpret → Evaluate: Did the move help? Adjust plan and iterate.

---

## Mental Models and MDA
- Player’s mental model: How the player believes the system works; used to predict outcomes and explain behavior.
- Designer’s mental model: How you believe your game works; encoded in rules/mechanics.
- Mechanics–Dynamics–Aesthetics (MDA):
  - Designers create mechanics (rules/systems).
  - Players experience aesthetics (feelings, fun).
  - Dynamics emerge from mechanics plus player behavior.
- Communication challenge: Align the player’s mental model with the designer’s through rules, components, feedback, and affordances.

---

## Errors: Slips vs. Mistakes

### Slips (Execution errors; correct model, wrong action)
Examples:
- Dial a familiar number by mistake.
- Drive to work instead of a friend’s house out of habit.
- Forget mid-task; press a similar button.
- Misdeal cards (lose track of 5-card deal counts).
Mitigation: Design for routine support, visible status, and error checks.

### Mistakes (Model errors; wrong understanding)
Example:
- Settlers of Catan: Placing cities adjacent (illegal—cities must be at least two edges apart; cannot place next to opponent’s city either).
Learning is expected: Mistakes are part of forming the correct model.

### Failure and Engagement (Jesper Juul, The Art of Failure)
- Small, recoverable failures increase enjoyment.
- Findings (simple snake-like game):
  - No failures across levels → lower ratings (~5).
  - 1–2 failures → higher ratings (~7–8).
  - Repeated early failures → frustration and low ratings (~4–5).
Design implication: Calibrate difficulty and feedback to encourage learning and adaptation.

---

## Feedback and Error Handling

### Detect and Communicate Errors
- Make errors visible to the acting player and others.
- Provide structure for other players/referees to intervene before the game “crashes.”

### Recovery Tools
- Backward error recovery (“undo”):
  - Chess: Touch-move rules (tournament play specifics):
    - If you touch your own piece, you must make a legal move with it.
    - If you touch an opponent’s piece, you must capture it if legal.
    - You may adjust while your hand remains on the piece and before hitting the clock.
- Forward error recovery (compensation):
  - Mario: Adjust direction midair to avoid a fall—time penalty but not game-ending.

### Prevention
- Constraints: Physically or logically prevent illegal/undesired actions (e.g., boards with slots that only fit correct pieces).
- Checks and confirmations:
  - In board/sports games: Use referees or other players.
  - In digital games: Let the computer validate and restrict.

---

## Affordances and Constraints

### Definitions
- Affordance: A property that invites/permits a specific action (e.g., a handle invites grasping).
- Constraints: Limit actions to reduce errors. Norman’s four kinds:

### 1) Semantic Constraints (meaning/context)
- Doors should open to a traversable space; a door opening into a brick wall violates expectations.
- In games: A “door” labeled as such implies traversal to another area.

### 2) Logical Constraints (reasoning)
- Crash bars: Hinges and position imply pressing down to open (encourages pushing vs. pulling).
- In games: If A can’t be true, B must be—clear deduction guides action.

### 3) Physical Constraints (form/fit/force)
- Wide crash bars make pulling awkward; off-center grips generate torque to open doors easily.
- Board design (e.g., inset slots for Catan pieces) prevents misplacement.
- Component design: Frequently handled pieces shaped for easy pickup; rarely moved pieces shaped to discourage moving.

### 4) Cultural Constraints (conventions)
- Color, material, and texture (e.g., blue rubberized push area) signal where to place hands and how to act.
- In games: Iconography and color schemes convey roles or states (e.g., “evil” balaclava).

---

## Context, Naming, and Presentation

### Context (co-location and packaging)
- Boggle includes an hourglass timer packaged with the grid, immediately signaling timed play.

### Naming and Art Set Expectations
- Diplomacy vs. Risk:
  - Diplomacy: Art shows leaders negotiating; implies talk, trust, treachery, and dealmaking.
  - Risk: Cannons and soldiers; implies direct conflict and bold attacks.
  - Titles reinforce gameplay focus: “Diplomacy” (negotiation) vs. “Risk” (big gambles).
- Clue board: Windows suggest outdoor access, but rules disallow it—potential semantic mismatch for new players.

---

## Visibility (Make State Legible)

- Cosmic Encounter: Stackable ships and planet disks clearly show attackers, defenders, and relative strength across multiple fronts; supports mid-combat diplomacy.
- Battleship:
  - Dual grids allow tracking of guesses and outcomes (red pegs = hits; white pegs = misses).
  - Ship list and lengths visible; optional tracking of enemy shots.
Design principle: Externalize memory and status so players can reason efficiently.

---

## Prior Experience and Cultural Cues

- Dice: Players know to roll; dot under 6/9 disambiguates orientation.
- Randomizer deck (Kickstarter concept):
  - Depicts multiple randomizing tools: coins, dreidels, spinners (e.g., hex-grid spinner), various dice.
  - Players infer usage from familiar artifacts; no heavy instruction needed.

### Cultural Marker Example
- War on Terror: Wearing the “evil” balaclava marks a player as the villain; prompts coordinated responses while satirizing geopolitical double standards.

---

## Interaction Metaphors

### Software Metaphors (illustrative)
- Mail slots → Inbox/Outbox (messages).
- Rolodex → Contacts.
- Phone/Fax/Briefcase/“Hallway” icons → Suggestive, but can break down if the device lacks corresponding capabilities (metaphors must match real functions).

### Board Game Metaphor (Agricola)
- Worker placement: Family members are “action points.”
  - Place a family member on an action card (e.g., fireplace, market, fencing) to take that action.
  - Spots are exclusive (once occupied, others can’t use them that round).
  - Growing your family increases actions per round.
Metaphor benefits: Unifies action counting, exclusivity, and turn economy in a single, visible interaction.

---

## Accessibility (Focus on Color Blindness)
- Test legibility in grayscale (e.g., phone filter).
- Use high-contrast patterns, shapes, and symbols—not just color—to differentiate states and factions.
- Recruit color-blind testers when possible.
- Design credit: Proactively expanding accessibility earns positive evaluation.

---

## How to Apply This to Your Assignments
- Use the seven-stage model to anticipate where players might struggle and to shape feedback.
- Align the player’s mental model with your mechanics via:
  - Clear affordances and constraints.
  - Visible state and progress.
  - Meaningful context (naming, art, component placement).
- Support error handling:
  - Detect and signal errors.
  - Provide backward/forward recovery paths where appropriate.
  - Prevent illegal moves through physical/logical constraints.
- Leverage familiarity (dice, coins, spinners) to reduce teaching time.
- Design components to “teach the rules” (e.g., worker placement, stacking cues).
- Incorporate accessibility from the start (shapes, patterns, contrast).
- For Assignment 1: Keep awareness; for Assignment 2: Integrate these principles into boards, pieces, and rules to shorten the learning curve and improve decision feedback.

---

## Next Steps (Class)
- Work session begins now (1.5–2 hours).
- Instructor and Rick will retrieve prototyping materials and boxes.