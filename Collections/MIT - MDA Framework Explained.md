## MIT: MDA Framework Explained

Reading: The MDA framework paper by Robin Hunicke, Marc LeBlanc, and Robert Zubek (intentionally light reading).

Class plan:
- Use a short, shared play experience (Oasis/Defense of the Oasis) to discuss MDA: Mechanics → Dynamics → Aesthetics
- Give teams time to work on assignment 1 prototypes and plan for tomorrow's formal playtest

### Game: Oasis (Defense of the Oasis)

Platform: Originally PC, played on iPad  
Structure: Short, fast levels suitable for quick shared observation  
Why this game: One designer (Marc LeBlanc) co-authored the MDA paper; the game cleanly illustrates system-driven aesthetics

## Immediate Player Reactions (Aesthetics Observed)
- Positive:
  - Joy of exploration and discovery (clearing fog, finding cities, mines, technologies, oasis).
  - Satisfaction/salvation from “saving cities” and successfully defending.
  - Dramatic tension during combat resolution; cheering for defenders.
- Negative/Neutral:
  - Early confusion about controls and rules (e.g., double-tap to search, road building).
  - Perceived lack of control/influence at first.
  - UI redundancy: double-tapping cities to search felt unnecessary.
  - Uncertainty about where barbarians would attack.
  - Score feedback sometimes felt misaligned with the moment-to-moment experience (later clarified by scoring rules).

## Mechanics Identified (What the designer explicitly controls)
- Turn structure:
  - Turn-based exploration and setup; a brief 10-second real-time countdown resolves barbarian attacks after committing troops.
  - Player observation: revealing a new tile consumes a turn; moving across already revealed tiles may not.
- Exploration and fog:
  - Tap to reveal tiles (fog-of-war-like).
  - Hints:
    - Question marks indicate “something of interest.”
    - Farmland typically adjoins cities (Minesweeper-like inference).
    - The oasis forms a consistent rectangle; finding a corner predicts the full shape.
- Cities:
  - Double-tap to “search” a city (yields tech or resources).
  - Cities connected by roads grow faster and can share population.
- Followers (population) as a resource:
  - Limited “follower” pool; tapping allocates/spends followers to:
    - Work mines (accelerate technology discovery).
    - Build roads (connect cities; costs followers).
    - Defend cities (assign troops before a wave).
- Mines and technology:
  - Assigning more followers to mines speeds tech discovery.
  - Technologies (e.g., bows, helmets, catapults) improve combat outcomes or growth.
- Roads:
  - Built by tapping tiles; cost followers.
  - Benefits:
    - Link cities for shared growth and population transfer.
    - Enable last-moment troop redistribution across connected cities during the countdown.
- Barbarians:
  - Waves arrive after a fixed number of turns; player sets up defenses beforehand.
  - Combat resolves automatically via underlying algorithm.
- Scoring:
  - Factors include cities saved/lost, oasis discovered, survivors, etc.
  - Doing well (e.g., saving all cities and completing the oasis) yields a high score; missing the oasis or losing cities depresses scores.
  - Possible campaign-layer accumulation was discussed.
- Collectibles/Meta:
  - Oasis letters (O-A-S-I-S) and glyphs indicated; “collect all 12 glyphs to win” message observed.
  - Advisors/experts: special followers that buff start conditions (e.g., more starting followers or followers per turn).
  - Blue orbs: collected from the oasis and possibly during searches; appear to interact with barbarian resolution (uncertain whether they’re consumed to smite barbarians or stolen by them).

## Dynamics Observed (What emerges when mechanics interact)
- Increasing decision complexity:
  - Early turns: few choices (e.g., which adjacent tile to reveal).
  - Mid/late turns: many options (search cities, allocate to mines, build roads, connect cities, position defenses).
- Setup vs. resolution:
  - The player sets initial conditions (roads, tech, troop allocation) and then watches the battle resolve in a time-limited countdown.
- Resource allocation trade-offs:
  - Followers assigned to mines, roads, or city defense; tight budgets force prioritization.
  - Roads have opportunity costs but compound benefits (growth, redistribution).
- Spatial inference:
  - Terrain cues (farmland, oasis edges) guide efficient exploration paths.
- Combat “snowball” behavior:
  - Once one side gains a numeric/tech advantage, outcomes tend to rapidly tilt toward that side.
- Difficulty ramping:
  - Designer stated philosophy (reported): start extremely easy and end near-impossible; balance is “where the player meets their level.”

## Aesthetics Mapped (What players feel, produced by the system)
- Exploration and discovery (novelty, curiosity).
- Challenge and mastery (overcoming barbarians; learning tech/road synergies).
- Fellowship/empathy (cheering for defenders).
- Dramatic tension:
  - Uncertain outcomes during combat resolution create suspense and release.
- Negative aesthetics to watch:
  - Confusion (unclear controls or feedback).
  - Lack of control/influence (when players cannot see how to meaningfully affect outcomes).
  - Redundancy/friction (double-tap to search felt unnecessary to some).

## MDA in Action (Mechanics → Dynamics → Aesthetics)
- Example 1: Combat resolution and tension
  - Mechanics: automatic combat algorithm; technology modifiers; troop counts; last-second redistribution via roads.
  - Dynamics: a “snowball” curve in casualties; outcomes uncertain until a tipping point.
  - Aesthetics: dramatic tension, excitement, cheering on a successful hold.
  - Visualizing the curve:
    ```
    Followers vs. Barbarians (successful defense)

    Start: Followers < Barbarians
    Mid:   Both decline at similar rates; tension rises
    End:   Barbarians collapse quickly; relief/joy

    Followers:   \______/‾‾‾‾‾‾
    Barbarians:  ‾‾‾‾‾‾\______
    ```
- Example 2: Exploration and decision growth
  - Mechanics: fog-of-war, terrain cues, question marks, limited turns.
  - Dynamics: each reveal surfaces new options (search city, invest in mines, build roads, probe oasis).
  - Aesthetics: curiosity, discovery, flow into planning/optimization.

## Design Insights From the Session
- System aesthetics:
  - A term used here for aesthetics produced by mechanic interactions (as opposed to art/audio/narrative).
  - Especially relevant when prototyping with little or no audiovisual polish.
- Balance philosophy (one designer’s view):
  - Start trivially easy and end nearly impossible; let players find their “balanced” level.
  - Trade-off: reduces need for fine-grained tuning but may sacrifice accessibility at extremes.
- Feedback and UI matter:
  - Clear affordances (e.g., roads, search, combat path) help reduce confusion.
  - Reducing redundant inputs can lower friction (e.g., auto-search city on first tap?).
  - Show attack predictions/paths when possible to increase agency.
- Scoring vs. moment-to-moment experience:
  - Ensure end-of-level scoring aligns with what the game taught players to value (e.g., discovering the oasis, saving cities).
  - If misaligned, players can feel “punished” despite perceiving success.

## Playtesting Guidance
- Ask about feelings first:
  - “How did you feel at the end?”
  - “What moments felt good or bad?”
  - “Where did you feel in control or out of control?”
- Prefer external testers (not in this class) when possible:
  - They focus on experience rather than rules-level thinking.
- Translate aesthetics back to mechanics:
  - Desired feelings present? Double down on the mechanics/dynamics causing them.
  - Undesired feelings present? Identify which mechanics/dynamics to change.
  - Unexpected but positive feelings? Consider embracing and supporting them.
- Named aesthetics useful in discussion:
  - “Ripple-stomp” (overwhelming dominance).
  - “Dramatic tension,” “curiosity,” “challenge,” “salvation,” etc.

## Assignment 1: Expectations
- Go deep on a mechanic:
  - It’s okay to pivot mechanics if you discover something better—but then explore it thoroughly.
  - Purpose: build shared experience in probing mechanics so you can combine them effectively in later projects.
- Deliverable for tomorrow:
  - A playtestable prototype (rules/parts sufficient for in-class testing).
  - Today: workshop time; optional informal tests with instructors or classmates who haven’t played your game.

## Upcoming Reading
- David Parlett on randomization and the function of dice in games.
- Focus: how randomness operates as a mechanic and shapes dynamics/aesthetics.

## Oasis: Open Questions Raised by Players
- Exact rule for turn consumption (moving on revealed tiles vs. revealing new tiles).
- Whether searching cities always consumes a turn.
- How barbarians choose attack targets and whether the path is previewable.
- Role of blue orbs: are they consumed to destroy barbarians or stolen by them; can hitting zero cause a loss?
- Campaign scoring vs. per-level scoring details.
- Full effects/ordering of specific technologies.

## Key Takeaways
- MDA provides a practical lens:
  - Design mechanics, observe emergent dynamics, and target player-facing aesthetics.
- System aesthetics can be powerful:
  - Oasis achieves dramatic tension with minimal audiovisuals via well-tuned mechanics.
- Test for feelings, not just functionality:
  - Players ultimately care about their experience, not your implementation effort.
- Iterate with intent:
  - Use feedback to connect (or disconnect) mechanics to the experiences you want to create.

## License Note
- Portions of the lecture audio and referenced media may be excluded from the Creative Commons license; see ocw.mit.edu/fairuse for details.
- Game referenced: Oasis (PlayFirst, 2005).