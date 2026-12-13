# The current Netflix ident: research pack for MICAF STUDIOS ident 01

Compiled 30 Nov 2026. Each claim carries one of these labels:
- **SOURCE**: stated on a page fetched today. The URL is in §9.
- **SECONDARY**: from a search summary or a wiki summary we could not check against the page.
- **MEASURED**: frame numbers from the `cinematic-ident` skill's study (17 Nov 2026), taken from a screen recording.
  For Netflix that study saw only a 720×540 thumbnail tile at 2–8 unique frames/s.
- **INFERRED**: our reading. It is not a fact about Netflix.

No Netflix video was downloaded or studied frame by frame for this pack. §8 says how to get a proper measurement.

---

## 1. Which ident is "the current Netflix ident"
| Version | Date | What it is | Label |
|---|---|---|---|
| **Theatrical / film logo** | Developed first. Premiered at Venice in front of *Roma* (2018). | Imaginary Forces' page: beams of coloured light travel through space and converge to form the logo. Hans Zimmer's score (≈ 16 s, commissioned Aug 2020) plays before Netflix films in cinemas. | SOURCE (IF page; Zimmer coverage) |
| **"Netflix Originals" series sting** | Live 1 Feb 2019 (*Russian Doll*, *Velvet Buzzsaw*) | The red N on black. The camera pushes into it, and the N breaks into an array of colours. Keeps the original two-beat "ta-dum" sound. | SOURCE (Netflix blog; CNBC) |
| Logo update "7th logo" | 29 Aug 2022 (per AVID wiki) | The N forms from lines, turns solid red and zooms out while lines pulse outward. Then the NETFLIX wordmark. Sound refresh credited to Antfood. | SECONDARY (wiki summary; Antfood's own page confirms only a sonic refresh) |
| **Per-title variants** | 2021 → 2026 | Stranger Things, Squid Game, Wednesday, Bridgerton, One Piece and more. The N is rebuilt from each show's world. Several are by Devastudios; One Piece S2 won a 2026 Clio bronze. | SECONDARY (AVID wiki) |
| Netflix Animation Studios | Nov 2025 | A red line swoops across black, then the red N appears over a reflective floor. CGI by State Design. | SECONDARY |

Netflix has made no clear announcement of a new main ident in 2025–26. The 2019 system (theatrical logo plus series
sting) is still the core, and show variants sit on top of it. **INFERRED.**

## 2. Beat by beat: the series sting (≈ 4 s)
From the `cinematic-ident` breakdown `09-endcard-and-tile-idents.md`. All values are MEASURED on the thumbnail tile.

| τ (s) | Beat |
|---|---|
| 0.1–0.4 | The red N appears on black. Its width grows from 3 % to 10 % of the frame at constant height, as the strokes arrive left to right in ≈ 0.3 s. |
| 0.5–1.4 | Readable hold with a slow push: height +8 % in 0.85 s. |
| 1.4–2.4 | The push accelerates: scale 1.08 → 1.21 → 1.33 → 1.51 → 1.76, roughly exponential. The strokes start to shred into streaks. |
| 2.4–3.05 | Through the letter. One stroke fills the frame height, then the frame is wall-to-wall **vertical bars of colour**: reds, pinks, oranges, then blues (OBSERVED). |
| 3.05–3.7 | The bars thin, separate and go out. |
| 4.0 | One red bar is left, then black. |

At rest the N is ≈ 38 % of picture height and the picture averages ≈ 2/255, so it is almost all black.

The skill turned this into a reusable curve, `scale(t) = exp(0.262·(t − 0.8)^1.85)`
(`ident_curves.py: push_through_scale`, fit within 3 %). It also gave the structure a name: **Archetype B, push-through
sting**.

## 3. Concept, in Netflix's and its makers' words (paraphrased)
- Netflix: the colours are inspired by the *"spectrum of stories, emotions, languages, fans and creators"* behind
  the brand (SOURCE, Netflix blog, 1 Feb 2019).
- Netflix: the old ident was the red logo on white. The new one is darker, to set a mood for an immersive, cinematic
  experience (SOURCE).
- Netflix: the change reflects how far its range of content and languages had grown in the five years since the
  last ident (SOURCE).
- Imaginary Forces: the N's ribbon suggests a storyline. Turning the ribbon into bright beams makes an emotional and
  narrative spectrum (SOURCE, IF project page).
- About two years in development (SOURCE: CNBC quoting a Netflix spokesperson via Fast Company).
- The colour bands came from show thumbnails turned sideways, "like records on a shelf". **UNVERIFIED**: it appeared
  only in a search summary, and no fetched page confirmed it.
- Design commentary says the ribbon fold gave the animators a story: draw the strip, fold it, fly through it.
  SECONDARY.

## 4. Who made it
- **Imaginary Forces**, with the Netflix brand team (SOURCE, IF "Netflix Originals" page).
  - Creative director: Michelle Dougherty.
  - CG supervisor: Meng-Yang Lu.
  - Lead animator: Evan Sexton.
  - A design phase and an animation team are also credited.
- Netflix's own posts name no agency.
- Sound "ta-dum": Todd Yellin (Netflix) with sound designer Lon Bender (SOURCE, the 20K podcast as reported).
  - It is built from Bender's wedding ring knocked on a cabinet, plus a slowed anvil.
  - Composer Charlie Campagna added a reversed electric-guitar bloom.
  - One sceptical article notes that Netflix never documented this origin itself.
- Theatrical score: **Hans Zimmer**, ≈ 16 s, built as a rising crescendo that resolves on the familiar two beats (SOURCE,
  coverage from Aug 2020).
- 2022 sonic refresh: **Antfood**. It kept the core of "ta-dum" and widened the toolkit for marketing (SOURCE, Antfood
  page).

## 5. The Netflix system (why it works). All INFERRED, from §1–4.
1. **The logo's construction drives the film.** The N is a folded ribbon, so the animation draws it, folds it and
   flies through it. Nothing in the ident is foreign to the mark.
2. **The mark has a secret material.** Inside the flat red is a spectrum, and the spectrum is the brand promise
   (variety). This is the skill's T-GRADE-10, one colour hides a spectrum.
3. **Mark-first when it plays often.** The series sting shows the N within 0.4 s and is gone in ≈ 4 s, so it never
   wears out. The theatrical version reverses the order: journey first, mark last. Long and short are one grammar run
   in two directions.
4. **A dark field and one colour.** Almost all black. The red is the only saturated thing until the spectrum.
5. **Two beats of sound sit on two events.** The sonic logo is as recognisable as the picture, and the picture's main
   event is cut to it.
6. **It is a system, not a film.** There is a core sting, a theatrical cut, a sound kit, and per-title skins in which
   the world of the show rebuilds the N. Only the grammar stays fixed: N, push or form, colour, two beats.

## 6. What MICAF takes and what it must not take
**Take (the grammar):**
- Archetype B, with a theatrical counterpart.
- The mark's own construction drives the motion.
- One brand colour opens into a spectrum.
- A dark cinematic field.
- A sonic logo on picture events.
- Short and long versions plus a variant scheme.

**Do not take (the trademark), per `cinematic-ident` rule 1:**
- the N or a ribbon fold;
- Netflix red #E50914 as a field colour;
- the signature image of **wall-to-wall vertical multicolour bars**;
- the "ta-dum" rhythm or timbre;
- any Netflix frames in any deliverable or model input.

**The MICAF difference (INFERRED, developed in PLAN.md):**
- Netflix's spectrum lives *in the ink* (the red ribbon). MICAF's mark already carries a red→orange gradient.
- MICAF's most distinctive feature is the **cut**, the V-notch and two slashes that the white paper shows through.
- On a black field, those white cuts can *be* light. So the MICAF spectrum lives *in the cut*, not in the ink. It
  shows as warm light-blades at the mark's own 45° and ≈ 56° angles, never vertical bars.

## 7. Related studio-ident evidence already in this repo
- `~/.claude/skills/cinematic-ident/references/archetypes.md`: Archetype B (beat table, what it needs, how it fails)
  and J (journey → join → assembly) for the theatrical version.
- Techniques: T-CAM-08 push through, T-GRADE-10 one colour hides a spectrum, T-LIGHT-11 hairline open, T-LIGHT-05
  rim-first, T-LIGHT-08 light at the focal point, T-EDIT-05 hidden joins, T-EDIT-01 sequential ending, T-HOLD-01
  living hold.
- `KNOWLEDGE_BASE/MASTER_IDENT_REFERENCES/WB_01_*`: how this studio studied a master ident from a screen recording
  the Director supplied. That route is in §8.
- `lessons/INDEX.md`: 96 lessons. The ones that matter here are listed in PLAN.md, "Lessons applied".

## 8. Not established, and how to establish it
- **Frame-level timing of the full-size sting and the theatrical logo.** Only the thumbnail tile was measured, and the
  theatrical visuals are SECONDARY.
  - Route: the Director supplies screen recordings, as for WB_01.
  - They are kept in `KNOWLEDGE_BASE/MASTER_IDENT_REFERENCES/_private_study_media/` (private study only), then
    measured with `measure_clip.py` / `clip_sheet.py` / REA-Video into a `NF_01_netflix_ident/` study.
  - We did not download anything from YouTube or Vimeo; Vimeo also showed a bot check.
- **Audio.** No audio has been analysed. The skill has no audio evidence.
- **The 2022 "7th logo"** beats and the Antfood sound: wiki summary only.
- **The colour-sourcing method** ("thumbnails turned sideways"): unverified.

## 9. Sources (fetched 30 Nov 2026)
| # | Source | Status |
|---|---|---|
| S1 | Netflix, "Your new Netflix ident animation, cue Netflix sound", 1 Feb 2019. [about.netflix.com](https://about.netflix.com/en/news/your-new-netflix-ident-animation-cue-netflix-sound) (301 from media.netflix.com) | fetched, full text |
| S2 | Imaginary Forces, "Netflix Originals". [imaginaryforces.com/project/netflix-originals](https://imaginaryforces.com/project/netflix-originals) | fetched |
| S3 | Imaginary Forces, "Netflix". [imaginaryforces.com/project/netflix](https://imaginaryforces.com/project/netflix) | fetched |
| S4 | CNBC, 1 Feb 2019. [cnbc.com](https://www.cnbc.com/2019/02/01/heres-netflixs-new-intro-that-the-company-worked-on-for-two-years.html) | fetched |
| S5 | It's Nice That, 4 Feb 2019. [itsnicethat.com](https://www.itsnicethat.com/news/netflix-originals-new-ident-graphic-design-040219) | fetched |
| S6 | Creative Bloq, 4 Feb 2019. [creativebloq.com](https://www.creativebloq.com/news/netflix-channels-the-magic-of-the-cinema-in-new-ident) | header only (body truncated) |
| S7 | Audiovisual Identity Database, "Netflix (streaming service)". [avid.wiki](https://www.avid.wiki/Netflix_(streaming_service)) | fetched; 6th/7th-logo sections read only as a summary (SECONDARY) |
| S8 | Hans Zimmer theatrical version, Aug 2020: [Engadget](https://www.engadget.com/netflix-hans-zimmer-extended-ta-dum-intro-animation-123546424.html), [MPA](https://www.motionpictures.org/2020/08/hans-zimmer-extended-netflixs-signature-ba-dum-sound-for-theaters/) | search results only |
| S9 | "Ta-dum" origin: [Yahoo/20K report](https://news.yahoo.com/netflix-ta-dum-sound-almost-120045836.html), [MusicRadar](https://www.musicradar.com/news/the-netflix-ta-dum-sound-features-a-reversed-electric-guitar-sample-that-was-created-using-90s-effect-pedals), [20K episode](https://www.20k.org/episodes/netflix) | search results only |
| S10 | Antfood, Netflix sonic brand. [antfood.com/work/netflix](https://www.antfood.com/work/netflix) | search result only |
| S11 | Variety, 2019 ([link](https://variety.com/2019/digital/news/netflix-new-logo-animation-exploding-colors-1203125961/)) | not read (redirect to another host) |
| S12 | Creative Review, "Netflix updates its ident" ([link](https://www.creativereview.co.uk/netflix-updates-its-ident/)) | HTTP 403, not read |
| S13 | Vimeo 315781345 (IF reel) | bot check, not read |
