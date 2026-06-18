# Nexus — Brand Kit

> Version 1.0
> A modular, multi-model AI agent framework.

---

## Logo

```
    ███╗   ██╗███████╗██╗  ██╗██╗   ██╗███████╗
    ████╗  ██║██╔════╝╚██╗██╔╝██║   ██║██╔════╝
    ██╔██╗ ██║█████╗   ╚███╔╝ ██║   ██║███████╗
    ██║╚██╗██║██╔══╝   ██╔██╗ ██║   ██║╚════██║
    ██║ ╚████║███████╗██╔╝ ██╗╚██████╔╝███████║
    ╚═╝  ╚═══╝╚══════╝╚═╝  ╚═╝ ╚═════╝ ╚══════╝
```

**Wordmark:** NEXUS (all caps, bold, monospace or sans-serif)

**Short logo / icon:** A hex-shaped "N" in gradient cyan-to-violet, or the ASCII art above.

### ASCII Icon

```
   ╭─────────╮
   │  N  X  S │
   │ ════╤═══ │
   │ ●═══╪═══●│
   │ ════╧═══ │
   │  G  T  M │
   ╰─────────╯
```

---

## Color Palette

| Color               | Hex       | Usage                                   |
|---------------------|-----------|-----------------------------------------|
| Background          | `#0a0f1a` | Page backgrounds                        |
| Background Alt      | `#111827` | Section backgrounds, table headers      |
| Card Background     | `#1a2236` | Cards, code windows, sidebars           |
| Border              | `#2a3456` | Dividers, card borders                  |
| **Primary (Cyan)**  | `#06b6d4` | Buttons, links, highlights              |
| Primary Light       | `#22d3ee` | Hover states, gradients                 |
| Primary Dark        | `#0891b2` | Button gradients                        |
| **Accent (Violet)** | `#8b5cf6` | Secondary accents, secondary gradients  |
| Accent Light        | `#a78bfa` | Gradient partners                       |
| Text                | `#f1f5f9` | Body text, headings                     |
| Text Muted          | `#94a3b8` | Secondary text                          |
| Text Dim            | `#64748b` | Placeholder, metadata                   |
| Success (Green)     | `#10b981` | Checkmarks, positive indicators         |
| Warning (Amber)     | `#f59e0b` | Warning indicators                      |
| Danger (Red)        | `#ef4444` | Error states, crossmarks                |

### Gradient

```css
background: linear-gradient(135deg, #06b6d4, #8b5cf6);
```

Used for: primary buttons, the "N" logo icon, hero section highlight text.

---

## Typography

| Use Case       | Font                       | Fallback Stack                                   |
|----------------|----------------------------|--------------------------------------------------|
| Headings/UI    | **Inter**                  | `-apple-system, BlinkMacSystemFont, Segoe UI, sans-serif` |
| Code           | **JetBrains Mono**         | `Fira Code, Consolas, monospace`                 |
| Body           | Inter (regular 400)        | Same as headings                                 |

### Font Weights

- Body: 400 (Regular)
- Strong/Buttons: 600 (Semi Bold)
- Subheadings: 600 (Semi Bold)
- Headings: 700 (Bold)
- Hero/Big headings: 800 (Extra Bold)

### Sizing

- Hero H1: 3.5rem / 56px (desktop), 2rem-2.5rem (mobile)
- Section H2: 2.25rem / 36px
- Card Titles: 1.1rem / 17.6px
- Body: 0.9-1rem / 14.4-16px
- Small/Meta: 0.75-0.85rem / 12-13.6px
- Code: 0.85rem / 13.6px

---

## Voice & Tone

**Tone:** Direct, technical, developer-friendly. No hype, no fluff.

**Voice principles:**
- **Clear over clever.** Say exactly what the framework does.
- **Honest comparisons.** Acknowledge tradeoffs.
- **Developer-first.** Use code snippets, not marketing slides.
- **Zero buzzwords.** "Multi-model agent orchestration" not "AI-powered synergy."

---

## Usage Examples

### Logo on Dark Background
Use the full wordmark or "N" icon in cyan/violet gradient. Never invert to light-on-light.

### Primary Button Style
```css
.btn-primary {
  background: linear-gradient(135deg, #06b6d4, #0891b2);
  color: white;
}
```

### Code Block Style
Dark background (`#0d1117`), border `#2a3456`, top bar `#161b22` with red/yellow/green dots.

---

## Do NOT

- Use bright colors on white backgrounds (the brand is dark-themed)
- Use Comic Sans, Papyrus, or serif fonts
- Overuse the gradient — apply sparingly to primary CTAs and the logo
- Make claims you can't back up in the comparison table

---

*Maintain this brand kit as the framework evolves.*