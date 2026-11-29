# Section 2. Finite and Algebraic Extensions

Throughout this section, let \(K/F\) be a field extension. Since \(K/F\) is an \(F\)-algebra, it is an \(F\)-vector space.

!!! definition "Degree and Finite Extension"

    The *degree* of the extension \(K/F\) is the dimension \(\dim_F K\), and is denoted by \([K:F]\). If \([K:F]<\infty\), we say that the extension is *finite*.

Note that the degree is always positive, since \(F\) is a subspace of \(K\).

!!! proposition

    Let \(L/K/F\) be extensions of fields. We have \([L:F] = [L:K][K:F]\), and in particular the extension \(L/F\) is finite if and only if both extensions \(L/K, K/F\) are finite.
    { #prop-field-deg-multi }

!!! proof

    Let \((\alpha_i)_{i\in I}\) be an \(F\)-basis of \(K\) and \((\beta_j)_{j\in J}\) be a \(K\)-basis of \(L\). We claim that the set \((\alpha_i\beta_j)_{(i,j)\in I\times J}\) is an \(F\)-basis of \(L\).

    First, every element of \(L\) is a finitely supported sum \(\sum_{j}b_j\beta_j\) where \(b_j\in K\), and each \(b_j\) is a finitely supported sum \(\sum_{i}a_{ij}\alpha_i\) where \(a_{ij}\in F\). Thus every element of \(L\) is a finitely supported sum \(\sum_{i,j}a_{ij}\alpha_{i}\beta_j\). If a finitely supported sum \(\sum_{i,j}a_{ij}\alpha_i\beta_j\) is zero, then as \((\beta_j)_{j\in J}\) is \(K\)-linearly independent, we have \(\sum_ia_{ij}\alpha_i = 0\) for all \(j\in J\). Since \((\alpha_i)_{i\in I}\) is \(F\)-linearly independent we have \(a_{ij} = 0\) for all \(i,j\). Thus the claim is proved.

    Since the degree is always positive, the second claim follows.

The finite extensions are closely related to algebraic extensions.

!!! definition "Zeros and Algebraic / Transcendental Extension"

    For any \(\alpha\in K\), there is unique morphism of \(F\)-algebras \(F[x]\to K\) sending \(x\) to \(\alpha\), and we denote this by \(f\mapsto f(\alpha)\). If \(f(\alpha) = 0\), we say that \(\alpha\) is a *zero* of \(f\). An element \(\alpha\) of \(K\) is called *algebraic over \(F\)* if there is a nonzero polynomial \(f\in F[x]\) having \(\alpha\) as its zero, and otherwise it is called *transcendental over \(F\)*. The extension \(K/F\) is called *algebraic*, or \(K\) is *algebraic over \(F\)*, if every element of \(K\) is algebraic over \(F\), and otherwise (i.e. if there exist a transcendental element) \(K/F\) called *transcendental* or \(K\) is *transcendental over \(F\)*. When \(\alpha\in K\) is algebraic over \(F\), there is unique monic polynomial in \(F[x]\) vanishing at \(\alpha\) with minimal degree, which is called the *minimal polynomial of \(\alpha\) over \(F\)*, and denoted by \(m_{\alpha,F}\). The degree of minimal polynomial is called the *degree* of \(\alpha\) over \(F\).

We shall talk about transcendental extensions later, and now focus on algebraic extensions. Let us observe the followings.

- An element \(\alpha\) is a zero of a polynomial \(f\) iff \(f\) lies in the kernel of the morphism \(F[x]\to K\). The kernel is a prime ideal of the Euclidean domain \(F[x]\), hence is of the form \((g)\) for some irreducible polynomial \(g\), or \((0)\). Thus \(\alpha\) is transcendental iff the kernel is \((0)\), and otherwise (i.e. it is algebraic) we have \(f(\alpha) = 0\) iff \(g\) divides \(f\). The generator \(g\) is determined up to a nonzero scalar multiple, hence it is unique if we force it to be monic. Moreover, it is the unique monic irreducible polynomial having \(\alpha\) as a zero, and by the division algorithm it is the unique monic polynomial with minimal degree among the ones having \(\alpha\) as a zero. This establishes well-definedness of minimal polynomial.
- If \(E/F\) is a subextension of \(K/F\) and \(\alpha\in E\), then the evaluation map into \(K\) factors through \(E\); we have decomposition \(F[x]\to E\to K\). Since the map \(E\to K\) is injective, the kernel is the same regardless of the codomain. Thus \(\alpha\) being algebraic is independent of the extension we consider, as long as it contains \(\alpha\), and moreover so is the minimal polynomial, justifying the notation \(m_{\alpha,F}\).
    { #obs-min-poly-indep }
- The minimal polynomial may change if we change the base field: for instance, the minimal polynomial of \(\alpha\in K/F\) over \(F(\alpha)\) is simply the polynomial \(x-\alpha\), but if \(\alpha\notin F\) it is not the minimal polynomial over \(F\). In general, we only have divisibility: since \(m_{\alpha,F}\in F[x]\subset E[x]\) vanishes at \(\alpha\), \(\alpha\) is algebraic over the larger subfield \(E\), and \(m_{\alpha,E}\mid m_{\alpha,F}\).
    { #obs-min-poly-base-change }

The above definition reads to the following description of simple extensions.

!!! proposition "Simple Extension"

    Let \(\alpha\in K/F\) and consider the evaluation homomorphism \(F[x]\to K\), \(x\mapsto\alpha\).
    { #prop-simple-ext }

    1. If \(\alpha\) is transcendental over \(F\), then the homomorphism is injective and induces the isomorphism \(F(x)\cong F(\alpha)\).
    2. If \(\alpha\) is algebraic over \(F\) with \(d = \deg m_{\alpha,F}\), then the homomorphism induces an isomorphism of fields \(F[x]/(m_{\alpha,F})\cong F(\alpha)\). In particular \(F(\alpha) = F[\alpha]\) is finite over \(F\) with \(F\)-basis \(1,\alpha,\dots,\alpha^{d-1}\), so that \([F(\alpha):F] = d\); the degree of an algebraic element is the degree of the simple extension it generates.

!!! proof

    The first item is clear by definition and the universal property of field of fractions. This explains the coincidence of notations for the field of rational functions and the simple extensions in this special case. Indeed, the field of rational functions \(F(x)\) is a simple extension generated by \(x\) in \(F(x)\) itself.

    If \(\alpha\in K\) is algebraic, the kernel of the homomorphism \((m_{\alpha,F})\) is a nonzero prime ideal of the PID \(F[x]\), hence is a maximal ideal. Thus the induced injective homomorphism \(F[x]/(m_{\alpha,F})\to K\) is a morphism of fields. The image equals the simple extension \(F(\alpha)\): indeed, the image is a subfield of \(K\) containing \(F\) and \(\alpha\), and any such subfield must contain the image, as the image consists of polynomials with variable \(\alpha\). In particular, we have \(F(\alpha) = F[\alpha]\); the \(F\)-algebra generated by \(\alpha\) is in fact a subfield of \(K\). Moreover, the division algorithm shows that it is a finite extension of degree \(\deg(m_{\alpha,F})\), since \(1, x, \cdots, x^{d-1}\) is an \(F\)-basis.

!!! remark
    
    For algebraic \(\alpha\), finding an inverse of a polynomial in \(\alpha\) in \(K\) can be done by Euclidean algorithm with the minimal polynomial \(m_{\alpha,F}\); if \(f\notin(m_{\alpha,F})\), then their gcd is \(1\), and finding \(g,h\in F[x]\) with \(fg + hm_{\alpha,F} = 1\) gives the inverse \(g\) of \(f\) modulo \(m_{\alpha,F}\).

!!! corollary

    If \((\alpha_i)_{i\in I}\) is a family of algebraic elements of \(K/F\), then \(F(\alpha_i:i\in I) = F[\alpha_i:i\in I]\). If \(I\) is finite, then the extension is finite over \(F\).
    { #cor-subfield-gen-by-alg-elts }

!!! proof

    First, suppose that \(I = \{1,2,\cdots,n\}\) is finite, and we shall use induction. If \(n = 0\), there's nothing to prove, and if \(n = 1\), this is immediate by the [proposition](#prop-simple-ext). Let \(n\ge 2\). For each \(i\le n-1\), \(\alpha_{i+1}\) is algebraic over \(F(\alpha_1,\cdots,\alpha_i)\) by the [base change of minimal polynomial](#obs-min-poly-base-change). Thus we have \(F(\alpha_1,\cdots,\alpha_i,\alpha_{i+1}) = F(\alpha_1,\cdots,\alpha_i)(\alpha_{i+1}) = F[\alpha_1,\cdots,\alpha_i][\alpha_{i+1}] = F[\alpha_1,\cdots,\alpha_{i+1}]\) by the induction hypothesis. Also, the subfield \(F(\alpha_1,\cdots,\alpha_i,\alpha_{i+1})\) is finite over \(F(\alpha_1,\cdots,\alpha_i)\) by the [proposition](#prop-simple-ext), and \(F(\alpha_1,\cdots,\alpha_i)\) is assumed to be finite over \(F\). Hence \(F(\alpha_1,\cdots,\alpha_i,\alpha_{i+1})\) is finite over \(F\) by [](#prop-field-deg-multi).

    For general index sets, note that every element of a field extension \(F(\alpha_i:i\in I)\) consists of rational functions with variables in \(\alpha_i\), and every such element lies in a finitely generated subextension \(F(\alpha_{i_1},\cdots,\alpha_{i_n}) = F[\alpha_{i_1},\cdots,\alpha_{i_n}]\subset F[\alpha_i:i\in I]\).

!!! corollary

    An element \(\alpha\in K/F\) is algebraic iff \(F(\alpha)\) is finite over \(F\), iff \(\alpha\) is contained in some finite subextension of \(K/F\).
    { #cor-alg-elt-char }

!!! proof

    If \(\alpha\) is algebraic, then \(F(\alpha)/F\) is finite as in [](#prop-simple-ext) 2. If \(F(\alpha)/F\) is finite, then it is a finite subextension of \(K/F\) containing \(\alpha\). If \(E/F\) is a finite subextension of \(K/F\) containing \(\alpha\), say of degree \(n\), then the elements \(1, \alpha, \cdots, \alpha^{n}\) are \(F\)-linearly dependent, hence there is a non-trivial polynomial \(f\in F[x]\) of degree \(\le n\) vanishing at \(\alpha\), and \(\alpha\) is algebraic over \(F\).

The above results combine to a precise relation between finite and algebraic extensions.

!!! proposition

    An extension \(K/F\) is algebraic iff it is the union of finite subextensions, and it is finite iff it is algebraic and finitely generated, iff it is finitely generated by algebraic elements.
    { #prop-fin-alg-relation }

!!! proof

    If \(K/F\) is algebraic, then it is the union of finite subextensions \(F(\alpha)/F\) (by [](#prop-simple-ext)) where \(\alpha\) runs over \(K\), and if \(K/F\) is a union of finite subextensions \(E_i/F\), then any element \(\alpha\in K\) is contained in some finite subextension, so that it is algebraic over \(F\) by the [](#cor-alg-elt-char).

    If \(K/F\) is finite, then it is algebraic by the previous assertion, and every element is algebraic. To prove that it is finitely generated, we use induction on the degree \([K:F]\). If the degree is \(1\), it is generated by the empty set. Suppose that the degree is \(\ge 2\). Then there is an element \(\alpha\in K\setminus F\), so that it is algebraic but the degree of the minimal polynomial is \(>1\) (otherwise it must be \(x-\alpha\), so that \(\alpha\in F\)). Then \(F(\alpha)/F\) is a subextension of degree \(>1\), so that \([K:F(\alpha)] = [K:F]/[F(\alpha):F] < [K:F]\), and \(K\) is finitely generated over \(F(\alpha)\) by the induction hypothesis. It follows that \(K\) is finitely generated over \(F\).

    Suppose that \(K/F\) is algebraic and finitely generated. Then it is clearly finitely generated by algebraic elements. If it is finitely generated by algebraic elements, then it is finite by [](#cor-subfield-gen-by-alg-elts).

A first consequence is that algebraic elements form a subfield.

!!! corollary

    In particular, algebraic elements of an extension \(K/F\) form a subextension.

!!! proof

    If \(\alpha,\beta\in K/F\) are algebraic, then the subextension \(F(\alpha,\beta)/F\) is finite by [](#prop-fin-alg-relation), so that the elements \(\alpha\pm\beta\), \(\alpha\beta\) and \(\alpha/\beta\) (if \(\beta\neq 0\)) are contained in some finite subextension, hence are algebraic over \(F\).

It also follows that algebraic extensions are also transitive.

!!! corollary

    Let \(L/K/F\) be field extensions. Then \(L/F\) is algebraic iff both \(L/K\) and \(K/F\) are.

!!! proof

    By the observations [1](#obs-min-poly-indep) and [2](#obs-min-poly-base-chance), we see that if \(L/F\) is algebraic then so are \(L/K\) and \(K/F\).

    Suppose that both \(L/K\) and \(K/F\) are algebraic, and let \(\alpha\in L\). There is a polynomial \(x^n+a_{n-1}x^{n-1}+\cdots+a_1x+a_0\in K[x]\) vanishing at \(\alpha\), so that we have a chain of finite extensions \(F(a_0,\cdots,a_{n-1},\alpha)/F(a_0,\cdots,a_{n-1})/F\) (each extension is finitely generated by algebraic elements), so that \(\alpha\) is contained in a finite subextension of \(L/F\) by [](#prop-field-deg-multi), and is algebraic over \(F\). This shows that \(L/F\) is algebraic.

<!-- We now introduce algebraic closures.

!!! definition

    A field \(K\) is said to be *algebraically closed* if every polynomial in \(K[x]\) has a zero in \(K\). An *algebraic closure* of a field \(F\) is an algebraic extension \(K/F\) which is algebraically closed.

There are many proof that the field \(\bbC\) is algebraically closed (in particular, it is an algebraic closure of \(\bbR\)), using complex analysis, algebraic topology, or even Galois theory with little real analysis. In general, it is not easy to see that a field has an algebraic closure, or even an algebraically closed extension: the following proof is due to Emil Artin.

!!! theorem

    Any field \(F\) has an extension \(K\) which is algebraically closed. In particular, the set of algebraic elements in \(K/F\) form an algebraic closure of \(F\).

!!! proof

    Consider the polynomial ring \(R = F[x_f:f\in F[x],\deg(f)\ge 1]\); the variables are indexed by every nonconstant polynomial in \(F[x]\). We claim that the ideal \(I\) of \(R\) generated by the polynomials \(f(x_f)\) is proper. Indeed, if not we have an equation 

    \[g_1f_1(x_{f_1}) + \cdots + g_nf_n(x_{f_n}) = 1,\]

    where \(g_1, \cdots, g_n\) are elements of \(R\). Only finitely many variables arise in the equation; thus we may say that \(g_1, \cdots, g_n\) are polynomials in \(x_{f_1}, \cdots, x_{f_m}\) for some \(m\in\bbN\), which we may assume to be \(\ge n\). Then the equality is in a polynomial ring \(F[x_{f_1},\cdots,x_{f_m}]\), which is absurd. -->