---
generated_from: 2_Mainmatters/Modern-Foundations/Homology-and-Sheaves/Chapter-1/Section-1.tex   # 자동 생성: 직접 고치지 마세요
---

# Section 1. Monomorphisms and Epimorphisms

<span data-thm-start="0"></span>

Before diving into the theory of abelian categories, we recall the general theory of monomorphisms and epimorphisms. They are analogues of injective and surjective functions in set theory, and for abelian categories they are particularly well-behaved.

!!! definition

    A morphism \(\varphi:A\to B\) in a category \(\sfC\) is called a *monomorphism* if for every \(\psi,\phi:C\to A\) in \(\sfC\), \(\varphi\circ\psi = \varphi\circ\phi\) implies \(\psi = \phi\). Dually, \(\varphi\) is called an *epimorphism* if for every \(\psi,\phi:B\to C\) in \(\sfC\), \(\psi\circ\varphi = \phi\circ\varphi\) implies \(\psi = \phi\).

!!! proposition

    <span id="prop-monoepi" data-box-id></span>

    Let \(\sfC\) be a category.

    1.  If a morphism has a left inverse, it is a monomorphism, and if a morphism has a right inverse, it is an epimorphism. In particular, isomorphisms are both monomorphisms and epimorphisms.
    2.  A monomorphism with right inverse, or an epimorphism with left inverse, is an isomorphism.
    3.  All equalizers are monomorphisms, and all coequalizers are epimorphisms.
    4.  Composition of monomorphisms is a monomorphism, and composition of epimorphisms is an epimorphism.
    5.  If \(\varphi\circ\psi\) is a monomorphism, then so is \(\psi\), and if the composition is an epimorphism, then so is \(\varphi\).

Be careful that a morphism which is both a monomorphism and an epimorphism might not be an isomorphism; the above \(\iota:\bbZ\to\bbQ\) is the counterexample.

!!! proof "Proof"

    (1) Suppose that \(\varphi\) has a left inverse \(\varphi'\), and \(\varphi\circ\psi = \varphi\circ\phi\). Then \(\psi = (\varphi'\circ\varphi)\circ\psi = (\varphi'\circ\varphi)\circ\phi = \phi\), as desired. The other statement is dual.

    (2) Let \(\varphi:A\to B\) be a monomorphism with right inverse \(\varphi'\). Then \(\varphi\circ(\varphi'\circ\varphi) = (\varphi\circ\varphi')\circ\varphi = \id_B\circ\varphi = \varphi = \varphi\circ\id_A\), hence \(\varphi'\circ\varphi = \id_A\), and \(\varphi'\) is the two-sided inverse of \(\varphi\), and we are done. The other statement is dual.

    (3) Let \(e:\eq(f,g)\to A\) be an equalizer of morphisms \(f, g:A\to B\). If \(e\circ a = e\circ b\) for some \(a, b:C\to\eq(f,g)\), as \(e\circ a = e\circ b\) equalize \(f, g\), by the universal property we must have \(a = b\). The proof for coequalizer is dual.

    (4) Let \(\varphi_1,\varphi_2\) be monomorphisms with composition \(\varphi_2\circ\varphi_1\) defined. If \((\varphi_2\circ\varphi_1)\circ\psi = (\varphi_2\circ\varphi_1)\circ\phi\), as \(\varphi_2\) is monomorphism, \(\varphi_1\circ\psi = \varphi_1\circ\phi\). As \(\varphi_1\) is also a monomorphism, \(\psi = \phi\), as desired. The other statement is dual.

    (5) Suppose that \(\psi\circ\phi_1 = \psi\circ\phi_2\). Then \((\varphi\circ\psi)\circ\phi_1 = (\varphi\circ\psi)\circ\phi_2\), hence \(\phi_1 = \phi_2\), as desired. The other one is dual.

!!! lemma

    <span id="lem-monolimepicolim" data-box-id></span>

    A morphism \(\varphi:A\to B\) is a monomorphism iff the following diagram is pullback square.

    ```tikzcd
    \begin{tikzcd}
        A \arrow[rr,equal]\arrow[dd,equal] & &A\arrow[dd,"\varphi"{description}]\\
        \\
        A \arrow[rr, "\varphi"{description}] & &B
    \end{tikzcd}
    ```

    Also, \(\varphi\) is an epimorphism iff the following diagram is pushout square.

    ```tikzcd
    \begin{tikzcd}
        A \arrow[rr,"\varphi"{description}]\arrow[dd, "\varphi"{description}] & &B\arrow[dd, equal]\\
        \\
        B \arrow[rr, equal] & &B
    \end{tikzcd}
    ```

!!! proof "Proof"

    Note that a cone over diagram is just a pair of morphisms \(C\to A\) which are coequalized by \(\varphi\), and the factorization implies that two morphisms are equal, hence the universal property coincides with the definition of monomorphism. The proof for epimorphism is dual.
