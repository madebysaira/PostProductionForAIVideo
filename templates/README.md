# Templates

Ready-to-import templates for post-production polish.

## remotion-brand-video/

This folder will contain a full Remotion project for 30-60 second brand videos.

**Structure (to be added):**
- `src/BrandVideo.tsx` - Main composition with scene timing
- `src/components/` - Reusable text overlay, lower third, and CTA components
- `src/styles/` - Color grading presets and animation curves
- `assets/` - Placeholder for your AI renders
- `package.json` - Dependencies (Remotion, React, any animation libs)

**Usage:**
1. `npm install` in this folder
2. Drop your AI render into `assets/`
3. Update `videoSrc` in `BrandVideo.tsx`
4. Customize text, colors, timing in the component props
5. `npx remotion studio` to preview
6. `npx remotion render BrandVideo out.mp4` to export

**Example use case:** Tanishq jewelry ad - product shots from Kling, text overlays for features (22k gold, traditional craftsmanship), brand logo watermark, CTA at end.

## remotion-explainer/

Vox-style explainer template with callouts and diagrams.

**Structure (to be added):**
- `src/Explainer.tsx` - Main composition with chapter markers
- `src/components/Callout.tsx` - Animated text callouts with arrows
- `src/components/Diagram.tsx` - Placeholder for diagrams/graphics
- `src/utils/timing.ts` - Helper functions for scene transitions

**Usage:**
Same as brand video template. Adjust chapter timings and callout positions based on your explainer script.

## ae-expression-snippets/

After Effects Expresso scripts for common fixes.

**Files (to be added):**
- `auto-timing.jsx` - Expression to auto-stretch clips to match music bed
- `color-match.jsx` - Quick color correction preset loader
- `text-animate.jsx` - Simple text animation presets (typewriter, fade, slide)
- `README.md` - How to install and use in After Effects

**Installation:**
1. Open After Effects
2. Window > Expresso (install if needed)
3. Load the .jsx file
4. Apply expression to your layer property

---

**Note:** These templates are starting points. Customize for each client's brand guidelines.
