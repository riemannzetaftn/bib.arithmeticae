# Section 4. Separable Extensions

Now we introduce separable extensions, which are special types of algebraic extensions. We start with the following definition.

!!! definition "Separable Polynomial"

    A polynomial \(f\in F[x]\) is said to be *separable* if in \(\bar{F}\), it has no multiple zeros: i.e. in the factorization \(f(x) = a\prod_{i=1}^{n}(x-\alpha_i)\) in \(\bar{F}[x]\), the numbers \(\alpha_i\) are distinct.

We may replace \(\bar{F}\) with any other extension where \(f\) splits completely. If \(K\) is such extension, with zeros \(\alpha_i\), then the factorization holds in the finite subextension \(E = F(\alpha_i:i=1,\cdots,n)\) (see [](<Section-3.md#prop-fin-alg-relation>)), which can be embedded by \(\varphi:E\to\bar{F}\). Then \(f = \varphi_\ast f\) factors as \(a\prod_{i=1}^{n}(x-\varphi(\alpha_i))\), and as \(\varphi\) is injective, the elements \(\alpha_i\) are distinct iff the elements \(\varphi(\alpha_i)\) are.

There are various characterizations of separable polynomials, and we introduce them before diving into separable elements and extensions. A first is the derivative criterion, which you have seen in calculus: derivative of polynomials can be defined in algebraic settings, and the criterion continues to hold.

!!! definition "Derivative"

    Given a polynomial \(f\in F[x]\), \(f(x) = \sum_{i=0}^{n}a_ix^i\), its *(algebraic) derivative* is given by \(f'(x) = \sum_{i=1}^{n}ia_ix^{i-1}\).

Then the usual laws of derivation, the \(F\)-linearity and product rule \((fg)' = f'g + fg'\), continues to hold; it is a straightforward computation.

!!! proposition

    A zero \(\alpha\) of a polynomial \(f\) is a multiple zero if and only if it is also a zero of \(f'\).