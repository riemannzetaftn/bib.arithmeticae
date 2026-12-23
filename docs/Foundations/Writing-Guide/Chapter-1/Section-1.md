---
generated_from: 2_Mainmatters/Foundations/Writing-Guide/Chapter-1/Section-1.tex   # 자동 생성: 직접 고치지 마세요
---

# Section 1. Environments and References

<span data-thm-start="0"></span>

A line starting with a percent sign is a comment. Inline mathematics is \(\caF:\sfC\to\sfD\), and a new notion is written as *functor*.

## Theorem Environments { #subsec-thm }

!!! definition "Category"

    <span id="def-category" data-box-id></span>

    A *category* \(\sfC\) consists of the following data.

    1.  A class \(\Ob(\sfC)\) of objects.

    2.  For each pair \((A,B)\) of objects, a set \(\Hom_\sfC(A,B)\).

        1.  <span data-type="a"></span>The elements are called morphisms.
        2.  We write \(\phi:A\to B\).

    These data are subject to the following condition.

    3.  <span data-start="3"></span>The composition is associative.
    4.  Every morphism composed with identity remains the same.

!!! lemma

    <span id="lem-id" data-box-id></span>

    The identity morphism is unique.

!!! proof "Proof"

    We have \(\id = \id\circ\id' = \id'\) by [Definition 1.1](#def-category) (3).

!!! theorem "Yoneda"

    <span id="thm-yoneda" data-box-id></span>

    There is a natural bijection

    \[\begin{aligned} \Hom(\Hom_\sfC(\bline,A),\caF) &\to \caF(A)\\ \alpha &\mapsto \alpha_A(\id_A). \end{aligned}\]

!!! proof "Sketch of the proof"

    Use [Lemma 1.2](#lem-id).

!!! remark

    Remarks, examples, propositions and corollaries share the same counter.

!!! notation "Notation"

    Notations, recalls and notes have no numbers.

## References

Compare [Definition 1.1](#def-category) and [Theorem 1.3](#thm-yoneda), [Section 1.3](Section-3.md), [Section 1.1.1](#subsec-thm), [Chapter 2](../Chapter-2/index.md) and [the Yoneda lemma](#thm-yoneda). Citations are [@FOAG] and [@MacLane, Ch. III]. A result in another book is [a theorem in another book](#lem-id).
