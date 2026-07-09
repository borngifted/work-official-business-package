# Design Brainstorm — Personal Website

## Reference: nicolaromei.com (Ground-Truth Spec)

Since the user explicitly wants to match the design of nicolaromei.com, this reference serves as the ground-truth spec. Fidelity to the reference overrides other stylistic considerations.

---

## Chosen Approach: Brutalist Editorial Noir

### Design Movement
Neo-brutalist editorial design with a dark, cinematic quality. Draws from Swiss typography, brutalist web design, and film noir aesthetics.

### Core Principles
1. **High-contrast monochrome** — Pure black backgrounds with white/grey text, creating maximum visual tension
2. **Typographic dominance** — Oversized, bold, uppercase headings that command attention
3. **Grid-as-content** — The layout grid itself is a visual element, not hidden infrastructure
4. **Texture and grain** — Film grain, noise overlays, and distressed textures add analog warmth to digital surfaces

### Color Philosophy
- **Primary**: Pure black (#0A0A0A) — the void, the canvas
- **Text**: Off-white (#E7E7E7) — softened to reduce harsh contrast
- **Accent**: Lime green (#00FF41) — a single electric accent for interactive elements, inspired by terminal aesthetics
- **Secondary text**: Mid-grey (#666666) — for labels and metadata
- **Borders**: Dark grey (#1A1A1A to #2A2A2A) — subtle grid lines

### Layout Paradigm
Full-viewport grid artboard with asymmetric cells. Content is organized in a bento-box style grid where each cell is a "card" or "fragment" containing different types of information. The grid itself has visible borders, creating a structured, architectural feel. No centered hero — information is distributed across the viewport.

### Signature Elements
1. **Parenthetical labels** — Section headers use the format `(section.name)` like code comments
2. **Film grain overlay** — A subtle animated noise texture across the entire viewport
3. **Monospaced metadata** — Timestamps, coordinates, and technical details in monospace font

### Interaction Philosophy
Interactions are deliberate and minimal. Hover states reveal additional information or shift opacity. Transitions are smooth but fast (150-250ms). No playful bounces — everything moves with mechanical precision.

### Animation
- Page load: Elements fade in with a staggered cascade (30-50ms delay per item)
- Hover: Opacity shifts and subtle scale (1.02) on grid cells
- Transitions: CSS transitions with cubic-bezier(0.23, 1, 0.32, 1) for snappy ease-out
- Scroll: Parallax-free, content reveals on scroll with intersection observer
- No decorative animations — motion serves information hierarchy

### Typography System
- **Display**: "Space Grotesk" or "Archivo Black" — bold, condensed, uppercase for headlines
- **Body**: "Space Mono" or "JetBrains Mono" — monospaced for that technical/editorial feel
- **Labels**: "Inter" tight tracking, uppercase, small — for metadata and section markers
- Hierarchy: 6rem+ for hero text, 1.5rem for section headers, 0.875rem for body/labels

### Brand Essence
A principal product engineer's digital workspace — a structured environment where systems thinking, technical leadership, and execution philosophy are organized, preserved, and continuously revisited. For technical leaders, founders, and collaborators who value clarity over flash.

**Personality adjectives**: Precise, Authoritative, Uncompromising

### Brand Voice
Headlines and CTAs sound like internal engineering documentation — direct, no-nonsense, and structured.
- Example: "SYSTEMS THAT SHIP. NOT DECKS THAT DON'T."
- Example: "(execution.philosophy) — MVPs, tradeoffs, boundaries."

### Wordmark & Logo
A geometric monogram mark — angular, constructed from grid lines, suggesting both architecture and code. Not decorative — functional and recognizable at any size.

### Signature Brand Color
**Terminal Green (#00FF41)** — the unmistakable color of a command line cursor, representing execution, building, and shipping.

---

## Content Adaptation

The pasted_content.txt describes a Principal Product Engineer who builds end-to-end systems. The website will present:

1. **Hero/Identity** — Name, role, location, time (like the reference)
2. **Expertise Grid** — Skills and capabilities in grid cells
3. **Philosophy** — Core engineering principles
4. **Project Showcase** — The Creative DAO Portal as the featured project
5. **Process** — How they work (MVP thinking, execution order)
6. **Contact** — Direct, no-nonsense contact section
