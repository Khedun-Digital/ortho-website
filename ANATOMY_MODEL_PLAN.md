# Optional soft-tissue layers for slide 3

## Current baseline

The current slide 3 viewer loads one locally hosted 59 KB GLB with the left tibia and fibula. Slide 5 reuses the same `<model-viewer>` component and swaps among six locally hosted fracture GLBs. Version 2 keeps that setup and changes long labels to optional numbered markers with a text key. The largest fracture GLB is about 66 KB; the revised spiral is about 62 KB.

## Proposed next step

1. **Start with a verified structure list and source.** Add the four compartment groups, a few high-value muscles (tibialis anterior, extensor hallucis longus, peroneus longus/brevis, gastrocnemius, soleus, tibialis posterior, flexor hallucis longus), the anterior/posterior tibial and peroneal arteries, and the deep/superficial peroneal and tibial nerves. Keep ligaments out of the first mid-shaft layer because the teaching focus is the shaft and compartments; add knee or ankle ligaments only with a dedicated joint view.
2. **Register everything to the left-sided bone mesh.** Verify source laterality, scale, axis orientation, names, and spatial relation in anterior, lateral, and cross-sectional views. Do not infer soft-tissue positions from the current bone-only asset. Get clinician sign-off on the structure list and placement.
3. **Use simple anatomy layers.** Default to bones only. Add controls for muscles, vessels, and nerves, with one group visible at a time to avoid clutter. Keep every structure name in a searchable text list; render at most a few small, numbered markers for the selected group. Provide a no-3D text equivalent.
4. **Load optional geometry only when requested.** Keep the initial slide 3 transfer near today's 59 KB bone GLB plus the already shared viewer script. Fetch a compressed low-detail layer only on its first selection and cache it for later toggles. Target under 500 KB per optional layer and under 1.5 MB total added anatomy. Test on a mid-range phone and revise the budget if interaction slows.
5. **Choose the engine after a small prototype.** `<model-viewer>` is sufficient for the current single-GLB bone and fracture views. A prototype can test whether one GLB with selectable meshes can be controlled cleanly. If fine-grained visibility or highlighting is awkward, move only slide 3 to a Three.js scene with lazy-loaded GLBs, shared camera presets, and the same accessible list. Slide 5 can adopt the same scene component later, but it does not need soft-tissue layers.
6. **Measure before expanding.** Track compressed transfer size, first render time, memory, and frame rate on desktop and mobile. Avoid importing an entire anatomical atlas when only a small teaching subset is needed.

## Review gates

- Compare the surface anatomy and axial relationships with a named anatomical reference and the user-supplied slide 4 image. Resolve conflicting labels before teaching.
- Verify licence and attribution for any added mesh source and for the supplied slide 4 illustration before broader reuse.
- Check the text list and toggles with keyboard and screen reader access.
- Confirm that the bone-only view still loads and that slide 5 fracture selection still works when optional layers fail to load.

References: [NCBI Bookshelf, posterior tibial artery and compartments](https://www.ncbi.nlm.nih.gov/books/NBK536981/), [AO Surgery Reference, spiral tibial shaft fracture](https://surgeryreference.aofoundation.org/orthopedic-trauma/adult-trauma/tibial-shaft/simple-spiral/definition), [model-viewer annotations](https://modelviewer.dev/examples/annotations.html).
