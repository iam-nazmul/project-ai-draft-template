---
name: ui-check
description: Check the screens of a client app against the design system - phone and desktop sizes, states, accessibility, touch targets, the Today Board at a distance, approval prompts. Use before calling any screen done.
---

# Check the UI

Rules: `ai/design-system.md` (quality gates) and the app's `ai/<app>/architecture.md`.

1. Start the app and the backend with the local stack (`.claude/launch.json` in the workspace), signed in as a seeded test user of the role the screen is for.
2. Look at every changed screen at phone (375 px) and desktop (1440 px) width, in light and dark. Once a crawl tool exists in `ai/tools/`, run it instead and read its report.
3. Check: no horizontal scroll, touch targets at least 44 px, no console errors or failed requests, empty, loading, error and no-access states present, contrast and focus order, labels on every control.
4. Today Board screens: readable from a few metres on the target display size; updates within the time `architecture.md` sets without a reload.
5. Any action with money or employment effect shows what will happen and asks for a confirm, and shows when it waits for approval. An action taken by AI is marked as such.
6. Update visual baselines only for intended changes, in the same pull request. For a deeper review, run the `ux-reviewer` agent with the screenshots.

Report what was checked, at which sizes and roles, and anything left.
