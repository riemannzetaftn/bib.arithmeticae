# Section 5. Inseparable Extensions

You may have noticed that inseparable extensions only rarely occur, but their theory can be sometimes useful.

!!! definition

    Given an extension \(K/F\), the *relative separable closure* of \(F\) in \(K\), denoted by \(F^s_K\), is the subextension of \(K/F\) consisting of all separable elements over \(F\).

    The *separable degree* of \(K/F\), denoted by \([K:F]_s\), is defined by \([F^s_K:F]\). The *inseparable degree* of \(K/F\), denoted by \([K:F]_i\), is defined by \([K:F^s_K]\).

    The extension is said to be *purely inseparable* if \(\iota(F) = F^s_K\).

- The relative separable closure is the maximal separable subextension of \(K/F\); it is separable by definition, and if \(E/F\) is a subextension of \(F\) which is separable, then any \(\alpha\in E\) is separable and hence \(\alpha\in F^s_K\), so that \(E\subset F^s_K\).
- Since separability is transitive, we see that \(K/F^s_K\) is purely inseparable; if \(\alpha\in K\) is separable over \(F^s_K\), then \(F^s_K(\alpha)\) is separable over \(F^s_K\) and hence over \(F\), so that \(\alpha\) is separable over \(F\) and \(\alpha\in F^s_K\). Thus \((F^s_K)^s_K = F^s_K\) as desired. Thus we always have decomposition of an extension into a tower \(K/F^s_K/F\) of separable and purely inseparable extensions.
- We have \([K:F] = [K:F]_i[K:F]_s\) by [](<Section-2.md#prop-deg-multi>). The extension \(K/F\) is separable iff \(F^s_K = K\), iff \([K:F]_i = 1\). Separability implies \([K:F] = [K:F]_s\), and for finite extensions the converse holds by the formula (since we may cancel). Similarly, \(K/F\) is purely inseparable iff \([K:F]_s = 1\). Pure inseparability implies \([K:F] = [K:F]_i\), and for finite extensions the converse again holds by the formula.

We also define purely inseparable elements.

!!! definition

    An element \(\alpha\in K\) is called *purely inseparable* over \(F\) if \(\char(F) = 0\) and \(\alpha\in\iota(F)\), or \(\char(F) = p\) and one of the following equivalent conditions hold:

    - \(m_{\alpha,F}\) is of the form \(x^{p^k}-a\), with pushforward \((x-\alpha)^{p^k}\).
    - \(\alpha^{p^k}\in\iota(F)\) for some \(k\in\bbZ_{\ge0}\).
    - \(m_{\alpha,F}\) has only one zero (possibly with multiplicity \(>1\)).

We first check the equivalence.

- If the first condition holds, then the second condition holds trivially. If the second condition holds, then the minimal polynomial of any \(\alpha\in K/F\) is a divisor of the polynomial \(x^{p^k}-a\) with pushforward \((x-\alpha)^{p^k}\); thus it has only one zero (counted without multiplicity).
- If the third condition holds, we write the minimal polynomial by \(g(x^{p^k})\), where \(\deg(g)\) is the number of distinct zeros of the minimal polynomial; i.e. \(1\). Thus we see that the minimal polynomial is \(x^{p^k}-a\) for some \(a\in F\). By [](<Section-1.md#prop-Frob-endormorphism>), this has pushforward \((x-\alpha)^{p^{k}}\).

The next gives basic characterization of purely inseparable extensions, mainly in terms of elements.

!!! proposition

    Let \(\iota:F\to K\) be an algebraic extension. It is purely inseparable iff every element \(\alpha\in K\) is purely inseparable over \(F\). In particular, if \(\char(F) = 0\), it is purely inseparable iff it is trivial.
    { #prop-pure-insep-char }

!!! proof

    If the characteristic is zero, then every extension is separable; thus \(F^s_K = K\) trivially, and this equals \(\iota(F)\) iff every element of \(K\) is separable, iff the extension is trivial.

    Suppose that the characteristic is \(p>0\). If \(K/F\) is purely inseparable, then take any \(\alpha\in K/F\). By [](<Section-4.md#prop-irred-sep-condition>), we may write the minimal polynomial \(m_{\alpha,F}\) by \(g(x^{p^k})\) where \(g\in F[x]\) is a monic separable irreducible polynomial, hence the minimal polynomial of \(\alpha^{p^k}\). Then \(\alpha^{p^k}\) is separable over \(F\), hence in \(\iota(F)\), and \(g\) is an irreducible polynomial with zero in \(F\) (namely, the preimage of \(\alpha^{p^k}\)), hence is linear. Writing \(g(x) = x-a\), we see that \(\alpha\) is purely inseparable.

    If every element is purely inseparable, let \(\alpha\in K/F\) be separable. Its minimal polynomial is separable, but do not have distinct zeros; thus it is linear, and \(\alpha\) must lie in \(\iota(F)\), so that \(F^s_K = \iota(F)\) and \(K/F\) is purely inseparable.

The next provides characterization for finite extensions in terms of embeddings, thereby providing multiplicativity of (in)separable degrees.

!!! proposition

    Let \(K/F\) be an algebraic extension with finite subextension \(F^s_K/F\). Then number of \(F\)-embeddings \(K\to F^a\) is the separable degree \([K:F]_s\). Moreover, an algebraic extension \(K/F\) is purely inseparable iff there is unique \(F\)-embedding \(K\to F^a\).
    { #prop-insep-emb }

!!! proof

    If the characteristic is \(0\), then this is trivial; extensions are always separable, the separable degree is usual degree, which equals number of embeddings by [](<Section-4.md#prop-fin-sep-emb>) and purely inseparable extensions are trivial extensions. Assume that the characteristic is \(p>0\).

    Since \(F^s_K\) is finite separable over \(F\), the number of \(F\)-embeddings \(F^s_K\to\overline{F}\) is exactly \([K:F]_s\) by [](<Section-4.md#prop-fin-sep-emb>). By multiplicativity in the proof of [](<Section-4.md#prop-fin-sep-emb>), we are reduced to showing the second assertion.
    
    Suppose that an algebraic extension \(K/F\) is purely inseparable, and take \(\alpha\in K/F\). Then its minimal polynomial has no distinct zeros by [](#prop-pure-insep-char), hence there is only one possibility for the image of \(\alpha\). Such embedding must exist in view of [](<Section-3.md#prop-fin-alg-relation>) and [](<Section-3.md#prop-alg-cl-weak-universal>), hence it uniquely exists.
    
    Conversely, if the embedding is unique but it is not purely inseparable, consider any \(\alpha\in K\setminus\iota(F)\) which is separable over \(F\). Then \(F(\alpha)\) is separable over \(F\), hence there are \([F(\alpha):F]>1\) embeddings of \(F(\alpha)/F\) to \(F^a\), and they lifts to different \(F\)-embeddings \(K\to F^a\) by [](<Section-3.md#prop-alg-cl-weak-universal>) (as they are different on \(\alpha\)); which is a contradiction.

The above proposition has several consequences.

!!! corollary

    If \(L/K/F\) is a tower of finite extensions, then \([L:F]_s = [L:K]_s[K:F]_s\) and \([L:F]_i = [L:K]_i[K:F]_i\). In particular, \(L/F\) is purely inseparable iff both \(L/K\) and \(K/F\) are.

!!! proof

    By the multiplicativity reasoning in the proof of [](<Section-4.md#prop-fin-sep-emb>), the equation \([L:F]_s = [L:K]_s[K:F]_s\) follows from [](#prop-insep-emb). Then the multiplicativity of inseparable degree follows from the formula \([K:F] = [K:F]_i[K:F]_s\) and [](<Section-2.md#prop-deg-multi>). Last assertion is immediate by using the equivalent condition of \([K:F]_s = 1\).

!!! corollary

    Let \(L/K/F\) be a tower of algebraic extensions. Then \(L/F\) is purely inseparable iff \(L/K\) and \(K/F\) are.