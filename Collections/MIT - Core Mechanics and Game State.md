### The Definition of Core Mechanics

Philip Tan's working definition for the assignment: A game mechanic is a "set of rules that allows a player to change the game state."

The key is focusing on *core* mechanics—the fundamental rules that drive the game—not every single rule. This distinction matters when you're prototyping.

### Deconstructing "Game State"

The class discussion on "game state" surfaced several useful interpretations:

**All Information**: Everything public and private—all variables in the game, even those hidden from players.

**Player Decisions**: The available choices and how they affect other players.

**A System of Variables**: The configuration of the game's medium and how it changes. Key insight: For something to be part of the game state, it must be a **variable**. The layout of the Monopoly board isn't game state (it never changes), but the location of player tokens and ownership of properties are.

**The Minimum Reproducible Information**: The most practical test—it's the "minimum amount of information you need" to give to a different group so they could perfectly resume the game from the exact same point. This is the best evaluation criteria.

### Edge Cases and Complexities

Where it gets interesting: physical games like sports.

**Reproducibility**: Sports are hard to reproduce. If you halt a football game at halftime due to weather, you can't perfectly replicate those conditions later. So weather is technically part of the game state.

**Player Fatigue**: Is fatigue part of the game state? Yes. This is why pausing a physical sport for a day creates a "very different game"—the players have rested, and that variable has reset.

Humorous thought experiment: To truly resume a game, you'd need a rule forcing players to first play another game to "exhaust themselves" back to their previous fatigue state. This illustrates how rules manage and abstract complex real-world variables.

**Multi-Day Events**: The Tour de France handles this by explicitly deciding that fatigue is *not* carried over (players sleep overnight). Instead, the game state is preserved by translating the previous day's results into a staggered start time for the next leg.

**Emergent Strategies**: Multi-day cricket matches can be halted due to darkness. This rule creates an emergent strategy where a losing team might deliberately delay the game to force it into another day, hoping for better conditions.

### What is a Game?

The "stupidest question in the world," according to Tan. Why stupid? Because we can usually recognize a game when we see one, but creating a formal definition that covers all cases and excludes all non-games is extremely difficult and murky.

**Bernard Suits' Definition**: A game is "the voluntary overcoming of unnecessary obstacles."

The classic example: **golf**. The goal is to get a ball in a hole. The most efficient way would be to walk over and drop it in. Instead, golf imposes "unnecessary obstacles" (you must use a club, you must start far away) that make the task inefficient but challenging and entertaining.

**Tan's Objection**: He dislikes the question "What is a game?" because trying to create a rigid definition is pointless and exclusionary. It leads to telling people that what they've created and enjoy "is not a game," which is anti-social. The experience of the player matters more than a formal definition from a designer or critic.