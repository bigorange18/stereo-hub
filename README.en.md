# stereo-hub

A **literature knowledge graph** and **milestone timeline** for stereo vision — binocular stereo, event-camera stereo, and video / temporal stereo.

One self-contained page: 104 papers, 381 intra-corpus citations, 60 external foundations and 37 hand-curated milestones, rendered as a clickable, filterable graph. No build tools, no network, no dependencies.

- Live: <https://bigorange18.github.io/stereo-hub/> — published by `.github/workflows/pages.yml` on every push to `main` (**Settings → Pages → Source** = `GitHub Actions`)
- Local: open `index.html` in a browser.
- 中文说明：[README.md](README.md)

## Five views

| View | Question it answers | Data |
| :--- | :--- | :--- |
| **Citation timeline** | Who cites whom, and how the field grew | `papers[]` + `cites[]` |
| **Method families** | Yearly output of each method family | `papers[].f` / `l` |
| **Dataset adoption** | Which datasets keep being reused | `papers[].d` + `datasets[]` |
| **External foundations** | The work the corpus inherits from outside, and what retrieval missed | `ext[]` + `grounds[]` |
| **Milestones** | Which steps actually changed how people work | `milestones.json` |

Click any node, bar or milestone to open its detail panel; one-hop neighbours are highlighted and everything else fades. IDs (`pX`, `eXXXXXX`, `mYYYY-slug`) are shared across views. Hash links work: `#cite`, `#family`, `#dataset`, `#ext`, `#mile`.

## Layout

```
index.html               single-page app (GitHub Pages entry); two data blocks are injected
data/kg.json             corpus: papers, citations, external works, datasets, families
data/milestones.json     milestones: tracks, eras, nodes
docs/schema.md           data format reference (hand-written)
docs/{corpus,foundations,milestones}.md   generated reports
scripts/build.py         validate -> inject data -> regenerate docs
scripts/export.py        reverse: index.html -> data/kg.json
.github/workflows/check.yml
```

## Workflow

`data/` is the single source of truth; `index.html` and the generated reports are renderings of it.

```bash
python scripts/build.py           # validate, inject, regenerate docs
python scripts/build.py --check   # CI: fail if page / docs are out of sync with data/
python scripts/export.py          # reverse-extract the page back into data/kg.json
```

Python 3.7+, standard library only, UTF-8 without BOM, LF endings. The two data blocks in `index.html` (between `/*<KG>*/ … /*</KG>*/` and `/*<MG>*/ … /*</MG>*/`) are generated — edit JSON, not the page.

The build refuses to write anything when validation fails: unique paper ids, complete fields, `c`/`o` consistent with `cites[]`, resolvable `grounds[]` and milestone `ref`s, ascending milestone years inside contiguous eras, and exactly one occurrence of each data marker.

## Numbers

| Item | Value |
| :--- | ---: |
| Papers | 104 (67 event-camera stereo · 37 temporal / video stereo) |
| Intra-corpus citations | 381 |
| External foundations | 60 (6 marked as retrieval gaps) |
| Datasets / method families | 14 / 8 |
| Full texts available | 46 |
| Milestones | 37 nodes · 6 eras · 5 tracks |

## Milestones

A node enters the timeline only if it (a) introduced a paradigm later reused, (b) provided a long-lived baseline or benchmark, (c) opened a new sub-direction, or (d) made a new kind of data usable. Years follow formal publication, which may differ from OpenAlex metadata by one year. Tracks: general stereo, event-camera stereo, temporal / video stereo, sensors, datasets & benchmarks.

## Data format

See [docs/schema.md](docs/schema.md) (Chinese) for every field and its constraints.
