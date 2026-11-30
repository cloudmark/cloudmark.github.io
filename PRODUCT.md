# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users
Practising software engineers who arrive on one feature from search or social links, usually to understand one technique (functional programming, Scala, actors, event logs, Kubernetes, machine learning) well enough to use it. Returning readers browse by issue (theme) or by date. A second, overlapping audience is people discovering the open-source projects behind the writing (Cats-Actors, EventStore, Agentomics-ML) and deciding whether to try them.

## Product Purpose
cloudmark (cloudmark.me) is a technical magazine, published since 2016 and edited by Mark Galea. It should be thought of as a book or an editorial magazine, not a personal blog. Each theme is an issue (Event logs, Actors, Functional programming, Infrastructure, Machine learning, Web); each post is a feature, with a standfirst, an illustrated cover and, often, a place in a multi-part series. Features teach through long, worked tutorials with runnable code. A reader should finish a feature understanding the idea, and be able to find and try the project behind it.

## Positioning
A technical magazine written by the person who builds the tools: long, practical features with real code, real output and runnable samples, organised into issues and series. It borrows its editorial language from increment.com (Stripe's former engineering magazine): issue colours, boxed issue badges, serif feature titles, sans standfirsts and labels, illustrated covers, dark closing bands. It keeps the editor's own voice, humour and running characters (ACME, Wile E. Coyote, Alice and Bob) rather than corporate documentation.

## Operating Context
Readers mostly arrive on a single feature, read for a long time, copy code, and follow links to GitHub repositories and samples. Features mix prose, code blocks, tables, Mermaid diagrams, MathJax maths, illustrations, interactive figures and occasionally live demos. Long features carry a contents list at the top. The front page runs one issue after another; Themes lists the issues; Archive is the timeline by date; About is the masthead, with the editor's credit.

## Capabilities and Constraints
- Jekyll site built and deployed by classic GitHub Pages from the `master` branch: no custom build step, only GitHub Pages-supported plugins, Sass that compiles on GitHub Pages' older Sass.
- Existing post URLs (`/:title/`) must keep working.
- MathJax and Mermaid must keep working in existing features. (Disqus comments were removed.)
- Drafts are posts with `published: false` in their front matter: never built on the live site, shown with a DRAFT stamp by the `jekyll-drafts` preview.
- Series are post tags backed by `_data/series.yml` (eventstore, cats-actors, language-detection) and are shown together in one place on the front page.
- Covers and theme images are generated from the prompts in `docs/illustration-prompts.md`; no per-post design work beyond `theme:`, `summary:`, `cover:` and `cover_alt:`.

## Brand Commitments
- The publication is **cloudmark**: the wordmark, page titles and RSS are the magazine's. Mark Galea is its editor, credited on About and in the footer.
- The sign-off "stay safe, keep hacking!" stays; features end "As always, stay safe, keep hacking!".
- Project identities are their own: the Cats-Actors astronaut-cat illustration, the EventStore "e" mark (images/eventstore/), Agentomics-ML's BioGeMT mark.
- Square and flat: no rounded corners or drop shadows, after Increment.

## Evidence on Hand
- 32 published features and drafts in `_posts/` (2016–2026), each with an illustrated cover in `images/covers/`, plus one cover per issue.
- Project artwork: `images/cats-actors/`, `images/eventstore/`, `images/language/`.
- No testimonials, metrics or press are on hand; do not fabricate any.

## Product Principles
1. The feature is the product: reading long technical writing comfortably comes first (Butterick's Practical Typography wins over the magazine on leading, measure and caps tracking).
2. Edit it like a magazine: issues, features, standfirsts, series and a masthead; check how Increment does something before inventing a pattern.
3. Every idea is backed by runnable code; make code and samples easy to read, copy and follow.
4. Projects are discoverable from the writing, and the writing from the projects.
5. An editor's voice, not a corporation's: humour and personality stay visible.
