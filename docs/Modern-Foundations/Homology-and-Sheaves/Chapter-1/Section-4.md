---
generated_from: 2_Mainmatters/Modern-Foundations/Homology-and-Sheaves/Chapter-1/Section-4.tex   # 자동 생성: 직접 고치지 마세요
---

# Section 4. Exact Sequences and Functors

<span data-thm-start="21"></span>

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

    <span id="def-ext-seq" data-box-id></span>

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
    3.  \(0\to A\xrightarrow{f}B\to 0\) is exact iff \(f\) is an isomorphism.
    4.  \(0\to A\xrightarrow{f}B\xrightarrow{g}C\) is exact iff the canonical factor \(A\to\ker(g)\) is an isomorphism.
    5.  \(A\xrightarrow{f}B\xrightarrow{g}C\to 0\) is exact iff the canonical factor \(\coker(f)\to C\) is an isomorphism.

    6.  \(0\to A\xrightarrow{f}B\xrightarrow{g}C\to 0\) is exact iff one of the following holds true.

        1.  <span data-type="a"></span>the canonical factors \(A\to\ker(g)\), \(\coker(f)\to C\) are isomorphisms,
        2.  \(f\) is a monomorphism and the canonical factor \(\coker(f)\to C\) is an isomorphism,
        3.  \(g\) is an epimorphism and the canonical factor \(A\to\ker(g)\) is an isomorphism.

!!! proof "Proof"

    (1) The composition is obviously zero. Then the exactness is equivalent to the factor \(0\to\ker(f)\) being isomorphism; i.e. the kernel being zero, which is equivalent to \(f\) being monomorphism by [Corollary 1.18](Section-3.md#cor-monoepiisominabcat). Dual argument proves (2). By combining (1) and (2) we obtain (3).

    (4) Exactness at \(A\) implies \(f\) being monomorphism, and exactness at \(B\) implies \(A\to\ker(g)\) being epimorphism, which is a factor of the monomorphism \(f\). Thus the factor is an isomorphism. Conversely, if the factor \(A\to\ker(g)\) is an isomorphism, then \(g\circ f = g\circ\ker(g)\circ(A\to\ker(g)) = 0\), and the factor is an epimorphism so that the sequence is exact at \(B\), and the composition \(f:A\cong\ker(g)\hookr B\) is a monomorphism, so that the sequence is exact at \(A\). Dual argument proves (5).

    (6) (a) is the combination of (4) and (5). (6) (b) is the combination of (1) and (5), and (6) (c) is the combination of (2) and (4).

!!! example

    A sequence of the form \(A\to 0\to B\) is always exact: the morphism \(h\) is zero.

    For any morphism \(f:A\to B\), we have an exact sequence

    \[\begin{aligned} 0 \to \ker(f) \hookr A\xrightarrow{f} B \twohr \coker(f) \to 0 \end{aligned}\]

    called the *kernel-cokernel sequence*. If \(f\) is monic or epic, this reduces to short exact sequences by discarding extra \(0\). (This does not lose information, since exactness at \(0\) is vacuous as in the above paragraph.)

    The importance of short exact sequences is described by the following principle: every exact sequence is decomposed into short ones, as follows.

    ```tikzcd
    \begin{tikzcd}[column sep = tiny]
        & &0 \arrow[dr] & &0 & &0 \arrow[dr] & &0\\
        & & &\substack{\im(f_1)\cong\\\ker(f_2)} \arrow[dr]\arrow[ur] & & & &\substack{\coker(f_2)\\\cong\im(f_3)} \arrow[dr]\arrow[ur]\\
        & &A_1 \arrow[rr,"f_1"{description}]\arrow[ur] & &A_2 \arrow[rr,"f_2"{description}]\arrow[dr] & &A_3 \arrow[rr,"f_3"{description}]\arrow[ur] & &A_4 \arrow[dr]\\
        &\ker(f_1) \arrow[ur] & & & &\substack{\coker(f_1)\cong\\\im(f_2)\cong\ker(f_3)} \arrow[ur]\arrow[dr] & & & &\coker(f_3) \arrow[dr]\\
        0\arrow[ur] & & & &0 \arrow[ur] & &0 & & & &0
    \end{tikzcd}
    ```

    This decomposition may be used when dealing with longer exact sequences.

!!! definition

    A short exact sequence \(0\to A\xrightarrow{f}B\xrightarrow{g}C\to 0\) is said to be *split* if it is naturally isomorphic to the sequence \(0\to A\xrightarrow{i_1}A\oplus C\xrightarrow{p_2}C\to 0\), with isomorphisms except for \(B\to A\oplus C\) being identities.

The sequence is indeed exact: as \(p_1\circ i_1\) and \(p_2\circ i_2\) are identities, \(i_1\) is monic and \(p_2\) is epic. Also, the composition \(p_2\circ i_1\) is zero. Suppose that \(i:B\to A\oplus C\) satisfies \(p_2\circ i = 0\); then we have \(j = p_1\circ i:B\to A\) with \(i_1\circ(p_1\circ i) = (\id_{A\oplus C}-i_2\circ p_2)\circ i = i - 0 = i\); thus \(i\) factors through \(A\), and this is moreover unique; if \(i_1\circ j = i\) then \(j = p_1\circ i\). Hence \(i_1\) is the kernel of \(p_2\), as desired.

!!! proposition

    For a short exact sequence \(0\to A\xrightarrow{f}B\xrightarrow{g}C\to 0\), the following are equivalent:

    1.  It is split.
    2.  There is some \(p:B\to A\) with \(p\circ f = \id_A\) (called a *retraction* of \(f\)).
    3.  There is some \(i:C\to B\) with \(g\circ i = \id_C\) (called a *section* of \(g\)).
    4.  There are some \(p:B\to A\) and \(i:C\to B\) with \(\id_B = f\circ p + i\circ g\).

!!! proof "Proof"

    Suppose (1). We have the following commutative diagram.

    ```tikzcd
    \begin{tikzcd}
        0 \arrow[rr] & &A \arrow[rr,"f"]\arrow[dd,equal] & &B \arrow[rr,"g"]\arrow[dd,"\wr\ h"] & &C \arrow[rr]\arrow[dd,equal] & &0\\
        \\
        0 \arrow[rr] & &A \arrow[rr,"i_1"] & &A\oplus C \arrow[rr,"p_2"] & &C \arrow[rr] & &0
    \end{tikzcd}
    ```

    (The arrows between zero are omitted, as the relevant commutativities are vacuous. We shall do this afterwards.) Then we let \(p = p_1\circ h\), so that \(p\circ f = p_1\circ (h\circ f) = p_1\circ i_1 = \id_A\), and (2) holds.

    Suppose (2). Then \(f = f\circ\id_A = f\circ p\circ f\), hence \((\id_B-f\circ p)\circ f = 0\). Thus \(\id_B-f\circ p\) factors through \(\coker(f)\cong g\), so that \(\id_B-f\circ p = i\circ g\). As \(\id_B-i\circ g = f\circ p\), we have \(g\circ(\id_B-i\circ g) = 0\circ p = 0\), so that \(g = g\circ i\circ g\), or \((\id_C-g\circ i)\circ g = 0\); as \(g\) is epic we have \(g\circ i = \id_C\).

    Suppose (3). As \(g = \id_C\circ g = g\circ i\circ g\), \(g\circ(\id_B-i\circ g) = 0\) and \(\id_B-i\circ g\) factors through \(\ker(g)\cong f\); i.e. \(\id_B-i\circ g = f\circ p\), which implies (4).

    Suppose (4). Then \(f = \id_B\circ f = (f\circ p+i\circ g)\circ f = f\circ p\circ f + i\circ 0 = f\circ p\circ f\), and as \(f\) is monic we have \(\id_A = p\circ f\). Similarly \(g = g\circ i\circ g\) and we have \(g\circ i = \id_C\). Finally, \(f\circ p\circ i = (\id_B-i\circ g)\circ i = i - i = 0\), and as \(f\) is monic \(p\circ i = 0\). In view of the assumption and the above three identities, \(B\) with morphisms \(f, i\) and \(p, g\) form a direct sum of \(A\) and \(C\) by [Lemma 1.6](Section-2.md#lem-biprod-identity), and we are done.

!!! remark

    There are non-split exact sequences. For instance, in \(\Ab\), we have \(0\to\bbZ\to\bbZ\to\bbZ/2\bbZ\to 0\), where the first map is the multiplication by \(2\); it is not split as there is no monomorphism from \(\bbZ/2\bbZ\) to \(\bbZ\).

    A nice feature of split exact sequences is that they are preserved by arbitrary additive functors, as such functors preserve zeros and direct sums. For general exact sequences, we need additional assumption.

!!! definition

    An additive functor \(\caF:\sfA\to\sfB\) between abelian categories is said to be

    1.  *left exact*, if for all exact sequence \(0\to A\xrightarrow{f}B\xrightarrow{g}C\), its image \(0\to\caF(A)\xrightarrow{\caF(f)}\caF(B)\xrightarrow{\caF(g)}\caF(C)\) is exact.
    2.  *right exact*, if for all exact sequence \(A\xrightarrow{f}B\xrightarrow{g}C\to 0\), its image \(\caF(A)\xrightarrow{\caF(f)}\caF(B)\xrightarrow{\caF(g)}\caF(C)\to 0\) is exact.
    3.  *exact*, if for all short exact sequence \(0\to A\xrightarrow{f}B\xrightarrow{g}C\to 0\), its image \(0\to\caF(A)\xrightarrow{\caF(f)}\caF(B)\xrightarrow{\caF(g)}\caF(C)\to 0\) is exact.

Note that by functoriality and preservation of zero morphisms, the image satisfies the condition (2) of [Definition 1.23](#def-ext-seq).

!!! proposition

    <span id="prop-ext-functor-char" data-box-id></span>

    An additive functor \(\caF:\sfA\to\sfB\) between abelian categories is

    1.  left exact iff it preserves kernels, iff it preserves finite limits, iff for all short exact sequence \(0\to A\to B\to C\to 0\), the part of image \(0\to\caF(A)\to\caF(B)\to\caF(C)\) is exact.
    2.  right exact iff it preserves cokernels, iff it preserves finite colimits, iff for all short exact sequence \(0\to A\to B\to C\to 0\), the part of image \(\caF(A)\to\caF(B)\to\caF(C)\to 0\) is exact.
    3.  exact iff it is both left and right exact, iff it preserves kernels and cokernels, iff it preserves finite limits and colimits, iff for all exact sequence \(A\to B\to C\), its image \(\caF(A)\to\caF(B)\to\caF(C)\) is exact.

!!! proof "Proof"

    (1) If \(\caF\) is left exact, then for any \(f:A\to B\) we have exact sequence \(0\to\ker(f)\to A\to B\), so that its image \(0\to\caF(\ker(f))\to\caF(A)\to\caF(B)\) is exact. Thus \(\caF(\ker(f)) = \ker(\caF(f))\), and \(\caF\) preserves kernels. Conversely, if \(f\) preserve kernels, then for any exact sequence \(0\to A\xrightarrow{f} B\xrightarrow{g} C\), \(f\cong\ker(g)\), hence \(\caF(f)\cong\ker(\caF(g))\); i.e. \(0\to\caF(A)\to\caF(B)\to\caF(C)\) is exact.

    Since additive functors preserve finite products and zeros, if it preserves kernels then it preserve equalizers, and hence all finite limits. Conversely, if it preserves all finite limits, then as it preserves zeros, it preserves kernels.

    If \(\caF\) is left exact, for all short exact sequence \(0\to A\to B\to C\to 0\), the part of image \(0\to\caF(A)\to\caF(B)\to\caF(C)\) is clearly exact. Conversely, suppose that this condition holds. Then any exact sequence \(0\to A\to B\to C\) decomposes as follows:

    ```tikzcd
    \begin{tikzcd}[column sep = small]
        & & & & & & & &0\\
        & & & & & & &\coker(g) \arrow[ur]\\
        0 \arrow[rr] & &A \arrow[rr,"f"] & &B \arrow[rr,"g"]\arrow[dr] & &C \arrow[from = dl]\arrow[ur]\\
        & & & & &\substack{\coker(f)\\\cong\im(g)} \arrow[from = dl]\arrow[dr]\\
        & & & &0 & &0
    \end{tikzcd}
    ```

    consisting of two short exact sequences, one bent at \(B\). By taking the image, we obtain the following sequence:

    ```tikzcd
    \begin{tikzcd}[column sep = small]
        & & & & & & &\caF(\coker(g))\\
        0 \arrow[rr] & &\caF(A) \arrow[rr,"\caF(f)"] & &\caF(B) \arrow[rr,"\caF(g)"]\arrow[dr] & &\caF(C) \arrow[from = dl]\arrow[ur]\\
        & & & & &\substack{\caF(\coker(f))\\\cong\caF(\im(g))} \arrow[from = dl]\\
        & & & &0
    \end{tikzcd}
    ```

    The sequences \(0\to\caF(A)\to\caF(B)\to\caF(\coker(f))\) and \(0\to\caF(\im(g))\to\caF(C)\to\caF(\coker(g))\) are exact. Thus \(\caF(f)\cong\ker\caF(\coker(f))\), and as \(\caF(\im(g))\) is a monomorphism, we see that \(\caF(f)\) is the kernel of the composition \(\caF(\coker(f))\circ\caF(\im(g)) = \caF(g)\) by [Lemma 1.21](Section-3.md#lem-co-ker-invariance), and this shows that the sequence \(0\to\caF(A)\to\caF(B)\to\caF(C)\) is exact, as desired.

    Dual argument proves (2).

    By (1) and (2), we see that \(\caF\) is exact iff it is both left and right exact, iff it preserves kernels and cokernels, iff it preserves all finite limits and colimits. Suppose that \(\caF\) is exact. If \(A\to B\to C\) is exact, then we have canonical isomorphism \(\im(f)\to\ker(g)\), and by taking \(\caF\) we see that the factor \(\im(\caF(f))\to\ker(\caF(g))\) is an isomorphism by preservation of (co)kernels and hence of (co)images. Thus the image \(\caF(A)\to\caF(B)\to\caF(C)\) is exact. Conversely, if images of exact sequences \(A\to B\to C\) are exact, then applying this three times we see that it preserves short exact sequences, hence it is exact.

!!! corollary

    Any left (resp. right) adjoint between additive categories is a right (resp. left) exact functor.

!!! proof "Proof"

    By [Corollary 1.13](Section-2.md#cor-adj-add), they are additive. Then left adjoints preserve finite colimits, and right adjoints preserve finite limits. Hence we are done by [Proposition 1.31](#prop-ext-functor-char).
