# Bibliotheca Arithmeticae
 
**A blog dedicated to number theory** — a record of my studies in mathematics, built with [Zensical](https://zensical.org) and published on GitHub Pages.
 
🔗 **https://riemannzetaftn.github.io/bib.arithmeticae/**
 
---
 
## About
 
I am an undergraduate student in the Department of Mathematics at KAIST, with a particular interest in analytic number theory. This site collects my notes on the background material needed to understand the deeper results of number theory. The aim is to reinterpret standard theories carefully and fill in the details often left out of the literature.
 
## Writing Conventions
 
### Page order
 
Pages are ordered by a `weight` in the front matter (lower comes first; pages without a weight go last, by name). A folder takes the weight of its `index.md`.
 
````markdown
---
title: Category Theory
weight: 1
---
````
 
Folder/files named `Chapter-N` / `Section-N` get short labels in the navigation automatically.
 
### Mathematics
 
Use `\( ... \)` for inline math and `\[ ... \]` for display math (`$...$` also works inline). Custom macros such as `\sfC`, `\Hom`, `\Ob` are defined in `docs/javascripts/mathjax.js`.
 
### Theorem environments
 
Use admonitions (or collapsible `???` blocks) with one of the types `definition`, `theorem`, `lemma`, `proposition`, `corollary`, `example`, `remark`. Give it an id so it can be referenced:
 
````markdown
!!! definition "Category"
 
    A *category* $\sfC$ consists of the following data.
    { #def-category }
````
 
All environments share one counter, numbered by chapter (e.g. *Definition 1.3*), continuing across sections of the same chapter.
 
### Cross-references
 
An empty link to an id is filled in with the environment's number:
 
````markdown
See [](#def-category).
See [](<Section-1.md#ex-category>).
````
 
Paths containing spaces must be wrapped in `<...>`.

An empty link to a chapter or section page is filled in with its number, read from the `Chapter-N/Section-M` path:

````markdown
See [](Section-2.md).                 <!-- Section 1.2 (same chapter) -->
See [](../Chapter-2/Section-1.md).    <!-- Section 2.1 -->
See [](index.md).                     <!-- Chapter 1 (current chapter) -->
See [](../Chapter-2/index.md).        <!-- Chapter 2 -->
````

To show the title as well, write the link text yourself, e.g. `[Section 1.2 (Finite Extensions)](Section-2.md)`; links with text are left unchanged.
 
### Unnumbered anchors
 
An observation outside a theorem environment can also be given an id, so that it can be linked without being numbered. Put `{ #id }` on the line right after the last sentence of the paragraph or bullet, with no blank line in between:
 
````markdown
- In general, we only have divisibility: ... \(m_{\alpha,E}\mid m_{\alpha,F}\).
    { #obs-minimal-poly-base-change }
````
 
Such an anchor has no number, so an **empty link to it renders as nothing** (`number_theorems.py` warns about it in the build log). Always write the link text yourself:
 
````markdown
by the [observation above](#obs-minimal-poly-base-change), ...
since [\(m_{\alpha,E}\mid m_{\alpha,F}\)](<../Chapter-1/Section-2.md#obs-minimal-poly-base-change>), ...
````
 
Use the prefix `obs-` for such anchors, to tell them apart from numbered ones (`def-`, `ex-`, `rmk-`, ...).
 
### Citations
 
Add the entry to `references.bib`, then cite it by key. A numbered **References** section is appended to the page automatically.
 
````markdown
[@MacLane]
[@MacLane, Ch. IV]
[@MacLane; @Riehl, Thm. 2.3]
````
 
### Commutative diagrams
 
Write a `tikzcd` fenced block (it also works inside admonitions):
 
````markdown
```tikzcd
\begin{tikzcd}
  A \arrow[r, "f"] \arrow[d, "g"'] & B \arrow[d] \\
  C \arrow[r] & D
\end{tikzcd}
```
````

Diagrams are rendered to SVG once and cached in `tikzcd/` by a hash of their source. They follow the theme's text color, including dark mode.