# Neighbourhoods and edge counts in critical diameter graphs

Siyuan Li · [Upper bounds and vertex motion](main.pdf) ([TeX](main.tex)) · [Sharpness](density.pdf) ([TeX](density.tex)) · [Minimum separation](spacing.pdf) ([TeX](spacing.tex)) · [Extensions](extension.pdf) ([TeX](extension.tex), [check](verify_extension.py)) · [Checksums](SHA256SUMS)

Take $n$ distinct points of diameter one in $\mathbb R^4$ and join every pair at distance one. The [first paper](main.pdf) bounds the number of edges under two separate neighbourhood conditions. The [second paper](density.pdf) attains both bounds to leading order, with no restriction on the minimum separation $\rho$.

When $\log(1/\rho)=o(n\log n)$, the sharp coefficient of $n^2$ drops from **$1/7$ to $1/8$** for incomparable open neighbourhoods and from **$4/23$ to $1/6$** for neighbourhoods of affine dimension at least three. The [third paper](spacing.pdf) determines both curves as this restriction is relaxed. Imposing both neighbourhood conditions gives the first curve.

The first curve gives an upper bound for vertex-critical diameter graphs in four dimensions because their open neighbourhoods are incomparable. We leave open whether it is sharp in that class. In our constructions attaining the sharp coefficients, a triangle or a four-clique forces all the colours used. Deleting a vertex outside that clique leaves the chromatic number unchanged.

The [fourth paper](extension.pdf) characterises when points can be added to a connected diameter graph so that every vertex has degree at least two, with all original positions fixed. Whenever this is possible, one can also make every open neighbourhood affinely span four dimensions and extend every proper colouring of the original graph. With no separation restriction, raising the required affine dimension from three to four lowers the sharp coefficient from **$4/23$ to $1/7$**.

## Extending four-dimensional diameter graphs without changing the chromatic number

[Paper (PDF)](extension.pdf) · [LaTeX source](extension.tex) · [Optional exact check](verify_extension.py)

For a finite set of diameter one in four dimensions, join every pair at distance one and suppose the graph is connected. Can we keep all positions and add points so that each point has at least two diametrical partners?

[Theorem 1](extension.pdf#page=1) gives an exact test. Every closed unit ball centred at an original point must be essential to their intersection. It suffices to check the leaves. For a leaf $q$ adjacent to $p$, the vector $q-p$ must lie outside the cone of nonnegative combinations of the other edges directed out of $p$. [Section 2](extension.pdf#page=2) gives a four-point obstruction and relates the test to [Bezdek and coauthors](https://doi.org/10.1007/s00454-007-1334-7).

Whenever the test passes, in particular whenever the minimum degree is at least two, every old colouring extends. The new graph retracts onto the old graph. Every open neighbourhood affinely spans four dimensions, no two are comparable by inclusion, and no proper module contains two or more vertices. [Section 6](extension.pdf#page=6) attaches a fixed bipartite graph along any edge cover, adding 44 points and 131 edges per selected edge.

[Theorem 2](extension.pdf#page=7) gives the maximum edge count $n^2/7+O(n)$ under the affine spanning condition alone. The examples use [six attachments](extension.pdf#page=9) and need exactly three colours. They do not give a matching lower bound for vertex-critical graphs or resolve the general four-dimensional Borsuk problem.

All proofs are on paper. Run `python -IBS verify_extension.py` with Python 3.10 or later to check the 46-vertex graph and its incidence Jacobian of rank 132 modulo 101. Rebuild offline with Tectonic 0.17.0 and the required TeX resources cached using `SOURCE_DATE_EPOCH=1798718663 tectonic --only-cached --untrusted --keep-logs extension.tex`. The timestamp is a build constant.

Siyuan Li organised the project and set its goals and review criteria. OpenAI Codex with GPT models developed the proofs and constructions, wrote the paper and verification program and conducted the internal reviews. There has been no independent human verification. No priority claim is made.

## Minimum separation and edge counts in four-dimensional diameter graphs

[Paper (PDF)](spacing.pdf) · [LaTeX source](spacing.tex) · [Theorem 1](spacing.pdf#page=1) · [Theorem 2](spacing.pdf#page=13)

For $n$ points of diameter one in four dimensions, let $\rho$ be their minimum separation. How far apart can the points stay while retaining many diameter pairs? The answer depends on $\lambda$, an upper bound for the limit superior of $\log(1/\rho)/(n\log n)$.

| Condition, imposed separately | At $\lambda=0$ | Sharp leading coefficient until saturation | Saturation threshold $\lambda$ | Final coefficient |
| --- | --- | --- | --- | --- |
| Pairwise incomparable open neighbourhoods | $1/8$ | $1/8+\lambda/2-7\lambda^2/2$ | $1/14$ | $1/7$ |
| Every neighbourhood has affine dimension at least three | $1/6$ | $1/6+\lambda/6-23\lambda^2/24$ | $2/23$ | $4/23$ |

Each row gives the largest possible $\limsup e(X)/n^2$, where $e(X)$ counts diameter pairs. At and above the indicated threshold for $\lambda$, the bound stays at the final coefficient. For fixed $\lambda>0$ the same curve gives the leading coefficient of the maximum edge count under the constraint $\rho\ge n^{-\lambda n}$ for all sufficiently large $n$. At zero the examples have $\rho\ge c/n$ for an absolute $c>0$. This has the largest possible order for a positive limiting edge density.

The proof is self-contained. Contacts between two pairs of orthogonal circles force a sequence of shrinking gaps. The constructions attain the curve at every fixed parameter for all sufficiently large orders. These examples are three-colourable. [Appendix A](spacing.pdf#page=14) imposes both conditions at once. The first curve remains sharp, with a separate four-colour example at zero attaining separation at least $c'/n$ for some $c'>0$. None of these examples supplies a matching lower bound for vertex-critical graphs.

Rebuild with Tectonic 0.17.0 using `SOURCE_DATE_EPOCH=1798717200 tectonic --only-cached --untrusted --keep-logs spacing.tex` with the required TeX files cached. The timestamp is a build constant.

Siyuan Li organised the project and set its goals and review criteria. OpenAI Codex with GPT models developed the proofs and constructions, wrote the paper and conducted the internal reviews. There has been no independent human verification. No priority claim is made.

## Sharp leading coefficients for two classes of diameter graphs in four dimensions

For $n$ distinct points of diameter one in $\mathbb R^4$, join **all** pairs at distance one. [Theorem 1 of the second paper](density.pdf#page=1) gives the following bounds for every $n\ge100$. Each row imposes its own condition.

| Condition on open neighbourhoods | Lower bound on the maximum edge count | Upper bound |
| --- | --- | --- |
| Pairwise incomparable by inclusion | $n^2/7+5n/14-2$ | $n^2/7+O(n)$ |
| Each affinely spans at least three dimensions | $4n^2/23+21n/46-6$ | $4n^2/23+O(n)$ |

The [construction](density.pdf#page=2) uses two pairs of orthogonal circles. [Figure 1](density.pdf#page=3) shows how to place each forbidden arc strictly before the preceding one. Taking endpoints makes the required edges between pairs. A reflection lets two points share a neighbour when the order is odd.

Both families have chromatic number three and vertex connectivity at least $2n/23$. They are **not vertex-critical**. The optimal linear terms and the corresponding lower bounds under vertex-criticality remain open here. See the [edge counts and additional properties](density.pdf#page=4).

## Neighbourhoods and edge counts in critical diameter graphs

The [original version](https://github.com/SatoriYoukai/borsuk-critical-diameter-graphs/blob/9743fa3d941c44e767e9c3a24a18301e8d360702/main.pdf) of the first paper is included unchanged.

How many diameter edges can survive if deleting any vertex lowers the chromatic number? And how much can we change the geometry while keeping every edge?

### Counting edges in four dimensions

Take $n$ points at pairwise distances at most one and include **all** pairs at distance one as edges. Write $N(x)$ for the set of neighbours of $x$. [Theorem 1](main.pdf#page=1) gives two separate bounds.

* If the open neighbourhoods of distinct vertices are incomparable by inclusion, there are at most $n^2/7+O(n)$ edges. Every vertex-critical graph has this property. Otherwise we could delete a vertex and then copy the colour of a vertex with a larger or equal neighbourhood.
* If each neighbourhood affinely spans at least three dimensions, there are at most $4n^2/23+O(n)$ edges.

The [two-circle argument](main.pdf#page=2) counts how many outside points are needed to distinguish vertices on a short arc. The [global estimate](main.pdf#page=3) uses these conditions only in the original graph.

[Proposition 3](main.pdf#page=4) constructs full-dimensional examples with incomparable neighbourhoods and $m^2+4m$ edges on $4m+2$ vertices for every integer $m\ge3$. Thus the quadratic order is necessary under incomparability alone. The examples are bipartite, fail vertex-criticality and have some neighbourhoods of affine dimension one. The second paper replaces these examples for the purpose of obtaining the best quadratic coefficients.

### Moving a vertex

Fix $d\ge4$ and $k\ge5$. Suppose a finite set of diameter one in $\mathbb R^d$ has as few points as possible among those whose diameter graphs cannot be coloured with $k$ colours. [Theorem 2](main.pdf#page=1) gives a sequence of moves that keeps the diameter and every old edge, adds edges and ends with all neighbourhoods of affine dimension at least three. A set with the most edges at this minimum order already has that property. In dimension four the first edge bound applies before any move.

[Theorem 4](main.pdf#page=5) treats an isolated point with coplanar neighbours in an inclusion-minimal compact obstruction to a cover by $k$ compact sets of diameter strictly below one. Some positions preserving those contacts violate the diameter constraint. To obtain a move adding a neighbour we also assume the neighbourhood is relatively open. The proof uses [two open sets](main.pdf#page=6), their [boundaries](main.pdf#page=7) and a [compact cover](main.pdf#page=8).

The existence of a finite obstruction in dimension four with $k=5$ is left open. No reduction from arbitrary bounded sets to finite diameter graphs is claimed.

## Context and authorship

The terminology follows [Dochtermann](https://arxiv.org/abs/math/0605275v4). The first paper discusses the two-circle results of [Swanepoel](https://arxiv.org/abs/0707.0213v1) and [Kupavskii](https://doi.org/10.1007/s00454-014-9581-x), the pyramid construction of [Katz](https://doi.org/10.1007/BF02187719) and a rotation argument of [Kupavskii and Polyanskii](https://arxiv.org/abs/1402.3694v4). We make no priority claim.

Siyuan Li organised the project and set its goals and review criteria. Google Antigravity with Gemini 4 Neon proposed the extremal order, adapted the circular motion and gave initial arguments for the quadrant colouring and the degree bound at isolated points for $k=5$. These contributions concern the first paper. OpenAI Codex with GPT models developed the first paper’s arc argument, compact extension, edge bounds and quadratic example, as well as the constructions and proofs in the other three papers. Codex wrote all four papers and the optional verification program and conducted the internal reviews. There has been no independent human verification.

## Rebuilding

All four PDFs were built with Tectonic 0.17.0. To verify the supplied files and rebuild offline with the required TeX resources already cached, run the following in a POSIX shell.

~~~sh
sha256sum -c SHA256SUMS
SOURCE_DATE_EPOCH=1798711887 tectonic --only-cached --untrusted main.tex
SOURCE_DATE_EPOCH=1798716203 tectonic --only-cached --untrusted density.tex
SOURCE_DATE_EPOCH=1798717200 tectonic --only-cached --untrusted spacing.tex
SOURCE_DATE_EPOCH=1798718663 tectonic --only-cached --untrusted extension.tex
~~~
