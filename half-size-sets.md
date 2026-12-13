---
title: "Counting half-size independent sets in regular and nearly regular uniform hypergraphs"
author: '`Bill Parker\\[2pt]\small Mind37`{=latex}'
date: "December 12, 2026"
documentclass: article
classoption: [11pt]
geometry: [letterpaper, margin=1in]
numbersections: true
colorlinks: true
linkcolor: ink
urlcolor: ink
citecolor: ink
header-includes: |
  \usepackage{amsmath,amssymb,amsthm,booktabs,tikz,needspace}
  \definecolor{ink}{HTML}{154D69}
  \definecolor{tealish}{HTML}{00746B}
  \newtheorem{theorem}{Theorem}
  \newtheorem{lemma}[theorem]{Lemma}
  \newtheorem{corollary}[theorem]{Corollary}
  \newtheorem{proposition}[theorem]{Proposition}
  \newcommand{\cp}{\mathrm{\#P}}
  \newcommand{\np}{\mathrm{NP}}
  \newcommand{\one}{\mathbf{1}}
  \newcommand{\calF}{\mathcal F}
  \newcommand{\calE}{\mathcal E}
  \setlength{\emergencystretch}{2em}
  \widowpenalty=10000
  \clubpenalty=10000
  \raggedbottom
abstract: |
  Given a $2h$-uniform hypergraph on $2m$ vertices, we count the $m$-sets meeting each edge in at most $h$ vertices. Regularity forces every such set to bisect every edge. For $h=1$ and $h=m-1$, regular instances admit a polynomial-time counting algorithm, even after a fixed number of edge additions. For every polynomial-time computable choice $2\le h(m)\le m-2$, feasibility is $\np$-complete even at degree $3h$ with exactly $3m$ edges. Counting complementary pairs is $\cp$-complete under parsimonious reductions. Counting individual sets is $\cp$-complete under a one-query counting reduction. Adding a single specified edge selects one member of each pair in the construction. More generally, for every $1\le h(m)\le m-1$, counting individual sets is parsimoniously $\cp$-complete when the largest and smallest degrees differ by one. We give an application to counting calibration samples that cause a screening procedure to miss a protected item.
---

# Introduction

Suppose we must select half of a population while taking at most half of each of several overlapping groups. If everyone belongs to the same positive number of groups, summing the quotas leaves no slack. Every group must split exactly in half. Does this extra structure make the number of possible selections easier to compute?

For groups of size two, the answer is yes. Each edge must have one endpoint on either side, so a choice of orientation in every bipartite component determines the selection. For groups of size four, the situation already changes. We construct instances in which each vertex belongs to six groups and counting the resulting bisections up to reversal encodes the number of satisfying assignments of a Boolean formula.

The effect of reversing a selection matters for counting. On regular instances every solution has a distinct complementary solution. A reduction preserving individual counts therefore cannot encode a formula with a unique satisfying assignment. We give a regular construction with exactly two solutions per assignment and show how one further edge removes this ambiguity.

# Framework and main results

Let $H=(V,\calE)$ be a simple hypergraph with $|V|=2m$ and $|B|=2h$ for every $B\in\calE$, where $1\le h<m$. Write
\[
 \calF(H)=\{C\subseteq V: |C|=m,\ |C\cap B|\le h\text{ for every } B\in\calE\}.
\]
We use the term $h$-*independent* for the edge-intersection condition, following the convention of Caro, Lauri and Zarb \cite{caro}. The degree of a vertex is the number of edges containing it. The *degree spread* is the maximum degree minus the minimum degree.

The input lists the vertices and edges explicitly. A schedule $h=h(m)$ is fixed in advance and computable in time polynomial in $m$. Each restriction on the schedule below need only hold for all sufficiently large $m$. This permits a constant edge size as well as one growing with the universe. A parsimonious reduction preserves the exact number of witnesses. We use $\cp$ in the sense of counting polynomial-time verifiable witnesses \cite{valiant}.

\begin{theorem}[Regular instances]\label{thm:reg}
For regular hypergraphs the following statements hold.
\begin{enumerate}
\item At either endpoint $h=1$ or $h=m-1$, both feasibility and the count $|\calF(H)|$ are computable in polynomial time.
\item For $2\le h(m)\le m-2$, feasibility is $\np$-complete even on $3h$-regular hypergraphs with $3m$ edges. Counting unordered complementary pairs in $\calF(H)$ is $\cp$-complete under parsimonious reductions. Counting individual members is $\cp$-complete under polynomial-time counting reductions requiring one oracle call and division by two.
\end{enumerate}
\end{theorem}

\begin{theorem}[Degree spread one]\label{thm:near}
For every schedule $1\le h(m)\le m-1$, feasibility is $\np$-complete and counting individual members of $\calF(H)$ is parsimoniously $\cp$-complete on hypergraphs of degree spread one with at most $3m+1$ edges. For interior values the degrees are $3h$ and $3h+1$, and deleting one specified edge leaves a regular hypergraph. For $h=1$ the degrees are two and three. For $h=m-1$ the edges are complements of edges of such a graph.
\end{theorem}

Theorem \ref{thm:near} includes schedules alternating between endpoint and interior values. We fix the output size before evaluating $h(m)$. The regular hardness assertion of Theorem \ref{thm:reg} requires an eventually interior schedule.

## Relation to earlier work

Exact bisection belongs to the theory of set splitting and discrepancy. Bernstein et al. \cite{split} study splitting at prescribed proportions. For even edge sizes, a zero-discrepancy coloring bisects each edge. In our positive regular instances such a coloring automatically has equally many vertices of each color, by counting incidences. Without regularity, a one-sided bound can allow more solutions. In a triangle with one isolated vertex, the isolated vertex and any one triangle vertex form a feasible half-set, although no coloring bisects all three edges.

At the graph endpoint, Dyer et al. \cite[Appendix A]{dyer} reduce counting satisfying assignments to counting independent sets of a specified limiting size in cubic graphs. Their reduction is nearly parsimonious: it multiplies every count by a known factor independent of the assignment. Padding by disjoint copies of $K_{2,3}$ would move their target to half the vertices while keeping degrees two and three. We use exact-one clauses and conflict edges to make the correspondence bijective, while fixing the target size at half the vertex count. On the Boolean side, Eggermont \cite[Theorem 4.4.5]{egg} reduces exact-one constraints to symmetric exact-two constraints. We use a shared Boolean reference for this conversion. The additional task is to realize every occurrence by distinct vertices while enforcing equal incidence at the prescribed edge size.

There is also a Hamming-distance formulation related to counting center strings \cite{boucher}. If $C$ has size $m$, then
\[
 d_{\rm H}(\one_{V\mathbin{\backslash} C},\one_B)=m-2h+2|C\cap B|.
\]
Thus the centers have weight $m$, all input strings have weight $2h$, and the radius is $m$. In the regular construction the incidence matrix also has constant column sum. The proofs below maintain these restrictions simultaneously.

# Symmetry and the source problem

\begin{lemma}\label{lem:balance}
If $H$ is regular, every $C\in\calF(H)$ meets every edge in exactly $h$ vertices. Consequently $\calF(H)$ is closed under complementation. For any $H$, replacing every edge and the chosen set by their complements exchanges $h$ with $m-h$.
\end{lemma}

\begin{proof}
At degree $d$ we have $2md=2h|\calE|$. For any feasible $C$,
\[
 \sum_{B\in\calE}|C\cap B|=md=h|\calE|.
\]
Each summand is at most $h$, forcing equality throughout. For the second assertion, use
$|(V\mathbin{\backslash} C)\cap(V\mathbin{\backslash} B)|=m-2h+|C\cap B|$.
\end{proof}

At $h=1$, a nonempty regular graph admits a feasible set precisely when it is bipartite. Each component has shores of equal size since their degree sums agree and the degree is positive. With $b$ components the count is $2^b$ in the bipartite case and zero otherwise. For the empty family it is $\binom{2m}{m}$. Complementing the edges preserves regularity, so Lemma \ref{lem:balance} also resolves $h=m-1$.

Membership in $\np$ and $\cp$ follows by testing a membership vector. To count pairs on regular inputs require the vector to contain a fixed vertex. Exactly one of the two complementary sets contains it.

\begin{lemma}\label{lem:source}
Counting assignments satisfying a list of signed triples, each requiring exactly one true literal, is parsimoniously $\cp$-complete. Repetitions within and between triples are allowed, and every variable occurs.
\end{lemma}

\begin{proof}
Simulate a polynomial-time verifier on fixed-length witness bits by a polynomial-size Boolean circuit. Use AND gates and signed wires. Write $E(u,v,w)$ for $u+v+w=1$ on bits. To implement $z=x\wedge y$, impose
\[
 E(\neg x,z,a),\qquad E(\neg y,z,b),\qquad E(a,b,t)
\]
with fresh $a,b,t$. The first two give $a=x-z$ and $b=y-z$. The third requires $a+b\le1$. These conditions force $z=x\wedge y$ and determine all auxiliary bits uniquely. Require the output literal $u$ to be true with $E(\neg u,\neg u,u)$. Constants can be forced in the same fashion. For any unused witness bit $x$ add $E(x,\neg x,f)$ with a fresh $f$, forcing only $f=0$. Hence accepting witnesses and satisfying assignments correspond bijectively. Testing an assignment is polynomial.
\end{proof}

Let $c\ge1$ be the number of triples. Repeating a triple changes no assignment and can pad beyond any fixed exceptional sizes. In both constructions we set
\[
                         m=16c
\]
before computing $h$. This common size is essential when the schedule varies.

# The regular construction

For the moment take $k=\min(h,m-h)$ with $2\le k\le m/2$. We build three blocks of $m$ edges each. Every block is $2k$-uniform and $k$-regular on the same $2m$ vertices.

Write the vertices as pairs $P_i=\{T_i,F_i\}$ for $1\le i\le m$. A pair contributes either both vertices, just one, or neither to an edge. We call a pair contributing both a *whole pair*. The first block forces one selected vertex in each pair. From then on every whole pair contributes one to the intersection with a feasible set.

For each triple $(\ell_1,\ell_2,\ell_3)$ form the four signed positions
\[
                  (\ell_1,\ell_2,\ell_3,\neg R),
\]
where $R$ is a single fresh variable shared by all triples. Give each position four separate pairs, even when literals repeat. This uses sixteen pairs per triple. In each pair, selecting $T_i$ represents value one for the underlying variable before applying its sign.

\begin{table}[ht]
\centering
\caption{Structure of one edge in each block. The last two columns count incidences at each vertex across the block.}
\label{tab:blocks}
\begin{tabular}{@{}lrrrr@{}}
\toprule
Block & Single vertices & Whole pairs & As single & In whole pairs\\
\midrule
A. Pair choices & 0 & $k$ & 0 & $k$\\
B. Agreement & 2 & $k-1$ & 1 & $k-1$\\
C. Triple constraints & 4 & $k-2$ & 2 & $k-2$\\
\bottomrule
\end{tabular}
\end{table}

## Block A. Forcing one choice per pair

\begin{lemma}\label{lem:matrix}
For $m$ divisible by $16$ and $2\le k\le m/2$, a nonsingular $m\times m$ zero-one matrix with all row and column sums $k$ can be constructed in polynomial time.
\end{lemma}

\begin{proof}
On a block of length $n>k$ use all cyclic shifts of the offsets $\{0,1,\ldots,k-2,k\}$. Take a single block of length $m$ unless $k\equiv2\pmod4$. In that case take two diagonal blocks of lengths $m/2-1$ and $m/2+1$. Both lengths are odd and exceed $k$, since $m/2$ is divisible by eight.

For a block of length $n$ the Fourier eigenvalues are the evaluations of
\[
                 f(z)=1+z+\cdots+z^{k-2}+z^k
\]
at the $n$th roots of unity. Here the initial sum is just $1$ when $k=2$. Since $f(1)=k$, suppose $z\ne1$ and $f(z)=0$. Then $|1-z^{k-1}|=|1-z|$. Two points on the unit circle equidistant from $1$ are equal or complex conjugates, so $z^{k-1}$ equals $z^{-1}$ or $z$.

If $z^k=1$, the polynomial evaluates to $1-z^{-1}\ne0$. If $z^{k-2}=1$, it evaluates to $1+z^2$. Vanishing would require order four and $k\equiv2\pmod4$. The odd block lengths exclude order four in precisely this case.
\end{proof}

For each row of the matrix $M$ in Lemma \ref{lem:matrix}, put the indicated whole pairs into one edge. The block is $k$-regular, so Lemma \ref{lem:balance} applied to this block forces equality in every row. For $w_i=|C\cap P_i|$ we have $Mw=k\one$. Since $M\one=k\one$ and $M$ is nonsingular, $w=\one$. Conversely every choice of one vertex per pair satisfies the block.

## Distributing whole pairs

We next need to increase the size of an edge without favoring any of the pairs. The following elementary matching argument gives the required incidence counts.

\begin{lemma}\label{lem:fill}
Suppose $m$ lists each name $s$ distinct pairs and every pair occurs on exactly $s$ lists. For any $0\le r\le m-s$ one can assign to each list $r$ further distinct pairs absent from it, using each pair exactly $r$ times in total.
\end{lemma}

\begin{proof}
Join each list to each absent pair in a bipartite graph. Both sides have size $m$ and every degree is $m-s$. If this degree is positive, counting edges from any subset of lists gives Hall's condition \cite{hall}. Removing a perfect matching reduces every degree by one. Repeat $r$ times, using a polynomial-time augmenting-path algorithm at each step. No list receives a pair twice.
\end{proof}

## Block B. Agreement among copies

For each underlying variable, including $R$, put all its pairs in one directed cycle. The cycle has length at least four. An arc $i\to j$ contributes $T_i,F_j$ to a new edge. Each pair is named twice and each vertex once. Complete each edge with $k-1$ whole pairs using Lemma \ref{lem:fill} with $s=2$. This gives degree $k$ at every vertex.

Let $x_i$ be the indicator that $T_i$ is selected. The edge for $i\to j$ gives
\[
            x_i+(1-x_j)+(k-1)\le k,
            \qquad\text{so}\qquad x_i\le x_j.
\]
Going around the cycle forces agreement. Conversely any consistent choice satisfies all these edges with equality.

## Block C. Encoding the triples

Within each triple call the four groups of pairs $A,B,C,D$, in the order of the four signed positions. Index the copies in each group by $\mathbb Z/4\mathbb Z$. For each shift $s$ and index $t$ in this group, name the four pairs
\[
                     A_{t+s},\quad B_t,\quad C_t,\quad D_t.
\]
For $s=0,1$ choose the vertex in each pair making its signed literal true. In particular the fourth vertex is the **false** vertex of $R$. For $s=2,3$ choose the opposite vertices. The shift of the first index distinguishes edges even when the same signed condition is used twice.

\begin{figure}[ht]
\centering
\begin{tikzpicture}[x=1.09cm,y=.62cm,font=\small]
\foreach \p/\name in {0/A,1/B,2/C,3/D}{
  \node[font=\small\bfseries] at (\p,1) {$\name$};
  \foreach \t in {0,1,2,3}{
    \draw[gray!45] (\p-.24,-\t-.24) rectangle (\p+.24,-\t+.24);
    \node[font=\scriptsize,text=gray] at (\p,-\t) {\t};
  }
}
\draw[ink,thick] (0,-1)--(1,0)--(3,0);
\foreach \x/\y in {0/1,1/0,2/0,3/0}{
  \fill[ink] (\x,-\y) circle (2.7pt);
}
\node[ink] at (1.5,-4) {$s=1,\ t=0$};
\begin{scope}[xshift=6.1cm]
\foreach \p/\name in {0/A,1/B,2/C,3/D}{
  \node at (\p,1) {$\name$};
  \foreach \t in {0,1,2,3}{
    \draw[gray!45] (\p-.24,-\t-.24) rectangle (\p+.24,-\t+.24);
    \node[font=\scriptsize,text=gray] at (\p,-\t) {\t};
  }
}
\draw[tealish,thick,dashed] (0,-3)--(1,0)--(3,0);
\foreach \x/\y in {0/3,1/0,2/0,3/0}{
  \fill[tealish] (\x,-\y) rectangle ++(.01,.01);
  \draw[tealish,fill=white,thick] (\x,-\y) circle (2.7pt);
}
\node[tealish] at (1.5,-4) {$s=3,\ t=0$};
\end{scope}
\end{tikzpicture}
\caption{Two of the sixteen edges for one triple, before adding whole pairs. Each box represents a pair. Filled markers choose the vertex making the signed literal true, open markers its opposite. Only the copy in group $A$ changes with the shift.}
\label{fig:shift}
\end{figure}

There are sixteen lists per triple and hence $m$ in total. For each shift, every pair occurs once as $t$ varies. Each vertex is therefore used twice. Apply Lemma \ref{lem:fill} with $s=4$ to add $k-2$ whole pairs per list. The lemma applies since $k\le m/2$ and $m\ge16$. Every vertex now has degree $k$ in this block.

Write $u$ for the number of true literals among the original three. After Block B the number of selected single vertices for shifts zero and one is $b=u+1-R$. For shifts two and three it is $4-b$. The two inequalities are
\[
             b+(k-2)\le k,\qquad (4-b)+(k-2)\le k.
\]
Thus $b=2$, or equivalently $u=1+R$. When $R=0$ this is the required exact-one condition. When $R=1$ complementing all the variable values gives an exact-one assignment, since each signed literal reverses truth value.

**Example.** Take the single triple $(x,y,z)$ and $h=2$. There are $32$ vertices and $48$ edges. At $R=0$ the three choices $100,010,001$ each specify one entire half-set. For instance $100$ selects the true vertices of the four $x$ pairs and the false vertices of the other twelve pairs. Every edge of Block C then contains two selected vertices. At $R=1$ the other solutions are the complements, corresponding to $011,101,110$. The six solutions form three complementary pairs.

## Completing the reduction

The three blocks have respectively zero, two and four pairs contributing single vertices to each edge, so edges cannot coincide across blocks. Within Block A, nonsingularity precludes duplicate rows. Within Block B no unordered adjacent pair repeats. Within Block C the four named pairs determine the triple, $t$ and $s$. Thus the hypergraph is simple. Table \ref{tab:blocks} gives degree $3k$ and the total number of edges is $3m$.

For $h>m/2$, replace each edge by its complement. The new edge size is $2h$ and the new degree is $3m-3k=3h$. The feasible sets themselves are unchanged. Indeed, in the regular core a feasible set intersects each original edge in exactly $k$ vertices, hence its complementary edge in exactly $m-k=h$. The reverse follows in the same way.

In either orientation, every satisfying assignment has exactly one encoding with $R=0$. The encodings with $R=1$ are precisely their complements. The construction has polynomial size and depends on the source instance alone. This proves the remaining assertions of Theorem \ref{thm:reg}. In particular the full count cannot give a parsimonious reduction from a problem admitting exactly one witness.

\begin{corollary}[One additional edge]\label{cor:pin}
In the interior construction there is an explicitly computable new $2h$-edge whose addition retains exactly the solutions with $R=0$.
\end{corollary}

\begin{proof}
Choose the true vertices of two distinct reference pairs and adjoin $h-1$ whole pairs avoiding them. There are $m-2$ available pairs. The new edge has two singleton contributions of the same sign, whereas a Block B edge has one of each sign even after edge complementation. Thus it is new. Its intersection with a feasible set has size
\[
                         h-1+2R.
\]
The bound is met exactly when $R=0$. The previous edge set remains intact, so no other solutions appear.
\end{proof}

Exactly $2h$ vertices now have degree $3h+1$ and the others have degree $3h$. The extra edge can be supplied as part of the input. This proves the interior assertion of Theorem \ref{thm:near}.

# Degree spread one at the graph endpoints

We give a different encoding for $h=1$. It uses the same value $m=16c$. For each of the three positions of each triple, allocate four pairs of vertices. For each variable, order its occurrences arbitrarily, but keep the four pairs of each occurrence consecutive in the order of copies 1, 2, 3, 4. Join its pairs in an even cycle using the pair edges $T_iF_i$ and the edges $T_iF_j$ for consecutive pairs $i,j$ in this cyclic order. Every cycle edge between different occurrences thus joins copy 4 to copy 1. The two maximum independent sets of this cycle are its two shores, representing the two values of the variable.

Each triple accounts for 24 vertices in the variable cycles. Add a triangle with vertices $a_0,a_1,a_2$ and a separate copy of the complete bipartite graph $K_{2,3}$ per triple. The total is $32c=2m$. For position $i$ and copy $j\in\{1,2,3,4\}$ let $S_{ij}$ and $U_{ij}$ denote the vertices satisfying and falsifying its signed literal. Add the following six edges per triple, with position indices taken modulo three. A conflict edge $S_{i2}S_{i+1,3}$ joins copies 2 and 3 of different occurrences, so it is not a cycle edge, even when the two literals concern the same variable.
\[
               a_iU_{i1},\qquad S_{i2}S_{i+1,3}
               \qquad (i=0,1,2).
\]

\begin{figure}[ht]
\centering
\begin{tikzpicture}[x=1cm,y=1cm,font=\small, every node/.style={inner sep=2pt}]
\foreach \i/\x in {0/0,1/2.15,2/4.3}{
  \node[draw=ink,rounded corners,fill=ink!4,minimum width=1.6cm,minimum height=.68cm] (u\i) at (\x,0) {$U_{\i 1}$};
  \node[draw=ink,circle,fill=white] (a\i) at (\x,1.22) {$a_{\i}$};
  \draw[thick,ink] (a\i)--(u\i);
}
\draw[thick] (a0)--(a1)--(a2);
\draw[thick] (a0) to[bend left=29] (a2);
\foreach \i/\x/\nxtpos in {0/0/1,1/2.15/2,2/4.3/0}{
  \node (s\i) at (\x,-.85) {$S_{\i 2}$};
  \node (t\i) at (\x,-1.82) {$S_{\nxtpos 3}$};
  \draw[thick,tealish] (s\i)--(t\i);
}
\foreach \i/\y in {0/1,1/-.95}{
  \foreach \j/\z in {0/1.35,1/.025,2/-1.3}{
    \draw[gray] (6.25,\y)--(8.05,\z);
  }
  \fill[ink] (6.25,\y) circle(3pt);
}
\foreach \z in {1.35,.025,-1.3}{\fill[tealish] (8.05,\z) circle(3pt);}
\node at (7.15,-1.86) {$K_{2,3}$};
\end{tikzpicture}
\caption{Graph construction for one triple. The triangle tests whether some literal is true. The three lower edges forbid pairs of true literals. The labeled $U$ and $S$ vertices belong to variable cycles, omitted here. The separate $K_{2,3}$ has a unique independent set of size three.}
\label{fig:endpoint}
\end{figure}

Before adding the six edges, the variable cycles contribute at most $12c$ vertices to an independent set, the triangles at most $c$, and the bipartite components at most $3c$. An independent set of size $16c$ must attain every bound. Thus the variable choices specify an assignment. A triangle vertex is available exactly when its literal is true, so at least one literal per triple must be true. The three edges between satisfying vertices forbid all three pairs of true literals. Consequently exactly one triangle vertex is available. The larger shore of each $K_{2,3}$ is also forced. Conversely a satisfying assignment gives a unique independent set of size $m$ by these choices.

Every cycle vertex is incident to at most one extra edge. Each triangle vertex has degree three, and both degrees two and three occur in $K_{2,3}$. The number of edges is
\[
            24c+3c+6c+6c=39c<3m.
\]
For $h=m-1$ complement both the edges and the chosen set. The degrees become $39c-3$ and $39c-2$. The bijection of Lemma \ref{lem:balance} preserves the count. This completes the proof of Theorem \ref{thm:near}, including schedules that take both endpoint and interior values.

# An application to screening by calibrated rankings

Consider a collection of $N$ labelled panels. In molecular screening, a panel might consist of compounds ranked by a predictor, with a protected set of five leaders determined by experimental measurements. We ask how often a list built from historical panels would omit at least one protected item. This is a retrospective question about a fixed table. It requires neither a sampling model nor a claim about the performance of any predictor on future panels.

In panel $i$, order the items so that the rational entry scores $s_{ir}(j)$ are nondecreasing in position $j$ for every rule $r$. The rules share this order within the panel. Let $P_i$ be the nonempty set of protected positions and put
\[
 A_{ir}=\max_{j\in P_i}s_{ir}(j).
\]
Choose a test index $i$ and an unordered set $C$ of $m$ other panel indices. Rule $r$ retains items with scores at most the $(h+1)$st largest of the $A_{\ell r}$ for $\ell\in C$, counting ties with multiplicity. Take the union of all retained lists. Write $L$ for the number of choices $(i,C)$ missing at least one protected position. Under uniform sampling of these choices the exact failure fraction is $L/[N\binom{N-1}{m}]$.

Each retained list is a prefix. A failure occurs precisely when every rule misses the last protected position, whose score is $A_{ir}$ for rule $r$. Define
\[
 B_{ir}=\{\ell\ne i:A_{\ell r}\ge A_{ir}\}.
\]
The cutoff lies strictly below $A_{ir}$ exactly when at most $h$ calibration scores reach it. Consequently
\[
 L=\sum_{i=1}^N
 \#\{C\subseteq [N]\mathbin{\backslash}\{i\}: |C|=m,\ 
                 |C\cap B_{ir}|\le h\text{ for every }r\}.
\]
The weak inequality defining $B_{ir}$ matters even for binary scores.

\begin{corollary}\label{cor:screen}
At $h=0$, $L$ is computable in polynomial time. For every schedule in Theorem \ref{thm:near}, computing $L$ is parsimoniously $\cp$-complete even with $2m+1$ panels, six positions, binary scores and at most $3m+1$ rules. Each rule always retains at least five items. Each panel has the same five protected positions.
\end{corollary}

\begin{proof}
At the maximum cutoff, let $d_i$ count the other panels with $A_{\ell r}<A_{ir}$ simultaneously for all rules. Then $L=\sum_i\binom{d_i}{m}$. This strict dominance statistic is related to counting subsets with a common maximizing observation in the study of concurrent extremes \cite[preprint, Eq.~(31)]{dombry}.

For the other cutoffs use the instances of Theorem \ref{thm:near}. Take one focal panel and one ordinary panel per vertex. Protect positions $1,2,3,4,6$. For each edge $B$ create one rule. Scores in positions one through five are zero everywhere. Position six has score one at the focal panel and on the ordinary panels in $B$, and zero elsewhere.

When the focal panel is tested its sets $B_{ir}$ are the edges themselves. Every ordinary panel is omitted by some edge. Indeed the largest degree is strictly less than the edge count in each construction, including the complemented graph where every original vertex has positive degree. The rule for an omitting edge always retains all six positions of that ordinary panel. Thus only focal tests contribute and $L=|\calF(H)|$. Testing a labelled index and a calibration membership vector proves membership in $\cp$.
\end{proof}

For example, apply this construction to the single triple $(x,y,z)$ at $h=2$ after adding the reference edge. There are 33 panels and 49 rules. Exactly three calibration subsets fail on the focal test, and none fail on the other 32 tests. The degree claim concerns how many rules give an ordinary panel score one at position six. The focal panel has that score under every rule.

## Limits of the hardness result

For a fixed number $q$ of rules, group the other panels by their membership vectors $v\in\{0,1\}^q$ in the sets $B_{ir}$. If class $v$ has size $n_v$, enumerate counts $0\le a_v\le\min(n_v,m)$ with $\sum_v a_v=m$ and $\sum_v a_v v_r\le h$ for each $r$. Each such vector contributes $\prod_v\binom{n_v}{a_v}$. This takes at most $(m+1)^{2^q}$ trials per test index. In particular, for positive regular degree $d$ the number of edges is $md/h$, so bounded degree and $h$ bounded below by a fixed positive fraction of $m$ also give a polynomial algorithm for the hypergraph problem.

For four-element edges, hardness of counting already appears at degree two. Barish and Shibuya \cite{barish} prove that counting 2-factors of 4-regular bipartite graphs is $\cp$-complete. Given such a graph $G$, take its edges as vertices and its vertex stars as four-element edges. Every vertex now has degree two. Regularity makes every admissible half-set meet every star in exactly two vertices, so the admissible half-sets are exactly the 2-factors of $G$. Distinct stars of a simple graph are distinct sets. If parallel edges are allowed, equal stars occur only in a component of two vertices joined by four edges, which contributes six choices and can be removed. Yet every degree-two instance is feasible. Form a multigraph with a node for each edge and a link for each vertex, joining the two edges containing it. It is 4-regular and loopless, so each component has an even number of links. Alternating along an Euler circuit of each component selects exactly two links at every node and half of all links. At degree two, exact counting is therefore hard while feasibility is trivial. We leave degrees three to five to a later version. Our construction gives six. We can, however, determine the effect of a bounded number of extra edges at either graph endpoint.

\begin{proposition}
At $h=1$ or $h=m-1$, if deleting $r$ specified edges leaves a regular core, the count can be computed in $2^r$ times a polynomial in the input size. For fixed $r$ it is polynomial even if the edges are unspecified.
\end{proposition}

\begin{proof}
By Lemma \ref{lem:balance} we may work with graphs. Apply inclusion-exclusion to the events that both endpoints of an added edge are selected. For a subset $J$ of added edges let $U$ be the union of their endpoints. The corresponding term, before its sign $(-1)^{|J|}$, counts core solutions containing $U$.

For an edgeless core this term is $\binom{2m-|U|}{m}$, taken as zero if $|U|>m$. A nonbipartite core has no solutions. Otherwise, for a core of positive degree, every component must contribute one entire shore. If $U$ touches both shores of any component the term is zero. If it touches $a$ of the $b$ components without conflict, exactly $2^{b-a}$ choices remain. This evaluates each term in polynomial time. For fixed $r$ we can try all candidate deletion sets until we find a regular core and use that one decomposition.
\end{proof}

Thus a single added edge selects an orientation in the hard interior construction, while at either endpoint even a fixed number of added edges preserves tractability.

# Computational checks

The proofs are independent of the computations. The accompanying programs check three possible sources of error.

* **Matrix and incidence checks.** Modular elimination certified nonsingularity in 76 cases. A further 304 checks tested the generated structure and assignment encodings. A truth table tested uniqueness of the auxiliary bits for AND.
* **Unintended solutions.** For 120 instances the solver enumerated all half-sets satisfying the original inequalities. The program compared the entire family with that predicted by direct Boolean enumeration. The 84 instances at $m=16$ cover all 15 cutoffs for three formulas. The remaining 36 at $m=32$ cover selected cutoffs for two formulas. Interior cutoffs include both versions of the construction.
* **Graph checks.** A separate enumeration examined all 182 labelled regular simple graphs on two, four and six vertices together. For all 6,240 choices of a regular core on four or six vertices and zero, one or two additional edges, direct enumeration agreed with inclusion-exclusion at both endpoints. The supplement also illustrates how adding a common set of padding vertices can change the count.

The solver and the assignment routine share the generated instances. This comparison can expose extra solutions to those instances, but cannot certify that the generator implements the proof for all sizes.

The paper and programs are archived at Zenodo, <https://doi.org/10.5281/zenodo.25140347>, and available at <https://github.com/Mind37/half-size-sets>. The code is released under the MIT License.

## Acknowledgment {.unnumbered}

OpenAI's ChatGPT and Codex assisted with developing the arguments, searching the literature, writing and testing the programs, and drafting the manuscript.

```{=latex}
\begin{thebibliography}{9}
\bibitem{barish} R. D. Barish and T. Shibuya.
\href{https://doi.org/10.1007/978-3-032-00281-5_7}{Counting 2-factors of 4-regular bipartite graphs is \#P-complete}.
In J. Akiyama, H. Ito and T. Sakai (eds.), \emph{Discrete and Computational Geometry, Graphs, and Games}, Lecture Notes in Computer Science, Springer, 2025, 94--103.

\bibitem{split} P. Bernstein, C. Bortner, S. Coskey, S. Li and C. Simpson.
\href{https://ajc.maths.uq.edu.au/pdf/75/ajc_v75_p190.pdf}{The set splittability problem}.
\emph{Australas. J. Combin.} \textbf{75} (2019), 190--209.

\bibitem{boucher} C. Boucher and M. Omar.
\href{https://doi.org/10.1109/TCBB.2012.84}{On the hardness of counting and sampling center strings}.
\emph{IEEE/ACM Trans. Comput. Biol. Bioinform.} \textbf{9} (2012), 1843--1846.

\bibitem{caro} Y. Caro, J. Lauri and C. Zarb.
\href{https://ajc.maths.uq.edu.au/pdf/63/ajc_v63_p012.pdf}{Independence and matchings in $\sigma$-hypergraphs}.
\emph{Australas. J. Combin.} \textbf{63} (2015), 12--33.

\bibitem{dombry} C. Dombry, M. Ribatet and S. Stoev.
\href{https://doi.org/10.1080/01621459.2017.1356318}{Probabilities of concurrent extremes}.
\emph{J. Amer. Statist. Assoc.} \textbf{113} (2018), 1565--1582.
\href{https://arxiv.org/abs/1503.05748}{Preprint arXiv:1503.05748}.

\bibitem{dyer} M. Dyer, L. A. Goldberg, C. Greenhill and M. Jerrum.
\href{https://algorithms.leeds.ac.uk/wp-content/uploads/sites/117/2017/09/dggj04.pdf}{The relative complexity of approximate counting problems}.
\emph{Algorithmica} \textbf{38} (2004), 471--500.

\bibitem{egg} C. E. J. Eggermont.
\href{https://doi.org/10.6100/IR723141}{Reachability problems in scheduling and planning}.
Ph.D. thesis, Technische Universiteit Eindhoven, 2012.

\bibitem{hall} P. Hall.
\href{https://doi.org/10.1112/jlms/s1-10.37.26}{On representatives of subsets}.
\emph{J. London Math. Soc.} \textbf{10} (1935), 26--30.

\bibitem{valiant} L. G. Valiant.
\href{https://doi.org/10.1137/0208032}{The complexity of enumeration and reliability problems}.
\emph{SIAM J. Comput.} \textbf{8} (1979), 410--421.
\end{thebibliography}
```
