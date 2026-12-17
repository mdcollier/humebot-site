# humebot-site

This repository contains **only the public website of the Modern Philosophy Reading Desk** (published as the HumeBot
project website until November 2026; the repository keeps its original name and address). It is a small static site:
- HTML and CSS only, with one inline SVG diagram in two layouts;
- no build step, framework or scripts on the site; `tools/harness_diagram_current.py` (standard-library Python, run by hand) generates the current HumeBot diagram inlined in `how-it-works.html`, and `tools/harness_diagram.py` regenerated the November 2026 diagram kept in `assets/diagram/`; the six PDF reports in `reports/` are built by hand from their Markdown sources with `tools/reports/build_reports.py` (Python with `markdown`, `pypdf` and Playwright's Chrome);
- two typefaces served from this site, Newsreader and Schibsted Grotesk, under the SIL Open Font License (`assets/fonts/`, with their licences);
- no analytics, cookies or forms.

Open `index.html` locally to preview it, or serve the directory with any static file server.

It is **separate from the HumeBot research and development repository**, which is not public. Nothing from that
repository is copied here wholesale.

## Rules for this repository

- **Substantive project claims are curated manually.** Every factual statement on the site is written by hand from
  project documents, checked against them, and published only with the faculty lead's approval; see
  `PUBLIC_CONTENT_SOURCES.md`.
- **Website content is never generated automatically from internal repository material.** That means no raw traces, prompts,
  schemas, decision logs, study records or internal paths.
- **No student data belongs in this repository**, ever.
- **No unpublished course materials or internal research records.** That includes lecture notes, evaluation records and
  decoding keys.
- **Screenshots and recordings** only if they show synthetic data and have been reviewed for release.
- No credentials, tokens or configuration secrets belong here.
- **HumeBot is an academic project.** The website must not imply external research funding, project sponsorship,
  institutional endorsement, official University status or formal research partnerships beyond those established by
  the project record. Accurate acknowledgments of computational resources and institutional access arrangements are
  appropriate. It uses no University names, marks or logos beyond plain reference.

## Structure (Version 4)

| file | purpose |
|---|---|
| `index.html` | Overview: the opening question and the Reading Desk film, AI and philosophical inquiry with the idea behind the design, the two complementary programmes, the four principles with examples, status and contact |
| `reading-desk.html` | Reading Desk: the six stages of inquiry, and an illustrated account of the environment's principal features, with views of the development application, privacy commitments and status |
| `how-it-works.html` | HumeBot: the original research programme, what it investigates, the normative harness and its research diagram, principal findings, the Reading Desk's answering for six philosophers, research status |
| `demo.html` | Demonstrations: the Modern Philosophy Reading Desk demonstration (December 2026) and the HumeBot Demonstration (November 2026) |
| `reading-desk-demo-transcript.html`, `demo-transcript.html` | Descriptive transcripts of the two films |
| `demo-details.html` | About the HumeBot Demonstration film, with the 8 November recording of the development build |
| `reports.html` | Research: the six HumeBot Research Reports with dated notes, four central ideas, HumeBot's research and the Reading Desk's design, and where the research stands |
| `report-notes.html` | Editorial notes on the six HumeBot Research Reports, with the November 2026 harness diagram |
| `sources.html` | Scholarly texts and sources: editions, copies and page-image sources of the course's works |
| `readiness.html` | Development and classroom readiness |
| `reports/`, `tools/reports/` | The six HumeBot Research Reports (Version 1.0 PDFs, unchanged), their sources and the report builder |
| `open-weight-research.html` | Open-Weight Model Research, a dated research record, linked from HumeBot and Research |
| `about.html`, `evidence.html`, `status.html`, `university-it.html` | Superseded-page notices |
| `assets/reading-desk-demo/` | The Reading Desk demonstration film, its captions and its two posters |
| `assets/screenshots/reading-desk/` | Screenshots of the development application on the Reading Desk page, synthetic data only |
| `assets/demo-v1/`, `assets/demo/` | The HumeBot Demonstration film and the 8 November recording |
| `assets/diagram/`, `tools/harness_diagram.py` | The harness diagram as published in November 2026 and the script that generated it |
| `tools/harness_diagram_current.py` | The script that generates the current HumeBot diagram |
| `assets/fonts/` | The site's two typefaces (WOFF2, Latin subsets), their licences and sources |

## History

- **2026-09-24.** Initial site: six pages and a one-page executive brief for University IT.
- **2026-11 (V1).** Reorganized as a single research-project home page; the earlier pages became superseded-page notices;
  the executive brief was withdrawn; a screenshot gallery and an Open-Weight Model Research page were added.
- **2026-11 (V2).** Reorganized into four pages, Home, How It Works, Demo and Reports, for an introduction to University IT
  and cloud-infrastructure colleagues; the governing educational principle added; a recorded demonstration added.

- **2026-11-11 (V2.5).** The Demo page reduced to the narrated conceptual demonstration; its background and the earlier
  recording moved to a new background page; a descriptive transcript page added.
- **2026-11-13 (V2.6).** The conceptual demonstration replaced by Demo V1, a narrated development preview of HumeBot's
  architecture and the Reading Desk; the Demo, transcript and background pages rewritten for it.

- **2026-11-30 (V3).** The site becomes the website of the Modern Philosophy Reading Desk: Overview, Reading Desk,
  HumeBot, Demonstration and Research, with supporting pages for sources, editorial notes and readiness. HumeBot is kept
  as a continuing research programme, and the HumeBot Demonstration film is retained.

- **2026-12-01 (Version 4).** The Reading Desk demonstration added, and the Demonstration page renamed
  Demonstrations, presenting both films; the Reading Desk page rewritten as an illustrated account of the environment's
  features; the HumeBot page streamlined, with a current diagram of the research architecture (the November 2026 diagram
  is kept in the editorial notes); the Overview's demonstration section replaced by a short introduction to the two films;
  the planned Spring 2027 introduction recorded on the Overview, Reading Desk and readiness pages.
- **2026-12-04.** The Reading Desk demonstration of 1 December 2026 replaced by the faculty-approved
  demonstration of 4 December 2026 (4 min 50 s), which follows a student preparing for a philosophy class and illustrates
  the four principles that guide the Reading Desk's design, with its captions, poster and a new descriptive transcript;
  the Demonstrations page's film section rewritten for it, and its length and description updated on the Overview and
  Reading Desk pages.
- **2026-12-04.** A second editorial and visual pass across the principal pages: the Overview opens with the
  demonstration's question, a short introduction and the film, then the two research programs, the four principles
  with examples, and the idea behind the design; the Reading Desk page follows a course's activities, with images from
  the December 2026 demonstration; the HumeBot page explains why its question matters and how the system works before
  naming the normative harness, and adds a section on extending the approach beyond Hume; the Research page sets out
  four central ideas and five strands of research; detailed status is gathered on the readiness page, linked from
  every page's footer. The six Version 1.0 report PDFs, both films, their captions and transcripts, and every page
  address and anchor are unchanged.
- **2026-12-04.** A new visual identity, accepted by the faculty on 4 December 2026, applied to every page
  with the second pass: the typefaces Newsreader and Schibsted Grotesk, served from this site; bone, near-black and
  vermilion, with coordinated light and dark schemes; an Overview that opens with the project's question and the
  demonstration; HumeBot's recorded answer, one of its statements with the words of Hume it cites, and the class
  discussion from the demonstration typeset as text, with the original images linked, and one editorial note, marked as
  such, on the evidence for statement 8; labels on the Reading Desk page
  saying whose work each image shows and what kind of material it is; and a menu for narrow screens that needs no
  script. The films, captions, transcripts, the diagrams' content, the six PDFs and every page address and anchor are
  unchanged.
- **2026-12-17.** The Reading Desk demonstration of 4 December 2026 replaced by its refresh of 16 December 2026 (4 min 50 s),
  with the same narration, captions, length and scenes: every view of the application is a new capture of the
  development release 1.76.1-dev.1, the editorial layouts are replaced by the application's own pages, and the
  question's sources and request disclosure are shown. The earlier film's files remain in this repository's history.
  The Reading Desk page's screenshots replaced by captures of the same release. The pages corrected for the two
  complementary programmes decided on 15 December 2026 (HumeBot Research; the Reading Desk, with AI answering planned
  through an institutionally approved model and service), the shared answering infrastructure, the textual preparation,
  and the status of AI answering, which awaits institutional approval and the course instructor's acceptance; the
  superseded-page notices point to the readiness page; two dated editorial notes added to the report notes. Unchanged:
  the HumeBot Demonstration film and its pages, the six Version 1.0 report PDFs, the diagrams' content, the visual
  design, and every page address and anchor. Then, at the faculty lead's direction of 16 December 2026, a final
  editorial refinement by subtraction: the film's closing card without its status line ("Live AI answering subject
  to review and approval"), whose planned status the film's accompanying material states; the five main pages
  shortened, with fewer and larger images on the Reading Desk page, the six stages of inquiry, HumeBot's answer shown
  in part with the rest on request, one readable page of the Notebook's export in place of its twelve-page montage,
  and the six reports nearer the top of the Research page. Every page address and section anchor is kept. Finally,
  the film's annotation scene and the matching image recaptured with Hume's text clear of the reader's Contents bar,
  and a few sentences corrected (the answer's status line, the privacy summary, the account of annotations and AI
  explanations, the testing of the answering system, educational effectiveness, "the course text").
- **[date of publication].** The Overview and Research pages streamlined, at the faculty lead's direction of
  17 December 2026, to remove conceptual repetition and unnecessary prose. The Overview keeps its opening question,
  the demonstration, the aim, the two questions, the governing principle and the four principles; the panels of
  Hume's text and HumeBot's interpretation are removed with their caption (they remain on the Reading Desk page and
  in the demonstration), and the programs and principles are described without separate questions and examples. The
  Research page states the reports' common date and version once, keeps the reports, the four ideas and the
  findings, and consolidates the research-and-design sections and "Where the research stands" into HumeBot
  Research and Philosophical Education. The other pages, both films, the six report PDFs, the visual design, and
  every page address and anchor are unchanged.

Earlier versions, including the withdrawn brief, remain in this repository's history.
