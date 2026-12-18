# Section 5. Inseparable Extensions

You may have noticed that inseparable extensions only rarely occur, but their theory can be sometimes useful.

!!! definition

    Given an extension \(K/F\), the *relative separable closure* of \(F\) in \(K\), denoted by \(F^s_K\), is the subextension of \(K/F\) consisting of all separable elements over \(F\).

    The *separable degree* of \(K/F\), denoted by \([K:F]_s\), is defined by \([F^s_K:F]\). The *inseparable degree* of \(K/F\), denoted by \([K:F]_i\), is defined by \([K:F^s_K]\).

    The extension is said to be *purely inseparable* if \(\iota(F) = F^s_K\).

- The relative separable closure is the maximal separable subextension of \(K/F\); it is separable by definition, and if \(E/F\) is a subextension of \(F\) which is separable, then any \(\alpha\in E\) is separable and hence \(\alpha\in F^s_K\), so that \(E\subset F^s_K\).
- Since separability is transitive, we see that \(K/F^s_K\) is purely inseparable; if \(\alpha\in K\) is separable over \(F^s_K\), then \(F^s_K(\alpha)\) is separable over \(F^s_K\) and hence over \(F\), so that \(\alpha\) is separable over \(F\) and \(\alpha\in F^s_K\). Thus \((F^s_K)^s_K = F^s_K\) as desired. Thus we always have decomposition of an extension into a tower \(K/F^s_K/F\) of separable and purely inseparable extensions.
- We have \([K:F] = [K:F]_i[K:F]_s\) by [](<Section-2.md#prop-deg-multi>). The extension \(K/F\) is separable iff \(F^s_K = K\), iff \([K:F]_i = 1\). Separability implies \([K:F] = [K:F]_s\), and for finite extensions the converse holds by the formula (since we may cancel). Similarly, \(K/F\) is purely inseparable iff \([K:F]_s = 1\). Pure inseparability implies \([K:F] = [K:F]_i\), and for finite extensions the converse again holds by the formula.

The next gives basic characterization of purely inseparable extensions.

<!-- !!! proposition

    Let \(\iota:F\to K\) be an algebraic extension. TFAE:

    1. \(K/F\) is purely inseparable.
    2. \([K:F] = 1\), or \(\char(F) = p\) and every \(\alpha\in K\) has minimal polynomial of the form \(x^{p^k}-a\), where \(\iota(a) = \alpha^{p^k}\).
    3. \([K:F] = 1\), or \(\char(F) = p\) and for every \(\alpha\in K\), \(\alpha^{p^k}\in\iota(F)\) for some \(k\ge 0\).

!!! proof

    Suppose that \(K/F\) is purely inseparable. If \([K:F] = 1\), then we are done. If not, take any \(\alpha\in K\). For \(\alpha\in\iota(F)\), the assertion holds with \(k = 0\). By definition, \(\alpha\notin F^s_K\) is not separable; thus \(\char(F) = p\) for some prime \(p\) by [](<Section-4.md#prop-irred-sep-condition>). Its minimal polynomial is of the form \(f(x) = g(x^{p^k})\) for separable \(g\), we see that any zero of \(g\) is separable over \(F\); thus it lies in \(F\), and as \(g\) is irreducible we see that \(g\) is linear; it follows that \(\iota_\ast f = (x-\alpha)^{p^k} = x^{p^k}-\iota(a)\) for some \(a\in F\).

    If 2 holds, then 3 is immediate. Suppose that 3 holds. If \([K:F]=1\), then it is clearly purely inseparable. Suppose that \(\alpha\in K\) is separable over \(F\), so that \(\iota_\ast m_{\alpha,F}\) divides the polynomial \(x-\alpha^{p^k} = (x-\alpha)^{p^k}\). Since the polynomial is separable, we must have \(\iota_\ast m_{\alpha,F} = x-\alpha\), and hence \(\alpha\in\iota(F)\), so that \(K/F\) is purely inseparable.

!!! proposition

    Let \(K/F\) be a finite extension.
    
    1. The number of \(F\)-embeddings \(K\to\overline{F}\) is the separable degree \([K:F]_s\).
    2. If \(L/K\) is another finite extension, then \([L:F]_s = [L:K]_s[K:F]_s\) and \([L:F]_i = [L:K]_i[K:F]_i\).
    3. \(K/F\) is purely inseparable iff there is unique \(F\)-embedding \(K\to\overline{F}\); this holds for any algebraic extension.

!!! proof

    Since \(F^s_K\) is separable over \(F\), the number of \(F\)-embeddings \(F^s_K\to\overline{F}\) is exactly \([K:F]_s\). Thus it suffices to prove this for purely inseparable cases. In that case, note that any minimal polynomial splits in \(K\) as \((x-\alpha)^{p^k}\); thus they have unique zero in any extension, and by the same induction procedure as in 
-->