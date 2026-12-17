# Section 5. Inseparable Extensions

You may have noticed that inseparable extensions only rarely occur, but their theory can be sometimes useful.

!!! definition

    In 2 of [](<Section-4.md#prop-irred-sep-condition>), the degree \(\deg(g)\), which is the number of distinct zeros of \(f\) (in any extension where \(f\) splits completely), is called the *separable degree* of \(f\) and denoted by \(\deg_s(f)\). The number \(p^k\) is called the *inseparable degree* of \(f\), and denoted by \(\deg_i(f)\). If \(\deg_i(f) = \deg(f)\), we say that \(f\) is *purely inseparable* over \(F\).

    If \(\alpha\in K/F\), the degrees \(\deg_s(m_{\alpha,F})\), \(\deg_i(m_{\alpha,F})\) are called the *separable degree*, *inseparable degree* of \(\alpha\), and denoted by \(\deg_s(\alpha)\), \(\deg_i(\alpha)\), respectively.

- By definition, \(\deg(f) = \deg_s(f)\deg_i(f)\), and hence \(f\) is purely inseparable iff \(\deg_s(f) = 1\). We make a convention that \(\deg_s(f) = \deg(f)\) and \(\deg_i(f) = 1\) when the characteristic is \(0\); this makes sense as \(f(x) = g(x^1)\) for a separable polynomial \(g\), and \(f\) has \(\deg(f)\)-distinct zeros in any extension where \(f\) splits completely.
- If \(f\) is purely inseparable iff it is either linear or is of the form \(x^{p^k}-a\) for some \(a\in F\), where \(\char(F) = p>0\) and \(k\ge 0\). In other words, it is purely inseparable iff it is of the form \(x^{\deg_i(f)}-a\) for some \(a\in F\).

<!-- ## Purely Inseparable Extensions

!!! definition

    An element \(\alpha\in K/F\) is said to be *purely inseparable* if its minimal polynomial is purely inseparable.

!!! definition

    Given an extension \(K/F\), the *relative separable closure* of \(F\) in \(K\), denoted by \(F^s_K\), is the subextension of \(K/F\) consisting of all separable elements over \(F\).

    The *separable degree* of \(K/F\), denoted by \([K:F]_s\), is defined by \([F^s_K:F]\). The *inseparable degree* of \(K/F\), denoted by \([K:F]_i\), is defined by \([K:F^s_K]\).

    The extension is said to be *purely inseparable* if \(\iota(F) = F^s_K\), or equivalently, if \([K:F]_s = 1\) or \([K:F]_i = [K:F]\).

- The relative separable closure is the maximal separable subextension of \(K/F\). Since separability is transitive, we see that \(K/F^s_K\) is purely inseparable.
- Let \(L/K/F\) be a tower of algebraic extensions. If \(L/F\) is purely inseparable, then every element of \(K\) separable over \(F\) are in the image of \(F\); thus \(K/F\) is purely inseparable.
- Clearly, \([K:F] = [K:F]_i[K:F]_s\), and \(K/F\) is separable iff \(K = F^s_K\), iff \([K:F] = [K:F]_s\), iff \([K:F]_i = 1\).

We now investigate purely inseparable extensions.

!!! proposition

    Let \(\iota:F\to K\) be an algebraic extension. TFAE:

    1. \(K/F\) is purely inseparable.
    2. \([K:F] = 1\), or \(\char(F) = p\) and every \(\alpha\in K\) has minimal polynomial of the form \(x^{p^k}-a\), where \(\iota(a) = \alpha^{p^k}\).
    3. \([K:F] = 1\), or \(\char(F) = p\) and for every \(\alpha\in K\), \(\alpha^{p^k}\in\iota(F)\) for some \(k\ge 0\).

!!! proof

    Suppose that \(K/F\) is purely inseparable. If \([K:F] = 1\), then we are done. If not, let \(\alpha\in K\) and \(f\) be its minimal polynomial. Writing \(f(x) = g(x^{p^k})\) for separable \(g\), we see that any zero of \(g\) is separable over \(F\); thus it lies in \(F\), and as \(g\) is irreducible we see that \(g\) is linear; it follows that \(\iota_\ast f = (x-\alpha)^{p^k} = x^{p^k}-\iota(a)\) for some \(a\in F\).

    If 2 holds, then 3 is immediate. Suppose that 3 holds. If \([K:F]=1\), then it is clearly purely inseparable. Suppose that \(\alpha\in K\) is separable over \(F\), so that \(\iota_\ast m_{\alpha,F}\) divides the polynomial \(x-\alpha^{p^k} = (x-\alpha)^{p^k}\). Since the polynomial is separable, we must have \(\iota_\ast m_{\alpha,F} = x-\alpha\), and hence \(\alpha\in\iota(F)\), so that \(K/F\) is purely inseparable.

!!! proposition

    Let \(K/F\) be a finite extension.
    
    1. The number of \(F\)-embeddings \(K\to\overline{F}\) is the separable degree \([K:F]_s\).
    2. If \(L/K\) is another finite extension, then \([L:F]_s = [L:K]_s[K:F]_s\) and \([L:F]_i = [L:K]_i[K:F]_i\).
    3. \(K/F\) is purely inseparable iff there is unique \(F\)-embedding \(K\to\overline{F}\); this holds for any algebraic extension.

!!! proof

    Since \(F^s_K\) is separable over \(F\), the number of \(F\)-embeddings \(F^s_K\to\overline{F}\) is exactly \([K:F]_s\). Thus it suffices to prove this for purely inseparable cases. In that case, note that any minimal polynomial splits in \(K\) as \((x-\alpha)^{p^k}\); thus they have unique zero in any extension, and by the same induction procedure as in  -->
