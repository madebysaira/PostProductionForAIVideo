# Workflow Decision Tree

Not sure where to start? Follow this tree.

## Quick Decision Tree

**What do you need to do?**

### Add text overlays to AI video
→ Use **remotion-brand-video** template
- Has built-in text components (lower thirds, titles, CTAs)
- Customize font, color, position in the component props
- See `templates/remotion-brand-video/src/components/`

### Create an explainer video with callouts
→ Use **remotion-explainer** template
- Built for Vox-style breakdowns
- Callout components with arrow animations
- Chapter markers for sections
- See `templates/remotion-explainer/src/`

### Generate a contact sheet for client review
→ Run **contact-sheet-generator.py**
```bash
python scripts/contact-sheet-generator.py --input video.mp4 --grid 3x4 --output contact.png
```
- Sends a grid of frames to client before final render
- Saves revision rounds (they can pick preferred shots)

### Detect scene cuts for timing
→ Run **scene-detector.py**
```bash
python scripts/scene-detector.py --input video.mp4 --output scenes.json
```
- Auto-detects cuts in your AI render
- Outputs JSON you can import directly into Remotion
- Use this when you need to add elements at specific scene changes

### Match clip timing to music/audio
→ Run **timing-adjuster.py**
```bash
python scripts/timing-adjuster.py --input clip.mp4 --target-duration 30 --output adjusted.mp4
```
- Stretches or compresses clip without audio artifacts
- Batch mode for multiple clips
- Use when your voiceover is fixed length but clips don't match

### Quick color correction
→ Use **ae-expression-snippets**
- Copy-paste Expresso scripts for AE
- Color match presets
- Use when AI render colors need brand alignment

### Multiple clips to composite
→ Start with **remotion-brand-video** or build custom Remotion composition
- Import multiple renders as separate layers
- Use Remotion's `Sequence` components for timing
- Add transitions between clips

### Just need to export in the right format
→ See **docs/export-settings.md**
- Client delivery formats (codec, resolution, bitrate)
- Social media specs (Instagram, YouTube, LinkedIn)
- Archive settings

---

## When to Use Remotion vs After Effects vs ffmpeg Scripts

| Task | Remotion | After Effects | ffmpeg Scripts |
|------|----------|---------------|----------------|
| Text overlays | ✓ Best (version controlled, reusable) | ✓ Good (manual setup) | ✗ Not suitable |
| Color grading | ✓ Good (presets) | ✓ Best (fine control) | ✗ Limited |
| Timing adjustments | ✓ Good (programmatic) | ✓ Good (time remapping) | ✓ Best (batch mode) |
| Contact sheets | ✗ Not suitable | ✗ Manual | ✓ Best (automated) |
| Scene detection | ✗ Not suitable | ✗ Manual | ✓ Best (automated) |
| Complex compositing | ✓ Good (React components) | ✓ Best (industry standard) | ✗ Not suitable |
| Export for social | ✓ Good (CLI render) | ✓ Good (Media Encoder) | ✓ Best (batch) |

**Rule of thumb:**
- Use Remotion if you want version control and reusability
- Use After Effects if you need fine creative control or client wants complex motion
- Use ffmpeg scripts for automation tasks (contact sheets, scene detection, batch processing)

---

## Common Workflows

### Workflow 1: Quick Brand Video (30-60s)
1. Generate AI renders (Kling/Runway/Luma)
2. Import into remotion-brand-video template
3. Add text overlays for key messages
4. Adjust timing to match music bed
5. Add logo watermark
6. Render and export

**Time:** 30-45 minutes

### Workflow 2: Explainer Video (2-3 min)
1. Write script, record voiceover
2. Generate AI renders for each section
3. Run scene-detector.py on renders
4. Import scene JSON into remotion-explainer
5. Add callouts and diagrams
6. Match timing to voiceover
7. Generate contact sheet for client review
8. Render final

**Time:** 1-2 hours (vs 4-6 hours manual)

### Workflow 3: Social Content Batch (5-10 videos)
1. Generate base AI renders
2. Run timing-adjuster.py on all clips (batch mode)
3. Import into Remotion template
4. Swap text/colors for each variant
5. Render all in queue

**Time:** 2-3 hours for full batch (vs 1-2 days manual)

---

## Troubleshooting

**"Template doesn't match my brand"**
- Templates are starting points. Change fonts, colors, animation curves in the component props.
- If it needs more than tweaking, build a custom template from the same structure.

**"Remotion render is slow"**
- Use `npx remotion render --frames` to render in parallel
- Reduce preview resolution in Studio mode
- Consider rendering proxies for client review, full res only for final

**"ffmpeg script errors"**
- Check ffmpeg is installed: `ffmpeg -version`
- Scripts require Python 3.8+
- Check input file path is correct (use absolute paths if unsure)

**"After Effects expression not working"**
- Make sure Expresso plugin is installed
- Check expression syntax (AE is picky about semicolons, parentheses)
- Some expressions need specific layer types (text, shape, etc.)
