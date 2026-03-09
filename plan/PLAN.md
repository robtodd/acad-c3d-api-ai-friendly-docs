# Implementation Plan

## Overview

Crawl the Autodesk help site (`help.autodesk.com`) for the **AutoCAD Managed .NET API** and **Civil 3D .NET API** reference documentation (versions 2023–2026), convert HTML pages to Markdown, organize them locally by version and namespace, and remap all internal links to the local file structure.

---

## 1. Source URL Structure

### AutoCAD .NET API (OARX)

| Item | Pattern |
|---|---|
| Base URL | `https://help.autodesk.com/view/OARX/{version}/ENU/` |
| Namespace page | `?guid=OARX-ManagedRefGuide-{Namespace}` |
| Type detail page | `?guid=OARX-ManagedRefGuide-{Namespace}_{TypeName}` |

GUID segments use underscores in place of dots (e.g., `Autodesk_AutoCAD_Runtime`).

**Known Namespaces (2025 — verify per version):**

- Autodesk.AutoCAD
- Autodesk.AutoCAD.AcInfoCenterConn
- Autodesk.AutoCAD.ApplicationServices
- Autodesk.AutoCAD.ApplicationServices.Core
- Autodesk.AutoCAD.BoundaryRepresentation
- Autodesk.AutoCAD.Colors
- Autodesk.AutoCAD.ComponentModel
- Autodesk.AutoCAD.Customization
- Autodesk.AutoCAD.DatabaseServices
- Autodesk.AutoCAD.DatabaseServices.Filters
- Autodesk.AutoCAD.DataExtraction
- Autodesk.AutoCAD.EditorInput
- Autodesk.AutoCAD.Geometry
- Autodesk.AutoCAD.GraphicsInterface
- Autodesk.AutoCAD.GraphicsSystem
- Autodesk.AutoCAD.LayerManager
- Autodesk.AutoCAD.PlottingServices
- Autodesk.AutoCAD.Publishing
- Autodesk.AutoCAD.Ribbon
- Autodesk.AutoCAD.Runtime
- Autodesk.AutoCAD.Windows
- Autodesk.AutoCAD.Windows.BGPublish
- Autodesk.AutoCAD.Windows.ToolPalette
- Autodesk.Windows
- Autodesk.Windows.Forms
- Autodesk.Windows.Media
- Autodesk.Windows.Palettes
- Autodesk.Windows.Palettes.Controls
- Autodesk.Windows.Themes
- Autodesk.Windows.ToolBars

### Civil 3D .NET API (CIV3D)

| Item | Pattern |
|---|---|
| Base URL | `https://help.autodesk.com/view/CIV3D/{version}/ENU/` |
| Reference entry point | `https://www.autodesk.com/civil3d-developer-net-reference-{version}` (redirects) |
| Namespace page | `?guid={hex-guid}` (e.g., `89ffd413-aada-d770-e322-89dfa7b99369`) |
| Type detail page | `?guid={hex-guid}` |

Civil 3D uses opaque hex GUIDs — URLs **cannot** be constructed programmatically; they must be discovered by crawling from each namespace page.

**Known Namespaces (2025 — verify per version):**

- Autodesk.Civil
- Autodesk.Civil.ApplicationServices
- Autodesk.Civil.DatabaseServices
- Autodesk.Civil.DatabaseServices.Styles
- Autodesk.Civil.DataShortcuts
- Autodesk.Civil.Runtime
- Autodesk.Civil.Settings

---

## 2. Target Local Folder Structure

```
docs/
├── autocad/
│   ├── 2023/
│   │   ├── Autodesk.AutoCAD/
│   │   │   └── _index.md                          ← namespace overview
│   │   ├── Autodesk.AutoCAD.Runtime/
│   │   │   ├── _index.md                          ← namespace overview
│   │   │   ├── CommandMethodAttribute.md           ← class detail
│   │   │   ├── CommandFlags.md                     ← enum detail
│   │   │   ├── IExtensionApplication.md            ← interface detail
│   │   │   └── ...
│   │   └── ...per namespace
│   ├── 2024/
│   ├── 2025/
│   └── 2026/
├── civil3d/
│   ├── 2023/
│   │   ├── Autodesk.Civil/
│   │   │   ├── _index.md
│   │   │   ├── AlignmentDesignCheck.md
│   │   │   └── ...
│   │   ├── Autodesk.Civil.DatabaseServices/
│   │   └── ...per namespace
│   ├── 2024/
│   ├── 2025/
│   └── 2026/
```

### File Naming Conventions

| Page Type | Filename |
|---|---|
| Namespace overview | `_index.md` |
| Class | `{ClassName}.md` |
| Enumeration | `{EnumName}.md` |
| Interface | `{InterfaceName}.md` |
| Delegate / Type | `{TypeName}.md` |
| Generic types | Angle brackets stripped or replaced: `Property_T.md` |

Filenames use the **short type name** (not fully-qualified) since the namespace folder provides context. Characters illegal in filenames (`< > : " / \ | ? *`) are replaced with `_`.

---

## 3. Crawling Strategy

### Phase 1 — Discover Namespace URLs

For each product × version combination (8 total):

1. **AutoCAD:** Fetch any known namespace page (e.g., `Autodesk.AutoCAD.Runtime`). The sidebar/footer "Additional Links" section lists all sibling namespace URLs. Scrape that list to get every namespace URL for the version.
2. **Civil 3D:** Start from the reference entry point redirect URL. The root namespace page (`Autodesk.Civil`) footer lists all child namespace URLs with their hex GUIDs. Collect them.

Store a manifest: `{ product, version, namespace, url }`.

### Phase 2 — Discover Type URLs

For each namespace URL:

1. Fetch the namespace page.
2. Parse the Classes, Enumerations, Interfaces, and Types/Delegates tables.
3. Extract the link (`href`) for each type.
4. Append to manifest: `{ product, version, namespace, typeName, typeKind, url }`.

### Phase 3 — Download & Convert

For each entry in the manifest:

1. Fetch the HTML page.
2. Extract the main content area (skip navigation chrome, footer boilerplate, "Was this information helpful?" section).
3. Convert HTML to Markdown using a library (e.g., Turndown for JS, markdownify / html2text for Python).
4. Write the `.md` file to the local path defined in Section 2.

### Phase 4 — Link Remapping

After all pages are downloaded:

1. Build a **URL → local path** lookup from the manifest.
2. For each `.md` file, scan for links matching `help.autodesk.com` patterns.
3. Replace with relative paths to the corresponding local `.md` file.
4. Links to pages outside the crawl scope (e.g., Developer's Guide, external sites) are left as absolute URLs.

---

## 4. Markdown Content Format

Each generated `.md` file should follow this structure:

### Namespace `_index.md`

```markdown
# {Namespace} Namespace

{Description}

**DLL:** {Assembly name(s)}

## Classes

| Class | Description |
|---|---|
| [{ClassName}](./{ClassName}.md) | {Description} |

## Enumerations

| Enumeration | Description |
|---|---|
| [{EnumName}](./{EnumName}.md) | {Description} |

## Interfaces
...

## Delegates
...
```

### Type Detail Page (`{TypeName}.md`)

```markdown
# {TypeName} {Kind}

**Namespace:** [{Namespace}](./_index.md)
**Assembly:** {DLL}

{Description}

## Syntax

\`\`\`csharp
{declaration}
\`\`\`

## Constructors
...

## Properties

| Property | Description |
|---|---|
| {Name} | {Description} |

## Methods

| Method | Description |
|---|---|
| {Name} | {Description} |

## Events
...

## Remarks
...

## Examples
...
```

---

## 5. Technology & Dependencies

| Concern | Choice | Rationale |
|---|---|---|
| Language | Python 3.11+ | Rich HTTP / HTML libraries |
| HTTP client | `httpx` or `aiohttp` | Async support for parallel fetches |
| HTML parsing | `beautifulsoup4` + `lxml` | Robust HTML extraction |
| HTML → Markdown | `markdownify` | Produces clean Markdown from HTML |
| Rate limiting | 2–3 requests/sec with back-off | Respect Autodesk servers |
| Configuration | YAML or JSON config file | Define products, versions, base URLs |
| Output | Flat `.md` files on disk | Easy to consume by editors & agents |

---

## 6. Implementation Steps

### Step 1 — Project Setup

- Initialize Python project with `pyproject.toml`.
- Install dependencies: `httpx`, `beautifulsoup4`, `lxml`, `markdownify`, `pyyaml`.
- Create config file defining products, versions, and seed URLs.

### Step 2 — Build Crawler Module (`crawler.py`)

- Async HTTP client with configurable concurrency and rate limiting.
- Retry logic with exponential back-off for transient failures.
- Response caching (save raw HTML to a temp cache directory) to allow re-runs without re-downloading.

### Step 3 — Build Parser Module (`parser.py`)

- **AutoCAD parser:** extract content from the OARX page layout.
- **Civil 3D parser:** extract content from the CIV3D page layout.
- Both parsers extract:
  - Page title / type name
  - Namespace
  - DLL / assembly info
  - Description
  - Tables (classes, enums, properties, methods, events, etc.)
  - Code examples
  - Links to related pages

### Step 4 — Build Converter Module (`converter.py`)

- Convert parsed HTML content to Markdown following the format in Section 4.
- Strip navigation boilerplate, ads, feedback widgets.
- Normalize table formatting.
- Preserve code blocks.

### Step 5 — Build Link Remapper (`linker.py`)

- After all files are written, scan every `.md` file.
- Replace absolute `help.autodesk.com` URLs with relative local paths.
- Handle cross-namespace links (e.g., a Civil 3D type referencing an AutoCAD base class).
- Leave external URLs unchanged.

### Step 6 — Build Orchestrator (`main.py`)

- Read config.
- Phase 1: discover namespaces → write manifest.
- Phase 2: discover types → update manifest.
- Phase 3: download & convert → write `.md` files.
- Phase 4: remap links.
- Log progress and errors.
- Support incremental runs (skip already-downloaded pages).

### Step 7 — Validation & Testing

- Verify all namespace pages have been crawled (compare against known namespace lists).
- Verify no broken local links in generated Markdown.
- Spot-check converted pages against the original HTML for fidelity.
- Check that generic type names are handled correctly in filenames.

---

## 7. Configuration File

```yaml
# config.yaml
products:
  - name: autocad
    product_code: OARX
    versions: [2023, 2024, 2025, 2026]
    guid_pattern: "OARX-ManagedRefGuide-{namespace_underscored}"
    base_url: "https://help.autodesk.com/view/OARX/{version}/ENU/"

  - name: civil3d
    product_code: CIV3D
    versions: [2023, 2024, 2025, 2026]
    seed_urls:
      2023: "https://www.autodesk.com/civil3d-developer-net-reference-2023"
      2024: "https://www.autodesk.com/civil3d-developer-net-reference-2024"
      2025: "https://www.autodesk.com/civil3d-developer-net-reference-2025"
      2026: "https://www.autodesk.com/civil3d-developer-net-reference-2026"
    base_url: "https://help.autodesk.com/view/CIV3D/{version}/ENU/"

output_dir: "./docs"
cache_dir: "./.cache"
concurrency: 3
delay_seconds: 0.4
```

---

## 8. Edge Cases & Risks

| Risk | Mitigation |
|---|---|
| Autodesk changes page layout between versions | Parse each version independently; detect layout variations and fall back to raw-text extraction |
| Pages return 404 for older versions | Log and skip; do not fail the entire run |
| Generic type names with `<>` characters | Sanitize filenames; maintain a mapping from sanitized name → original |
| Very large namespaces (e.g., `DatabaseServices` with hundreds of types) | No special handling needed — flat file list per namespace folder |
| Rate limiting / IP blocking | Conservative concurrency (3 parallel), 400 ms delay between requests, honor `Retry-After` headers |
| Civil 3D GUID discovery may miss namespaces | Cross-reference footer links on multiple pages; log namespaces found vs. expected |
| Duplicate type names across namespaces | Not an issue — each namespace is its own folder |
| Content behind JavaScript rendering | Autodesk help pages are server-rendered; standard HTTP fetch is sufficient |
| Licensing | Autodesk docs are CC BY-NC-SA 3.0; include attribution in output |

---

## 9. Estimated Scope

| Metric | Approximate |
|---|---|
| Products | 2 (AutoCAD, Civil 3D) |
| Versions per product | 4 (2023–2026) |
| AutoCAD namespaces | ~30 |
| Civil 3D namespaces | ~7 |
| Types per namespace (avg) | 20–200 |
| Total pages to crawl | ~5,000–15,000 |
| Output `.md` files | ~5,000–15,000 |

---

## 10. Deliverables

1. **Python crawler application** — fully automated, config-driven.
2. **`docs/` directory** — local Markdown mirror organized by product → version → namespace → type.
3. **Manifest file** (`manifest.json`) — complete index of crawled URLs mapped to local paths.
4. **Validation report** — summary of crawl completeness, broken links, and any errors encountered.
