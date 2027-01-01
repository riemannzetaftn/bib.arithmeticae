---
generated_from: 2_Mainmatters/Modern-Foundations/Homology-and-Sheaves/Chapter-1/Section-4.tex   # 자동 생성: 직접 고치지 마세요
---

# Section 4. Exact Sequences and Functors

<span data-thm-start="20"></span>

Now we study the exact sequences. Throughout this section, let \(\sfA\) be an abelian category.

!!! definition

    Let \(I\) be a convex subset of the poset \(\bbZ\) considered as a poset category. A *sequence* in \(\sfA\) indexed by \(I\) is a functor \(I\to\sfA\), or equivalently a collection of object \((A_i)_{i\in I}\) with morphisms \(f_i:A_i\to A_{i+1}\) for all \(i\in\bbZ\) with \(i, i+1\in I\).

Suppose that we are given a sequence \(A\xrightarrow{f}B\xrightarrow{g}C\), with \(g\circ f = 0\). Then we obtain the following canonical commutative diagram.

```tikzcd
\begin{tikzcd}
    \im(f) \arrow[rr,dashed,hook]\arrow[ddrr,hook] & &\ker(g) \arrow[dd,hook]\\
    \\
    A \arrow[rr,"f"{description}]\arrow[uu,two heads]\arrow[uurr,dashed] & &B \arrow[rr,"g"{description}]\arrow[dd,two heads]\arrow[ddrr,two heads] & &C\\
    \\
    & &\coker(f) \arrow[rr,two heads,dashed]\arrow[uurr,dashed] & &\im(g) \arrow[uu,hook]
\end{tikzcd}
```

As \(g\circ f\), \(f\) uniquely factors through \(\ker(g)\), and \(g\) uniquely factors through \(\coker(f)\), inducing the slant dashed arrows. We know that the compositions \(A\to\im(f)\to B\xrightarrow{g} C\) and \(A\xrightarrow{f}B\to\im(g)\to C\) equal \(g\circ f = 0\), and as \(A\to\im(f), \im(g)\to C\) are epic and monic, the compositions \(\im(f)\to B\xrightarrow{g}C\) and \(A\xrightarrow{f}B\to\im(g)\) are also zero. Thus we have unique factors \(\im(f)\to\ker(g)\) and \(\coker(f)\to\im(g)\), which are monic and epic as the morphisms \(\im(f)\to B, B\to\im(g)\) are monic and epic. Then the triangles without \(B\) commutes, as they do when composed with the monomorphism \(\ker(g)\) and precomposed with epimorphism \(\coker(f)\).

!!! definition

    A sequence consisting of objects \(A_i\) and morphisms \(f_i:A_i\to A_{i+1}\) in \(\sfA\) indexed by \(I\) is said to be *exact* at \(A_i\), if the followings hold.

    1.  \(i-1, i, i+1\in I\).
    2.  \(f_i\circ f_{i-1} = 0\).
    3.  The canonical factor \(\im(f_{i-1})\to\ker(f_i)\) is an isomorphism.

    The sequence itself is said to be an *exact sequence*, if it is exact at each \(i\in I\) such that \(i-1, i+1\in I\). An exact sequence of the form \(0\to A\to B\to C\to 0\) is called a *short exact sequence*.

We first give basic characterization of exactness.

!!! proposition

    Let \(A\xrightarrow{f}B\xrightarrow{g}C\) be a sequence with \(g\circ f = 0\). Then \(\im(f)\hookrightarrow\ker(g)\) is the kernel and \(\coker(f)\twoheadrightarrow\im(g)\) is the cokernel of the composition \(h := \coker(f)\circ\ker(g)\). In particular, the following are equivalent.

    1.  The sequence is exact.
    2.  \(h\) is the zero morphism.
    3.  The canonical factor \(\coker(f)\twoheadrightarrow\im(g)\) is an isomorphism.
    4.  The canonical factor \(A\to\ker(g)\) is an epimorphism.
    5.  The canonical factor \(\coker(f)\to C\) is a monomorphism.

!!! proof "Proof"

    First, the composition \(\im(f)\hookr\ker(g)\hookr B\twohr\coker(f)\) equals \(\im(f)\hookr B\twohr\coker(f)\), which is zero by definition of image. If we have \(k:K\to\ker(g)\) with \(\coker(f)\circ\ker(g)\circ k = 0\), then \(\ker(g)\circ k\) factors through \(\im(f)\); i.e. \(\ker(g)\circ k = \im(f)\circ l\) for some \(l:K\to\im(f)\). As \(\ker(g)\) is monic, we have \(k = (\im(f)\hookr\ker(g))\circ l\), as desired. A dual argument with the identification \(\coim(g)=\im(g)\) shows that \(\coker(f)\to\im(g)\) is the \(\coker(h)\).

    (1) holds iff \(\ker(h)\) is an isomorphism, iff \(h = 0\), iff \(\coker(h) = 0\), by [Corollary 1.18](Section-3.md#cor-monoepiisominabcat). Thus (1), (2), (3) are equivalent. (1) and (4) are equivalent, for if \(\im(f)\to\ker(g)\) is an isomorphism then the composition \(A\twohr\im(f)\cong\ker(g)\) is epic, and if the composition is epic then so is the monomorphism \(\im(f)\hookr\ker(g)\), hence it is an isomorphism. Similarly (3) and (5) are equivalent. Thus the proof is complete.

!!! corollary

    1.  \(0\to A\xrightarrow{f}B\) is exact iff \(f\) is a monomorphism.
    2.  \(B\xrightarrow{g}C\to 0\) is exact iff \(g\) is an epimorphism.
    3.  \(0\to A\xrightarrow{f}B\xrightarrow{g}C\) is exact iff the canonical factor \(A\to\ker(g)\) is an isomorphism.
    4.  \(A\xrightarrow{f}B\xrightarrow{g}C\to 0\) is exact iff the canonical factor \(\coker(f)\to C\) is an isomorphism.

    5.  \(0\to A\xrightarrow{f}B\xrightarrow{g}C\to 0\) is exact iff one of the followings hold true.

        1.  <span data-type="a"></span>the canonical factors \(A\to\ker(g)\), \(\coker(f)\to C\) are isomorphisms,
        2.  \(f\) is a monomorphism and the canonical factor \(\coker(f)\to C\) is an isomorphism,
        3.  \(g\) is an epimorphism and the canonical factor \(A\to\ker(g)\) is an isomorphism.

!!! proof "Proof"

    (1) The composition is obviously zero. Then the exactness is equivalent to the factor \(0\to\ker(f)\) being isomorphism; i.e. the kernel being zero, which is equivalent to \(f\) being monomorphism by [Corollary 1.18](Section-3.md#cor-monoepiisominabcat). Dual argument proves (2).

    (3) Exactness at \(A\) implies \(f\) being monomorphism, and exactness at \(B\) implies \(A\to\ker(g)\) being epimorphism, which is a factor of the monomorphism \(f\). Thus the factor is an isomorphism. Conversely, if the factor \(A\to\ker(g)\) is an isomorphism, then \(g\circ f = g\circ\ker(g)\circ(A\to\ker(g)) = 0\), and the factor is an epimorphism so that the sequence is exact at \(B\), and the composition \(f:A\cong\ker(g)\hookr B\) is a monomorphism, so that the sequence is exact at \(A\). Dual argument proves (4).

    (5) (a) is the combination of (3) and (4). (5) (b) is the combination of (1) and (4), and (5) (c) is the combination of (2) and (3).

!!! example

    A sequence of the form \(A\to 0\to B\) is always exact: the morphism \(h\) is zero.

    For any morphism \(f:A\to B\), we have an exact sequence

    \[\begin{aligned} 0 \to \ker(f) \hookr A\xrightarrow{f} B \twohr \coker(f) \to 0 \end{aligned}\]

    called the *kernel-cokernel sequence*. If \(f\) is monic or epic, this reduces to short exact sequences by discarding extra \(0\). (This does not lose information, since exactness at \(0\) is vacuous as in the above paragraph.)
