---
generated_from: 2_Mainmatters/Modern-Foundations/Homology-and-Sheaves/Chapter-1/Section-3.tex   # 자동 생성: 직접 고치지 마세요
---

# Section 3. Abelian Categories

<span data-thm-start="13"></span>

Now we define abelian categories.

!!! definition

    In an additive category (and more generally, in any category with zero object), a *kernel* of a morphism \(f:A\to B\) is the equalizer of \(f\) and \(0_A^B\), denoted by \(\ker f\). Dually, a *cokernel* of \(f\) is the coequalizer of \(f\) and \(0_A^B\), denoted by \(\coker f\). We also define the *image* of \(f\) by \(\im f = \ker(\coker f)\) and the *coimage* of \(f\) by \(\coim f = \coker(\ker f)\).

Alternatively, we have the universal property described by the following diagrams.

```tikzcd
\begin{tikzcd}
    K' \arrow[drr, "\forall k"{description}]\arrow[drrrr, bend left = 15, "0"{description}]\arrow[dd, dashed, "\exists!\Tilde{k}"{description}]\\
    & &A \arrow[rr, "f"{description}] & &B\\
    K \arrow[urr, "\ker(f)"{description}]\arrow[urrrr, bend right = 15, "0"{description}]
\end{tikzcd}\quad\begin{tikzcd}
    & & & &C \arrow[dd,dashed,"\exists!\Tilde{c}"{description}]\\
    A \arrow[rr, "f"{description}]\arrow[urrrr, bend left = 15, "0"{description}]\arrow[drrrr, bend right = 15, "0"{description}] & &B \arrow[urr,"\coker(f)"{description}]\arrow[drr,"\forall c"{description}]\\
    & & & &C'
\end{tikzcd}
```

Sometimes, we denote the objects \(K\) and \(C\) by \(\ker f\) and \(\coker f\), and omit the notation for morphism. We shall use them interchangeably. Note that by [Proposition 1.2](Section-1.md#prop-monoepi), kernels (and hence images) are monomorphisms and cokernels (and hence coimages) are epimorphisms.

!!! definition "Abelian Category"

    An additive category \(\sfA\) is called *abelian* if the following conditions hold.

    1.  Every morphism has kernel and cokernel.
    2.  Every monomorphism is kernel of some morphism, and every epimorphism is cokernel of some morphism.

The first examples are \(\Ab\), \({}_R\Mod\) and \(\Mod_R\). An easy consequence is that abelian categories have all equalizers and coequalizers (and thus every finite limit and colimit), as \(\eq(f,g)\) is nothing but \(\ker(f-g)\) and \(\coeq(f,g)\) is nothing but \(\coker(f-g)\), by comparing the universal property. In particular, we have pullbacks and pushouts; explicitly, the pullback of \(A\xrightarrow{f}C\xleftarrow{g}B\) is given by \(\ker\begin{pmatrix} f &-g \end{pmatrix}\), and the pushout of \(A\xleftarrow{f}C\xrightarrow{g}B\) is given by \(\coker(\begin{pmatrix} f &-g \end{pmatrix}^T)\).

!!! lemma

    <span id="lem-kercokerker" data-box-id></span>

    In an abelian category, kernels (equivalently, monomorphisms) are kernel of its cokernel, and cokernels (equivalently, epimorphisms) are cokernel of its kernel.

!!! proof "Proof"

    Let \(A\in\sfA\), and consider the categories \(\sfA/A\) and \(A/\sfA\). Then \(\ker\) defines a functor \(A/\sfA\to\sfA/A\), as \(g = h\circ f\) implies that \(g\circ\ker f = 0\), hence \(\ker f\) factors through \(\ker g\) uniquely. Similarly, \(\coker\) defines a functor \(\sfA/A\to A/\sfA\).

    Moreover, for \(f\in A/\sfA\) and \(g\in\sfA/A\), we have a morphism \(g\to\ker f\) in \(\sfA/A\) (which must be unique) if and only if \(f\circ g = 0\), if and only if there is a morphism \(\coker g\to f\) (also unique) in \(A/\sfA\). That is, we have adjunction \(\coker\dashv\ker\).

    Then the triangle identities says that \(\ker(\coker(\ker f))\) factors through \(\ker f\) and vice versa. As the factor is unique by universal property, we conclude that \(\ker(\coker(\ker f))\cong\ker f\). Dually, \(\coker(\ker(\coker f))\cong \coker f\), so that kernels are kernel of its cokernel, and cokernels are cokernel of its kernel.

!!! proposition "First Isomorphism Theorem"

    <span id="prop-1stisomAbcat" data-box-id></span>

    Let \(f:A\to B\) be a morphism in an abelian category. We have canonical factorization of \(f\) as \(A\twoheadrightarrow\coim f\to\im f\hookrightarrow B\), where the middle morphism is an isomorphism.

After this proposition, we shall frequently identify \(\coim(f)\) with \(\im(f)\); then we have canonical factorization of \(f\) as \(A\twoheadrightarrow\im(f)\hookrightarrow B\).

!!! proof "Proof"

    Since \(\coker(f)\circ f = 0\), \(f\) factors through \(\im f = \ker(\coker f)\) uniquely. Also, \(f\circ\ker(f) = 0\), or the triple composition

    \[\begin{aligned} \ker(f)\to A \to\im f\to B \end{aligned}\]

    is \(0\), where the rightmost morphism is a monomorphism. Thus the composition of left two is \(0\), hence the morphism \(q:A\to\im f\) factors through \(\coim f = \coker(\ker f)\). Thus we have such factorization.

    Since the morphism \(i:\im f\to B\) is a monomorphism, we see that a morphism \(g:C\to A\) is zero when composed with \(f\) if and only if it is zero when composed with \(q\). Therefore, we see that \(\ker f = \ker q\). Thus to show that the map \(\coim f = \coker(\ker f) = \coker(\ker q)\) is isomorphic to \(\im f\) via the above map, it suffices to show that the morphism \(q\) is an epimorphism, by [Lemma 1.16](#lem-kercokerker).

    To show this, suppose that \(g, h:\im f\to C\) are equal when precomposed with \(q\). Then \(q\) factors through the equalizer \(e:E\to\im f\) of \(g\) and \(h\). Consider the following diagram.

    ```tikzcd
    \begin{tikzcd}
        A \arrow[rr, "q"{description}]\arrow[dd,"m"{description}]\arrow[ddrr, near end, "f"{description}] & &\im f \arrow[dd,"i"{description}]\arrow[ddll, dashed, near end, "t"{description}]\\
        \\
        E \arrow[rr, "i\circ e"{description}] & &B \arrow[rr, "q'"{description}]\arrow[dd, "q''"{description}] & &\coker(i\circ e)\\
        \\
        & &\coker f \arrow[uurr, dashed, "r"{description}]
    \end{tikzcd}
    ```

    Since \(q'\circ f = (q'\circ(i\circ e))\circ m = 0\circ m = 0\), we see that \(q'\) factors through \(q'':B\to\coker f\). As \(i\circ e\) is a composition of two monomorphism, it is also monomorphism, hence is a kernel of its cokernel, i.e. \(i\circ e = \ker q'\). We have \(q'\circ i = r\circ(q''\circ i) = r\circ 0 = 0\), hence \(i\) factors through \(\ker q' = i\circ e\), hence we have the map \(t:\im f\to E\) s.t \((i\circ e)\circ t = i\). As \(i\) is a monomorphism, we have \(e\circ t = \id_{\im f}\), hence \(e\) is a monomorphism (being equalizer) with right inverse, hence is an isomorphism. Thus \(g\circ e = h\circ e\) implies that \(g = h\), and by definition we see that \(q\) is an epimorphism.

!!! corollary

    <span id="cor-monoepiisominabcat" data-box-id></span>

    A morphism \(f:A\to B\) in an abelian category \(\sfA\) is a(n)

    1.  monomorphism iff \(\ker f = 0\) (as both an object and a morphism), iff \(\coim f\) is an isomorphism.
    2.  epimorphism iff \(\coker f = 0\) (as both an object and a morphism), iff \(\im f\) is an isomorphism.
    3.  isomorphism iff it is monomorphism and epimorphism.
    4.  zero morphism iff the kernel is an isomorphism, iff the cokernel is an isomorphism.

!!! proof "Proof"

    If \(f\) is a monomorphism, then \(f\circ\ker f = 0\) implies that \(\ker f = 0\) as a morphism. Thus we have diagram

    ```tikzcd
    \begin{tikzcd}
        0 \arrow[dd, shift right = 5pt, dashed]\arrow[drr, "0"{description}]\arrow[drrrr, bend left = 15, "0"{description}]\\
        & &A \arrow[rr, "f"{description}] & &B\\
        \ker f \arrow[uu, shift right = 5pt]\arrow[urr]\arrow[urrrr, bend right = 15,"0"{description}]
    \end{tikzcd}
    ```

    and the composition \(0\to\ker f\to 0\) is trivially \(0 = \id_0\), and the composition \(\ker f\to 0\to\ker f\) is \(\id_{\ker f}\) by the universal property. Thus \(\ker f = 0\) as objects.

    If \(\ker f = 0\), then \(\coim f = \coker(\ker f)\) is an isomorphism; as any morphism precomposed with \(\ker f\) is \(0\), the universal property is trivial to verify.

    If \(\coim f\) is an isomorphism, then \(f:A\cong\coim f\cong\im f\hookrightarrow B\) is a monomorphism.

    The proof for epimorphism is dual.

    An isomorphism is monomorphism and epimorphism. If a morphism is both a monomorphism and an epimorphism, by (1) and (2) we see that \(\coim f, \im f\) are isomorphisms, so that their composition \(f:A\to\coim f\cong\im f\to B\) is also an isomorphism.

    If \(f = 0\), then the identity \(\id_A\) obviously satisfies the universal property of kernel, and \(\id_B\) satisfies the universal property of cokernel. Conversely, if kernel or cokernel is an isomorphism, then it is zero when (pre)composed with isomorphism, hence is itself zero by (pre)composing its inverse.

!!! remark

    <span id="rmk-abcat1stisom" data-box-id></span>

    In fact, one can replace the condition (2) in the definition of abelian category with the first isomorphism theorem. Indeed, let \(\sfA\) be an additive category with condition (1). Then the existence of factorization \(A\to\coim f\to\im f\to B\), and the proof that for monomorphisms, \(\coim f\) is an isomorphism, still work. Thus in such categories, a monomorphism is isomorphic to \(\im f = \ker(\coker f)\) as desired. Dual argument completes the proof.

!!! proposition

    <span id="prop-abcat-fnct-cat" data-box-id></span>

    Let \(\sfA\) be an abelian category. Then so is any functor category \([\sfI,\sfA]\) with small index category, where addition of morphisms, zero objects, zero morphisms, direct sums, kernels and cokernels are given pointwise.

!!! proof "Proof"

    Let \(\eta,\varepsilon:\caF\to\caG\) be two morphisms in the functor category. Then the morphisms \(\eta_i-\varepsilon_i:\caF(i)\to\caG(i)\) for \(i\in\Ob(\sfI)\) form a natural transformation: as composition in \(\sfA\) is bilinear, \(\caG(\phi)\circ(\eta_i-\varepsilon_i) = \caG(\phi)\circ\eta_i - \caG(\phi)\circ\varepsilon_i = \eta_j\circ\caF(\phi)-\varepsilon_j\circ\caF(\phi) = (\eta_j-\varepsilon_j)\circ\caF(\phi)\) for every morphism \(\phi:i\to j\) in \(\sfI\). Clearly, zero morphisms \(0:\caF(i)\to\caG(i)\) form a natural transformation, hence the componentwise operations define abelian groups \(\Nat(\caF,\caG)\) for each \(\caF,\caG:\sfI\to\sfA\). Since composition in \(\sfA\) is bilinear, so is the composition of natural transformations (which are defined componentwise).

    By the theorem on (co)limits in functor categories, \([\sfI,\sfA]\) has direct sums and in particular zero objects, which are given pointwise. Thus the evaluation functors \(\ev_i\) preserve zero morphisms, and it follows from the same theorem that \([\sfI,\sfA]\) has kernels and cokernels, which are computed pointwise.

    Finally, if a morphism in \([\sfI,\sfA]\) is pointwise an isomorphism (i.e. it is a natural transformation whose every component morphism is an isomorphism), then it is isomorphism itself. Therefore, the first isomorphism theorem follows, and by [Remark 1.19](#rmk-abcat1stisom) we are done.

The following lemma appears handy later.

!!! lemma

    <span id="lem-co-ker-invariance" data-box-id></span>

    Let \(f:A\to B\). Composing \(f\) with a monomorphism do not change kernel, and precomposing \(f\) with an epimorphism do not change the cokernel.

!!! proof "Proof"

    Suppose that \(i:B\to C\) is a monomorphism. Then a morphism \(k:K\to A\) satisfies \((i\circ f)\circ k = 0\) iff \(f\circ k = 0\), hence the universal properties coincide. Dual argument proves the second assertion.
