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

!!! proof

    If \(\alpha\) is a multiple zero, then \(f(x) = (x-\alpha)^2g(x)\) for some \(g(x)\in\bar{F}[x]\). Then \(f'(x) = 2(x-\alpha)g(x) + (x-\alpha)^2g'(x)\), hence it vanishes at \(\alpha\). Conversely, suppose that \(f(\alpha) = f'(\alpha) = 0\). Then \(f(x) = (x-\alpha)g(x)\) for some \(g(x)\in\bar{F}[x]\), and \(f'(x) = g(x) + (x-\alpha)g'(x)\) so that \(g(\alpha) = f'(\alpha) = 0\), \(g(x) = (x-\alpha)h(x)\), and \(f(x) = (x-\alpha)^2h(x)\) as desired.

    If \(\gcd(f,f')\neq 1\), take an irreducible factor \(g\) of the gcd. Then any zero of \(g\) (which exists in the algebraic closure) is a zero of both \(f\) and \(f'\), hence a multiple zero of \(f\), and \(f\) is not separable. Conversely, if \(f\) is not separable, then there is a multiple zero \(\alpha\), which is also a zero of \(f'\). Then \(m_{\alpha,F}\) divides both \(f\) and \(f'\), so that \(\gcd(f,f')\neq 1\).

This gives interesting results for irreducible polynomials.

!!! proposition

    Let \(f\in F[x]\) be irreducible.
    { #prop-irred-sep-condition }

    1. If \(f\) is not separable, then \(\char(F) = p\) for some prime \(p\).
    2. If \(\char(F) = p\), there exist unique \(k\in\bbZ_{\ge0}\) and \(g\in F[x]\) which is irreducible and separable, such that \(f(x) = g(x^{p^k})\). In this case, every zero of \(f\) has multiplicity \(p^k\). In particular, \(f\) is separable iff \(k = 0\), iff \(f\) is not a polynomial in \(x^p\).

!!! proof

    If \(f\) is not separable, then \(\gcd(f,f')\neq 1\) by [](#prop-sep-poly-derivative-test). Since \(f\) is irreducible, this implies that \(f\mid f'\). But \(\deg(f')<\deg(f)\), hence we must have \(f' = 0\). This cannot happen when the characteristic is \(0\); if \(a_nx^n\) is the leading term, the derivative has leading term \(na_nx^{n-1}\) with \(na_n\neq 0\).

    Suppose that the characteristic is \(p\). If \(f\) is separable, then we may take \(k = 0\) and \(g = f\). If \(f\) is not separable, then as above we have \(f' = 0\). If we write \(f(x) = \sum_{i=0}^{n}a_ix^i\), this implies that \(ia_i = 0\) for all \(i = 1, \cdots, n\); thus either \(a_i = 0\) or \(i = 0\). That is, \(a_i = 0\) whenever \(p\mid i\), or \(f\) is a polynomial in \(x^p\). Thus there is some polynomial \(g\) with \(f(x) = g(x^p)\). The polynomial \(g\) is irreducible, for otherwise a nontrivial factorization \(g = g_1g_2\) (where both \(g_1, g_2\) are nonconstant) would lead to a nontrivial factorization \(f(x) = g_1(x^p)g_2(x^p)\). If \(g\) is separable, then we are done with \(k = 1\), and if not, there is further irreducible polynomial \(h\) such that \(g(x) = h(x^p)\) and hence \(f(x) = h(x^{p^2})\). By continuing this, we must stop at a point, since \(f\) and the polynomials \(g, h, \cdots\) are nonconstant, and the degree of \(f\) is finite. Thus we end up with the expression \(f(x) = g(x^{p^k})\) where \(g\) is separable and irreducible.

    Let us factorize such \(g\) by \(\prod_{i=1}^{m}(x-\alpha_i)\) in \(\bar{F}\), where all \(\alpha_i\) are distinct. Then \(f(x) = \prod_{i=1}^{m}(x^{p^k}-\alpha_i)\). Since \(\bar{F}\) is algebraically closed, there is some \(\beta_i\in\bar{F}\) such that \(\beta_i^{p^k} = \alpha_i\). Since \(\alpha_i\) are distinct, so are \(\beta_i\). It follows that \(f(x) = \prod_{i=1}^{m}(x-\beta_i)^{p_k}\) by [](<Section-1.md#prop-Frob-endomorphism>). Since this is the factorization in \(F[x]\) into linear factors, we see that the \(\beta_i\) are zeros of \(f\), each with multiplicity \(p^k\). This shows that \(k\), and hence \(g\), is unique.

If the base field is perfect, the above do not happen.

!!! corollary

    A field \(F\) is perfect if and only if every irreducible polynomial is separable. In this case, a polynomial is separable iff it is a product of distinct irreducible polynomials.

!!! proof

    If \(F\) has characteristic \(0\), then we are done by [](#prop-irred-sep-condition). If it has characteristic \(p\), then let us write an irreducible polynomial \(f\) as \(g(x^{p^k})\) with \(g\) separable. Writing \(g(x) = \sum_{i=0}^{n}a_ix^i\), we see that each \(a_i\) is \(p^k\)-th power of some \(b_i\in F\), since the powering by \(p^k\) is \(k\)-times composition of the Frobenius automorphism. Then \(f(x) = \sum_{i=0}^{n}b_i^{p^k}x^{ip^k} = \left(\sum_{i=0}^{n}b_ix^i\right)^{p^k}\), hence if \(k\ge 1\), \(f\) is not irreducible; thus we must have \(k = 0\) and \(f\) is separable.