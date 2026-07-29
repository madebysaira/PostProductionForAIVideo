# Before/After Notes

Real examples showing raw AI render vs polished with these templates.

## Example 1: Tanishq Jewelry Ad

**Brief:** 30-second Instagram ad for new jewelry collection. AI-generated product shots need branded text overlays, timing adjustments, and logo watermark.

**Raw AI render (from Kling):**
- 4 product shots, each ~5 seconds
- No text, no branding
- Timing doesn't match music bed (needs to be exactly 30s)
- Color slightly inconsistent between shots

**Polished with templates:**
- Imported into remotion-brand-video template
- Added text overlays: "22K Gold", "Handcrafted", "New Collection"
- Added Tanishq logo watermark (bottom right)
- Adjusted timing: 6s per shot + 2s intro + 2s outro = 30s total
- Applied color grading preset for warm gold tones
- Added fade transitions between shots

**Time breakdown:**
- Raw AI gen: 15 minutes (Kling)
- Post-production with template: 25 minutes
- Total: 40 minutes vs 3-4 hours manual

**What the template handled:**
- Text overlay positioning and animation
- Timing controls (stretch/compress to match music)
- Logo placement
- Export settings for Instagram (1080x1080, H.264, 15 Mbps)

**What needed manual touch:**
- Choosing which shots to use (creative decision)
- Exact wording on text overlays (client preference)
- Color grading tweaks (gold needed warmer tone than preset)

---

## Example 2: Horlicks Social Content

**Brief:** 15-second vertical video for Instagram Reels. AI-generated lifestyle shots need text callouts and brand colors.

**Raw AI render (from Runway):**
- 3 lifestyle scenes, vertical 9:16
- Good quality but no branding
- No text for key messages

**Polished with templates:**
- Used remotion-explainer template structure
- Added text callouts: "Immunity Support", "Essential Vitamins", "Daily Nutrition"
- Applied Horlicks brand colors (blue/orange)
- Added chapter markers for each benefit
- Exported for Reels (1080x1920)

**Time:** 20 minutes with template vs 2+ hours building from scratch

---

## Example 3: Vox-Style Explainer

**Brief:** 2-minute explainer on "How AI Video Works" for YouTube. Mix of AI renders, screen recordings, and diagrams.

**Raw materials:**
- 5 AI-generated scene renders (various lengths)
- 3 screen recordings of tools
- Voiceover track (2:15 duration)

**Polished with templates:**
- Used scene-detector.py to auto-detect cuts in AI renders
- Imported scene JSON into Remotion for precise timing
- Used explainer template for callouts and diagrams
- Matched all clips to voiceover timing using timing-adjuster.py
- Added lower thirds for tool names
- Generated contact sheet for client review before final render

**Time:** 45 minutes vs 3-4 hours manual AE work

**Client feedback:** "Looks professional, exactly what we needed for the channel launch."

---

## Common Patterns

**What templates consistently speed up:**
- Text overlay placement and animation
- Timing adjustments to match audio
- Export settings (no more guessing codecs/bitrate)
- Contact sheet generation for review

**What always needs creative input:**
- Which shots to use
- Exact text wording
- Color/brand alignment
- Pacing decisions (fast cuts vs slow builds)

**Bottom line:** Templates handle the repetitive 80%. You focus on the creative 20% that clients actually care about.
