---
generated_from: 2_Mainmatters/Modern-Foundations/Homology-and-Sheaves/Chapter-2/Section-1.tex   # 자동 생성: 직접 고치지 마세요
---

# Section 1. Chain Complexes

<span data-thm-start="0"></span>

!!! definition

    Let \(\sfA\) be an abelian category. A *(chain) complex* in \(\sfA\) is a sequence of morphisms

    ```tikzcd
    \begin{tikzcd}
        \cdots\arrow[r,"d_{i-2}"] &A_{i-1} \arrow[r,"d_{i-1}"] &A_i \arrow[r, "d_i"] &A_{i+1} \arrow[r,"d_{i+1}"] &\cdots
    \end{tikzcd}
    ```

    indexed by integers, such that \(d_i\circ d_{i-1} = 0\) for all \(i\in\bbZ\).
