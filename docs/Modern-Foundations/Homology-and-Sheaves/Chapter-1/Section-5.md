---
generated_from: 2_Mainmatters/Modern-Foundations/Homology-and-Sheaves/Chapter-1/Section-5.tex   # 자동 생성: 직접 고치지 마세요
---

# Section 5. Diagram Lemmas

<span data-thm-start="32"></span>

In this section we introduce some fundamental lemmas regarding exact sequences.

!!! proposition "Snake Lemma"

    In \({}_R\Mod\), suppose we have the following commutative diagram with exact rows.

    ```tikzcd
    \begin{tikzcd}
        & &M \arrow[rr,"f"{description}]\arrow[dd,"a"{description}] & &N \arrow[rr,"g"{description}]\arrow[dd,"b"{description}] & &P \arrow[rr]\arrow[dd,"c"{description}] & &0\\
        \\
        0 \arrow[rr] & &M' \arrow[rr,"f'"{description}] & &N' \arrow[rr,"g'"{description}] & &P'
    \end{tikzcd}
    ```

    Then we have a morphism \(\delta:\ker(c)\to\coker(a)\) such that the induced sequence

    \[\begin{aligned} \ker(a)\to\ker(b)\to\ker(c)\xrightarrow{\delta}\coker(a)\to\coker(b)\to\coker(c) \end{aligned}\]

    exact; we describe this by the following diagram.

    ```tikzcd
    \begin{tikzcd}[sep = small]
        & &\ker(a) \arrow[dd]\arrow[rr] & &\ker(b) \arrow[dd]\arrow[rr] & &\ker(c) \arrow[dd]\\
        \\
        & &M \arrow[rr,"f"{description}]\arrow[dd,near start,"a"]\arrow[dd,phantom,""{coordinate, name=Z, pos=.65}] & &N \arrow[rr,"g"{description}]\arrow[dd,near start,"b"] & &P \arrow[rr]\arrow[dd,near start,"c"] & &|[alias=R]|0\\
        \\
        |[alias=L]|0 \arrow[rr] & &M' \arrow[rr,"f'"{description}]\arrow[dd] & &N' \arrow[rr,"g'"{description}]\arrow[dd] & &P' \arrow[dd]\\
        \\
        & &\coker(a) \arrow[rr] & &\coker(b) \arrow[rr] & &\coker(c)
        \arrow[from=1-7, to=7-3, dashed, rounded corners, "\delta"{pos=0.9},
            to path={-| ([xshift=1.5ex]R.east) \tikztonodes |- (Z)
                     -| ([xshift=-1.5ex]L.west) |- (\tikztotarget)}]
    \end{tikzcd}
    ```

The following proof technique is so-called ‘diagram chasing’.

!!! proof "Proof"

    We explicitly construct the map. Let \(p\in\ker(c)\subset P\). As \(g\) is surjective, we have \(g(n) = p\) for some \(n\in N\). Then we have \(g'(b(n)) = c(g(n)) = c(p) = 0\), hence \(b(n)\in\ker(g') = \im(f')\); thus \(b(n) = f'(m')\) for unique \(m'\in M'\). Then we take \(\delta(p) = m'+\im(a)\in\coker(a)\).

    This is well-defined. Suppose that we have chosen different \(\Tilde{n}\in N\) and \(\Tilde{m'}\in M'\) in the above procedure. Then \(n - \Tilde{n}\in\ker(g) = \im(f)\), hence \(n - \Tilde{n} = f(m)\) for some \(m\in M\), and hence \(f'(m'-\Tilde{m'}) = f'(m') - f'(\Tilde{m'}) = b(n) - b(\Tilde{n}) = b(n-\Tilde{n}) = b(f(m)) = f'(a(m))\), so that by injectivity of \(f'\) we have \(m' - \Tilde{m'} = a(m)\in\im(a)\); hence we have \(m'+\im(a) = \Tilde{m'}+\im(a)\).

    The maps between kernels and cokernels are induced by universal properties; for instance, if \(m\in\ker(a)\) then \(b(f(m)) = f'(a(m)) = f'(0) = 0\), hence \(f(m)\in\ker(b)\); thus \(\ker(a)\to\ker(b)\) is just the restriction of \(f\). Then the sequence is exact at \(\ker(b)\); it is clear that the composition is \(0\), and if \(n\in\ker(b)\) satisfies \(g(n) = 0\) then \(n = f(m)\) for some \(m\in M\), and \(f'(a(m)) = b(f(m)) = b(n) = 0\) and \(f'\) is injective so that \(a(m) = 0\) and \(m\in\ker(a)\). Dual argument gives exactness at \(\coker(b)\).

    Let \(n\in\ker(b)\). Then \(g(n)\in\ker(c)\), and \(\delta(g(n))\) is given as follows: \(b(n) = 0 = f'(0)\), hence \(\delta(g(n)) = 0+\im(a) = 0\). Thus the composition \(\ker(b)\to\ker(c)\to\coker(a)\) is zero. Suppose that \(\delta(p) = 0\) for some \(p\in\ker(c)\). Then for the choice of \(n, m'\) we have \(m'\in\im(a)\); i.e. \(m' = a(m)\) for some \(m\in M\). Then \(b(n) = f'(a(m)) = b(f(m))\), and \(n-f(m)\in\ker(b)\), so that \(p = g(n) = g(n)-g(f(m)) = g(n-f(m))\in\im(\ker(b)\to\ker(c))\).

    We now establish the exactness at \(\coker(a)\). Let \(p\in\ker(c)\), and let \(n, m'\) be chosen as before. Then the image of \(\delta(p)\) in \(\coker(b)\) is \(f'(m')+\im(b) = b(n)+\im(b) = 0\). Conversely, suppose that \(m'+\im(a)\in\coker(a)\) satisfies \(f'(m')\in\im(b)\). Then \(f'(m') = b(n)\) for some \(n\in N\), and we take \(p = g(n)\). By construction, we see that \(m'+\im(a) = \delta(p)\), as desired.

Unfortunately, the above proof do not directly generalize to abstract abelian categories, since objects and morphisms are not necessarily sets and functions. However, we can overcome this difficulty by reasoning with morphisms instead of elements.
