# Section 4. Separable Extensions

Now we introduce separable extensions, which are special types of algebraic extensions. We start with separable polynomials.

## Separable Polynomials

!!! definition "Separable Polynomial"

    A polynomial \(f\in F[x]\) is said to be *separable* if in \(F^a\), it has no multiple zeros: i.e. in the factorization \(f(x) = a\prod_{i=1}^{n}(x-\alpha_i)\) in \(F^a[x]\), the zeros \(\alpha_i\) are distinct.
    { #def-sep-poly }

- Let \(\iota:F\to K\) be any extension. Then \(\iota\) can be extended to an extension \(\iota':F^a\to K^a\) by [](<Section-3.md#cor-alg-cl-functorial-and-isom>). Thus the factorization in \(F^a[x]\) induces a factorization \(\iota_\ast f = a\prod_{i=1}^{n}(x-\iota(\alpha_i))\) in \(K^a[x]\), so that the zeros and their multiplicities are preserved by \(\iota\). In particular, \(f\) is separable iff \(\iota_\ast f\) is.
- As a consequence, the above definition can be generalized: \(f\) is separable iff it has no multiple zero in some field extension \(\iota:F\to K\) where \(\iota_\ast f\) splits into linear factors. Indeed, the factorization \(f = a\prod_{i=1}^{n}(x-\alpha_i)\) in \(F^a[x]\) gives the factorization in \(K^a[x]\), and as zeros lie in \(K\), it is a factorization in \(K[x]\), so the zeros and their multiplicities are preserved by \(\iota\).
    { #obs-zero-multi-sep-preserved }
- If \(g\mid f\) in \(F[x]\), then it does in \(F^a[x]\). It follows that the zeros of \(g\) form a sub-multiset of the zeros of \(f\), and hence if \(f\) is separable, then so is \(g\).
    { #obs-sep-divisor-sep }

There are various characterizations of separable polynomials, and we introduce them before diving into separable elements and extensions. A first is the derivative criterion, which you have seen in calculus: derivative of polynomials can be defined in algebraic settings, and the criterion continues to hold.

!!! definition "Derivative"

    Given a polynomial \(f\in F[x]\), \(f(x) = \sum_{i=0}^{n}a_ix^i\), its *(algebraic) derivative* is given by \(f'(x) = \sum_{i=1}^{n}ia_ix^{i-1}\).

Then the usual laws of derivation, namely the \(F\)-linearity and the product rule \((fg)' = f'g + fg'\), continues to hold; verifications are done by straightforward computation. Obviously, this remains invariant if we extend the base field; we have \((\iota_\ast f)' = \iota_\ast(f')\).

!!! proposition

    A zero \(\alpha\in K\) of a polynomial \(f\in F[x]\) is a multiple zero if and only if it is also a zero of \(f'\). Therefore, \(f\) is separable if and only if \(\gcd(f,f') = 1\).
    { #prop-sep-poly-derivative-test }

Being a zero, their multiplicity, derivative, and gcds are preserved by \(F\)-embeddings and their induced map on polynomials; thus we may replace \(K\) by \(F^a\), which we do below.

!!! proof

    If \(\alpha\) is a multiple zero, then \(f(x) = (x-\alpha)^2g(x)\) for some \(g(x)\in F^a[x]\). Then \(f'(x) = 2(x-\alpha)g(x) + (x-\alpha)^2g'(x)\), hence it vanishes at \(\alpha\). Conversely, suppose that \(f(\alpha) = f'(\alpha) = 0\). Then \(f(x) = (x-\alpha)g(x)\) for some \(g(x)\in F^a[x]\), and \(f'(x) = g(x) + (x-\alpha)g'(x)\) so that \(g(\alpha) = f'(\alpha) = 0\), \(g(x) = (x-\alpha)h(x)\), and \(f(x) = (x-\alpha)^2h(x)\) as desired.

    If \(\gcd(f,f')\neq 1\), take an irreducible factor \(g\) of the gcd. Then any zero of \(g\) (which exists in the algebraic closure) is a zero of both \(f\) and \(f'\), hence a multiple zero of \(f\), and \(f\) is not separable. Conversely, if \(f\) is not separable, then there is a multiple zero \(\alpha\), which is also a zero of \(f'\). Then \(m_{\alpha,F}\) divides both \(f\) and \(f'\), so that \(\gcd(f,f')\neq 1\).

Determining separability reduces to irreducible ones.

!!! proposition

    Distinct monic irreducible polynomials do not have common zeros in any extension. Therefore, a polynomial is separable if and only if its monic irreducible factors are distinct and separable.
    { #prop-sep-into-irred-factors }

!!! proof

    Let \(f, g\) be two different monic irreducible polynomials. Then they are non-associate and hence \(\gcd(f,g) = 1\). If \(\alpha\in K\) is a common zero, then \(m_{\alpha,F}\) divides both \(f\) and \(g\), which is a contradiction.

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

    Let us factorize such \(g\) by \(\prod_{i=1}^{m}(x-\alpha_i)\) where \(\alpha_i\)'s are distinct. Then \(f(x) = \prod_{i=1}^{m}(x^{p^k}-\alpha_i)\). Since \(F^a\) is algebraically closed, there is some \(\beta_i\in F^a\) such that \(\beta_i^{p^k} = \alpha_i\). Since \(\alpha_i\) are distinct, so are \(\beta_i\). It follows that \(f(x) = \prod_{i=1}^{m}(x-\beta_i)^{p^k}\) by [](<Section-1.md#prop-Frob-endomorphism>). Since this is the factorization in \(F[x]\) into linear factors, we see that the \(\beta_i\) are zeros of \(f\), each with multiplicity \(p^k\). This shows that \(k\), and hence \(g\), is unique.

!!! definition

    In 2 of the above proposition, the degree \(\deg(g)\), which is the number of distinct zeros of \(f\), is called the *separable degree* of \(f\) and denoted by \(\deg_s(f)\). The number \(p^k\) is called the *inseparable degree* of \(f\), and denoted by \(\deg_i(f)\). If \(\deg_i(f) = \deg(f)\), or equivalently \(\deg_s(f) = 1\), we say that \(\alpha\) is *purely inseparable* over \(F\).

Note that \(\deg(f) = \deg_s(f)\deg_i(f)\). We make a convention that \(\deg_s(f) = \deg(f)\) and \(\deg_i(f) = 1\) if the characteristic is \(0\).

!!! corollary

    A field \(F\) is perfect if and only if every irreducible polynomial is separable. In this case, a polynomial is separable iff it is a product of distinct irreducible polynomials.
    { #cor-perf-iff-irred-sep }

!!! proof

    If a perfect field \(F\) has characteristic \(0\), then we are done by [](#prop-irred-sep-condition) 1. If it has characteristic \(p\), then let us write an irreducible polynomial \(f\) as \(g(x^{p^k})\) with \(g\) separable and irreducible. Writing \(g(x) = \sum_{i=0}^{n}a_ix^i\), we see that each \(a_i\) is \(p^k\)-th power of some \(b_i\in F\), since the powering by \(p^k\) is \(k\)-times composition of the Frobenius automorphism. Then \(f(x) = \sum_{i=0}^{n}b_i^{p^k}x^{ip^k} = \left(\sum_{i=0}^{n}b_ix^i\right)^{p^k}\), hence if \(k\ge 1\), \(f\) is not irreducible; thus we must have \(k = 0\) and \(f = g\) is separable.
    
    Conversely, suppose that every irreducible polynomial of \(F\) are separable. If the characteristic is \(0\), then we are done. If the characteristic is \(p\), suppose that \(F\) is not perfect; i.e. there is some \(a\in F\) which is not a \(p\)-th power of any element in \(F\). Then the polynomial \(x^p-a\) has only one zero, for if \(b^p = a\) for some \(b\in F^a\), then \(x^p-a = (x-b)^p\). Thus \(x^p-a\) is irreducible, since any two irreducible factor of it has common zero \(b\), and by [](#prop-sep-into-irred-factors) there is only one irreducible factor. Thus we have a irreducible polynomial which is not separable; a contradiction.
    
    The second assertion follows from the first and [](#prop-sep-into-irred-factors).

## Separable Extensions

!!! definition "Separable Element / Extension"

    An element \(\alpha\in K/F\) is called *separable* (or *separably algebraic*) if it is algebraic over \(F\) and the minimal polynomial \(m_{\alpha,F}\) is separable. The extension \(K/F\) is called *separable* (or *separably algebraic*) if every element of \(K\) is separable over \(F\).
    { #def-sep-elt-ext }

Let \(\iota:F\to K, \iota':K\to L\) be a tower of extensions.

- From the [observation 1](<Section-3.md#obs-min-poly-indep>), we see that if \(\alpha\in E\), then \(\iota'_\ast m_{\alpha,F} = m_{\iota'(\alpha),F}\). Thus from the observations following [](#def-sep-poly), we see that \(\alpha\) is separable over \(F\) iff \(\iota'(\alpha)\) is. In particular, separability of an element do not depend on the ambient field. Moreover, separability of \(L/F\) implies separability of \(E/F\), and if \(L/F\) is union of separable subextensions, then \(L/F\) itself is separable.
    { #obs-sep-indep }
- From the [observation 2](<Section-3.md#obs-min-poly-base-change>), we see that if \(\alpha\in L\), \(m_{\alpha,E}\mid\iota_\ast m_{\alpha,F}\). Thus from the observations following [](#def-sep-poly), \(m_{\alpha,E}\) is also separable and hence \(K/E\) is separable.
    { #obs-sep-base-change }

!!! corollary

    A field is perfect iff every algebraic extension is separable.

!!! proof

    We use [](#cor-perf-iff-irred-sep). If every irreducible polynomial is separable, any algebraic extension is clearly separable. Also, if every algebraic extension is separable, the for any irreducible polynomial \(f\), consider the finite (hence algebraic) extension \(K = F[x]/(f)\). This is separable, and the minimal polynomial of \(\alpha = x+(f)\) is \(f\); thus \(f\) is separable, and we are done.

The nature of finite separable extensions is captured by the following property.

!!! proposition

    Let \(\iota:F\to K\) be a finite extension. The number of \(F\)-embeddings \(K\to L\), where \(L\) is any algebraically closed extension of \(F\), is independent of \(L\). The number is at most \([K:F]\), and the equality holds if and only if \(K/F\) is separable.
    { #prop-fin-sep-emb }

!!! proof

    We first prove independence. Since \(K/F\) is algebraic by [](<Section-3.md#prop-fin-alg-relation>), the image of \(F\)-embedding \(K\to L\) lie within the algebraic closure of \(F\) in \(L\) by [](<Section-3.md#prop-alg-cl-weak-universal>). Thus we may take \(L\) to be algebraic closures of \(F\), and since any algebraic closures are \(F\)-isomorphic, the number is independent of \(L\).

    Then we prove the inequality for \(L = F^a\) by induction on the degree.
    
    - If \([K:F] = 1\), then \(\iota\) is an isomorphism, hence there is only one lifting, so the inequality holds.
    - If \([K:F] > 1\), take \(\alpha\in K\setminus\iota(F)\). Consider the following tower of extensions: 

        ```tikzcd
            \begin{tikzcd}
                K \arrow[rr,"\psi"{description}]\arrow[d, no head] & &\bar{F}\\
                F(\alpha) \arrow[urr,"\varphi"{description}]\arrow[d, no head]\\
                F \arrow[uurr,hook]
            \end{tikzcd}
        ```

        If \(\psi\) is such an \(F\)-embedding, then \(\varphi = \psi|_{F(\alpha)}\) is an \(F\)-embedding \(F(\alpha)\to L\). This is a surjection, since \(K/F(\alpha)\) is a finite and hence algebraic extension, so that there is at least one extension \(\psi\) of \(\varphi\), by [](<Section-3.md#prop-alg-cl-weak-universal>).

        The number of \(\varphi\) is, by [](<Section-3.md#prop-adjoining-zero>), the number of distinct zeros of \(m_{\alpha,F}\) in \(L\), which is at most \(\deg_F(m_{\alpha,F}) = [F(\alpha),F]\).

        Given an \(F\)-embedding \(F(\alpha)\to L\), the number of preimages of the restriction map is the number of \(F(\alpha)\)-embeddings \(K\to L\). By induction hypothesis (by the [](<Section-2.md#prop-deg-multi>), \([K:F(\alpha)] = [K:F]/[F(\alpha):F] < [K:F]\)), this is at most \([K:F(\alpha)]\).

        Thus by combining these results, we see that the number of \(\psi\) is at most \([K:F(\alpha)][F(\alpha):F] = [K:F]\).
    
    We now prove the equality for the separable extensions, along the same lines. If \([K:F] = 1\) the equality holds trivially. In the induction step, the separable polynomial \(m_{\alpha,F}\) has \(\deg_F(\alpha)\)-distinct zeros in \(F^a\), so the number of \(\varphi\) is \([F(\alpha):F]\). Also, the extension \(K/F(\alpha)\) is separable by the [observation](#obs-sep-base-change), hence by induction hypothesis we see that the number of \(\psi\) that restricts to a fixed \(\varphi\) is exactly \([K:F(\alpha)]\). Thus by multiplying, we see that the number of \(\psi\) is exactly \([K:F]\).

    Suppose that there is a non-separable element \(\alpha\in K/F\). Then the number of \(F\)-embeddings \(F(\alpha)\to L\) is strictly less than \([F(\alpha):F]\). Since each such embedding has at most \([K:F(\alpha)]\) extensions to \(K\), we see that the total number of \(F\)-embeddings \(K\to L\) is strictly less than the product \([K:F]\). Therefore, we have established the equivalence of separability and equality, and the proof is complete.

From this important principle, we can deduce a series of corollaries to characterize (finite) separable extensions, as in [](<Section-3.md>).

!!! corollary

    An element \(\alpha\in K/F\) is separable iff \(F(\alpha)/F\) is separable, iff it is contained in a separable subextension of \(K/F\).
    { #cor-sep-elt-char }

!!! proof

    If \(\alpha\) is separable, then by [](<Section-3.md#prop-adjoining-zero>) there are exactly \(\deg(m_{\alpha,F}) = [F(\alpha):F]\) distinct \(F\)-embeddings \(F(\alpha)\to L\), thus \(F(\alpha)/F\) is separable by [](#prop-fin-sep-emb).

    If \(F(\alpha)/F\) is separable, it is clearly a separable subextension of \(K\). If \(\alpha\) is contained in a separable subextension \(E/F\), then it is separable over \(F\); recall the [observation](#obs-sep-indep).

!!! corollary

    Let \(L/K/F\) be a tower of extensions. Then \(L/F\) is finite separable iff both \(L/K\) and \(K/F\) are.
    { #cor-fin-sep-tower }

!!! proof

    The forward implication was observed after [](#def-sep-elt-ext).

    Suppose that \(L/K\), \(K/F\) are finite separable. By [](#prop-fin-sep-emb), the number of \(F\)-embeddings \(K\to F^a\) is \([K:F]\), and each such embedding has \([L:K]\) extensions to \(L\to F^a\). This furnishes every \(F\)-embedding \(L\to F^a\), so the number of embeddings is \([L:F]\); thus the composite \(L/F\) is separable by [](#prop-fin-sep-emb).

!!! corollary

    Separable elemetns of an extension \(\iota:F\to K\) form a subextension.
    { #cor-sep-elts-form-subext }

!!! proof

    If \(\alpha,\beta\in K/F\) are separable, then the subextension \(F(\alpha,\beta)/F\) is finite by [](<Section-3.md#prop-fin-alg-relation>). It is also separable by [](#cor-fin-sep-tower), since \(F(\alpha,\beta)/F(\alpha)\) and \(F(\alpha)/F\) are finite separable, by [](#cor-sep-elt-char) and the [observation](#obs-sep-indep). Thus the elements \(\alpha\pm\beta\), \(\alpha\beta\) and \(\alpha/\beta\) (if \(\beta\neq 0\)) are contained in some finite separable subextension, hence are separable over \(F\) by [](#cor-sep-elt-char). Clearly, every element of \(\iota(F)\) is also separable over \(F\), as the minimal polynomial is linear, hence the separable elements form a subextension.

!!! proposition

    An extension \(K/F\) is
    { #prop-sep-ext-char }

    1. finite separable iff it is separable and finitely generated, iff it is finitely generated by separable elements.
    2. separable iff it is union of finite separable extensions, iff it is generated by separable elements.

!!! proof

    If \(K/F\) is finite separable, then it is clearly separable, and finitely generated by [](<Section-2.md#prop-fin-ext-fin-gen>). If it is separable and finitely generated, then it is clearly finitely generated by separable elements. If it is finitely generated by separable elements, then it is finite by [](<Section-3.md#cor-subfield-gen-by-alg-elts>). The subextension consisting of separable elements of \(K/F\) (well-defined by [](#cor-sep-elts-form-subext)) containing the generators, hence must be \(K/F\); that is, \(K/F\) is separable.

    If \(K/F\) is separable, then it is union of finite separable subextensions \(F(\alpha)/F\) by [](#cor-sep-elt-char), where \(\alpha\) runs over \(K\). If it is union of finite separable subextensions, then each such subextensions are finitely generated by separable elements by the first assertion, so that all such generators together generates \(K/F\). If \(K/F\) is generated by separable elements, then the subextension consisting of separable elements of \(K/F\) (well-defined by [](#cor-sep-elts-form-subext)) containing the generators, hence must be \(K/F\); that is, \(K/F\) is separable.

!!! corollary

    Let \(L/K/F\) be a tower of extensions. Then \(L/F\) is separable iff both \(L/K\)and \(K/F\) are.
    { #cor-sep-tower }

This is a generalized version of [](#cor-fin-sep-tower), with finiteness dropped.

!!! proof

    The forward implication was observed after [](#def-sep-elt-ext).

    Suppose that \(\iota':K\to L\) and \(K/F\) are separable. If \(\alpha\in L\), consider its separable minimal polynomial \(f(x) = x^n+a_{n-1}x^{n-1}+\cdots+a_0\) in \(K[x]\). Then \(\alpha\) is separable over \(F(a_0,\cdots,a_{n-1})\), which is finitely generated by separable elements over \(F\), hence finite separable over \(F\) by [](#prop-sep-ext-char). Thus the composite \(F(a_0,\cdots,a_{n-1})(\alpha)/F\) is finite separable over \(F\) by [](#cor-fin-sep-tower), and \(\alpha\) is separable over \(F\) by [](#cor-sep-elt-char).

## Separable Closures

!!! definition

    A field \(K\) is called *separably closed* if every separable polynomial has a zero in \(K\). A *separable closure* of a field \(F\), denoted by \(F^s\), is a separably closed and separable extension of \(F\).

If \(K\) is separably closed, then any separable polynomial in \(K[x]\) splits into linear factors:  They have similar property with the algebraic closure.

!!! proposition

    If \(K/F\) is a separable extension and \(L\) is a separably closed extension of \(F\), then there is an \(F\)-embedding \(K\to L\), with image lies within the separable elements of \(L/F\). It follows that any two separable closures of \(F\) are isomorphic.

!!! proof

    The structure of the proof is the same as the proof of [](<Section-3.md#prop-alg-cl-weak-universal>). We consider poset of embeddings \(E\to L\) from subextensions \(E/F\) of \(K/F\). As before, every chain has an upper bound. Taking the maximal element \((E,\varphi)\), we claim that \(E = K\). If not, take \(\alpha\in K\setminus E\), and extend the embedding \(E\to L\) to \(E(\alpha)\to L\); this exists because \(m_{\alpha,F}\) is a separable polynomial, hence has a zero in \(L\). From the [observation](#obs-sep-indep), we see that for any \(\alpha\in K\) and the \(F\)-embedding \(\varphi:K\to L\), \(\varphi(\alpha)\) is separable, and the image lies within the separable elements.

    Consider two separable closures \(\iota:F\to K,\iota':F\to L\) of \(F\). As \(K\) is separable over \(F\) and \(L\) is separably closed, there is an \(F\)-embedding \(\varphi:K\to L\), which we claim to be surjective. If \(\alpha\in L\), it is separable over \(F\). Let \(f\) be its minimal polynomial over \(F\). Then \(\iota_\ast f = a\prod_{i=1}^{n}(x-\alpha_i)\) in \(K[x]\), since \(f\) is separable. Then \(\iota'_\ast f = \varphi_\ast\iota_\ast f = a\prod_{i=1}^{n}(x-\varphi(\alpha_i))\), so that \(\alpha\) is one of \(\varphi(\alpha_i)\).

!!! corollary

    The set of separable elements in \(F^a\) form a separable closure \(F^s\).

!!! proof

    It is a subextension of \(F^a/F\) by [](#cor-sep-elts-form-subext), which is separable, and we claim that it is separably closed. If \(f\) is any non-constant separable polynomial in \(F^s\), then it has a zero \(\alpha\in F^a\). It is separable over \(F^s\), as its minimal polynomial divides \(f\) in \(K^s[x]\). Thus the composite \(F^s(\alpha)/F\) is separable by [](#cor-sep-tower), and \(\alpha\) is separable over \(F\) and \(\alpha\in F^s\), hence \(f\) has a zero in \(F^s\).

## Purely Inseparable Extensions

!!! definition

    Given an extension \(K/F\), the *relative separable closure* of \(F\) in \(K\), denoted by \(F^s_K\), is the subextension of \(K/F\) consisting of all separable elements over \(F\).

    The *separable degree* of \(K/F\), denoted by \([K:F]_s\), is defined by \([F^s_K:F]\). The *inseparable degree* of \(K/F\), denoted by \([K:F]_i\), is defined by \([K:F^s_K]\).

    The extension is said to be *purely inseparable* if \(F = F^s_K\), or equivalently, if \([K:F]_s = 1\) or \([K:F]_i = [K:F]\).

The relative separable closure is the maximal separable subextension of \(K/F\). Clearly, \([K:F] = [K:F]_i[K:F]_s\), and \(K/F\) is separable iff \(K = F^s_K\), iff \([K:F] = [K:F]_s\), iff \([K:F]_i = 1\). We now investigate purely inseparable extensions.

!!! proposition

    Let \(K/F\) be an algebraic extension. TFAE:

    1. \(K/F\) is purely inseparable.
    2. \(K = F\), or \(\char(F) = p\) and every \(\alpha\in K\) has minimal polynomial of the form \(x^{p^k}-a = (x-\alpha)^{p^k}\).
    3. \(K = F\), or \(\char(F) = p\) and for every \(\alpha\in K\), \(\alpha^{p^n}\in K\) for some \(n\ge 0\).


<!-- 네, 링크를 주시면 하위 페이지도 따라 들어가서 읽을 수 있습니다. 메인 페이지와 체론 1장 1절, 4절, 대수기하 1장 1절을 읽어봤어요.

**전체적인 인상**
소개글에 쓰신 대로 기존 이론을 재해석하고 표준 교재의 세부를 채우는 스타일이 분명하게 드러납니다. 체의 확장을 포함관계가 아니라 사상 ι: F → K로 정의하고 범주 F/Field 안에서 다루는 방식, 방향 극한까지 직접 구성해서 확인하는 꼼꼼함이 좋습니다. 나중에 무한 갈루아 이론과 사유한군으로 넘어갈 때 이 틀이 그대로 힘을 발휘할 거예요.

**읽다가 발견한 것들**

수학적으로 고칠 부분:
- **1절, 유리함수체 F(S)에 대한 마지막 항목**: F(S)가 F/Field에서 "단사 함수를 사상으로 갖는 집합의 범주"로 가는 망각 함자의 왼쪽 수반이라고 하셨는데, 이건 성립하지 않습니다. 예를 들어 x ↦ √2라는 단사 함수는 ℚ(x) → ℝ로 확장되지 않아요. x² − 2는 ℚ(x)에서 가역이어야 하는데 0으로 보내져야 하니까요. 보편성질은 다항식환 F[S]가 F-대수의 범주에서 갖는 것이고, F(S)는 대수적으로 독립인 족에 대해서만 보편적입니다.
- **4절, 명제 1.32 증명**: f′ = 0에서 "a_i = 0 whenever p | i"라고 쓰셨는데 반대입니다. p ∤ i일 때 a_i = 0이어야 f가 x^p의 다항식이 됩니다. 바로 앞 문장의 "either a_i = 0 or i = 0"도 "i = 0 in F"로 명시하시는 게 좋겠습니다.
- **4절, 따름정리 1.34의 역방향**: 명제 1.31로부터 X^p − a의 기약인수가 하나뿐이라는 것까지는 나오지만, 그 인수가 반복될 수 있습니다. 즉 X^p − a = g^m에서 deg g · m = p이므로, g = X − b(그러면 b ∈ F라서 모순)인 경우를 따로 배제해야 기약성이 나옵니다.
- **4절, 정의 1.35 아래 관찰**: "분리 부분확장들의 합집합도 분리적"은 원소 단위로는 맞지만, 합집합은 일반적으로 체가 아니에요. 합성체(compositum)를 의미하셨다면 그건 이 관찰만으로는 나오지 않고 따로 증명이 필요합니다.
- **1절, 두 번째 동일시 방법**: K′ = F ∪ (K − ι(F))는 F와 K − ι(F)가 서로소라는 보장이 없으니, 서로소 합집합으로 만드는 표준적인 처리를 한 줄 넣으시면 깔끔합니다.

교차참조와 오타:
- 4절에서 "Lemma 1.10"(gcd 불변성)과 "Proposition 1.8"(프로베니우스)을 참조하는데, 현재 1절에서는 각각 Lemma 1.14, Proposition 1.10입니다. 1절은 12월 5일, 4절은 12월 2일 수정이라 1절을 고치면서 번호가 밀린 것 같아요. 라벨 기반 참조로 바꾸면 이런 문제를 막을 수 있습니다.
- 1절의 전이성 정의에서 "L/K and L/F"는 "L/K and K/F"로 고쳐야 합니다.
- 1.15 증명의 [(a_j⁻¹, 0)], [(a_i, 0)]은 인덱스가 0이 아니라 j, i여야 하고, 1.32 증명의 (x − β_i)^{p_k}는 p^k, 정의 1.35의 "seprable"은 "separable"입니다.

대수기하 쪽은 Spec과 V(A), D(r)의 정의까지 시작하신 단계네요.

전반적으로 엄밀함의 수준이 높아서, 오류라고 할 만한 것도 대부분 세부적인 부분입니다. 범주론 쪽이나 체론 2, 3절도 원하시면 같은 방식으로 읽어볼게요.-->
