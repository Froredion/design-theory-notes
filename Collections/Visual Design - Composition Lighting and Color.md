## How to Make a Game Look Good (Without AAA Assets)

You don't need hyper‑realistic assets or a full art team to create visually appealing games. A stylized approach can be just as effective. Three pillars shape a scene's aesthetics across both 2D and 3D:
- Composition
- Lighting
- Color

Key principles, practical steps, and examples for transforming a basic 2D puzzle scene and enhancing a 3D temple environment.

---

## Composition

### What It Is
- Composition is the placement and arrangement of elements in a scene to guide attention, balance the image, and present information clearly.

### Why It Matters
- It’s arguably the most important visual factor: even great assets can fail if presented poorly.
- Guides both viewer attention and player behavior (e.g., toward objectives, pathways, or puzzle elements).
- In games, camera control is dynamic; use composition intentionally during key moments (narrative beats, reveals) for maximum impact.

### Focus Hierarchy
Establish what the player should see first and create a hierarchy of importance.

- Direct focus influencers:
  - High contrast
  - High saturation
  - Size
  - Movement
- Indirect focus influencers:
  - Guidelines (geometry lines pointing to the focal element)
  - Framing (environment elements encasing the subject)
  - Camera placement and “breathing room”

---

## Lighting

### Narrative-Driven Lighting
- Think of lighting as storytelling: “Where is the light coming from, and why?”
- Use it to:
  - Highlight focal elements
  - Balance the scene (avoid one-sided emphasis)
  - Guide the player’s path
- Key heuristic: players tend to move toward the light.

### 2D Example (Puzzle Scene)
- Add a spotlight from the cave entrance to illuminate the key puzzle box.
- Add a dim fill on the right to balance composition and subtly suggest the exit.

---

## Color

### Choosing Colors
- Small changes in hue/saturation can make or break a palette.
- Use color harmony tools (e.g., Adobe Color) to quickly generate cohesive palettes:
  - Analogous: calm, cohesive; often subtle
  - Monochromatic: minimal and calm; requires stronger support from shape/motion for interest
  - Triad: strong and colorful; can be harder to control
  - Complementary: high contrast, very common; use one dominant and the other sparingly to avoid harshness
- Tips:
  - Rearrange swatches to test adjacency relationships.
  - Upload an image to extract a 5-color palette.
  - Treat tool outputs as starting points; adjust or omit colors as needed.

---

## 2D Scene Makeover: Step-by-Step

Initial problems:
- Cluttered framing and “zoomed-in” feel
- No clear focal element
- Weak visual hierarchy; puzzle box and coins blend into the environment

### 1) Camera and Composition
- Move the camera up to create “breathing room” and a better level overview.
- Seeing the ceiling clarifies horizontal movement intent.

### 2) Establish Focal Priority
- Decide the primary focal element: the player.
- Reduce global contrast by darkening environment, coins, and box so the player stands out.
- Slightly increase the character’s size to reinforce focus.

### 3) Indirect Focus via Environment
- Add slanted ceiling pieces that point toward the box (guidelines + frame).
- Result: clearer focus on the box and a more cohesive play area.

### 4) Lighting for Guidance and Balance
- Add a spotlight from the entrance onto the box.
- Add a subtle fill light on the right to balance the scene and suggest the exit.
- Principle: players gravitate toward illuminated areas.

### 5) Motion for Interactables
- Animate coins with a gentle float to increase salience and signal interactivity.
- Movement is a strong focus cue in otherwise static scenes.

### 6) Color Application
- Use Adobe Color to explore harmonies; test analogous, monochromatic, triad, and complementary.
- Extract a palette from an image; adjust saturation (e.g., tone down an overly strong orange).
- Apply sparingly to maintain hierarchy.

### 7) Finishing Touches
- Add a vignette to subtly darken edges and tie the frame together.
- Add subtle glow lights to coins.
- Add micro-animations to the character (lean toward movement direction, simple jump animation) to improve perceived responsiveness without altering mechanics.

Result: A clearer, more readable, and more appealing scene—achieved without changing the underlying gameplay.

---

## 3D Lighting Techniques (Temple Scene)

Initial problems:
- Flat, front-lit look hides interesting shadows.
- Unbalanced visual interest between left and right sides.

### Step-by-Step Enhancement
1) Rotate the Sun
   - Avoid straight-on lighting; reveal more visible shadows for added drama.

2) Add Rim/Backlight
   - Place a secondary light opposite the sun with a cool (blue/purple) tint to pop silhouettes and separate forms from the background.

3) Add Ambient Light
   - Gentle ambient illumination lifts deep shadows and smooths contrast transitions.

4) Add Practical Lights (In-World Sources)
   - Make the central blue symbol actually illuminate surroundings.
   - Add a torch on the right side to balance composition and add warmth.

5) Use Complementary Color Contrast
   - Orange (torch) vs. blue (symbol/sun hue) increases drama and depth—use one as dominant, the other as accent.

6) Suggest Environment via Bounce/Spill
   - Introduce subtle green spill to simulate jungle canopy light—small but effective for mood.

Result: A balanced, dramatic, and inviting scene with clear depth and focal cues.

---

## Key Principles and Heuristics

- Composition first: presentation can elevate or sink even high-quality assets.
- Create a clear focus hierarchy; avoid giving everything equal contrast/saturation/motion.
- Leverage:
  - Direct focus: contrast, saturation, size, movement
  - Indirect focus: guidelines, framing, camera placement
- Light with intent; think narratively. Players follow light.
- In 3D, show shadows for drama; use rim/backlighting and ambient fill.
- Add practical light sources that justify illumination and color accents.
- Use color harmonies; keep one dominant color and use complements sparingly.
- Subtle polish (vignette, glows, micro-animations) meaningfully boosts perceived quality.
- Many principles are engine-agnostic and apply to both 2D and 3D.

---

## Quick Checklist (Apply to Any Scene)

- What is the primary focal element?
- Does camera framing provide breathing room and clarity?
- Is there a clear hierarchy of contrast/saturation/size/motion?
- Are there guidelines or frames leading to important elements?
- Does lighting tell a coherent story and balance the scene?
- Are interactables distinguished (motion, light, color)?
- Is the palette cohesive and restrained (harmony, dominance, accents)?
- Are there subtle post-process and micro-animations to tie it together?

---

## Resources
- Adobe Color (free) for palettes: harmonies, swatch adjacency testing, image palette extraction.
- Andrew Price’s videos on composition, color, and lighting in 3D.
- Post-processing stack overview video (as referenced).
- Core (coregames.com) for free tools and assets; suitable for prototyping and game jams.

---

## Recap of the 2D Workflow
1) Move camera; reduce environment contrast.
2) Add environmental guidelines framing the puzzle box.
3) Light the focal box and add balancing fill; animate coins.
4) Choose and apply a cohesive color palette (adjust saturation as needed).
5) Add subtle post-processing, glows, and character micro-animations.

The before/after results demonstrate how composition, lighting, and color—plus small polish passes—can dramatically improve visuals without AAA assets.