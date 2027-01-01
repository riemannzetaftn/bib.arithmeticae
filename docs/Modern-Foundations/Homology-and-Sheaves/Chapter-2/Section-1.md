---
generated_from: 2_Mainmatters/Modern-Foundations/Homology-and-Sheaves/Chapter-2/Section-1.tex   # 자동 생성: 직접 고치지 마세요
---

# Section 1. Chain Complexes

<span data-thm-start="0"></span>

We first introduce chain complexes.

!!! definition

    Let \(\sfA\) be an abelian category. A *(chain) complex* in \(\sfA\), denoted by \(A_\bullet = (A_\bullet,d_\bullet)\), is a sequence of morphisms

    ```tikzcd
    \begin{tikzcd}
        \cdots\arrow[r,"d_{i+2}"] &A_{i+1} \arrow[r,"d_{i+1}"] &A_i \arrow[r, "d_i"] &A_{i-1} \arrow[r,"d_{i-1}"] &\cdots
    \end{tikzcd}
    ```

    indexed by integers, such that \(d_i\circ d_{i+1} = 0\) for all \(i\in\bbZ\). The maps \(d_i\) are called the *boundary operators* or *differentials*. A *chain map* \(f_\bullet:A_\bullet\to B_\bullet\) between two chain complexes is a sequence of morphisms \((f_i:A_i\to B_i)_{i\in\bbZ}\) such that the following diagram is commutative.

    ```tikzcd
    \begin{tikzcd}
        \cdots\arrow[r,"d^A_{i+2}"] &A_{i+1} \arrow[r,"d^A_{i+1}"]\arrow[d,"f_{i+1}"] &A_i \arrow[r, "d^A_i"]\arrow[d,"f_{i}"] &A_{i-1} \arrow[r,"d^A_{i-1}"]\arrow[d,"f_{i-1}"] &\cdots\\
        \cdots\arrow[r,"d^B_{i+2}"] &B_{i+1} \arrow[r,"d^B_{i+1}"] &B_i \arrow[r, "d^B_i"] &B_{i-1} \arrow[r,"d^B_{i-1}"] &\cdots
    \end{tikzcd}
    ```

    The index \(i\) is called the *degree* of the object \(A_i\). The chain complexes and chain maps form the *category of chain complexes* in \(\sfA\), denoted by \(\Ch(\sfA)\).

    Similarly, a *cochain complex* in \(\sfA\), denoted by \(A^\bullet = (A^\bullet,d^\bullet)\), is a sequence of morphisms

    ```tikzcd
    \begin{tikzcd}
        \cdots\arrow[r,"d^{i-2}"] &A^{i-1} \arrow[r,"d^{i-1}"] &A^i \arrow[r,"d^{i}"] &A^{i+1} \arrow[r,"d^{i+1}"] &\cdots
    \end{tikzcd}
    ```

    indexed by integers, such that \(d^{i}\circ d^{i-1} = 0\) for all \(i\in\bbZ\). The maps \(d^i\) are called the *coboundary operators*. A *cochain map* \(f^\bullet:A^\bullet\to B^\bullet\) between two cochain complexes is a sequence of morphisms \((f^i:A^i\to B^i)_{i\in\bbZ}\) making the following diagram commutative.

    ```tikzcd
    \begin{tikzcd}
        \cdots\arrow[r,"d_A^{i-2}"] &A^{i-1} \arrow[r,"d_A^{i-1}"]\arrow[d,"f^{i-1}"] &A^i \arrow[r, "d_A^{i}"]\arrow[d,"f^{i}"] &A^{i+1} \arrow[r,"d_A^{i+1}"]\arrow[d,"f^{i+1}"] &\cdots\\
        \cdots\arrow[r,"d_B^{i-2}"] &B^{i-1} \arrow[r,"d_B^{i-1}"] &B_i \arrow[r, "d_B^{i}"] &B^{i+1} \arrow[r,"d_B^{i+1}"] &\cdots
    \end{tikzcd}
    ```

    The index \(i\) is called the *degree* of \(A^i\) in this case, too. The cochain complexes and cochain maps form the *category of cochain complexes*, denoted by \(\coCh(\sfA)\).

    A chain or cochain complex is said to be *bounded above* if \(A_i\) or \(A^i\) equals zero for all large enough \(i\), and *bounded below* if this holds for all small enough \(i\). It is called *bounded* if it is both bounded above and below.

!!! remark

    The name of (co)boundary operators and differentials have origin in algebraic topology and differential geometry, which will be apparent in subsequent volumes.

    If a (co)chain complex is bounded above or below, we may omit continuing zeros and present the complexes as

    ```tikzcd
    \begin{tikzcd}
        A_i \arrow[r, "d_i"] &A_{i-1} \arrow[r,"d_{i-1}"] &A_{i-2} \arrow[r,"d_{i-2}"] &\cdots,\\
        \cdots\arrow[r,"d_{i+3}"] &A_{i+2} \arrow[r,"d_{i+2}"] &A_{i+1} \arrow[r,"d_{i+1}"] &A_i,
    \end{tikzcd}
    ```

    or a bounded complex such as

    ```tikzcd
    \begin{tikzcd}
        0 \arrow[r] &A \arrow[r,"f"] &B \arrow[r,"g"] &C \arrow[r] &0.
    \end{tikzcd}
    ```

    In this way, we may assume that the indices are any convex subsets of \(\bbZ\), pretending that the zeros are implicitly attached.

It is clear that \(\Ch(\sfA)\) is a full subcategory of \([\sfZ^\op,\sfA]\), where \(\sfZ\) is the poset category with underlying poset \(\bbZ\). Similarly, \(\coCh(\sfA)\) is a full subcategory of \([\sfZ,\sfA]\). Thus we have:

!!! proposition

    The categories \(\Ch(\sfA)\) and \(\coCh(\sfA)\) are abelian.

!!! proof "Proof"

    Since the functor categories \([\sfZ^\op,\sfA]\) and \([\sfZ,\sfA]\) are abelian by [Proposition 1.20](../Chapter-1/Section-3.md#prop-abcat-fnct-cat), it suffices to show that \(\Ch(\sfA)\) and \(\coCh(\sfA)\) contain zero objects, and are closed under (binary) direct sums, kernels and cokernels in those functor categories; since the subcategories are full, the abelian group structure on hom-sets follow immediately. Also, since fully faithful functors reflect isomorphisms (i.e. if \(\caF(\phi)\) is an isomorphism, so is \(\phi\); see category theory), the first isomorphism theorem follows.

    By the same proposition, the zero object, direct sums, kernels and cokernels are computed pointwise. The zero object is clearly a (co)chain complex, and direct sums form (co)chain complex by functoriality (i.e. if \(d^{A}_i\circ d_{i+1}^{A} = 0\) and \(d^{B}_i\circ d^{B}_{i+1} = 0\) then \(d^{A\oplus B}_i\circ d^{A\oplus B}_{i+1} = 0\oplus 0 = 0\) and similarly for cochain complex). For kernels and cokernels, consider the following diagrams.

    ```tikzcd
    \begin{tikzcd}
        \cdots\arrow[r] &\ker(f_{i+1}) \arrow[r]\arrow[d,hook] &\ker(f_i) \arrow[r]\arrow[d,hook] &\ker(f_{i-1}) \arrow[r]\arrow[d,hook] &\cdots\\
        \cdots\arrow[r,"d^A_{i+2}"] &A_{i+1} \arrow[r,"d^A_{i+1}"]\arrow[d,"f_{i+1}"] &A_i \arrow[r, "d^A_i"]\arrow[d,"f_{i}"] &A_{i-1} \arrow[r,"d^A_{i-1}"]\arrow[d,"f_{i-1}"] &\cdots\\
        \cdots\arrow[r,"d^B_{i+2}"] &B_{i+1} \arrow[r,"d^B_{i+1}"]\arrow[d,two heads] &B_i \arrow[r, "d^B_i"]\arrow[d,two heads] &B_{i-1} \arrow[r,"d^B_{i-1}"]\arrow[d,two heads] &\cdots\\
        \cdots\arrow[r] &\coker(f_{i+1}) \arrow[r] &\coker(f_i) \arrow[r] &\coker(f_{i-1}) \arrow[r] &\cdots
    \end{tikzcd}
    ```

    as the diagram is commutative and the morphism \(\ker(f_{i-1})\hookrightarrow A_{i-1}\) is monomorphism, it follows that the composition \(\ker(f_{i+1})\to\ker(f_{i-1})\) is zero. Also, as \(B_{i+1}\to\coker(f_{i+1})\) is an epimorphism, we see that the composition \(\coker(f_{i+1})\to\coker(f_{i-1})\) is zero. Similar argument shows that \(\coCh(\sfA)\) is closed under kernel and cokernel, and we are done.

Let a part of complex be given as

```tikzcd
\begin{tikzcd}
    A \arrow[r,"f"] &B \arrow[r,"g"] &C.
\end{tikzcd}
```

Then from \(g\circ f = 0\), we see that \(f\) factors through \(\ker(g)\), and \(g\) factors through \(\coker(f)\). By taking the functors \(\coker\) and \(\ker\) respectively, we obtain morphisms

```tikzcd
\begin{tikzcd}
    &\substack{\coim(g)\\\cong\im(g)} \arrow[rr,dashed] & &\coker(f) \arrow[dr]\\
    A \arrow[rr,"f"]\arrow[dr,two heads] & &B \arrow[rr,"g"]\arrow[ul,two heads]\arrow[ur,two heads] & &C\\
    &\substack{\im(f)\cong\\\coim(f)} \arrow[rr,dashed]\arrow[ur,hook] & &\ker(g) \arrow[ul,hook]
\end{tikzcd}
```
