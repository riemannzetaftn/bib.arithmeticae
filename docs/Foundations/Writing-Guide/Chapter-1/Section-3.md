---
generated_from: 2_Mainmatters/Foundations/Writing-Guide/Chapter-1/Section-3.tex   # 자동 생성: 직접 고치지 마세요
---

# Section 3. Equations, Diagrams and Exercises

<span data-thm-start="5"></span>

## Equations

Numbered equations have the same numbers as in the PDF.

<span id="eq-euler"></span>

\[e^{i\pi}+1 = 0 \tag{1.1}\]

We refer to it by [(1.1)](#eq-euler), and to [(1.2)](#eq-second) below.

<span id="eq-second"></span>

\[\begin{align}a &= b \notag \\ b &= c \tag{1.2}\end{align}\]

## Diagrams

!!! example

    <span id="ex-diagram" data-box-id></span>

    Diagrams are placed inside `center`.

    ```tikzcd
    \begin{tikzcd}
        A \arrow[r,"f"]\arrow[d,"g"{description}] &B \arrow[d]\\
        C \arrow[r] &D
    \end{tikzcd}\qquad\begin{tikzcd}
        X \arrow[r,shift left] &Y \arrow[l,shift left]
    \end{tikzcd}
    ```

    Pictures and small tables work in the same way.

    ```tikzcd
    \begin{tikzpicture}
        \draw[->] (-1,0) -- (4,0) node[right] {\(\Spec(\bbZ)\)};
        \foreach \x/\p in {0/2, 1.2/3, 2.4/5} {
            \filldraw[black] (\x,0) circle (0.8pt) node[below=2pt] {\((\p)\)};
        }
    \end{tikzpicture}
    ```

    ```tikzcd
    \begin{tabular}{c|cc}
        ring & \(\bbZ\) & \(k[x,y]\)\\\hline
        dimension & 1 & 2
    \end{tabular}
    ```

## Exercises

!!! exercise

    <span id="exer-first" data-box-id></span>

    Show that Proposition 1.5 is not a link on the blog.

    ??? solution "Solution"

        The section is not published. Solutions are folded on the blog, and collected at the end of the PDF.

!!! exercise

    An exercise without a solution.[^1]

[^1]: Footnotes also work.
