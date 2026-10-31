<!-- page 1 -->

# Parallel Recognition of Series-Parallel Graphs 

David Eppstein 

Department of Information and Computer Science University of California, Irvine, CA 92717 

### October 4, 1990 

#### **Abstract** 

Recently, He and Yesha gave an algorithm for recognizing directed series parallel graphs, in time _O_ (log<sup>2</sup> _n_ ) with linearly many EREW processors. We give a new algorithm for this problem, based on a structural characterization of series parallel graphs in terms of their ear decompositions. Our algorithm can recognize undirected as well as directed series parallel graphs. It can be implemented in the CRCW model of parallel computation to take time _O_ (log _n_ ). In the EREW model the time is _O_ (log<sup>2</sup> _n_ ) but the number of processors required improves the bounds of the previous algorithm. 

## **1 Introduction** 

A directed graph _G_ is _two-terminal series parallel_ , with terminals _s_ and _t_ , if it can be produced by a sequence of the following operations: 

1. Create a new graph, consisting of a single edge directed from _s_ to _t_ . 

2. Given two two-terminal series parallel graphs _X_ and _Y_ , with terminals _sX_ , _tX_ , _sY_ , and _tY_ , form a new graph _G_ = _P_ ( _X, Y_ ) by identifying _s_ = _sX_ = _sY_ and _t_ = _tX_ = _tY_ . This is known as the _parallel composition_ of _X_ and _Y_ . 

3. Given two two-terminal series parallel graphs _X_ and _Y_ , with terminals _sX_ , _tX_ , _sY_ , and _tY_ , form a new graph _G_ = _S_ ( _X, Y_ ) by identifying _s_ = _sX_ , _tX_ = _sY_ , and _t_ = _tY_ . This is known as the _series composition_ of _X_ and _Y_ . 

1

<!-- page 2 -->

An undirected graph is two terminal series parallel with terminals _s_ and _t_ if for some orientation of its edges it forms a directed two terminal series parallel graph with those terminals. A directed or undirected graph is _series parallel_ if for some two vertices _s_ and _t_ it is two terminal series parallel with those terminals. 

Recognition of series parallel graphs is one of the classical problems in the design of algorithms, and it is well known that this can be performed in linear time [14]. Further, given a decomposition of a series parallel graph according to the above operations, one can perform many other computations on the graph in linear time; these computations include problems such as maximum matchings, maximum independent sets, minimum dominating sets, and other problems including many that for general graphs are NP-complete [3, 9, 12]. Such a decomposition can be constructed in linear time. 

Recently, a parallel algorithm was given by He and Yesha for recognizing directed series parallel graphs and providing a decomposition into the series parallel composition operations [7]. This algorithm takes time _O_ (log<sup>2</sup> _n_ ), and uses _O_ ( _n_ + _m_ ) shared-memory parallel processors. Two processors never attempt to access the same memory cell at the same time; this model of parallel computation is known as EREW (for Exclusive Read Exclusive Write). 

In this paper we present a new algorithm for both directed and undirected series parallel graph recognition and decomposition, which takes time _O_ (log _n_ ) with _C_ ( _m, n_ ) processors; here _C_ ( _m, n_ ) is the number of processors required to compute connected components of a graph in logarithmic time. The best bound known for this is _C_ ( _m, n_ ) = _O_ ( _mα_ ( _m, n_ ) _/_ log _n_ ) [5]. We use the stronger concurrent read concurrent write (CRCW) model of parallelism; however any CRCW algorithm can be executed on an EREW machine with a logarithmic loss of time and efficiency. In our case this results in time bounds of _O_ (log<sup>2</sup> _n_ ), matching the previous result; however the number of processors we require, _C_ ( _n, m_ ), is an improvement over the previous _O_ ( _m_ + _n_ ). 

Our algorithm is based on the concept of an _open ear decomposition_ of a graph. In the next section we define this concept, and show that undirected two terminal series parallel graphs may be characterized by a _nesting_ property of their ear decompositions. Next we show how to reduce the problem of directed series parallel graph recognition and the cases in which terminals have not been specified to the undirected two terminal case. In the following section we describe how to test the nesting property in parallel, and in 

2

<!-- page 3 -->

the final section we describe how to combine all these steps to give a series parallel graph recognition algorithm. 

## **2 Nested Ear Decompositions** 

An _ear decomposition_ of an undirected graph _G_ is defined to be a partition of the edges of _G_ into a sequence of _ears E_ 1 _, E_ 2 _, . . . En_ . Each ear is a path in the graph with the following properties: 

1. If two vertices in the path are the same, they must be the two endpoints of the path. 

2. The two endpoints of each ear _Ei_ , _i >_ 1, appear in previous ears _Ej_ and _Ej_<sup>_′_,with</sup><sup>_j< i_and</sup><sup>_j′< i_.</sup> 

3. No interior point of _Ei_ is in _Ej_ for any _j < i_ . 

Typically there are further restrictions on the first ear _E_ 1; for instance _E_ 1 may be required to be a single vertex or edge. 

An _open ear decomposition_ is one in which even the two endpoints of each ear must be distinct; i.e., each path must be simple. We say that an ear decomposition or open ear decomposition _starts from_ a certain path _P_ if _E_ 1 = _P_ . 

Ear decompositions have a number of uses, in particular in computing the connectivity of a graph. For instance, the following theorem is well known. 

**Lemma 1** _(Whitney [15]) An undirected graph is biconnected (2-vertexconnected) if and only if it has an open ear decomposition starting from a single edge. 2_ 

Given a graph _G_ and an open ear decomposition _ED_ = _{E_ 1 _, E_ 2 _, . . . Ek}_ of _G_ , we define function _eED_ ( _v_ ) to be _Ei_ if _v_ appears as an interior vertex in ear _Ei_ . If _v_ is an endpoint of the initial ear _E_ 1, then let _eED_ ( _v_ ) = _E_ 1 for completeness. By property 3 of the ear decomposition, _eED_ ( _v_ ) is well defined. 

Given a graph _G_ and an open ear decomposition _ED_ = _{E_ 1 _, E_ 2 _, . . . Ek}_ of _G_ , we say that _Ei_ is _nested_ in _Ej_ if _j < i_ and the endpoints of _Ei_ both appear in _Ej_ . For such _i_ and _j_ , let the _nest interval_ of _Ei_ in _Ej_ be the path in _Ej_ between the two endpoints of _Ei_ . 

We say that _ED_ is _nested_ if the following conditions hold: 

3

<!-- page 4 -->

1. For each _i >_ 1 there is some _j < i_ such that _Ei_ is nested in _Ej_ . 

2. If two ears _Ei_ and _Ei′_ are both nested in the same ear _Ej_ , then either the nest interval of _Ei_ contains that of _Ei′_ , or vice versa, or the two nest intervals are disjoint; i.e., no two nest intervals in each ear _Ej_ cross each other. 

Khuller [8] proposed a class of _tree_ ear decompositions, which corresponds to only the first condition above. The class of nested ear decompositions is much more restrictive, and in fact we shall see that it is equivalent to the series parallel property. 

**Lemma 2** _If ED is nested, the nest intervals in any given ear Ei form a tree, in which I is a child of J if I is a maximal subinterval of J, and I is an adjacent sibling to J if they share a parent and there is no interval between them._ 

**Proof:** Obvious from the definition of a nested decomposition. _2_ 

**Lemma 3** _If ear decomposition ED is nested, then for each ear Ei, with i >_ 1 _and endpoints x and y, Ei is nested in the greater of the two ears eED_ ( _x_ ) _and eED_ ( _y_ ) _._ 

**Proof:** By induction on _i_ . We assume that the lemma holds for all _i_<sup>_′_</sup> _< i_ . Then by the definition of nesting there must be some _j_ with _Ei_ nested in _Ej_ . If _j_ = _eED_ ( _x_ ) or _j_ = _eED_ ( _y_ ), we are done, because since _j_ contains both endpoints it must, by the second property in the definition of ear decompositions, be the greater of _eED_ ( _x_ ) and _eED_ ( _y_ ). Otherwise, _x_ and _y_ must also be the endpoints of _j_ ; but then the lemma follows from the induction hypothesis. _2_ 

Thus we can extend function _eED_ from vertices to ears: if _Ei_ has endpoints _x_ and _y_ , define _eED_ ( _Ei_ ) to be the the greater of the two ears _eED_ ( _x_ ) and _eED_ ( _y_ ); then lemma 3 implies that _Ei_ is nested in _eED_ ( _Ei_ ). 

We say that _Ei_ is _properly nested_ in _Ej_ if _Ej_ = _eED_ ( _Ei_ ), and that _Ei_ is _contained_ in _Ej_ when there is a sequence of ears _Ei, Ek, . . . Ej_ such that each ear is properly nested in the next; that is, containment is the transitive closure of the proper nesting relation. The following lemma demonstrates that only proper nesting need be considered in testing whether an ear decomposition is nested. 

4

<!-- page 5 -->

**Lemma 4** _Let graph G have an open ear decomposition ED, such that:_ 

_1. ED starts from a single edge._ 

_2. For each i >_ 1 _there is some j < i such that Ei is nested in Ej._ 

_3. If two ears Ei and Ei′ are both properly nested in the same ear Ej, either the nest interval of Ei contains that of Ei′, or vice versa, or the two nest intervals are disjoint._ 

_Then ED is nested._ 

**Proof:** If _Ei_ is nested, but not properly nested, in _Ej_ , then the nest interval of _Ei_ is all of _Ej_ , which clearly cannot cross any other nest interval in _Ej_ . _2_ Conversely, any nested ear decomposition clearly satisfies conditions 2 and 3. This shows that verification of nestedness for ear decompositions starting from a single edge can be performed as two simple steps. First, we check property 2 above, that every ear is nested in some other ear. Next, we check property 3, by collecting the set of ears properly nested in each ear, and checking that there is no pair that cross. 

**Lemma 5** _Let ED be a nested ear decomposition, and let Ei be an ear with endpoints x and y. Then x and y separate the subgraph induced by the set of ears contained in ear Ei from the rest of the graph._ 

**Proof:** Let _Ej_ be an ear that touches an ear _Ek_ which is contained in _Ei_ . Clearly it must do so only at its endpoints, and therefore it is nested in _Ek_ . If it is properly nested in _Ek_ , it is contained in _Ei_ , and cannot furnish a counterexample to the lemma. 

Otherwise, let _Ej_ have the same endpoints as _Ek_ . If _k̸_ = _i_ , _Ej_ is again contained in _Ei_ , because it is properly nested in the same ear as _Ek_ . Otherwise, _Ej_ touches the collection of contained ears only at vertices _x_ and _y_ , and is therefore separated from them by those two vertices. _2_ 

**Lemma 6** _If undirected graph G has a nested open ear decomposition starting from a path from s to t, then G is two terminal series parallel with terminals s and t._ 

5

<!-- page 6 -->

**Proof:** If _G_ has only a single edge, then clearly it is series parallel. Otherwise there are two cases. 

In the first case, there is some ear _Ej_ , _j >_ 1, having the same endpoints _s_ and _t_ as _E_ 1. Then let _Y_ be the graph induced by _Ej_ and the ears contained in it, and let _X_ be the graph induced by the remaining edges. By lemma 5, _X_ and _Y_ are connected only at _s_ and _t_ . The ears in _Y_ form a nested ear decomposition starting with the path _Ej_ , and the remaining ears in _X_ form a nested ear decomposition starting from path _E_ 1. By induction, _X_ and _Y_ are series parallel, and _G_ = _P_ ( _X, Y_ ). 

In the second case, no such ear exists. Let _Ej_ be an ear properly nested in _E_ 1, such that the nest interval of _Ej_ is not contained in any other nest interval. Then _Ej_ has an endpoint _x_ which is neither _s_ nor _t_ , since otherwise _Ej_ would satisfy the conditions of the first case. Let _X_ be the subpath of _E_ 1 from _s_ to _x_ , together with all ears _Ei_ contained in this subpath. Similarly let _Y_ be the subpath of _E_ 1 from _x_ to _t_ , together with all ears _Ei_ contained in this subpath. By the nesting property and the maximality of _Ej_ no ear nested in _E_ 1 crosses _Ej_ ; thus all ears properly nested in _E_ 1 are part of either _X_ or _Y_ . By induction we see that each ear _Ei_ is part of one of the subgraphs, and no ear connects the two subgraphs, for each ear _Ei_ must be nested in some previous ear, which in turn cannot connect the subgraphs. Further, _X_ and _Y_ have nested open ear decompositions starting from their respective subpaths of _E_ 1. Thus _G_ = _S_ ( _X, Y_ ). _2_ 

**Lemma 7** _If ED_ = _{E_ 1 _, E_ 2 _, . . . Ek} is an open ear decomposition of a two terminal series parallel graph G with terminals s and t, and with E_ 1 _a path from s to t, then ED is nested._ 

**Proof:** The proof is by induction on the number of series parallel composition operations making up _G_ . If _G_ consists of the single edge ( _s, t_ ), then _ED_ must consist of a single ear _E_ 1 = _{_ ( _s, t_ ) _}_ , which is clearly nested. 

The next case is that _G_ = _P_ ( _X, Y_ ) for some _X_ and _Y_ . _X_ and _Y_ are connected only through _s_ and _t_ , so _E_ 1 must be contained entirely within one or the other component. Further, each successive ear must again be contained in one or the other component, or else _s_ or _t_ would be an interior vertex of the ear, contradicting the properties of an ear decomposition. Assume without loss of generality that _E_ 1 is contained in _X_ . The ears in _X_ form an open ear decomposition, and so by induction on the size of _G_ they are nested. Now let _Ej_ be the first ear with an edge in _Y_ . Then the endpoints of _Ej_ must be _s_ and _t_ , because those are the only vertices of _Y_ that appear 

6

<!-- page 7 -->

in previous ears. Thus the ears in _Y_ again form an open ear decomposition starting from _Ej_ , and again they are nested. No ear _Ei_ from _X_ can cross an ear _Ei_<sup>_′_in</sup><sup>_Y_,becauseiftheyarebothnestedinthesameear,thentheir</sup> endpoints must be _s_ and _t_ and so their nest intervals must both be equal to the entire ear in which they are nested. Thus the entire ear decomposition is nested. 

Finally, assume _G_ = _S_ ( _X, Y_ ), with _X_ and _Y_ meeting at vertex _x_ . Then _x_ disconnects _G_ into two components, so _E_ 1 must go through _x_ and no other ear can contain edges in both _X_ and _Y_ . The path in _E_ 1 from _s_ to _x_ together with the remaining ears in _X_ forms an ear decomposition of _X_ , which is therefore nested, and the path in _E_ 1 from _x_ to _t_ together with the remaining ears in _Y_ again forms a nested ear decomposition. No ear in _X_ can cross one in _Y_ , because if they are nested in any ear it must be ear _E_ 1, and their nest intervals are contained in the disjoint subpaths from _s_ to _x_ and from _x_ to _t_ . Thus again the entire ear decomposition is nested. _2_ 

Let us summarize the results of this section: 

**Theorem 1** _Any undirected two terminal series parallel graph has a nested ear decomposition starting with a path between the terminals, and any undirected graph with a nested ear decomposition is two terminal series parallel with its terminals being the endpoints of the first ear. 2_ 

## **3 Terminal Selection** 

Before we can use theorem 1 in an algorithm for recognizing series parallel graphs, we must first relate them to lemma 1 so that we can be sure of finding an open ear decomposition. Also, since our input graph will not have its terminals specified, we must show how to select a pair of vertices _s_ and _t_ such that, if _G_ is series parallel, it is series parallel with those terminals. 

Recall the well known fact that the set of _biconnected components_ of a graph (maximal subgraphs that remain connected after the deletion of any vertex) forms a tree, having as its nodes the biconnected components and separating vertices of the graph, and with two nodes connected by an edge in the following two cases: 

1. One node is a separating vertex, and the other is a biconnected component containing that vertex. 

7

<!-- page 8 -->

2. Both nodes are separating vertices connected by a single edge in the graph. 

We now show some standard properties of series parallel graphs (e.g. see [6]). 

**Lemma 8** _If G is two terminal series parallel, with terminals s and t, then the tree of biconnected components of G must be a path, such that s and t are contained only in the components at the ends of the path (i.e. they can not be separating vertices)._ 

**Proof:** We show inductively that all the following facts hold: 

1. The tree of biconnected components of _G_ must be a path, with _s_ and _t_ properly contained in the components at the ends of the path. 

2. If _G_ is formed by a parallel composition operation, it is biconnected. 

3. If _v_ is a vertex of _G_ , there exist vertex disjoint paths in _G_ from _s_ to _v_ , and from _v_ to _t_ . 

4. If _v_ and _w_ are vertices of _G_ in different biconnected components then there exist vertex disjoint paths _P_ 1, _P_ 2, and _P_ 3 connecting _v_ to _w_ and the two vertices with the two terminals, either _v_ to _s_ and _w_ to _t_ , or _v_ to _t_ and _w_ to _s_ . 

The lemma clearly holds for a single edge. 

Let _G_ = _S_ ( _X, Y_ ) meeting at point _x_ . Then the biconnected components of _G_ are those of _X_ and _Y_ , connected by a pair of edges corresponding to the cutpoint at _x_ . Thus if the trees of components of _X_ and _Y_ are each paths, then the tree of _G_ is also a path, and fact (1) holds. Fact (2) holds vacuously. To prove fact (3), without loss of generality assume that _v_ is in _X_ . Then there are vertex-disjoint paths from _v_ to _s_ , and _v_ to _x_ . Compose the latter path with any path from _x_ to _t_ to form a path from _v_ to _t_ that is disjoint from that from _v_ to _s_ . Finally we must prove fact (4). If both _v_ and _w_ are in the same subgraph, without loss of generality _X_ , the paths of fact (4) exist simply by using the induction hypothesis of fact (4), and extending the path to vertex _x_ by composing it with with any path from _x_ to _t_ in _Y_ . Otherwise, assume without loss of generality that _v_ is in _X_ and _w_ is in _Y_ . By the induction hypothesis of fact (3), there are disjoint paths in _X_ from _s_ to _v_ , and from _v_ to _x_ . Similarly there are disjoint paths in _Y_ from _x_ to 

8

<!-- page 9 -->

_w_ , and from _w_ to _t_ . Now simply compose the paths from _v_ through _x_ to _w_ , forming together with the remaining two paths the three disjoint paths required by fact (4). So the lemma holds for series composition. 

Finally let _G_ = _P_ ( _X, Y_ ). Fact (1) is implied by fact (2), because the tree of biconnected components of a biconnected graph is trivially a path. To show that _G_ is biconnected we need to find two vertex-disjoint paths between any two vertices _v_ and _w_ . If _v_ and _w_ are respectively in _X_ and _Y_ , use the induction hypothesis of fact (3) to find disjoint paths from _v_ to _s_ and _v_ to _t_ in _X_ , and from _w_ to _s_ and _w_ to _t_ in _Y_ . Compose the path from _v_ to _s_ with that from _w_ to _s_ in _Y_ to form one path from _v_ to _w_ ; and similarly compose the paths through _t_ to form another path; these two paths must be vertex-disjoint. Otherwise, assume both _v_ and _w_ are in _X_ , and use the induction hypothesis of fact (4) to find three disjoint paths, all in _X_ , without loss of generality from _s_ to _v_ , _v_ to _w_ , and _w_ to _t_ . Then compose the paths from _s_ to _v_ and _w_ to _t_ with any path in _Y_ from _s_ to _t_ , to produce a second disjoint path from _v_ to _w_ . Thus again the two vertices are connected by disjoint paths, and so the graph must be biconnected. To prove fact (3), without loss of generality for _v_ in _X_ , simply use the induction hypothesis of fact (3) for _X_ . Fact (4) follows trivially from the biconnectedness of the graph. Thus all four facts hold for parallel as well as series composition, and so for all series parallel graphs. _2_ 

**Lemma 9** _If G is a biconnected series parallel graph, and_ ( _s, t_ ) _is any edge in G, then G is two terminal series parallel with s and t as terminals._ 

**Proof:** If _G_ is a single edge, the lemma clearly holds. Otherwise, let _G_ be series parallel with terminals _v_ and _w_ . Since _G_ is biconnected it must be _P_ ( _X, Y_ ) for some _X_ and _Y_ . Assume without loss of generality that ( _s, t_ ) is in _X_ . We prove the theorem by induction on the size of _X_ . If _X_ is a single edge, then again we are done. If _X_ = _S_ ( _A, B_ ), assume without loss of generality that ( _s, t_ ) is in _A_ . Then _G_ = _P_ ( _A, S_ ( _B, Y_ )), and _A_ is smaller than _X_ , so by induction the lemma holds. If _X_ = _P_ ( _A, B_ ), with ( _s, t_ ) in _A_ , then _G_ = _P_ ( _A, P_ ( _B, Y_ )) and again the lemma holds. _2_ 

**Lemma 10** _If series parallel graph G is not biconnected, Let X and Y be the biconnected components at the endpoints of the path of biconnected components, let x and y be the cutpoints between their respective components and the remainder of the graph, and let s and t be any vertices in X and_ 

9

<!-- page 10 -->

_Y adjacent to x and y respectively. Then G is two terminal series parallel with terminals s and t._ 

**Proof:** By lemma 8, _G_ must be the series composition of each of its biconnected components. By lemma 9, the components can be decomposed with terminals ( _s, x_ ) and ( _y, t_ ). Using these decompositions together with the serial composition of the remaining components gives back _G_ , decomposed to have terminals _s_ and _t_ . _2_ 

To summarize: 

**Theorem 2** _Any series parallel graph G is two terminal series parallel with terminals selected as in lemma 9 if G is biconnected, or as in lemma 10 otherwise. 2_ 

## **4 Detecting Nesting** 

We describe here the solution to a key subproblem in the recognition of series parallel graphs. In our recognition algorithm, we will have constructed an ear decomposition, which if the graph is series parallel must be nested. However we will need to verify this property in order to check whether the graph is in fact series parallel. If we wish to find a decomposition into the series and parallel composition operations, we further need to find the tree corresponding to the nesting structure. In fact we wish to create a nesting tree that also contains nodes for each of the edges in the outer ear, treated as if they were ears themselves. Therefore we now show how this can be done. 

We can treat the collection of ears properly nested in a given ear independently of those ears nested in other ears. Form the _ear path graph Hi_ for each ear _Ei_ as follows: _Hi_ contains a path composed of copies of the vertices in ear _Ei_ ; further, for each ear _Ej_ properly nested in _Ei_ we add an edge in _Hi_ between the vertices that are copies of the endpoints of _Ej_ . Note that _Hi_ may have multiple edges with the same pairs of endpoints; this will not be a problem for our algorithms. 

From now on in this section the words “edge” and “vertex” refer to edges and vertices in _Hi_ , and not in the original input graph. A _path edge_ is an edge of _Hi_ corresponding to one of the edges in ear _Ei_ . A _non-path edge_ is any other edge of _Hi_ ; that is, an edge corresponding to an ear properly nested in _Ei_ . 

10

<!-- page 11 -->

A subtle point in the construction of _Hi_ is how to split the adjacency lists of vertices in the original graph into adjacency lists in the various graphs _Hi_ . This can be solved by using the property that each vertex must be an interior vertex of at most one ear. We first split the adjacency lists into two sets: those edges corresponding to ears nested in the ear in which the vertex is interior, and those nested in other ears. Thus, for each graph _Hi_ , we can compute the adjacency lists of all vertices except the copies of the endpoints of ear _Ei_ . But these two remaining adjacency lists can be constructed in a prefix computation [1, 5, 10] simply by scanning all ears properly nested in _Ei_ . 

With these definitions, our problem becomes that of testing, for each _Hi_ , whether the non-path edges of _Hi_ nest, and if so constructing a nesting tree. We must take logarithmic time and a number of operations proportional to the size of _Hi_ . 

Number the vertices in _Hi_ in order from one end of the path to the other. This can be done with a parallel list ranking algorithm [1, 5]. For each edge _e_ in _Hi_ , let MIN( _e_ ) be the smaller of the two numbers of its endpoints, and let MAX( _e_ ) be the larger of the two numbers. 

For each vertex, split its list of adjacent edges into two lists: the edges going backwards (to a vertex with a lower number) and the edges going forwards (to a vertex with a higher number). We assume that the path edges are listed first in each case. Concatenate all the lists of backwards edges, from lower numbered endpoints to higher numbered ones. This gives a list of all edges in _Hi_ , sorted in order by their values of MAX( _e_ ). For a given value of MAX( _e_ ), the path edge having that value comes before the other edges with the same value. 

For each edge _e_ in this list, let NEST( _e_ ) be the nearest edge _f_ appearing before _e_ in the list with MIN( _f_ ) _≤_ MIN( _e_ ); this can be computed with the “All Nearest Smaller Values” algorithm of Berkman et al. [2]. We now show that NEST( _e_ ) captures the nesting order of the edges of _Hi_ . 

First we must define a unique nesting order. The only ambiguous case is when for two edges _e_ and _f_ of _Hi_ , MIN( _e_ ) = MIN( _f_ ) and MAX( _e_ ) = MAX( _f_ ). Then if _f_ appears earlier in the list of edges than _e_ , we say that _f_ is nested in _e_ . This unambiguously and consistently resolves any possible ambiguity. By this criterion, all path edges are nested within any edges sharing the same pairs of endpoints, and all non-path edges have at least a path edge nested within them; this is the reason we listed path edges before other edges with the same values of MAX( _e_ ). 

We say that an edge _g_ is nested _directly_ within edge _e_ if _g_ is nested in _e_ , 

11

<!-- page 12 -->

but there is no edge _f_ with _g_ nested in _f_ and _f_ nested in _e_ . 

**Lemma 11** _Let the graph Hi be nested. Then for each non-path edge e,_ MIN( _e_ ) = MIN(NEST( _e_ )) _, and_ NEST( _e_ ) _is the unique edge nested directly within e and sharing the same value of_ MIN _._ 

**Proof:** First assume that, MIN(NEST( _e_ )) _<_ MIN( _e_ ). Then let _f_ be the path edge with MIN( _f_ ) = MIN( _e_ ). If MIN(NEST( _e_ )) _<_ MIN( _e_ ), then by the assumption that _Hi_ is nested, MAX(NEST( _e_ )) _≤_ MIN( _e_ ) _<_ MAX( _f_ ), and so NEST( _e_ ) occurs before _f_ in the list of edges. But, since _f_ was not chosen as NEST( _e_ ), it must not occur before _e_ in the list, and the only way this can happen is that _e_ = _f_ . 

So if _e_ is a non-path edge, MIN( _e_ ) = MIN(NEST( _e_ )). It follows that NEST( _e_ ) is nested in _e_ . 

The nearest edge in the list having the same value of MIN will be one with the largest value of MAX. If two such edges exist, the later one in the list will be chosen. Therefore, by our disambiguating rule, it follows that NEST( _e_ ) is directly nested in _e_ . _2_ 

**Theorem 3** _Given an ear decomposition of a graph, we can test whether the decomposition is nested, and if so construct the tree corresponding to the nesting structure within each ear, in time O_ (log _n_ ) _with O_ ( _n_ ) _parallel operations._ 

**Proof:** In fact we compute the nesting trees and then use them to verify that the decomposition is nested. Therefore we now construct a nesting tree, with nodes corresponding to the edges of _Hi_ , and links corresponding to the nesting of those edges. We will later verify that our construction actually gives us a nesting tree. 

We first create a node for each edge of _Hi_ , with one extra root node. Our tree will be specified by listing, for each node, its first child and its next sibling. All other information can be recovered from these two links. 

Lemma 11 lets us determine the first child of each parent node. The nonparent nodes are exactly those corresponding to the path edges. It remains to find the next sibling of each node. 

First note that the node corresponding to edge _e_ has a next sibling if and only if _e_ is not nested within another ear _f_ with MAX( _e_ ) = MAX( _f_ ). Symmetrically, _e_ has a previous sibling if and only if it is not nested within another ear _f_ with MIN( _e_ ) = MIN( _f_ ). 

12

<!-- page 13 -->

Therefore for each vertex _v_ interior to path _Hi_ , there is exactly one pair of edges _e_ and _f_ such that MAX( _e_ ) = MIN( _f_ ) = _v_ , and such that _f_ is the next sibling of _e_ . The edge _f_ can be found by searching the adjacency list of _v_ for the edge appearing last in the sorted list of edges. The edge _e_ can be found symmetrically; for this we need to construct a different sorted list of all edges by concatenating the adjacency lists of the path vertices in reversed order. 

The root of the nesting tree must be added as a new node, with first child the edge _e_ with MIN( _e_ ) the first vertex in the path, and of all such edges the one appearing last in the sorted list. 

All these steps can be performed for any decomposition, nested or not, yielding a first child and next sibling for some of the nodes in the tree. If _Hi_ is nested, each edge in _Hi_ must occur exactly once either as a first child or as a next sibling; this can be tested as follows. We allocate an array of memory cells corresponding to the nodes in the tree. Each node first clears its own cell. Then each node concurrently writes its name in the cell for its first child, and for its next sibling, if it has either of those two links. Third, each node verifies that no other node concurrently wrote to those two cells. Fourth, each node other than the root node verifies that some other node wrote a name in its cell. 

The chains of nodes found by following the next sibling links cannot be cyclic. Therefore each first child of a parent can send its parent’s identity along these chains, by a prefix computation. After this stage every node will know its parent, and it can easily be verified that each node is nested in its parent. 

If all these conditions hold, we will have constructed a graph that is acyclic (because of the nesting property) and with a number of edges one fewer than the number of nodes (the specially constructed root node has no incoming edges). Therefore this graph must be a tree, and the decomposition must be nested. _2_ 

## **5 The Algorithm** 

We now show how our results may be combined into a series parallel graph recognition algorithm. We should note a related concept of series parallel graphs, in which the terminals are not required to be disjoint; such graphs can be formed by including an isolated vertex in the class of series parallel graphs. It seems likely that our algorithms can be modified to recognize 

13

<!-- page 14 -->

such graphs by using arbitrary ear decompositions, instead of open ear decompositions; however it seems easier to simply verify that each biconnected component of such a graph is series parallel in the usual sense. 

Let _C_ ( _m, n_ ) be the number of processors required to compute the connected components and spanning forest of a graph with _m_ edges and _n_ vertices, in time _O_ (log _n_ ). The best bound known for this problem is _C_ ( _m, n_ ) = _O_ ( _mα_ ( _m, n_ ) _/_ log _n_ ) [5]. This differs from the best possible bound by at most the inverse Ackermann function. It is not known whether linear work can be achieved in logarithmic time. 

To recognize an undirected series parallel graph, we perform the following steps on the given graph _G_ . We will achieve our desired time bound if each step takes time _O_ (log _n_ ), and a number of operations (time multiplied by processors) no more than _O_ ( _C_ ( _m, n_ ) log _n_ ). Several of the steps assume the graph is specified as lists of the edges incident to each vertex. If the graph is specified instead as one list of all the edges, a sorting step can be performed to transform it into the desired representation, but this will take _O_ ( _n_ ) processors. 

1. Find the tree of biconnected components of _G_ using the algorithm of Tarjan and Vishkin [13]. This takes time _O_ (log _n_ ) and uses _C_ ( _m, n_ ) processors on a CRCW machine. 

2. If _G_ is biconnected, let ( _s, t_ ) be any edge in _G_ . Otherwise, verify that the tree of biconnected components is a path (i.e., _G_ is connected and each component is adjacent to at most two others). Let _v_ and _w_ be the cutpoints of the end components in the path, and ( _s, v_ ) and ( _t, w_ ) be edges in those components. Add edge ( _s, t_ ) to the graph, so that _G_ is now biconnected. By the lemmas of the previous section, we will now have a pair of adjacent vertices _s_ and _t_ such that, if _G_ is series parallel, _s_ and _t_ can be terminals of _G_ . All these steps can be done in constant time with linearly many processors. 

3. Find an open ear decomposition _ED_ of _G_ starting from the ear consisting of the single edge ( _s, t_ ). This can be done by the algorithm of Maon et al [11], which again takes logarithmic time and _C_ ( _m, n_ ) processors. If _G_ is series parallel, by lemma 7, _ED_ will be nested; now we must verify whether this is the case. 

4. For each vertex _v_ , compute _eED_ ( _v_ ), the ear in which _v_ is interior. For each ear _Ei_ , compute _eED_ ( _Ei_ ), the ear properly containing _Ei_ , as the 

14

<!-- page 15 -->

greater of the two values of _eED_ applied to the endpoints of _Ei_ . These steps take constant time with linearly many processors. 

5. Verify that the decomposition is nested, and form the nesting tree for each ear as in theorem 3. This step takes time _O_ (log _n_ ) with _O_ (( _n_ + _m_ ) _/_ log _n_ ) processors. 

6. Form the decomposition into series parallel composition operations as follows. Allocate place holders for the following symbols: _W_ ( _Ei_ ) for each ear _Ei_ ; _X_ ( _ej_ ), _Y_ ( _ej_ ), and _Z_ ( _ej_ ) for each node _ej_ in the nesting tree for each ear _Ei_ . If _ej_ corresponds to ear _Ej_ , let _X_ ( _ej_ ) = _W_ ( _Ej_ ); otherwise _ej_ corresponds to an edge in ear _Ei_ , and we let _X_ ( _ej_ ) be that edge. If _ej_ has first child _ek_ , let _Y_ ( _ej_ ) = _P_ ( _X_ ( _ej_ ) _, Z_ ( _ek_ )); if _ej_ has no child let _Y_ ( _ej_ ) = _X_ ( _ej_ ). If _ej_ has next sibling _ek_ let _Z_ ( _ej_ ) = _S_ ( _Y_ ( _ej_ ) _, Z_ ( _ek_ )); otherwise let _Z_ ( _ej_ ) = _Y_ ( _ej_ ). Finally for each ear _Ei_ let _W_ ( _Ei_ ) = _Z_ ( _x_ ) where _x_ is the root of the nesting tree for _Ei_ . All these steps can be performed in constant time with linearly many processors, and compressing the resulting decomposition to yield only the composition operations and not the equivalences between placeholders can be done in time _O_ (log _n_ ) with _O_ (( _n_ + _m_ ) _/_ log _n_ ) processors. 

To recognize an undirected series parallel graph with specified terminals, we simply omit the first two steps above. To recognize a directed series parallel graph, we take the terminals to be the unique source and sink of the graph, perform the steps above, and verify that each edge in the graph is directed in the appropriate direction. 

To reconcile the differences between times and numbers of processors used by each step above, recall that any parallel algorithm can be slowed down to any time no slower than the total amount of work without changing the number of operations by more than a constant factor [4]. In our case the work of each step is at least linear and the slowdown is at most logarithmic, so there is no problem applying this result. 

Putting the bounds for these steps together, we have 

**Theorem 4** _If G is a series parallel graph, specified by lists of edges incident to each vertex, that fact can be verified, and a series parallel decomposition of G constructed, in time O_ (log _n_ ) _with C_ ( _m, n_ ) _processors on a CRCW machine. 2_ 

15

<!-- page 16 -->

## **Acknowledgements** 

This research was performed in part at Columbia University, supported in part by NSF grants DCR-85-11713 and CCR-86-05353, and by DARPA contract N00039-84-C-0165. 

I would like to thank Baruch Schieber, for persuading me to publish these results, and an anonymous referee, for suggestions leading to the improvement of the processor bounds for my algorithms. 

## **References** 

- [1] R.J. Anderson and G.L. Miller, Deterministic Parallel List Ranking, 3rd Aegean Workshop on Computing, Springer-Verlag LNCS 319 (1988) 91–100. 

- [2] O. Berkman, D. Breslauer, Z. Galil, B. Schieber, and U. Vishkin, Highly Parallelizable Problems, Proc. 21st ACM Symp. Theory of Computing (1989) 309–319. 

- [3] M.W. Bern, E.L. Lawler, and A.L. Wong, Linear-time Computation of Optimal Subgraphs of Decomposable Graphs, J. Algorithms 8(2) (1987) 216–235; a preliminary version appeared as Why Certain Subgraph Computations Require Only Linear Time, Proc. 26th IEEE Symp. Foundations of Computer Science (1985) 117–125. 

- [4] R.P. Brent, The Parallel Evaluation of General Arithmetic Expressions, J. ACM 21 (1974) 201–206. 

- [5] R. Cole and U. Vishkin, Approximate and Exact Parallel Scheduling with Applications to Optimal Parallel List Ranking, Info. and Control 70 (1986) 32–53. 

- [6] R.J. Duffin, Topology of Series Parallel Networks, J. Math. and Appl. 10 (1965) 303–318. 

- [7] X. He and Y. Yesha, Parallel Recognition and Decomposition of Two Terminal Series Parallel Graphs, Info. and Comput. 75 (1987) 15–38. 

- [8] Samir Khuller, Ear Decompositions, SIGACT News 20(1) (1989) 128. 

16

<!-- page 17 -->

- [9] Tohru Kikuno, Noriyoshi Yoshida, and Yoshiaki Kakuda, A Linear Algorithm for the Domination Number of a Series Parallel Graph, Disc. Appl. Math. 5 (1983) 299–311. 

- [10] R.E. Ladner and M.J. Fischer, Parallel Prefix Computation, J. ACM 27 (1980) 831–838. 

- [11] Y. Maon, B. Schieber, and U. Vishkin, Parallel Ear Decomposition Search (EDS) and ST-Numbering in Graphs, Theor. Comput. Sci. 47 (1986) 277–198, and VLSI Algorithms and Architectures, SpringerVerlag LNCS 227 (1986) 34–45. 

- [12] K. Takamizawa, T. Nishizeki, and N. Saito, Linear-Time Computability of Combinatorial Problems on Series-Parallel Graphs, J. ACM 29 (1982) 623–641. 

- [13] R.E. Tarjan and U. Vishkin, An Efficient Parallel Biconnectivity Algorithm, SIAM J. Comput. 14(4) (1985) 862–874; a preliminary version appeared as Finding Biconnected Components and Computing Tree Functions in Logarithmic Parallel Time, Proc. 25th IEEE Symp. Foundations of Computer Science (1984) 12–20. 

- [14] Jacobo Valdes, Robert E. Tarjan, and Eugene L. Lawler, The Recognition of Series Parallel Digraphs, SIAM J. Comput. 11 (1982), 289–313, and Proc. 11th ACM Symp. Theory of Computing (1979) 1–12. 

- [15] H. Whitney, Non-Separable and Planar Graphs, Trans. Amer. Math. Soc. 34 (1932) 339–362. 

17
