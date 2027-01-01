---
title: How to create documentation
slug: development/docs
sidebar:
  label: Documentation
---

## Purpose

This guide explains how to create and update the RDEToolKit documentation. The site is built with [Blume](https://useblume.dev) and published on GitHub Pages.

## Prerequisites

Before you start, confirm the following.

- Development environment: [Development environment setup](/rdetoolkit/en/development#development-environment-setup) is complete
- Node.js 22.19 or later and uv: used to build the site and generate the API reference
- Markdown/MDX knowledge: basic Markdown, and how components are written in MDX
- Multilingual support: ability to write in Japanese and English

## Steps

### 1. Understand documentation structure

#### Directory structure

```text
docs/
├── blume.config.ts            # Site settings (i18n, theme, deployment)
├── package.json               # Pinned Blume version and npm scripts
├── index.mdx                  # Home page (Japanese)
├── (01-getting-started)/      # A sidebar group (not part of the URL)
│   ├── meta.ts                # Group label
│   └── 03-installation.mdx    # slug: installation
├── (02-concepts)/             # Same shape for (03-tutorials)/ through (09-adr)/
├── en/                        # English pages, mirroring the Japanese tree
│   ├── index.mdx
│   └── (01-getting-started)/...
├── img/                       # Images that pages reference by relative path
├── public/                    # Files served at a fixed URL (logo, search index)
└── _api/                      # Generated API reference. Not committed
```

#### Files and URLs

- Japanese (the default locale) lives directly under `docs/`, and English at the same relative path under `docs/en/`. A page without an English version shows the Japanese page at its English URL.
- A parenthesized folder such as `(01-getting-started)` is a sidebar group and adds nothing to the URL. Its label comes from the `meta.ts` in that folder (the one under `en/` gives the English label).
- A numeric filename prefix (`03-`) sets the sidebar order.
- The `slug` in a page's frontmatter sets its URL. Don't change the `slug` of an existing page: other sites link to it.

### 2. Determine page type

#### Four page types

| Type | Purpose | Naming Example | Components |
|------|---------|----------------|------------|
| Tutorial | Experiential Learning | `(01-getting-started)/04-quick-start.mdx` | Steps, expected results, achievement |
| How-to Guide | Problem Solving | `(01-getting-started)/03-installation.mdx` | Prerequisites, steps, verification |
| Concept Explanation | Understanding | `(02-concepts)/01-eager-execution.mdx` | Background, key concepts, summary |
| Technical Reference | Specification | `(06-reference)/(06-api-core)/05-workflows.mdx` | Parameters, return values, examples |

#### Page type selection criteria

```mermaid
graph TD
    A[New Page] --> B{User's Purpose?}
    B -->|Want to Learn| C[Tutorial]
    B -->|Want to Solve Problem| D[How-to Guide]
    B -->|Want to Understand| E[Concept Explanation]
    B -->|Want to Check Specs| F[Technical Reference]
```

### 3. Create Japanese version

#### Basic template

Put the page title in the frontmatter `title`, and start the body at H2 (`##`).

````mdx title="template.mdx"
---
title: Title in verb form
slug: user-guide/example
---

## Purpose

Describe the purpose of this page and the value readers get from it.

## Prerequisites

Describe the knowledge, environment, or problem the reader starts from.

## Steps

### Subsection 1

```python title="example.py"
# Comment the important lines
def example_function():
    return "Hello, RDE!"
```

### Subsection 2

:::tip[Hint]
Additional information that helps the reader.
:::

## Next Steps

- [Developer Guide](/development) - Setting up the development environment
````

#### Writing guidelines

**Structured writing**:
- Use bullet points and tables actively
- Avoid long paragraphs and prioritize readability
- Give each section a clear purpose

**`.md` or `.mdx`**:
- Use `.mdx` for pages with callouts (`:::note`), tabs, Mermaid, or components.
- In `.mdx`, `{` and `<` are read as JSX. In prose, write them as code (`` `{key}` ``) or escape them (`\{`).

**Callouts**:

```mdx
:::note[Additional information]
Background or supplementary explanation.
:::

:::tip[Practical tip]
Efficient usage or handy features.
:::

:::warning[Important]
Warnings and limitations that help avoid errors.
:::
```

### 4. Translate to English

#### Translation principles

- Natural technical English: Avoid literal translation, use natural English expressions
- Term consistency: Consistent translation of technical terms
- Cultural adaptation: Explanation methods suitable for English-speaking readers

#### Term correspondence table

| Japanese | English | Notes |
|----------|---------|-------|
| 構造化処理 | Structuring process | Core concept |
| 設定ファイル | Configuration File | General term |
| 前提条件 | Prerequisites | Standard expression |
| 手順 | Steps / Instructions | Choose based on context |
| 確認 | Verification | Meaning of result confirmation |

#### Translation example

**Japanese**:
````markdown
## 手順

### 1. 環境を準備する

以下のコマンドを実行して、必要な依存関係をインストールします：

```bash
pip install rdetoolkit
```
````

**English**:
````markdown
## Steps

### 1. Prepare Environment

Execute the following command to install required dependencies:

```bash
pip install rdetoolkit
```
````

### 5. Set up internal links

Link to a page by its `slug` (URL). Write the same path on English pages too: Blume moves the link to the English URL.

```mdx
<!-- Link to a page -->
[Configuration File](/user-guide/config)

<!-- Link to a heading on the same page -->
[Steps](#steps)

<!-- External link -->
[GitHub Issues](https://github.com/nims-mdpf/rdetoolkit/issues)
```

API reference pages have slugs that start with `rdetoolkit/`, the same string as the site's base path `/rdetoolkit`. A link written as `/rdetoolkit/workflows` is therefore read by Blume as already carrying the base, and it breaks once published. Link to API reference pages with a relative link to the page's file instead.

```mdx
[workflows](<../(06-reference)/(06-api-core)/05-workflows.mdx>)
```

Reference images by a path relative to the page (for example `![Diagram](../img/overview_workflow.svg)`).

### 6. Build and check the site

Run the following in `docs/`. `npm run dev` and `npm run build` first generate the API reference into `docs/_api/`.

```bash title="terminal"
cd docs
npm ci

# Development server (Japanese at /rdetoolkit/, English at /rdetoolkit/en/)
npm run dev

# The production build and the link check
npm run build
npm run validate
```

## Verification

### Quality checklist

#### Content quality

- [ ] Purpose is clearly described
- [ ] Writing is structured
- [ ] Code blocks have titles
- [ ] Appropriate callouts are used
- [ ] Next steps are provided

#### Multilingual support

- [ ] Japanese and English pages sit at the same relative path
- [ ] Terminology is consistent
- [ ] The language switcher opens the matching page

#### Technical quality

- [ ] `npm run build` succeeds
- [ ] `npm run validate` reports no broken links
- [ ] Images and Mermaid diagrams display correctly

On pull requests, CI (`.github/workflows/docs.yml`) runs the same build and link check. Check Japanese prose with textlint as well.

## Troubleshooting

### Common issues and solutions

#### The build fails with `BLUME_MDX_SYNTAX`

An `.mdx` page has `{` or `<` in prose. Put it in code, or escape it (`\{`, `&lt;`).

#### `BLUME_BROKEN_LINK` or `BLUME_BROKEN_ANCHOR`

Check the target's `slug` or heading. To pin a heading's id, end the heading with `[#id]`.

#### Japanese text in the English sidebar

The page has no English version, so the Japanese page stands in. Add the English page at the same relative path under `docs/en/`, and set the group label in the `meta.ts` under `en/`.

## Related information

- [Developer Guide](/rdetoolkit/en/development) - Setting up the development environment
- [Contributing](/rdetoolkit/en/development/contributing) - How to contribute
- [Blume documentation](https://useblume.dev/docs) - Syntax, navigation, and configuration

:::tip[Continuous Improvement]
Documentation is continuously improved. Actively collect user feedback and conduct regular reviews.
:::
