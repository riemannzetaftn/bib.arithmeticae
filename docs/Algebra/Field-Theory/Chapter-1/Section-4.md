# Section 4. Separable Extensions

Now we introduce separable extensions, which are special types of algebraic extensions. We start with the following definition.

!!! definition "Separable Polynomial"

    A polynomial \(f\in F[x]\) is said to be *separable* if in \(\bar{F}\), it has no multiple zeros: i.e. in the factorization \(f(x) = a\prod_{i=1}^{n}(x-\alpha_i)\) in \(\bar{F}[x]\), the numbers \(\alpha_i\) are distinct.

We may replace \(\bar{F}\) with any other extension where \(f\) splits completely. If \(K\) is such extension, with zeros \(\alpha_i\), then the factorization holds in the finite subextension \(E = F(\alpha_i:i=1,\cdots,n)\) (see [](<Section-3.md#prop-fin-alg-relation>)), which can be embedded by \(\varphi:E\to\bar{F}\). Then \(f = \varphi_\ast f\) factors as \(a\prod_{i=1}^{n}(x-\varphi(\alpha_i))\), and as \(\varphi\) is injective, the elements \(\alpha_i\) are distinct iff the elements \(\varphi(\alpha_i)\) are. Moreover, this argument shows that the multiplicities of zeros remain invariant for such extensions.

There are various characterizations of separable polynomials, and we introduce them before diving into separable elements and extensions. A first is the derivative criterion, which you have seen in calculus: derivative of polynomials can be defined in algebraic settings, and the criterion continues to hold.

!!! definition "Derivative"

    Given a polynomial \(f\in F[x]\), \(f(x) = \sum_{i=0}^{n}a_ix^i\), its *(algebraic) derivative* is given by \(f'(x) = \sum_{i=1}^{n}ia_ix^{i-1}\).

Then the usual laws of derivation, namely the \(F\)-linearity and the product rule \((fg)' = f'g + fg'\), continues to hold; it is a straightforward computation. Obviously, this remains invariant if we extend the base field.

!!! proposition

    A zero \(\alpha\) of a polynomial \(f\) is a multiple zero if and only if it is also a zero of \(f'\). Therefore, \(f\) is separable if and only if \(\gcd(f,f') = 1\).
    { #prop-sep-poly-derivative-test }

In particular, this shows that extending (or restricting) the base field do not change the separability, when combined with [](<Section-1.md#lem-div-gcd-invariant>).

!!! proof

    If \(\alpha\) is a multiple zero, then \(f(x) = (x-\alpha)^2g(x)\) for some \(g(x)\in\bar{F}[x]\). Then \(f'(x) = 2(x-\alpha)g(x) + (x-\alpha)^2g'(x)\), hence it vanishes at \(\alpha\). Conversely, suppose that \(f(\alpha) = f'(\alpha) = 0\). Then \(f(x) = (x-\alpha)g(x)\) for some \(g(x)\in\bar{F}[x]\), and \(f'(x) = g(x) + (x-\alpha)g'(x)\) so that \(g(\alpha) = f'(\alpha) = 0\), \(g(x) = (x-\alpha)h(x)\), and \(f(x) = (x-\alpha)^2h(x)\) as desired.

    If \(\gcd(f,f')\neq 1\), take an irreducible factor \(g\) of the gcd. Then any zero of \(g\) (which exists in the algebraic closure) is a zero of both \(f\) and \(f'\), hence a multiple zero of \(f\), and \(f\) is not separable. Conversely, if \(f\) is not separable, then there is a multiple zero \(\alpha\), which is also a zero of \(f'\). Then \(m_{\alpha,F}\) divides both \(f\) and \(f'\), so that \(\gcd(f,f')\neq 1\).

Determining separability reduces to irreducible ones.

!!! proposition

    Distinct monic irreducible polynomials do not have common zeros. Therefore, a polynomial is separable if and only if its monic irreducible factors are distinct and separable.
    { #prop-sep-into-irred-factors }

!!! proof

    Let \(f, g\) be two different monic irreducible polynomials. Then they are non-associate and hence \(\gcd(f,g) = 1\). If \(\alpha\) is a common zero, then \(m_{\alpha,F}\) divides both \(f\) and \(g\), which is a contradiction.

    Let \(f = a\prod_{i=1}^{n}p_i\) be the factorization into monic irreducibles. If \(f\) is separable, then \(p_i\)'s are distinct, for otherwise a zero of \(p_i = p_j\) is a multiple zero. Also, each \(p_i\) must be separable, for otherwise its multiple zero is a multiple zero of \(f\). Conversely, if \(p_i\)'s are distinct and separable, then there's no multiple zero of \(f\) by the first assertion.

Then the derivative criterion tells which irreducible polynomials are separable.

!!! proposition

    Let \(f\in F[x]\) be irreducible.
    { #prop-irred-sep-condition }

    1. If \(f\) is not separable, then \(\char(F) = p\) for some prime \(p\).
    2. If \(\char(F) = p\), there exist unique \(k\in\bbZ_{\ge0}\) and \(g\in F[x]\) which is irreducible and separable, such that \(f(x) = g(x^{p^k})\). In this case, every zero of \(f\) has the same multiplicity \(p^k\). In particular, \(f\) is separable iff \(k = 0\), iff \(f\) is not a polynomial in \(x^p\).

!!! proof

    If \(f\) is not separable, then \(\gcd(f,f')\neq 1\) by [](#prop-sep-poly-derivative-test). Since \(f\) is irreducible, this implies that \(f\mid f'\). But \(\deg(f')<\deg(f)\), hence we must have \(f' = 0\). This cannot happen when the characteristic is \(0\); if \(a_nx^n\) is the leading term, the derivative has leading term \(na_nx^{n-1}\) with \(na_n\neq 0\).

    Suppose that the characteristic is \(p\). If \(f\) is separable, then we may take \(k = 0\) and \(g = f\). If \(f\) is not separable, then as above we have \(f' = 0\). If we write \(f(x) = \sum_{i=0}^{n}a_ix^i\), this implies that \(ia_i = 0\) for all \(i = 1, \cdots, n\); thus either \(a_i = 0\) or \(i = 0\). That is, \(a_i = 0\) whenever \(p\mid i\), or \(f\) is a polynomial in \(x^p\). Thus there is some polynomial \(g\) with \(f(x) = g(x^p)\). The polynomial \(g\) is irreducible, for otherwise a nontrivial factorization \(g = g_1g_2\) (where both \(g_1, g_2\) are nonconstant) would lead to a nontrivial factorization \(f(x) = g_1(x^p)g_2(x^p)\). If \(g\) is separable, then we are done with \(k = 1\), and if not, there is further irreducible polynomial \(h\) such that \(g(x) = h(x^p)\) and hence \(f(x) = h(x^{p^2})\). By continuing this, we must stop at a point, since \(f\) and the polynomials \(g, h, \cdots\) are nonconstant, and the degree of \(f\) is finite. Thus we end up with the expression \(f(x) = g(x^{p^k})\) where \(g\) is separable and irreducible.

    Let us factorize such \(g\) by \(\prod_{i=1}^{m}(x-\alpha_i)\) in \(\bar{F}\), where all \(\alpha_i\) are distinct. Then \(f(x) = \prod_{i=1}^{m}(x^{p^k}-\alpha_i)\). Since \(\bar{F}\) is algebraically closed, there is some \(\beta_i\in\bar{F}\) such that \(\beta_i^{p^k} = \alpha_i\). Since \(\alpha_i\) are distinct, so are \(\beta_i\). It follows that \(f(x) = \prod_{i=1}^{m}(x-\beta_i)^{p_k}\) by [](<Section-1.md#prop-Frob-endomorphism>). Since this is the factorization in \(F[x]\) into linear factors, we see that the \(\beta_i\) are zeros of \(f\), each with multiplicity \(p^k\). This shows that \(k\), and hence \(g\), is unique.

!!! definition

    In 2 of the above proposition, the degree \(\deg(g)\), which is the number of distinct zeros of \(f\), is called the *separable degree* of \(f\) and denoted by \(\deg_s(f)\). The number \(p^k\) is called the *inseparable degree* of \(f\), and denoted by \(\deg_i(f)\).

Note that \(\deg(f) = \deg_s(f)\deg_i(f)\). We make a convention that \(\deg_s(f) = \deg(f)\) and \(\deg_i(f) = 1\) if the characteristic is \(0\).

!!! corollary

    A field \(F\) is perfect if and only if every irreducible polynomial is separable. In this case, a polynomial is separable iff it is a product of distinct irreducible polynomials.

!!! proof

    If \(F\) has characteristic \(0\), then we are done by [](#prop-irred-sep-condition). If it has characteristic \(p\), then let us write an irreducible polynomial \(f\) as \(g(x^{p^k})\) with \(g\) separable. Writing \(g(x) = \sum_{i=0}^{n}a_ix^i\), we see that each \(a_i\) is \(p^k\)-th power of some \(b_i\in F\), since the powering by \(p^k\) is \(k\)-times composition of the Frobenius automorphism. Then \(f(x) = \sum_{i=0}^{n}b_i^{p^k}x^{ip^k} = \left(\sum_{i=0}^{n}b_ix^i\right)^{p^k}\), hence if \(k\ge 1\), \(f\) is not irreducible; thus we must have \(k = 0\) and \(f\) is separable.
    
    Conversely, suppose that every irreducible polynomial of \(F\) are separable. If the characteristic is \(0\), then we are done. If the characteristic is \(p\), suppose that \(F\) is not perfect; i.e. there is some \(a\in F\) which is not a \(p\)-th power of any element in \(F\). Then the polynomial \(X^p-a\) has only one zero, for if \(b^p = a\) for some \(b\in\bar{F}\), then \(X^p-a = (X-b)^p\). It is irreducible, since any two irreducible factor of it has common zero \(b\), and by [](#prop-sep-into-irred-factors) there is only one irreducible factor. Thus we have a irreducible polynomial which is not separable; a contradiction.
    
    The second assertion follows from the first and [](#prop-sep-into-irred-factors).

Now we introduce the separable extensions.

!!! definition "Separable Element / Extension"

    An element \(\alpha\in K/F\) is called *separable* (or *separably algebraic*) if it is algebraic over \(F\) and the minimal polynomial \(m_{\alpha,F}\) is separable. The extension \(K/F\) is called *seprable* (or *seprably algebraic*) if every element of \(K\) is separable over \(F\).

The following observations are immediate: let \(E/F\) be a subextension of a separable extension \(K/F\).

- From the [observation 1](<Section-3.md#obs-min-poly-indep>), we see that if \(\alpha\in E\), then the minimal polynomial over \(F\) is the same in \(E\) or \(K\), hence any subextension of a separable extension \(K/F\) is also separable. Conversely, this argument shows that any union of separable subextensions is also separable.
    { #obs-sep-sub-and-union }
- From the [observation 2](<Section-3.md#obs-min-poly-base-change>), we see that if \(\alpha\in K\), \(m_{\alpha,E}\mid m_{\alpha,F}\), so that \(m_{\alpha,E}\) is also separable and hence \(K/E\) is separable.
    { #obs-sep-base-change }

Observe that if \(E/F\) is a subextension, then by [](Section-3.md#obs-min-poly-base-change), \(m_{\alpha,E}\mid m_{\alpha,F}\). Thus if \(\alpha\) is separable over \(F\), then it is separable over \(E\). In particular, if \(K/F\) is separable, then so are \(K/E\) and \(E/F\) (the latter is clear from [](Section-3.md#obs-min-poly-indep)).

The nature of finite separable extensions is captured by the following property.

!!! proposition

    Let \(K/F\) be a finite extension. The number of \(F\)-embeddings \(K\to L\) where \(L\) is any algebraically closed field containing \(F\) is independent of \(L\). The number is at most \([K:F]\), and the equality holds if and only if \(K/F\) is separable.

!!! proof

    We prove a slightly more general statement. Let \(\varphi:F\to F'\) be an isomorphism of fields. Then there are at most \([K:F]\) embeddings \(\psi:K\to L\) (called liftings) making the following diagram commutative: 

    ```tikzcd
        \begin{tikzcd}
            K \arrow[rr,"\psi"{description}]\arrow[dd, no head] & &L \arrow[dd,no head]\\
            \\
            F \arrow[rr,"\varphi"{description}] & &F'
        \end{tikzcd}
    ```
    where the number is independent of \(L\), and equals \([K:F]\) iff \(K/F\) is separable.

    We first prove independence. Since \(K/F\) is algebraic by [](<Section-3.md#prop-fin-alg-relation>), the embedding has image inside \(\bar{F'}\subset L\) by [](<Section-3.md#prop-alg-closure-weak-universal>) and [](<Section-3.md#thm-Artin-alg-closure>). Thus we may replace \(L\) by \(\bar{F'}\) inside \(L\), and any two algebraic closures are \(F'\)-isomorphic, hence the number is independent of the choice of \(L\).

    Then we prove the inequality and the equality when \(K/F\) is separable, by induction on the degree. If \([K:F] = 1\), then \(K = F\), hence there is only one lifting, so the inequality and moreover the equality holds. If \([K:F] > 1\), take \(\alpha\in K\setminus F\). Then the lifting of \(\varphi\) to \(\phi:F(\alpha)\to L\) corresponds to the zeros of \(\varphi_\ast m_{\alpha,F}\) in \(L\) by [](Section-3.md#rmk-simple-ext-repn-zeros); there are at most \(\deg(m_{\alpha,F}) = [F(\alpha):F]\) of them, and the number equals \([F(\alpha):F]\) if \(K/F\) is separable. Moreover, each such lifting has at most \([K:F(\alpha)]\) liftings \(K\to L\), by induction hypothesis, as \([K:F(\alpha)]<[K:F]\) and \(\phi\) induces an isomorphism from \(F(\alpha)\) to its image in \(L\), an algebraically closed field containing the image. The number equals \([K:F(\alpha)]\) when \(K/F\) is separable, since then \(K/F(\alpha)\) is also separable by [observation 2](#obs-sep-base-change). Combining them, we see that there are at most \([K:F(\alpha)]\cdot[F(\alpha):F] = [K:F]\) liftings of \(\varphi\) to \(\psi:K\to L\); note that any such embedding is obtained by a lifting of some \(\phi:F(\alpha)\to L\), namely, \(\phi = \psi|_{F(\alpha)}\). Moreover, if \(K/F\) is separable then the number equals \([K:F]\).

    If \(\alpha\in K\) is not separable, then \(\varphi_\ast m_{\alpha,F}\) has less zeros in \(L\) then the degree \([F(\alpha):F]\); thus there are \(<[F(\alpha):F]\) liftings of \(\varphi\) to \(F(\alpha)\), and each such lifting admits at most \([K:F(\alpha)]\) liftings to \(K\to L\). Since every lifting of \(\varphi\) to \(K\to L\) is obtained in this way, we see that there are less than \([K:F]\) liftings, proving the only if direction.


<!-- !!! theorem

    Let \(K/F\) be a finite extension. The number of \(F\)-embeddings \(K\to\bar{F}\) is at most \([K:F]\), and this equals \([K:F]\) if and only if \(K/F\) is separable. In general, an extension is separable if and only if it is union of finite separable subextensions.

!!! proof

    We use induction on the degree \([K:F]\). To avoid delicacy regarding identification, we slightly generalize the statement: given an isomorphism of fields \(\varphi:F\to F'\), and a finite extension \(K/F\), there is at most \([K:F]\) liftings \(\psi:K\to\bar{F'}\), and the equality holds iff \(K/F\) is separable. Here, the lifting means a morphism making the following diagram commutative:

    
    Then our theorem follows by taking \(\varphi = \id_F\). If the degree is \(1\), then there is nothing to prove; the extension is always separable, as minimal polynomials are linear, and the lifting is unique. Suppose that \([K:F]\ge 2\), and choose an element \(\alpha\in K\setminus F\). Then the number of liftings \(F(\alpha)\to\bar{F'}\) is the number of zeros of \(\varphi_\ast m_{\alpha,F}\) in \(\bar{F'}\), by [](<Section-3.md#rmk-simple-ext-repn-zeros>), which is at most \(\deg(m_{\alpha,F}) = [F(\alpha):F]\) and the equality holds iff \(\alpha\) is separable over \(F\). Each such lifting has at most \([K:F(\alpha)]\) distinct extensions to \(K\to\bar{F'}\) by the induction hypothesis, as \([K:F(\alpha)] < [K:F]\). since extensions of different embeddings are different, we see that there are at most \([K:F(\alpha)]\deg_s(m_{\alpha,F})\le[K:F(\alpha)][F(\alpha):F] = [K:F]\) embeddings of extensions.

    Suppose that \(K/F\) is separable. Then we have equality \(\deg_s(m_{\alpha,F}) = \deg(m_{\alpha,F}) = [F(\alpha),F]\), hence we have equality by induction; note that \(K/F(\alpha)\) is also separable by the [observation 2](#obs-sep-base-change). If \(K/F\) is not separable, then for some \(\alpha\in K/F\), the number of \(F\)-embeddings \(F(\alpha)\to\bar{F}\) is \(\deg_s(m_{\alpha,F}) < [F(\alpha),F]\), so that the number of \(F\)-embeddings \(K\to\bar{F}\) is at most \([K:F(\alpha)]\deg_s(m_{\alpha,F}) < [K:F]\), so we do not have equality. This completes the proof.

    Let \(K/F\) be any extension of fields. If it is separable, then by definition it is algebraic, hence is a union of finite subextensions, which are separable by the [observation 1](#obs-sep-sub-and-union). Conversely, if \(K/F\) is union of finite separable subextensions, then it is separable by the same [observation](#obs-sep-sub-and-union). -->

