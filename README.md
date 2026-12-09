## Release history

- **v2.1 (9 December 2026):** Removed X-ray annotation controls and overlays on slides 2 and 9, and the illustrated model box on slide 14.
- **v2.2 (9 December 2026):** Refined the visual system with one teal accent, neutral surfaces, clearer typography, and more spacing.

# Adult tibial shaft fractures — teaching site

A 16-slide, case-led teaching presentation for interns and medical officers by Kyle Bryce Khedun. Intended live teaching time: 20–25 minutes. The presentation also works as a self-paced mobile site. Presenter notes are supplied separately as a [printable PDF](output/pdf/Adult-tibial-shaft-fractures-speaker-notes.pdf) and [editable Markdown](speaker-notes.md); neither is served by the website.

## Local preview

From the repository root, preview the same repository subpath GitHub Pages will use:

```sh
mkdir -p /tmp/ortho-pages-preview
ln -s "$PWD/docs" /tmp/ortho-pages-preview/ortho-website
python3 -m http.server 8000 --directory /tmp/ortho-pages-preview
```

Open `http://localhost:8000/ortho-website/`. Assets use relative paths, so the site works below the GitHub Pages repository URL. It has no backend or runtime network requests; the viewer dependency, GLBs and images are local.

Use **Previous / Next**, the chapter menu, or **Left / Right** arrow keys. Individual slides have direct URLs such as `docs/#slide=limb-threats`. Open `docs/?print=1` (also linked in the chapter menu) to print every slide with static 3D fallbacks. Browser printing from a slide also expands the full deck. The separate presenter PDF includes dated source links.

## GitHub Pages setup

GitHub Pages publishes the `pages-preview` branch. The preserved v1 site remains at **https://khedun-digital.github.io/ortho-website/**. Preview builds are available at **/version-2/**, **/version-2-1/**, and **/version-2-2/** under that address. Source branches are `version-2`, `version-2.1`, and `version-2.2`; `main` and `version-1` remain the v1 source. All navigation uses URL hashes and relative asset paths.

## Models and reproducibility

The normal model combines licensed BodyParts3D release 4.0 left tibia and fibula source OBJs. The five selectable fracture models—transverse, oblique, spiral, wedge and segmental—are **Illustrative 3D models** cut from that normal anatomy. They are not CT-derived. The revised spiral has a curved cut edge but remains a schematic approximation and needs clinician review, as do the wedge geometry and diagram labels. All six GLBs and labelled PNG fallbacks are checked into `docs/assets/models/`.

To regenerate:

```sh
python3 -m pip install trimesh numpy matplotlib pillow shapely
python3 tools/build_models.py
```

See [ASSET_CREDITS.md](ASSET_CREDITS.md) for per-file provenance, licences, modifications and the clinical image review.

## Clinical scope and review

The presenter notes cite AO/OTA 2018, AO Surgery Reference, BOASt 2017/2025/2026, NICE NG37, the South African Adult Hospital STG/EML updated September 2026, and a 2021 review on posterior malleolar injury. BOASt and NICE are UK guidance, not South African local policy. The facility-specific open-fracture antimicrobial protocol was unavailable. Drug choice, dose, interval, duration, allergy substitutions and renal adjustments require local confirmation. No fixed post-realignment follow-up imaging interval is asserted.

Kyle Bryce Khedun should review all clinical wording, model geometry and the compartment schematic before presenting. The opening radiograph's source does not certify projection, laterality or acquisition timing, and its low resolution limits detailed fracture classification. The motorbike vignette is explicitly fictional and separate from that image.

The five 3D patterns do not have individual, case-matched radiographs in this build. The one included two-view composite is an independent example. Other candidates were excluded because of visible identifiers or paediatric anatomy; see the asset review log.
