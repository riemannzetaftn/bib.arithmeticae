---
generated_from: 2_Mainmatters/Modern-Foundations/Homology-and-Sheaves/Chapter-1/Section-2.tex   # 자동 생성: 직접 고치지 마세요
---

# Section 2. Additive Categories

<span data-thm-start="3"></span>

In this section, we define additive categories, where we can add (and subtract) objects and morphisms.

!!! definition "Additive Category"

    <span id="def-add-cat" data-box-id></span>

    An *additive category* is a category \(\sfA\) with the following conditions and structures.

    1.  It has *zero object*, which is both initial and final, denoted by \(0\). Then for any pair of objects \(A, B\), there is a unique composition \(A\to 0\to B\), called the *zero morphism* from \(A\) to \(B\), denoted by \(0 = 0_A^B\).

    2.  It has every *finitary biproduct*, or *finitary direct sum*: i.e. for any finite family of object \(A_1, \cdots, A_n\), there is an object \(A\) with morphisms \(i_k:A_k\to A\) and \(p_k:A\to A_k\), such that

        -   \((A,(i_k)_{k=1}^{n})\) is the coproduct of \(A_k\)’s, and \((A,(p_k)_{k=1}^{n})\) is the product of \(A_k\)’s.
        -   \(p_k\circ i_k = \id_{A_k}\) for all \(k\), and \(p_l\circ i_k = 0_{A_k}^{A_l}\) for all \(k\neq l\).

        The biproduct is denoted by \(A_1\oplus\cdots\oplus A_n\) or \(\oplus_{k=1}^{n}A_k\).

    3.  The sets \(\Hom_\sfA(A,B)\) are given structures of abelian groups, in a way that the composition is distributive (or biadditive, \(\bbZ\)-bilinear); i.e. \(f\circ(g_1+g_2) = f\circ g_1+f\circ g_2\) and \((f_1+f_2)\circ g = f_1\circ g+f_2\circ g\). It follows that hom sets form a functor \(\Hom_\sfA:\sfA^\op\times\sfA\to\Ab\).

!!! remark

    <span id="rmk-zero-morphism" data-box-id></span>

    Let \(\sfA\) be any category with a zero object. Any morphism composed or precomposed with zero morphism is again zero. Indeed, the composition \(A\to 0\to B\to C\) is simply \(A\to 0\to C\), by initiality of \(0\), and the composition \(C\to A\to 0\to B\) is simply \(C\to 0\to B\) by finality of \(0\).

    Under the same assumption, an object \(A\) of \(\sfA\) is zero iff \(\id_A\) is zero. If \(A\) is a zero object, then \(\Hom_\sfA(A,A)\) is a singleton, hence a trivial group, and \(\id_A = 0_A^A\) is the unique element. If \(\id_A = 0_A^A\), then we have factorization \(\id_A:A\to 0\to A\), and the composition \(0\to A\to 0\) is clearly the identity morphism of \(0\), hence we have isomorphism \(A\cong 0\).

    If \(\sfA\) is a category satisfying conditions (1) and (3), for \(A, B\in\Ob(\sfA)\), \(0_A^B\) is the identity of the abelian group \(\Hom_\sfA(A,B)\). Indeed, the set \(\Hom_\sfA(0,B)\) is a singleton and hence a trivial group \(\{0_0^B\}\), and the zero morphism \(0_A^B\) lies in the image of the group homomorphism \(\Hom_\sfA(0_A^0,B):\Hom_\sfA(0,B)\to\Hom_\sfA(A,B)\) from a trivial group; thus it must be the identity.

!!! lemma

    <span id="lem-biprod-identity" data-box-id></span>

    In an additive category \(\sfA\) with finitary direct sum \(A = \oplus_{k\in I}A_k\), we have the identity

    \[\begin{aligned} \sum_{k\in I}i_k\circ p_k = \id_{A}. \end{aligned}\]

    Moreover, in any category \(\sfA\) with conditions (1) and (3) of [Definition 1.4](#def-add-cat), an object \(A\) with morphisms \(i_k:A_k\to A\) and \(p_k:A\to A_k\) is a direct sum iff the equations regarding \(p_l\circ i_k\) and the above equation holds true.

!!! proof "Proof"

    Suppose that \(A\) with the morphisms \(i_k, p_k\) form a biproduct. Then we have

    \[\begin{aligned} \left(\sum_{k=1}^{n}i_k\circ p_k\right)\circ i_l &= i_l\circ(p_l\circ i_l) + \sum_{k\neq l}i_k\circ(p_k\circ i_l)\\ &= i_l\circ\id_{A_l} + \sum_{k\neq l}i_k\circ 0_{A_l}^{A_k}\\ &= i_l + 0_{A_l}^{A}\\ &= i_l \end{aligned}\]

    and obviously \(\id_A\circ i_l = i_l\) for all \(l\in I\), hence by the universal property of coproduct we obtain the equation.

    Conversely, suppose that we have equations regarding \(p_l\circ i_k\) and the above equality. Let \((B,(\psi_k)_{k\in I})\) be any co-cone over \((A_k)_{k\in I}\). If \(\varphi:A\to B\) is a morphism of co-cones, then we must have

    \[\begin{aligned} \varphi &= \varphi\circ\id_A = \varphi\circ\sum_{k\in I}i_k\circ p_k = \sum_{k\in I}(\varphi\circ i_k)\circ p_k = \sum_{k\in I}\psi_k\circ p_k, \end{aligned}\]

    and for this choice of \(\varphi\) we have

    \[\begin{aligned} \varphi\circ i_l &= \sum_{k\in I}\psi_k\circ(p_k\circ i_l) = \psi_l\circ\id_{A_l} + \sum_{k\neq l}\psi_k\circ 0_{A_l}^{A_k} = \psi_l + \sum_{k\neq l}0_{A_l}^{B} = \psi_l, \end{aligned}\]

    hence this is the unique morphism of co-cones, so that \(A\) with \(i_k\)’s form coproduct of \(A_k\)’s. If \((B,(\psi_k)_{k\in I})\) is a cone over \((A_k)_{k\in I}\), then by similar computation we have unique morphism of cones \(\varphi = \sum_{k\in I}i_k\circ\psi_k\).

!!! remark

    In the sense of linear algebra, we shall write morphisms from or into direct sums as matrices: i.e. if \(\varphi:\oplus_{k=1}^{n}A_k\to B\) is induced from morphisms \(\psi_k:A_k\to B\), \(k = 1, 2, \cdots, n\), then it is \(\varphi = \sum_{k=1}^{n}\psi_k\circ p_k\), and we write this by the matrix \(\begin{pmatrix}\psi_1 &\psi_2 &\cdots &\psi_n\end{pmatrix}\), and if \(\varphi:B\to\oplus_{k=1}^{n}A_k\) is induced from \(\psi_k:B\to A_k\), then \(\varphi = \sum_{k=1}^{n}i_k\circ\psi_k\), and we write this as \(\begin{pmatrix}\psi_1 &\psi_2 &\cdots &\psi_n\end{pmatrix}^T\).

    This generalizes more: a morphism \(\varphi:\oplus_{j=1}^{n}A_j\to\oplus_{k=1}^{m}B_k\) corresponds to morphisms \(\varphi_{kj}:A_j\to B_k\) as follows:

    ```tikzcd
    \begin{tikzcd}
        \oplus_{j=1}^{n}A_j \arrow[rr,"\varphi"]\arrow[dd,shift right=5pt,swap,"p^A_j"] & &\oplus_{k=1}^{m}B_k \arrow[dd,shift right=5pt,swap,"p^B_k"]\\
        \\
        A_j \arrow[rr,"\varphi_{kj}"]\arrow[uu,shift right=5pt,swap,"i^A_j"] & &B_k \arrow[uu,shift right=5pt,swap,"i^A_k"]
    \end{tikzcd}
    ```

    if we define \(\varphi_{kj} := p^B_k\circ\varphi\circ i^A_j\), then we have \(\varphi = \sum_{j,k}i^B_k\circ\varphi_{kj}\circ p^A_j\), as we have

    \[\begin{aligned} p^B_{l_0}\circ\left(\sum_{j,k}i^B_k\circ\varphi_{kj}\circ p^A_j\right)\circ i^A_{j_0} = \varphi_{j_0l_0} \end{aligned}\]

    for all \(j_0, l_0\) and we may use the universal properties. In this case, we represent this map by a matrix

    \[\begin{aligned} M_\varphi := \begin{pmatrix} \varphi_{11} &\cdots &\varphi_{1n}\\ \vdots &\ddots &\vdots\\ \varphi_{m1} &\cdots &\varphi_{mn} \end{pmatrix} \end{aligned}\]

    which makes sense in view of composition. Indeed, if \(M_\psi = (\psi_{lk})_{k\le m,l\le p}\) is another such matrix; i.e. \(\psi\) is a morphism \(\oplus_{k=1}^{m}B_k\to\oplus_{l=1}^{p}C_l\) corresponding to \(\psi_{lk}\)’s, then we have composition

    \[\begin{aligned} \psi\circ\varphi &= \left(\sum_{k,l}i^C_l\circ\psi_{lk}\circ p^C_k\right)\left(\sum_{j,k}i^B_k\circ\varphi_{kj}\circ p^A_j\right) = \sum_{j,l}\left(i^C_l\circ\left(\sum_{k=1}^{m}\psi_{lk}\circ\varphi_{kj}\right)\circ p^A_j\right) \end{aligned}\]

    where the inner sum is the \(lj\)-entry of the matrix product \(M_\psi M_\varphi\).

    For instance, the *diagonal morphism* \(\Delta_A:A\to A\oplus A\) and the *codiagonal morphism* \(\nabla_A:A\oplus A\to A\) are the morphisms given by the matrices

    \[\begin{aligned} &\begin{pmatrix} \id_A\\ \id_A \end{pmatrix} &&\text{and} &\begin{pmatrix} \id_A &\id_A \end{pmatrix}. \end{aligned}\]

    Also, given a sequence of morphisms \(f_k:A_k\to B_k\), there is a morphism \(\oplus_{k=1}^{m}f_k:\oplus_{k=1}^{m}A_k\to\oplus_{k=1}^{m}B_k\) given by the diagonal matrix \(\diag(f_1,\cdots,f_m)\). This is explicitly given by \(\sum_{k=1}^{m}i^B_k\circ f_k\circ p^A_k\), and it has the property that \(p^B_{k_0}\circ\oplus f_k = f_{k_0}\circ p^A_{k_0}\) and \((\oplus f_k)\circ i^A_{k_0} = i^B_{k_0}\circ f_{k_0}\); thus this equals the morphisms \(\prod_{k=1}^{m}f_k\) and \(\coprod_{k=1}^{m}f_k\) at the same time.

!!! proposition

    <span id="prop-addition-unique" data-box-id></span>

    In an additive category \(\sfA\), the choice of group structures on hom-sets is unique.

!!! proof "Proof"

    For \(f, g:A\to B\) we have

    \[\begin{aligned} f+g = \begin{pmatrix} \id_B &\id_B \end{pmatrix}\begin{pmatrix} f &0\\ 0 &g \end{pmatrix}\begin{pmatrix} \id_A\\ \id_A \end{pmatrix} = \nabla_B\circ(f\oplus g)\circ\Delta_A, \end{aligned}\]

    and the latter expression only relies on the biproduct structures (or the universal properties).

!!! remark

    It follows that the group structure is in fact an intrinsic *property* of the category, not an additional *structure* we arbitrarily impose to \(\sfA\). In other words, the additive categories are a *special type of categories*, rather than *something more than a category*.

The above definition of additive category is easy to admit, but turns out to be redundant; i.e. we can assume much less to recover the whole condition, and by doing so checking whether some categories are additive gets much easier. We explain this by next two propositions.

!!! proposition

    <span id="prop-reduction-biproduct" data-box-id></span>

    A category \(\sfA\) with a zero object has all finitary biproducts iff it has binary biproducts.

!!! proof "Proof"

    The only if direction is trivial. To show the other direction, we claim that for families \((A_k)_{k\in I}\) and \((A_k)_{k\in J}\) with disjoint index sets and biproducts \(A_I, A_J\), the object \(A := A_I\oplus A_J\) (with natural morphisms \(i_I, i_J, p_I, p_J\)) is the biproduct of \((A_k)_{k\in I\cup J}\).

    The natural morphisms are given by compositions

    \[\begin{aligned} & i'_k := \begin{cases} i_I\circ i_k, &k\in I,\\ i_J\circ i_k, &k\in J \end{cases} &&\text{and} &p'_k := \begin{cases} p_k\circ p_I, &k\in I,\\ p_k\circ p_J, &k\in J. \end{cases} \end{aligned}\]

    To prove that they form coproduct, suppose that \((B,(\psi_k)_{k\in I\cup J})\) is a co-cone. Then \((B,(\psi_k)_{k\in I})\) and \((B,(\psi_k)_{k\in J})\) are also co-cones, we see that there are unique morphisms \(\varphi_I:A_I\to B\) and \(\varphi_J:A_J\to B\) such that \(\varphi_I\circ i_k = \psi_k\) for all \(k\in I\) and \(\varphi_J\circ i_k = \psi_k\) for all \(k\in J\). Then \(B\) with \(\varphi_I, \varphi_J\) is a co-cone over \((A_I, A_J)\), hence there is a unique morphism \(\varphi:A\to B\) such that \(\varphi\circ i_I = \varphi_I\) and \(\varphi\circ i_J = \varphi_J\). Combining the equations we see that \(\varphi\circ( i_I\circ i_k) = \psi_k\) for all \(k\in I\) and \(\varphi\circ(i_J\circ i_k) = \psi_k\) for all \(k\in J\); i.e. \(\varphi\circ i'_k = \psi_k\) for all \(k\in I\cup J\). Thus we have proved the existence. If \(\varphi'\) is any other morphism of co-cones, then by definition of \(i'_k\) we see that \(\varphi'\circ i_I\) and \(\varphi'\circ i_J\) are morphisms of co-cones from \(A_I, A_J\to B\), hence we must have \(\varphi'\circ i_I = \varphi_I, \varphi'\circ i_J = \varphi_J\); i.e. \(\varphi'\) is a morphism of co-cones over \((A_I, A_J)\), and we must have \(\varphi' = \varphi\), proving uniqueness. The proof for the product is dual.

    It remains to check equations on morphisms. If \(l, k\in I\), then

    \[\begin{aligned} p'_l\circ i'_k &= p_l\circ p_I\circ i_I\circ i_k = p_l\circ i_k = \begin{cases} \id_{A_k} &l = k,\\ 0_{A_k}^{A_l} &l\neq k. \end{cases} \end{aligned}\]

    We have the same result if \(l, k\in J\). If \(l\in I\) and \(k\in J\), or vice versa, as \(p_I\circ i_J\) and \(p_J\circ i_I\) are zero, the above composition is \(0_{A_k}^{A_l}\). Thus we are done.

    We end the proof by induction on the size of \(I\). If \(\abs{I} = 0\), we have zero object by assumption. If \(\abs{I} = 1\), this is trivial, as the unique object \(A_i\) with identity morphisms obviously form a unary biproduct over itself. If \(\abs{I}\ge 2\), then we choose \(i_0\in I\), and take \(I' = I\setminus\{i_0\}\), and \(J = \{i_0\}\). By the previous case and induction hypothesis, both families over \(I'\) and \(J\) have biproducts, and hence so does the family \((A_i)_{i\in I}\).

!!! proposition

    <span id="prop-reduction-add-cat" data-box-id></span>

    If a category \(\sfA\) satisfies (3) of [Definition 1.4](#def-add-cat), has initial (or final) object, and has all binary products (or all binary coproducts), then it is additive.

!!! proof "Proof"

    If \(\sfA\) has an initial object \(A\), then \(\Hom_\sfA(A,A)\) is a singleton and hence a trivial group. Thus \(\id_A\) is the identity of the group. Thus for any \(f:B\to A\), we see that \(f = \id_A\circ f = (\id_A+\id_A)\circ f = \id_A\circ f + \id_A\circ f = f+f\), so that \(f\) is the identity of the group \(\Hom_\sfA(B,A)\), so that \(\Hom_\sfA(B,A)\) is a singleton, or \(A\) is final. A dual argument shows that any final object is also initial, and hence \(\sfA\) has a zero object.

    We now claim that the binary product is binary biproduct. If \(A_1, A_2\in\Ob(\sfA)\) and \(A = A_1\times A_2\) is the product with projections \(p_1, p_2\), then we have morphisms \(i_1 = (\id_{A_1},0_{A_1}^{A_2}):A_1\to A\) and \(i_2 = (0_{A_2}^{A_1},\id_{A_2}):A_2\to A\). By definition the conditions for \(p_l\circ i_k\) holds, and it suffices to show the identity \(\id_A = i_1\circ p_1 + i_2\circ p_2\) by [Lemma 1.6](#lem-biprod-identity). Indeed, we have \(p_k\circ(i_1\circ p_1+i_2\circ p_2) = p_k\) for \(k = 1, 2\), and by universal property of product we are done.

    If we are given binary coproduct, it is also the binary biproduct. If \(A = A_1\coprod A_2\) is the coproduct with inclusions \(i_1, i_2\), then there are morphisms \(p_1\) induced from \(\id_{A_1}\) and \(0_{A_2}^{A_1}\) and \(p_2\) induced from \(0_{A_1}^{A_2}\) and \(\id_{A_2}\). By definition we have identities regarding \(p_l\circ i_k\), and we claim that \(\id_A = i_1\circ p_1 + i_2\circ p_2\). Indeed, we have \((i_1\circ p_1+i_2\circ p_2)\circ i_k = i_k\) for \(k = 1, 2\), and by the universal property of coproduct we are done.

    Then every finitary biproducts exists, by [Proposition 1.10](#prop-reduction-biproduct). This completes the proof.

!!! remark

    Essentially the same argument (if we replace \(I = \{1,2\}\) with finite sets) shows that in additive category, a finite product (or coproduct) naturally inherits a structure as direct sum.

We also have additive functors between additive categories.

!!! definition "Additive Functor"

    An *additive functor* \(\caF:\sfA\to\sfD\) between additive categories is a functor such that

    1.  It preserves every finitary biproduct: i.e. for any biproduct \(A = \oplus_{k\in I}A_k\) with projections \(p_k\) and inclusions \(i_k\), the object \(\caF(A)\) is the biproduct \(\oplus_{k\in I}\caF(A_k)\) with projections \(\caF(p_k)\) and inclusions \(\caF(i_k)\). In particular, it preserves zero object and hence zero morphisms.
    2.  It is additive on morphisms: i.e. for each pair \(A,B\in\Ob(\sfA)\), the map on morphisms \(\Hom_\sfA(A,B)\to\Hom_\sfD(\caF(A),\caF(B))\) is an abelian group homomorphism. In other words, it preserves addition of morphisms, or \(\caF(f+g) = \caF(f)+\caF(g)\).

This definition could be simplified too. The following proof is application of previous arguments to functors.

!!! proposition

    For a functor \(\caF:\sfA\to\sfD\) between additive categories, the followings are equivalent.

    1.  \(\caF\) is additive.
    2.  \(\caF\) is additive on morphisms.
    3.  \(\caF\) preserves finitary biproducts.
    4.  \(\caF\) preserves initial or final object, and all binary products or all binary coproducts.

!!! proof "Proof"

    Clearly (1) implies (2). Suppose (2). Then by the functoriality and additivity on morphisms, we have identities

    \[\begin{aligned} &\caF(p_l)\circ\caF(i_k) = \begin{cases} \id_{\caF(A_k)} &k = l,\\ 0_{\caF(A_k)}^{\caF(A_l)} &k\neq l \end{cases} &&\text{and} &\sum_{k\in I}\caF(i_k)\circ\caF(p_k) = \id_{\caF(A)}. \end{aligned}\]

    Thus \(\caF\) preserves finite direct sums by [Lemma 1.6](#lem-biprod-identity).

    Clearly (3) implies (4). Suppose (4). Then it preserves the zero object, since any zero object is initial and final, hence its image is initial or final by assumption, which must be the zero object in the additive category \(\sfD\) by the proof of [Proposition 1.11](#prop-reduction-add-cat). It follows that it preserves the zero morphisms, since a factorization \(A\to 0\to B\) induces a factorization \(\caF(A)\to 0\to\caF(B)\).

    Let \(A = A_1\times A_2\) be a binary product with projections \(p_1, p_2\). Then \(\caF(A)\) is the binary product \(\caF(A_1)\times\caF(A_2)\) with projections \(\caF(p_1), \caF(p_2)\). Then as in the proof of [Proposition 1.11](#prop-reduction-add-cat), \(A\) is the biproduct with \(i_1 = (\id_{A_1},0_{A_1}^{A_2})\) and \(i_2 = (0_{A_2}^{A_1},\id_{A_2})\). Since \(\caF\) preserves binary products, we see that \(\caF(i_1) = (\id_{\caF(A_1)},0_{\caF(A_1)}^{\caF(A_2)})\) and \(\caF(i_2) = (0_{\caF(A_2)}^{\caF(A_1)},\id_{\caF(A_2)})\). Thus the proposition shows that \(\caF(A)\) with \(\caF(p_k), \caF(i_k)\) form the binary biproduct, as desired. Similarly, preservation of binary coproducts imply preservation of binary biproducts.

    Recall the proof of [Proposition 1.8](#prop-addition-unique). Since \(\caF\) preserves binary biproducts, zero morphisms and identities, we see that \(\caF\) preserves diagonal morphisms, codiagonal morphisms and the direct sum of morphisms \(f\oplus g\). Therefore,

    \[\begin{aligned} \caF(f+g) = \caF(\nabla_B\circ(f\oplus g)\circ\Delta_A) = \nabla_{\caF(B)}\circ(\caF(f)\oplus\caF(g))\circ\Delta_{\caF(A)} = \caF(f)+\caF(g) \end{aligned}\]

    and \(\caF\) is additive on morphisms, and the implication (2) \(\implies\) (3) says that \(\caF\) preserves every finitary biproducts, so that \(\caF\) is additive.

!!! corollary

    Every left or right adjoint functor between additive categories is additive.

!!! proof "Proof"

    Left adjoints preserve initial object and binary coproducts, and right adjoints preserve final object and binary products.
