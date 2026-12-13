---
title: "Counting half-size independent sets in regular and nearly regular uniform hypergraphs"
author: '`Bill Parker\\[2pt]\small Mind37`{=latex}'
date: "Revised draft, December 12, 2026"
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
  We count half-size vertex sets meeting every edge of a uniform hypergraph in at most half its vertices. In regular hypergraphs every feasible set bisects every edge. For four-element edges, degree two guarantees feasibility although counting is $\cp$-complete under counting reductions. At degree three, feasibility is $\np$-complete and counting complementary pairs is parsimoniously $\cp$-complete even for connected linear hypergraphs. One additional edge preserves linearity and gives parsimonious hardness for individual sets. We prove a sharp size bound for the equality gadget used in this reduction. For edges of size $2h$ on $2m$ vertices we also give a construction at degree $3h$ for every efficiently prescribed interior value $2\le h\le m-2$. The two graph endpoints admit polynomial-time counting under regularity. Finally, we characterize failures in a calibrated ranking procedure and give an exact algorithm for a fixed number of rules.
---

# Introduction

Suppose we must select half of a population while taking at most half of each of several overlapping groups. If everyone belongs to the same positive number of groups, counting memberships shows that every group must split exactly in half. How hard is it to find one selection? How hard is it to count them all?

For groups of four, the answers diverge. When each person belongs to two groups, an Euler tour gives a selection, yet counting is already hard. A third membership makes even the existence question hard in the worst case, although we can require that two groups share at most one member. We encode each satisfying assignment by two complementary selections. A single extra group picks one of the two.

The distinction matters in molecular screening. Suppose a team has ranked compounds in 21 historical panels and knows the five experimental leaders in each. Hold out one panel for testing. There are $\binom{20}{10}=184{,}756$ ways to choose ten of the remaining panels to set a screening cutoff. A shortlist that retains all five leaders for one choice may drop a leader for another. How often would that happen across all choices?

Section 7 shows how to compute this fraction exactly for a fixed number of rules sharing a common ranking. A team could compare a stricter cutoff with a more permissive one, weighing the reduction in historical misses against the number of additional compounds sent for testing. The calculation measures sensitivity to the choice of calibration panels. Predicting the outcome on a new panel requires further assumptions.

# Framework and main results

Let $H=(V,\calE)$ be a simple hypergraph on $2m$ vertices with all edges of size $2h$, where $1\le h<m$. We study
\[
 \calF(H)=\{C\subseteq V: |C|=m,\ |C\cap B|\le h\text{ for every }B\in\calE\}.
\]
We call the intersection condition $h$-*independence* following Caro, Lauri and Zarb \cite{caro}. All vertices and edges are explicitly listed. Edges are sets and no edge occurs twice. The degree of a vertex is its number of incident edges. The *degree spread* is the maximum degree minus the minimum. A hypergraph is *linear* if two distinct edges meet in at most one vertex. Connectivity refers to the bipartite incidence graph.

We count labelled selections. On regular instances we also count unordered pairs $\{C,V\mathbin{\backslash}C\}$, identifying only global complementation. A parsimonious reduction preserves witness counts exactly. A one-query counting reduction allows polynomial-time postprocessing of a single oracle answer. All reductions produce valid instances of the stated class. We use $\cp$ for counts of polynomial-time verifiable witnesses \cite{valiant}.

\begin{theorem}[Four-element edges]\label{thm:cubic}
On regular 4-uniform hypergraphs the following statements hold.
\begin{enumerate}
\item At degrees zero and one, feasibility and counting are polynomial-time solvable.
\item At degree two, every instance is feasible. Counting individual solutions or complementary pairs is $\cp$-complete under counting reductions, even for linear instances.
\item At degree three, even on connected linear instances, feasibility is $\np$-complete and counting complementary pairs is parsimoniously $\cp$-complete. Counting individual solutions is $\cp$-complete under a one-query reduction with division by two.
\item Adding one designated edge to such a degree-three core suffices for parsimonious $\cp$-completeness of individual counting and $\np$-completeness of feasibility. The resulting instances are connected and linear. Exactly four vertices have degree four and all others have degree three.
\end{enumerate}
\end{theorem}

For growing edge sizes, a *schedule* $h=h(m)$ is fixed in advance and computable in time polynomial in $m$. The range restrictions on a schedule need only hold for all sufficiently large $m$.

\begin{theorem}[Regular instances]\label{thm:reg}
At either endpoint $h=1$ or $h=m-1$, feasibility and individual counting are polynomial-time solvable for regular hypergraphs. For every interior schedule $2\le h(m)\le m-2$, feasibility is $\np$-complete even at degree $3h$ with exactly $3m$ edges. Counting complementary pairs on this restricted class is parsimoniously $\cp$-complete. Counting individual solutions is $\cp$-complete under a one-query reduction with division by two.
\end{theorem}

\begin{theorem}[Degree spread one]\label{thm:near}
For every schedule $1\le h(m)\le m-1$, feasibility is $\np$-complete and counting individual solutions is parsimoniously $\cp$-complete on hypergraphs of degree spread one with at most $3m+1$ edges. For interior values the degrees are $3h$ and $3h+1$, and deleting one designated edge leaves a regular hypergraph. At $h=1$ the degrees are two and three. At $h=m-1$ the edges are complements of edges of such a graph.
\end{theorem}

Theorem \ref{thm:near} permits schedules alternating between interior and endpoint values. The regular hardness claim in Theorem \ref{thm:reg} requires an eventually interior schedule. At $h=2$, Theorem \ref{thm:cubic} uses $3m/2$ core edges, while the construction of Theorem \ref{thm:reg} has $3m$.

## Relation to earlier work

For even edge sizes, exact bisection is a zero-discrepancy coloring, a special case of the splitting problems studied by Bernstein et al. \cite{split}. On a nonregular instance, the cap may admit solutions even when bisection is impossible. In a triangle with one isolated vertex, the isolated vertex and any one triangle vertex form a feasible half-set, although no coloring bisects the triangle's three edges.

Barish and Shibuya \cite{barish} prove hardness for counting 2-factors in 4-regular bipartite graphs. The degree-two counting statement follows by taking vertex stars. For degree three, Scheffler \cite[Theorem 21]{scheffler} proves decision hardness for planar monotone 2-in-4 SAT with three appearances per variable. His formulation permits repeated variables within a clause, and the proof uses an auxiliary variable twice in a clause. Replacing two occurrences by a single member of a set changes the constraint. Our construction uses four distinct vertices per edge and at most one common vertex between edges. Its unique extensions control the count. We make no planarity claim.

Eggermont \cite[Theorem 4.4.5]{egg} converts exact-one constraints into symmetric exact-two constraints. We use a shared reference bit in two different incidence constructions. The worst-case counts studied here also differ from the satisfiability thresholds for random regular occupation problems studied by Panagiotou and Pasch \cite{occupation}.

At the graph endpoint, the cubic construction of Dyer et al. \cite[Appendix A]{dyer} multiplies the number of satisfying assignments by $2^{r_2}3^{r_3}$, where $r_j$ counts clauses with $j$ true literals in their prepared formula. These numbers are independent of the satisfying assignment. For $r$ clauses their graph has $6r$ vertices and independent-set upper bound $5r/2$. Adding $r$ disjoint copies of $K_{2,3}$ gives $11r$ vertices with target $5r/2+3r=11r/2$. Each copy has a unique independent set of size three. This already gives half-size hardness with a known factor. Our conflict edges enforce exact-one satisfaction and remove the multiplicity.

There is also a fixed-weight version of the center-string problem \cite{boucher}. For $|C|=m$, the Hamming distance from the indicator of its complement to the indicator of an edge is
\[
 d_{\rm H}(\one_{V\mathbin{\backslash}C},\one_B)=m-2h+2|C\cap B|.
\]
A cap of $h$ is therefore equivalent to a radius of $m$. The center has weight $m$, every input string has weight $2h$, and regularity fixes the column sums of the input matrix.

# Symmetry and the source problem

\begin{lemma}\label{lem:balance}
If $H$ is regular, every $C\in\calF(H)$ meets every edge in exactly $h$ vertices. Consequently $\calF(H)$ is closed under complementation. For any $H$, replacing every edge and the chosen set by their complements exchanges $h$ with $m-h$.
\end{lemma}

\begin{proof}
At degree $d$ we have $2md=2h|\calE|$. For any feasible $C$,
\[
 \sum_{B\in\calE}|C\cap B|=md=h|\calE|.
\]
Conversely, at positive degree, any set bisecting every edge has size $m$ by the same incidence count. For a feasible half-set each summand above is at most $h$, forcing equality throughout. For the second assertion, use
$|(V\mathbin{\backslash} C)\cap(V\mathbin{\backslash} B)|=m-2h+|C\cap B|$.
\end{proof}

At $h=1$, a nonempty regular graph admits a feasible set precisely when it is bipartite. Each component has shores of equal size since their degree sums agree and the degree is positive. With $b$ components the count is $2^b$ in the bipartite case and zero otherwise. For the empty family it is $\binom{2m}{m}$. Complementing the edges preserves regularity, so Lemma \ref{lem:balance} also resolves $h=m-1$.

\begin{proposition}
At $h=1$ or $h=m-1$, if deleting $r$ specified edges leaves a regular core, the count can be computed in $2^r$ times a polynomial in the input size. For fixed $r$ it is polynomial even if the edges are unspecified.
\end{proposition}

\begin{proof}
By Lemma \ref{lem:balance} we may work with graphs. Apply inclusion-exclusion to the events that both endpoints of an added edge are selected. For a subset $J$ of added edges let $U$ be the union of their endpoints. The corresponding term, before its sign $(-1)^{|J|}$, counts core solutions containing $U$.

For an edgeless core this term is $\binom{2m-|U|}{m}$, taken as zero if $|U|>m$. A nonbipartite core has no solutions. Otherwise, for a core of positive degree, every component must contribute one entire shore. If $U$ touches both shores of any component the term is zero. If it touches $a$ of the $b$ components without conflict, exactly $2^{b-a}$ choices remain. This evaluates each term in polynomial time. For fixed $r$ we can try all candidate deletion sets until we find a regular core and use that one decomposition.
\end{proof}

## A count-preserving source problem

Membership in $\np$ and $\cp$ follows by testing a membership vector. To count pairs on regular inputs require the vector to contain a fixed vertex. Exactly one of the two complementary sets contains it.

\begin{lemma}\label{lem:source}
Counting assignments satisfying a list of signed triples, each requiring exactly one true literal, is parsimoniously $\cp$-complete. Repetitions within and between triples are allowed, and every variable occurs.
\end{lemma}

\begin{proof}
Fix an input to a polynomial-time verifier. Unroll its bounded computation in polynomial time as a Boolean circuit whose free inputs are its fixed-length witness bits. Use AND gates and signed wires. Write $E(u,v,w)$ for $u+v+w=1$ on bits. To implement $z=x\wedge y$, impose
\[
 E(\neg x,z,a),\qquad E(\neg y,z,b),\qquad E(a,b,t)
\]
with fresh $a,b,t$. The first two give $a=x-z$ and $b=y-z$. The third requires $a+b\le1$. If either input is zero, nonnegativity forces $z=0$. When both inputs are one, $z=0$ would give $a+b=2$. Thus $z=x\wedge y$ and the unique completion has $t=1-a-b$. Applying this argument gate by gate preserves each witness exactly once. Require the output literal $u$ to be true with $E(\neg u,\neg u,u)$. Constants can be forced in the same fashion. For any unused witness bit $x$ add $E(x,\neg x,f)$ with a fresh $f$, forcing only $f=0$. Hence accepting witnesses and satisfying assignments correspond bijectively. Testing an assignment is polynomial.
\end{proof}

# Four-element edges and the degree threshold

## Degrees zero, one and two

An edgeless instance has $\binom{2m}{m}$ solutions. At degree one the edges partition the vertices, so there are $6^{|\calE|}$ ways to take two from each edge.

At degree two form a multigraph with one node for each hyperedge. Each original vertex gives an edge joining the two nodes corresponding to its incidences. This graph is loopless and 4-regular. Every component has an even number of edges, twice its number of nodes. Select alternate edges around an Euler circuit of each component. Each visit pairs a selected and an unselected edge, including at the starting node. This yields a spanning subgraph of degree two, called a *2-factor*.

Conversely every feasible selection is a 2-factor by Lemma \ref{lem:balance}. For hardness, start with a simple 4-regular bipartite graph and form the hypergraph of its vertex stars, with graph edges as vertices. Distinct stars share at most one edge, so the hypergraph is simple and linear. A 2-factor selects exactly half the graph edges. The translation thus preserves individual counts, and Barish and Shibuya's counting reduction \cite{barish} applies. A pair-count oracle recovers the same answer by multiplication by two. Every valid degree-two instance has a solution, so it cannot represent zero witnesses parsimoniously.

For completeness, parallel edges in the source can also be eliminated. Replace each link $uv$ by a fresh $K_{4,4}$ missing one edge $ab$, joining $u$ to $a$ and $b$ to $v$ with the bipartition respected. The two external links have equal selection bits by summing degrees on each shore. The two states have the same positive number of completions by complementation in the four incidences at each new vertex. Positivity follows by taking two disjoint perfect matchings avoiding $ab$. Thus each replacement contributes a fixed computable factor, and the resulting graph is simple.

## Enforcing equality with a unique extension

At degree three we replace each occurrence of a logical symbol by a separate vertex. We need to enforce agreement among the copies without introducing a choice of auxiliary values. The next lemma concerns exact bisections of its rows. We will apply it inside a regular core where all the caps are tight.

\begin{lemma}[Three-terminal equality]\label{lem:gadget}
There is a linear family of twelve four-sets on three terminals $p,q,r$ of degree one and fifteen private vertices of degree three. No row contains two terminals. A terminal assignment extends to an exact bisection of every row if and only if its bits agree, and then the extension is unique.
\end{lemma}

\begin{table}[ht]
\centering
\caption{Equality constraints. Each row contains the four vertices shown. The last two columns mark the two parity sums used in the proof.}
\label{tab:gadget}
\begin{tabular}{rcccccc}
\toprule
Row & \multicolumn{2}{c}{First pair} & \multicolumn{2}{c}{Second pair} & Sum I & Sum II\\
\midrule
1 & $a_2$ & $a_4$ & $p$ & $b_1$ & $\bullet$ & \\
2 & $a_1$ & $a_6$ & $b_3$ & $b_4$ & & $\bullet$\\
3 & $a_1$ & $a_7$ & $b_2$ & $b_7$ & $\bullet$ & \\
4 & $a_2$ & $a_3$ & $b_4$ & $b_5$ & & \\
5 & $a_2$ & $a_6$ & $b_2$ & $b_6$ & $\bullet$ & \\
6 & $a_3$ & $a_6$ & $b_1$ & $b_7$ & $\bullet$ & $\bullet$\\
7 & $a_0$ & $a_1$ & $b_5$ & $b_6$ & $\bullet$ & $\bullet$\\
8 & $a_0$ & $a_5$ & $q$ & $b_2$ & $\bullet$ & \\
9 & $a_3$ & $a_7$ & $r$ & $b_3$ & $\bullet$ & $\bullet$\\
10 & $a_5$ & $a_7$ & $b_1$ & $b_6$ & & $\bullet$\\
11 & $a_0$ & $a_4$ & $b_4$ & $b_7$ & & $\bullet$\\
12 & $a_4$ & $a_5$ & $b_3$ & $b_5$ & $\bullet$ & $\bullet$\\
\bottomrule
\end{tabular}
\end{table}

\begin{proof}
Use Table \ref{tab:gadget}, with private vertices $a_0,\ldots,a_7,b_1,\ldots,b_7$. Reading down the columns verifies the degrees. The six unordered pairs in each row give 72 distinct pairs, proving linearity.

Identify each vertex with its selection bit. The sum of all twelve equations is
\[
 p+q+r+3\left(\sum_{i=0}^7 a_i+\sum_{j=1}^7 b_j\right)=24.
\]
Thus $p+q+r$ is zero or three. By complementation it suffices to handle $p=q=r=0$. Add the marked rows in each of the last two columns modulo two. All bits of even multiplicity disappear, leaving
\[
 p+q+r+b_2\equiv0,\qquad r+b_3\equiv0\pmod 2.
\]
Hence $b_2=b_3=0$. Rows 8 and 9 force $a_0=a_5=a_3=a_7=1$. Row 10 gives $b_1=b_6=0$. Rows 3 and 6 yield $a_1=a_6=1-b_7$. Row 2 now gives $2a_1+b_4=2$, so $a_1=a_6=1$ and $b_4=b_7=0$. Row 7 forces $b_5=0$. Row 1 forces $a_2=a_4=1$. The assignment with all $a_i=1$ and all $b_j=0$ indeed bisects every row.
\end{proof}

## Why fifteen private vertices are necessary

\begin{proposition}\label{prop:min}
In any linear family of four-sets with three degree-one terminals and all private degrees three, enforcing equality with unique extensions under exact bisection requires at least fifteen private vertices and twelve rows.
\end{proposition}

\begin{proof}
Let $t$ be the number of private vertices and $s$ the number of rows. Counting incidences gives $3t+3=4s$. Below fifteen the only possible $(t,s)$ are $(3,3),(7,6),(11,9)$. Each private vertex lies in three pairs of rows and no pair may occur twice, so $3t\le\binom{s}{2}$. This excludes the first two possibilities.

For $(11,9)$ regard the row indices as nine points. Each private vertex gives a triple of points. The eleven triples cover 33 of the 36 pairs exactly once. Each point has even degree in the graph of uncovered pairs, since each incident triple accounts for two pairs. The three uncovered edges must therefore form a triangle. Add that triangle as a twelfth triple. Every pair now lies in exactly one triple, giving a Steiner triple system on nine points.

Each point lies in four triples. Fix a triple $T$. Nine other triples meet it, leaving two disjoint from it. For each point outside $T$, three of its four incident triples join it to the three points of $T$ separately. Thus exactly one of the two disjoint triples contains it. These two triples together with $T$ partition the nine points. Each triple belongs to exactly one such partition, so the twelve triples form four parallel classes of three triples each.

Three entire classes avoid the added triple. Choose any two of those classes and select the private vertices represented by their triples. Each point then occurs twice, so every row is bisected with all terminals zero. The three choices give distinct extensions, a contradiction.
\end{proof}

The bound concerns this interface of three degree-one terminals, cubic private vertices and linear exact-two constraints. It does not bound the size of an arbitrary reduction. The last case also illustrates why existence alone is insufficient. In the affine plane over the field of three elements, remove one of the twelve lines. Use the remaining lines as private vertices and place a terminal on each of the three deficient point rows. Summing the row equations forces agreement. The parallel classes above supply multiple extensions, which would multiply the count.

## A direct degree-three reduction

Take a list of $c\ge1$ signed exact-one triples on $v$ occurring variables from Lemma \ref{lem:source}. Give each variable two symbols $X_i,Y_i$ and introduce a common reference bit $R$. At first we use lists of occurrences, allowing repetitions. The logical row $(X_i,X_i,Y_i,Y_i)$ must have sum two, giving $Y_i=1-X_i$.

For each triple make a row consisting of the **opposites** of its three literals and $R$. The opposite of $x_i$ is $Y_i$ and that of $\neg x_i$ is $X_i$. If $u$ original literals are true, the row equation is
\[
                 3-u+R=2,\qquad u=1+R.
\]
For example, $(x_1,\neg x_2,x_3)$ gives $(Y_1,X_2,Y_3,R)$. At $R=0$ this requires exactly one true literal. At $R=1$ every solution is the global complement of one at $R=0$.

**Replacing occurrences.** Replicate each logical row six times and give every position of every replica a fresh vertex. The replicated rows are now disjoint four-sets even when the same symbol occurred twice in a row. For a symbol appearing $d$ times before replication, label the edges of a connected cubic graph on $4d$ nodes with its $6d$ occurrence vertices, bijectively. A cycle with the matching of opposite nodes suffices. At every node install a fresh copy of Lemma \ref{lem:gadget} with the three incident labels as terminals.

\begin{figure}[ht]
\centering
\begin{tikzpicture}[font=\small,thick]
\foreach \j/\x/\y in {1/0/0,2/3.8/0,3/1.9/3.3,4/1.9/1.1}{
  \coordinate (v\j) at (\x,\y);
}
\foreach \u/\v/\lab/\pos in {1/2/1/below,2/3/2/right,3/1/3/left,1/4/4/above,2/4/5/above,3/4/6/right}{
  \draw[ink] (v\u)--(v\v) node[midway,fill=white,inner sep=1.5pt,text=tealish] {$z_{\lab}$};
}
\foreach \j in {1,2,3,4}{
  \node[draw=ink,fill=ink!5,circle,inner sep=3pt] at (v\j) {$G_{\j}$};
}
\node[align=left,text width=6.4cm,anchor=west] at (4.5,1.55) {Occurrence $z_4$ belongs to one replicated row. It is also a terminal of $G_1$ and $G_4$, contributing one incidence in each. Its total degree is three.};
\end{tikzpicture}
\caption{The auxiliary graph for a symbol appearing once before replication. Each node represents a separate copy of the twelve rows in Table \ref{tab:gadget}. Each edge label represents a single hypergraph vertex shared by two copies.}
\label{fig:connector}
\end{figure}

**Degrees and intersections.** Each occurrence vertex belongs to its replicated row and appears once at each of two nodes, as in Figure \ref{fig:connector}. Private vertices have degree three. Rows within a copy meet in at most one vertex. Different copies have disjoint private vertices, and each local row contains at most one occurrence vertex. This proves linearity, including intersections with the replicated rows.

There are $24(v+c)$ occurrence vertices. Each is used at two nodes, with three terminals per node, giving $16(v+c)$ copies of the lemma. Consequently the numbers of vertices and edges are
\[
 N=(24+15\cdot16)(v+c)=264(v+c),\qquad
 |\calE|=(6+12\cdot16)(v+c)=198(v+c).
\]

The incidence graph of a local copy is connected. Flipping a component without terminals would contradict uniqueness. Flipping a component containing a proper nonempty subset of the terminals would contradict agreement. The auxiliary graph therefore connects all occurrences of each symbol. The common reference links all clauses, every variable occurs, and the rows for $X_i,Y_i$ link the two symbols of each variable. This proves connectivity of the whole instance.

**Witness counts.** Lemma \ref{lem:balance} forces every row of the regular core to be bisected. Conversely, summing exact row equations gives $3|C|=2|\calE|=3N/2$, so exact solutions have the required size. Agreement at each node forces a single bit per symbol. Every consistent logical assignment determines all private bits uniquely, and complementation commutes with this extension. Thus each satisfying assignment of the source gives exactly one complementary pair. These constructions take polynomial time.

**One additional edge.** Take any four of the $6c$ occurrences of $R$. No old row contains two such vertices. This new edge preserves linearity and raises exactly four degrees to four. Its intersection with a core solution has size $4R$, so the cap of two keeps precisely $R=0$. The equality argument applies to the unchanged regular core only. Requiring the new edge itself to be bisected would destroy every solution. This proves Theorem \ref{thm:cubic}.


# Regular constructions for prescribed edge sizes

The remaining proofs of Theorems \ref{thm:reg} and \ref{thm:near} use a common output size. Given $c\ge1$ signed triples, set $m=16c$ before evaluating $h(m)$. A fixed schedule has only a fixed finite exceptional range. Repeating an existing triple as needed takes us past that range without changing the variable set or assignment count. We can now choose the appropriate construction even for a schedule alternating between endpoints and interior values.

At an interior value we build a regular core, then add a row if an individual count is required. Unlike the preceding construction we have to fill rows to a prescribed size. The first block forces one choice from each pair, so adding a whole pair to a later row contributes a known amount. The other two blocks enforce agreement and the logical constraints.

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
On a block of length $n>k$ use all cyclic shifts of the offsets $\{0,1,\ldots,k-2,k\}$. Take a single block of length $m$ unless $k\equiv2\pmod4$. In that case take two diagonal blocks of lengths $m/2-1$ and $m/2+1$. Both lengths are odd. Since $m/2$ is divisible by eight, in this case $k\le m/2-2$, so both exceed $k$.

For a block of length $n$ the Fourier eigenvalues are the evaluations of
\[
                 f(z)=1+z+\cdots+z^{k-2}+z^k
\]
at the $n$th roots of unity. At $k=2$ the polynomial is $1+z^2$, whose roots have order four and therefore do not occur on odd blocks. For $k>2$ use
\[
             (1-z)f(z)=1-z^{k-1}+z^k(1-z).
\] Since $f(1)=k$, suppose $z\ne1$ and $f(z)=0$. Then $|1-z^{k-1}|=|1-z|$. Two points on the unit circle equidistant from $1$ are equal or complex conjugates, so $z^{k-1}$ equals $z^{-1}$ or $z$.

If $z^k=1$, the polynomial evaluates to $1-z^{-1}\ne0$. If $z^{k-2}=1$, it evaluates to $1+z^2$. Vanishing would require order four and $k\equiv2\pmod4$. The odd block lengths exclude order four in precisely this case.
\end{proof}

For each row of the matrix $M$ in Lemma \ref{lem:matrix}, put the indicated whole pairs into one edge. The block is $k$-regular, so Lemma \ref{lem:balance} applied to this block forces equality in every row. For $w_i=|C\cap P_i|$ we have $Mw=k\one$. Since $M\one=k\one$ and $M$ is nonsingular, $w=\one$. Conversely every choice of one vertex per pair satisfies the block.

## Distributing whole pairs

We fill rows without changing the relative degrees of the pairs.

\begin{lemma}\label{lem:fill}
Suppose $m$ lists each name $s$ distinct pairs and every pair occurs on exactly $s$ lists. For any $0\le r\le m-s$ one can assign to each list $r$ further distinct pairs absent from it, using each pair exactly $r$ times in total.
\end{lemma}

\begin{proof}
Join each list to each absent pair in a bipartite graph. Both sides have size $m$ and every degree is $m-s$. If this degree is positive, counting edges from any subset of lists gives Hall's condition \cite{hall}. Removing a perfect matching reduces every degree by one. Repeat $r$ times, using a polynomial-time augmenting-path algorithm at each step. No list receives a pair twice. Each assigned whole pair raises the degree of both its vertices by one, regardless of which vertex is selected.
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

For $h>m/2$, before adding any extra edge, replace each edge by its complement. The new edge size is $2h$ and the new degree is $3m-3k=3h$. The feasible sets themselves are unchanged. Indeed, in the regular core a feasible set intersects each original edge in exactly $k$ vertices, hence its complementary edge in exactly $m-k=h$. The reverse follows in the same way. Here we complement only the edges. Without the tightness supplied by regularity this operation would turn an upper bound into a lower bound. Lemma \ref{lem:balance} complements both the set and the edges when applied to a general instance.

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

\clearpage

# Degree spread one at the graph endpoints

For $h=1$ keep $m=16c$. Allocate four vertex pairs per literal occurrence. For each variable order its occurrences arbitrarily, keeping the four copies of each occurrence consecutive in the order $1,2,3,4$. Join its pairs in an even cycle using the pair edges $T_iF_i$ and the edges $T_iF_j$ for consecutive pairs $i,j$ in cyclic order. An independent set attaining half the cycle length must alternate, since each selected vertex needs a following gap. The two maximum independent sets of this cycle are its two shores, representing the two values of the variable.

To the 24 cycle vertices per triple add a triangle $a_0,a_1,a_2$ and a separate complete bipartite graph $K_{2,3}$, giving $32c=2m$ vertices. For position $i$ and copy $j\in\{1,2,3,4\}$ let $S_{ij}$ and $U_{ij}$ denote the vertices satisfying and falsifying its signed literal. Add the following six edges per triple, with position indices taken modulo three.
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
\caption{Graph construction for one triple. The triangle tests whether some literal is true. The three lower edges forbid pairs of true literals. The labeled $U$ and $S$ vertices belong to variable cycles, omitted here. }
\label{fig:endpoint}
\end{figure}

Even for repeated variables, cycle edges between occurrences join copy 4 to copy 1. Each conflict edge $S_{i2}S_{i+1,3}$ joins copies 2 and 3 of different occurrences, so it is new. These three conflict edges have disjoint endpoints and test the three unordered pairs of positions.

Before adding the six edges, the variable cycles contribute at most $12c$ vertices to an independent set, the triangles at most $c$, and the bipartite components at most $3c$. An independent set of size $16c$ must attain every bound. Thus the variable choices specify an assignment. A triangle vertex is available exactly when its literal is true, so at least one literal per triple must be true. The three edges between satisfying vertices forbid all three pairs of true literals. Consequently exactly one triangle vertex is available. The larger shore of each $K_{2,3}$ is also forced. Conversely a satisfying assignment gives a unique independent set of size $m$ by these choices.

Every cycle vertex is incident to at most one extra edge. Each triangle vertex has degree three, and both degrees two and three occur in $K_{2,3}$. The cycles, triangles, bipartite graphs and six added edges per triple give $24c+3c+6c+6c=39c<3m$ edges.
For $h=m-1$ complement both the edges and the chosen set. Each degree $d$ becomes $39c-d$, giving $39c-3$ and $39c-2$. Lemma \ref{lem:balance} preserves the count, completing Theorem \ref{thm:near}.

\clearpage

# An application to screening by calibrated rankings

Consider a collection of $N$ labelled panels. In molecular screening, a panel might consist of compounds ranked by a predictor, with a protected set of five leaders determined by experimental measurements. We ask how often a list built from historical panels would omit at least one protected item. This is a retrospective question about a fixed table. It requires neither a sampling model nor a claim about the performance of any predictor on future panels.

In panel $i$, order the items so that the rational entry scores $s_{ir}(j)$ are nondecreasing in position $j$ for every rule $r$. The rules share this order within the panel. Let $P_i$ be the nonempty set of protected positions and put
\[
 A_{ir}=\max_{j\in P_i}s_{ir}(j).
\]
The experimental leaders need not form a prefix of the predicted order. Take $1\le m<N$, $0\le h<m$ and a nonempty family of rules. Choose a test index $i$ and an unordered set $C$ of $m$ other panel indices. Rule $r$ retains items with scores at most the $(h+1)$st largest of the $A_{\ell r}$ for $\ell\in C$, counting ties with multiplicity. Take the union of all retained lists. Write $L$ for the number of choices $(i,C)$ missing at least one protected position. Under uniform sampling of these choices the exact failure fraction is $L/[N\binom{N-1}{m}]$.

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
The weak inequality defining $B_{ir}$ matters even for binary scores. With $h=2$ and a protected score of one, two calibration ones leave the third-largest score at zero. A third one raises the cutoff to one and retains the protected item.

\begin{corollary}\label{cor:screen}
At $h=0$, $L$ is computable in polynomial time. For every schedule in Theorem \ref{thm:near}, computing $L$ is parsimoniously $\cp$-complete even with $2m+1$ panels, six positions, binary scores and at most $3m+1$ rules. Each rule always retains at least five items. Each panel has the same five protected positions.
\end{corollary}

\begin{proof}
At the maximum cutoff, let $d_i$ count the other panels with $A_{\ell r}<A_{ir}$ simultaneously for all rules. Then $L=\sum_i\binom{d_i}{m}$. This strict dominance statistic is related to counting subsets with a common maximizing observation in the study of concurrent extremes \cite[preprint, Eq.~(31)]{dombry}.

For the other cutoffs use the instances of Theorem \ref{thm:near}. Take one focal panel and one ordinary panel per vertex. Protect positions $1,2,3,4,6$. For each edge $B$ create one rule. Scores in positions one through five are zero everywhere. Position six has score one at the focal panel and on the ordinary panels in $B$, and zero elsewhere.

When the focal panel is tested its sets $B_{ir}$ are the edges themselves. Every ordinary panel is omitted by some edge. Indeed the largest degree is strictly less than the edge count in each construction, including the complemented graph where every original vertex has positive degree. The rule for an omitting edge always retains all six positions of that ordinary panel. Thus only focal tests contribute and $L=|\calF(H)|$. Testing a labelled index and a calibration membership vector proves membership in $\cp$.
\end{proof}

For example, apply this construction to the single triple $(x,y,z)$ at $h=2$ after adding the reference edge. There are 33 panels and 49 rules. Exactly three calibration subsets fail on the focal test, and none fail on the other 32 tests. The degree claim concerns how many rules give an ordinary panel score one at position six. The focal panel has that score under every rule.

## An exact algorithm for few rules

The hardness proof allows the number $q$ of rules to grow. For fixed $q$, one approach groups the other panels by their membership vectors in the sets $B_{ir}$. Each of at most $2^q$ classes contributes some number $a$ of its $n$ panels, weighted by $\binom{n}{a}$. Enumerating the class counts takes up to $(m+1)^{2^q}$ trials per test index. Tracking only the totals needed by the rules gives a smaller state space.

\begin{proposition}
Given the historical scores, the exact failure count can be computed in $O(N^2q(m+1)(h+1)^q)$ arithmetic operations using $O((m+1)(h+1)^q)$ auxiliary count cells for $q\ge1$.
\end{proposition}

\begin{proof}
For a fixed test panel $i$, process the other panels once in any order. Keep a count $D(s,w)$ of subsets of processed indices having size $s$ and vector of intersection sizes $w=(|C\cap B_{ir}|)_{r=1}^q$. Start with $D(0,0)=1$ and zero elsewhere. When index $\ell$ arrives, form its membership vector $v=(\one_{\ell\in B_{ir}})_{r=1}^q$. Use the recurrence
\[
 D_{\rm new}(s,w)=D(s,w)+D(s-1,w-v),
 \qquad 0\le s\le m,\quad w\in\{0,\ldots,h\}^q,
\]
with out-of-range entries zero. The terms count subsets omitting and containing $\ell$. All increments are nonnegative, so a discarded state can never become admissible. Sum $D(m,w)$ over the final states and then over $i$. Two consecutive layers suffice. Each state costs at most $O(q)$ operations per index and all counts have $O(N)$ bits.
\end{proof}

The algorithm is polynomial for each fixed $q$, with an exponent depending on $q$. The same recurrence counts hypergraph solutions with one coordinate per edge. In a positive regular instance of degree $d$ there are $md/h$ edges. Hence bounded degree and $h$ at least a fixed positive fraction of $m$ also yield polynomial-time counting.

These results concern exact retrospective enumeration. They give no lower bound for estimating the failure fraction to a specified additive accuracy. Predicting performance on a new panel would also require assumptions relating that panel to the historical data.

# Computational checks

The proofs do not rely on computation. The supplement distinguishes tests of local equations from enumeration of complete instances.

**Four-element edges.** Exhausting all $2^{18}$ bit strings for Table \ref{tab:gadget} gave exactly the two extensions in Lemma \ref{lem:gadget}. A separate check reads the table from the manuscript and verifies both parity sums and all 72 vertex pairs. The logical translation was checked on 266,304 ordered formulas of one to three signed triples over two named variables. We checked degrees, linearity and the additional edge on 100 seeded constructions. On seven complete cores with 528 to 1,584 vertices, the solver enumerated all exact bisections without supplied copy constraints. Filtering these solutions by the extra cap gave the predicted assignments. The solver used the regularity identity, so this check does not independently test that identity.

**Variable edge sizes.** Modular elimination verified 76 incidence matrices. We ran 304 structure and witness checks and enumerated all inequality solutions on 120 instances using a shared generator. An independent implementation checked 52 cores and their augmented versions at $m=16$ by matching subset sums from two halves of the vertex set.

**Endpoints and screening.** We checked 182 labelled regular graphs through order six. Inclusion-exclusion agreed with enumeration at both endpoints on 6,240 cores with up to two additions, counting each choice separately. Direct order statistics confirmed 1,440 synthetic screening counts including ties.

# Conclusion

For four-element groups, the difficulty of counting appears one degree before the difficulty of finding a solution. At degree two, every instance has a feasible selection, yet counting is $\cp$-complete under counting reductions. At degree three, even deciding existence is $\np$-complete on connected linear hypergraphs. The difference between a feasible encoding and a count-preserving one is crucial here. The equality gadget gives each consistent choice a unique extension, and the lower bound shows why a smaller gadget with the same degree and intersection constraints cannot do so.

Regularity also explains the role of complementary pairs. Every solution of a regular instance comes with its complement. For every prescribed interior edge size in Theorem \ref{thm:reg}, one additional edge can select exactly one member of each pair in our construction. At the graph endpoints, counting remains polynomial after any fixed number of edge additions.

For screening, the practical distinction is how much information must be tracked as calibration panels are chosen. When the rules share an ordering, a shortlist misses a protected compound precisely when it misses the last protected compound in that order. The dynamic program therefore needs only the sample size and one count per rule. The number of states grows exponentially with the number of rules for a fixed positive cutoff index. A useful direction for further work is to exploit overlap among the sets of panels that meet or exceed each rule’s threshold to reduce the number of states needed for exact counting.

**Availability.** An earlier version and its programs are archived at [Zenodo](https://doi.org/10.5281/zenodo.25140347) and linked from the [project repository](https://github.com/Mind37/half-size-sets). The earlier code carries the MIT License. The expanded checks described here accompany this revision.

## Acknowledgment {.unnumbered}

OpenAI's ChatGPT and Codex assisted with developing the arguments, searching the literature, writing and testing the programs, and drafting the manuscript.

```{=latex}
\clearpage
\begingroup
\small
\begin{thebibliography}{99}
\setlength{\itemsep}{3pt}
\bibitem{barish} R. D. Barish and T. Shibuya.
\href{https://doi.org/10.1007/978-3-032-00281-5_7}{Counting 2-factors of 4-regular bipartite graphs is $\#\mathrm{P}$-complete}.
In J. Akiyama, H. Ito and T. Sakai (eds.), \emph{Discrete and Computational Geometry, Graphs, and Games}, Lecture Notes in Computer Science \textbf{14364} (2025), 94--103.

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

\bibitem{occupation} K. Panagiotou and M. Pasch.
\href{https://doi.org/10.4230/LIPIcs.ICALP.2019.90}{Satisfiability thresholds for regular occupation problems}.
\emph{46th International Colloquium on Automata, Languages, and Programming}, LIPIcs \textbf{132} (2019), article 90.

\bibitem{scheffler} R. Scheffler.
\href{https://doi.org/10.1016/j.dam.2022.06.009}{The distance orientation problem}.
\emph{Discrete Appl. Math.} \textbf{323} (2022), 324--342.

\bibitem{valiant} L. G. Valiant.
\href{https://doi.org/10.1137/0208032}{The complexity of enumeration and reliability problems}.
\emph{SIAM J. Comput.} \textbf{8} (1979), 410--421.
\end{thebibliography}
\endgroup
```
