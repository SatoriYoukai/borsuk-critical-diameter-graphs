# Neighbourhoods and edge counts in critical diameter graphs

Siyuan Li · [Paper](main.pdf) · [TeX source](main.tex) · [Checksums](SHA256SUMS)

How many diameter edges can survive if deleting any vertex lowers the chromatic number? And how much can we change the geometry while keeping every edge?

## Counting edges in four dimensions

Take $n$ points at pairwise distances at most one and include **all** pairs at distance one as edges. Write $N(x)$ for the set of neighbours of $x$. [Theorem 1](main.pdf#page=1) gives two separate bounds.

* If the open neighbourhoods of distinct vertices are incomparable by inclusion, there are at most $n^2/7+O(n)$ edges. Every vertex-critical graph has this property. Otherwise we could delete a vertex and then copy the colour of a vertex with a larger or equal neighbourhood.
* If each neighbourhood affinely spans at least three dimensions, there are at most $4n^2/23+O(n)$ edges.

The [two-circle argument](main.pdf#page=2) counts how many outside points are needed to distinguish vertices on a short arc. The [global estimate](main.pdf#page=3) uses these conditions only in the original graph.

[Proposition 3](main.pdf#page=4) constructs full-dimensional examples with incomparable neighbourhoods and $m^2+4m$ edges on $4m+2$ vertices for every integer $m\ge3$. Thus the quadratic order is necessary under incomparability alone. The examples are bipartite, fail vertex-criticality and have some neighbourhoods of affine dimension one. The optimal coefficients remain undetermined here.

## Moving a vertex

Fix $d\ge4$ and $k\ge5$. Suppose a finite set of diameter one in $\mathbb R^d$ has as few points as possible among those whose diameter graphs cannot be coloured with $k$ colours. [Theorem 2](main.pdf#page=1) gives a sequence of moves that keeps the diameter and every old edge, adds edges and ends with all neighbourhoods of affine dimension at least three. A set with the most edges at this minimum order already has that property. In dimension four the first edge bound applies before any move.

[Theorem 4](main.pdf#page=5) treats an isolated point with coplanar neighbours in an inclusion-minimal compact obstruction to a cover by $k$ compact sets of diameter strictly below one. Some positions preserving those contacts violate the diameter constraint. To obtain a move adding a neighbour we also assume the neighbourhood is relatively open. The proof uses [two open sets](main.pdf#page=6), their [boundaries](main.pdf#page=7) and a [compact cover](main.pdf#page=8).

The existence of a finite obstruction in dimension four with $k=5$ is left open. No reduction from arbitrary bounded sets to finite diameter graphs is claimed.

## Context and authorship

The terminology follows [Dochtermann](https://arxiv.org/abs/math/0605275v4). The paper discusses the two-circle results of [Swanepoel](https://arxiv.org/abs/0707.0213v1) and [Kupavskii](https://doi.org/10.1007/s00454-014-9581-x), the pyramid construction of [Katz](https://doi.org/10.1007/BF02187719) and a rotation argument of [Kupavskii and Polyanskii](https://arxiv.org/abs/1402.3694v4). We make no priority claim.

Siyuan Li organised the project and set its goals and review criteria. Google Antigravity with Gemini 4 Neon proposed the extremal order, adapted the circular motion and gave initial arguments for the quadrant colouring and the degree bound at isolated points for $k=5$. OpenAI Codex with GPT models developed the arc argument, compact extension, edge bounds and quadratic example, wrote the paper and conducted the internal reviews. There has been no independent human verification.

## Rebuilding

All proofs are in the paper. Check the files before rebuilding. The PDF was built with Tectonic 0.17.0 and a fixed timestamp.

~~~sh
sha256sum -c SHA256SUMS
SOURCE_DATE_EPOCH=1798711887 tectonic main.tex
~~~
