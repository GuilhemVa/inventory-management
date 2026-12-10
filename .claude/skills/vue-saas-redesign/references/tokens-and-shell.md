# Tokens and shell checklist

Read before writing CSS in step 3 of the skill. Values below are starting points: if the project already defines a palette or tokens, use those values and keep their names.

## Token skeleton

```css
:root {
  /* color: replace with the project palette when it has one */
  --color-bg: #f8fafc;
  --color-surface: #ffffff;
  --color-border: #e2e8f0;
  --color-text: #0f172a;
  --color-text-muted: #64748b;
  --color-primary: #2563eb;
  --color-primary-hover: #1d4ed8;
  --color-success: #15803d;
  --color-info: #1d4ed8;
  --color-warning: #a16207;
  --color-danger: #b91c1c;
  --sidebar-bg: #0f172a;
  --sidebar-text: #cbd5e1;
  --sidebar-text-active: #ffffff;
  --sidebar-item-active-bg: rgba(255, 255, 255, 0.1);

  /* spacing: 4 px base */
  --space-1: 4px;  --space-2: 8px;   --space-3: 12px; --space-4: 16px;
  --space-5: 20px; --space-6: 24px;  --space-8: 32px; --space-10: 40px;

  --radius-sm: 6px; --radius-md: 8px; --radius-lg: 12px;
  --shadow-sm: 0 1px 2px rgba(15, 23, 42, 0.06);
  --shadow-md: 0 4px 12px rgba(15, 23, 42, 0.08);
  --font-sans: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;

  --sidebar-width: 248px;
  --topbar-height: 56px;

  /* z-index: modals always above the sidebar */
  --z-toolbar: 90; --z-topbar: 100; --z-sidebar: 200; --z-drawer-backdrop: 300; --z-modal: 1000;
}
```

The status colors above are darker than the usual green, blue, yellow, red on purpose: they reach 4.5:1 on a white surface. Why a z-index scale: stacking bugs between a sticky toolbar, the sidebar, dropdowns and modals are the most common regression of a shell change.

Check contrast of every text and background pair you define, including `--sidebar-text` on `--sidebar-bg` and white text on each status color, against 4.5:1. Adjust the values, not the rule.

## Shell layout

- Root container: CSS grid with `grid-template-columns: var(--sidebar-width) 1fr`. The sidebar is `position: sticky; top: 0; height: 100vh; overflow-y: auto`.
- Right column: sticky filter toolbar (offset by the topbar height only when the topbar is visible), then `<main>` with a max width and `--space-6` to `--space-8` padding.
- Below 900 px: one column, a slim topbar with a hamburger, the sidebar as a fixed off-canvas drawer with a backdrop.

## Behavior checklist for the shell

- One link per route, `router-link` with `exact-active-class` (default `router-link-exact-active`) styled as the active state, so `/` is active only on `/`.
- `<nav aria-label="...">` around the links; `aria-current="page"` on the active one (`router-link` sets it).
- Hamburger: `aria-expanded`, `aria-controls`; Escape, backdrop click and route change close the drawer; focus returns to the hamburger.
- `:focus-visible` ring on links, buttons and inputs, not removed anywhere.
- Footer dropdowns (language, profile) open upward and are not clipped by the sidebar's `overflow`.
- Long labels truncate with an ellipsis and a `title`; no horizontal scroll at 390 px.
- Transitions disabled under `@media (prefers-reduced-motion: reduce)`.
- Every new visible label has a key in every locale file.
- Icons: one component taking a `name` prop, 24 px stroke SVG, `aria-hidden="true"` when the label is visible next to it.
