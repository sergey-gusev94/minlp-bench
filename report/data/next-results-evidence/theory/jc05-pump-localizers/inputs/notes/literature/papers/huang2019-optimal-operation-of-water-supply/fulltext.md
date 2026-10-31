<!-- page 1 -->

## **Optimal Operation of Water Supply Networks by Mixed Integer Nonlinear Programming and Algebraic Methods** 

vom Fachbereich Mathematik der Technischen Universität Darmstadt zur Erlangung des Grades eines Doktors der Naturwissenschaften (Dr. rer. nat.) genehmigte Dissertation 

Tag der Einreichung: 01.02.2019 Tag der mündlichen Prüfung: 16.04.2019 

Gutachter: Prof. Dr. Marc E. Pfetsch PD Dr. Raymond Hemmecke 

von Dipl.-Math. Wei Huang aus Hubei (China) 

Darmstadt, D 17 2019

<!-- page 2 -->

Huang, Wei: Optimal Operation of Water Supply Networks by Mixed Integer Nonlinear Programming and Algebraic Methods Darmstadt, Technische Universität Darmstadt Jahr der Veröffentlichung der Dissertation auf TUprints: 2019 URN: urn:nbn:de:tuda-tuprints-86575 Tag der mündlichen Prüfung: 16.04.2019 Veröffentlicht unter CC BY-SA 4.0 International https://creativecommons.org/licenses/

<!-- page 3 -->

For my family

<!-- page 4 -->



<!-- page 5 -->

### **Abstract** 

In this thesis we are dealing with the operative planning of water supply networks. The task of an operative planning is to create a pump and valve configuration such that the water requirement from consumers is fulfilled with necessary quality. An optimal operation corresponds to a configuration that minimizes the operation cost as well as potential water procurement cost. 

There are different ways to handle this problem. We solve it as an optimization problem using mathematical programming. 

On the one hand, the network problem contains some discrete variables, for example, the pump or valve status; on the other hand, nonlinearities and nonconvexities from physical behaviors make the mathematical model extremely difficult. We model the optimization problem as a mixed-integer nonlinear program (MINLP). 

We choose MINLP solver SCIP, developed mainly at Zuse Insitute Berlin. We use two realworld instances provided by industrial partner Siemens and a further real-world instance obtained from the Department of Hydraulic Engineering of Tsinghua University. 

In this thesis, we first show that our solver SCIP is able to solve the optimal operation problem to global optimality in a fixed point of time. However, for a daily operation which contains 24 coupled time periods (hours), “good” solutions are usually found rapidly, but the dual gap cannot verify the solution quality. 

In a further chapter we show that a class of subnetworks which only contains pipes and consumers, can be simplified and the original nonlinear constraints can be replaced by few (or single) nonlinear constraints, without changing the feasible region. Computation shows that this simplification makes the MINLP easier to solve. 

The algorithm which solves our nonconvex MINLP generates at every iteration a convex relaxation of the feasible region. A lot of theories and experiments showed that tighter convex relaxation is quite relevant for the branch-and-bound approach. 

In the objective of our model, we have bivariate polynomial term with degree 3. Based on the default construction of convex relaxation, we want to find additional linear constrains (“valid cuts”) to make the relaxation tighter. We investigate the graph of general polynomial functions over a polytope in general dimension and develop theory to describe the convex hull of the graph and to find halfspaces which contain the convex hull. After that we define “tight” halfspaces which denote the “efficient” halfspaces when forming the convex hull. For bivariate polynomial functions with degree 3, algorithms are designed to find such tight halfspaces. After adding these halfspaces (linear constraints) into the MINLP, computation shows that both primal and dual bound are definitively improved within the same time limit. 

v

<!-- page 6 -->

### **Zusammenfassung** 

In dieser Arbeit beschäftigen wir uns mit der operativen Planung von Wasserversorgungsnetzen. Die Aufgabe einer operativen Planung ist eine Pump- und Ventilkonfiguration zu erstellen, so dass der Wasserbedarf von Verbrauchern mit notwendiger Qualität erfüllt wird. 

Ein optimaler Betrieb entspricht einer Konfiguration, welche die Betriebskosten sowie mögliche Wasserbeschaffungskosten minimiert. Es gibt verschiedene Möglichkeiten, dieses Problem zu lösen. Wir lösen es als ein Optimierungsproblem mit mathematischer Optimierung. Einerseits enthält das Netzwerkproblem einige diskrete Variablen, zum Beispiel der Pumpen- oder Ventilstatus; andererseits, machen Nichtlinearitäten und Nichtkonvexitäten aus physikalischem Verhalten das mathematische Modell extrem schwierig. Wir modellieren das Optimierungsproblem als ein gemischt-ganzzahliges nichtlineares Programm (MINLP). 

Wir haben uns für den MINLP-Solver SCIP entschieden, der im Zuse Institut Berlin entwickelt wird. Wir verwenden zwei reale Instanzen bereitgestellt von dem Industriepartner Siemens und eine weitere reale Instanz versorgt von der Fakultät Hydraulic Engineering der TsinghuaUniversität. 

Wir zeigen zuerst, dass unser Solver SCIP in der Lage ist, das optimale Planungsproblem der Wasserversorgungsnetzen in einem festen Zeitpunkt zu globaler Optimalität zu lösen. Allerdings können zwar _gute_ Lösungen für den täglichen Betrieb, welcher 24 gekoppelte Zeiträume (Stunden) enthält, gefunden werden. Deren Qualität kann allerdings wegen der schwachen dualen Schranke nicht bestätigt werden. 

In einem weiteren Kapitel zeigen wir, dass eine Klasse von Teilnetzen, welche nur Wasserrohren und Verbraucher enthalten, vereinfacht werden kann. Mathematisch zeigen wir, dass die ursprünglichen nichtlinearen Nebenbedingungen durch wenige (oder einzelne) Nebenbedingungen ersetzt werden können ohne den zulässigen Bereich zu ändern. Numerische Ergebnisse zeigen, dass diese Vereinfachung die MINLPs deutlich einfacher lösbar macht. 

Der Algorithmus, welcher unser nichtkonvexes MINLP löst, erzeugt bei jeder Iteration eine konvexe Relaxation des zulässigen Bereichs. Viele Theorien und Experimente zeigten, dass eine engere konvexe Relaxation für den Branch-and-Bound-Ansatz ziemlich relevant ist. 

In der Zielfunktion unseres Modells haben wir nichtlineare Funktionen in Form von bivariaten Polynomen mit Grad 3. Basierend auf der Standardkonstruktion der konvexen Relaxation wollen wir noch zusätzliche lineare Nebenbedingungen ( _gültige Schnitte_ ) finden, um die Relaxation enger zu machen. Wir untersuchen den Graphen von allgemeinen Polynomfunktionen, der auf einem Polytop definiert ist, und entwickeln eine Theorie, um die konvexe Hülle des Graphen zu beschreiben und um Halbräume zu finden, welche die konvexe Hülle enthalten. Danach definieren wir _enge_ Halbräume, die die _effizienten_ Halbräume bei Darstellung der konvexen Hülle bezeichnen. Für bivariate Polynomfunktionen mit Grad 3 werden Algorithmen entwickelt, um solche engen Halbräume zu finden. Nach dem Hinzufügen solcher engen Halbräume (lineare Nebenbedingungen) in das MINLP, zeigen unsere weiteren numerischen Berechnungen, dass sowohl die primale als die duale Schranke innerhalb derselben Zeitlimite definitiv verbessert werden. 

vi

<!-- page 7 -->

### **Acknowledgement** 

First of all, I would like to thank my supervisor PD. Dr. Raymond Hemmecke during the first phase of my doctoral studies at Technische Universität München in Munich and my supervisor Prof. Dr. Marc E. Pfetsch during the final phase of my doctoral studies in Darmstadt. I am very thankful for all the fruitful discussions, patience, encouragement and the support from you both. 

Next, I want to thank Prof. Christopher T. Ryan for inviting me to visit the University of Chicago. With his supervision and encouragement I finished the theoretical part of Chapter 5. Furthermore I want to thank Prof. Jiahua Wei to support me for a research stay at the Tsinghua University. There I got advices and obtained a real-world instance to finish the computational part of Chapter 5. 

Many thanks go to Dr. Christoph Moll and Dr. Harald Held from Siemens AG for their supervision, especially contributions from industrial point of view and preparing computational data. 

In addition, I want to thank all (former) members of the work group “Modeling, Simulation and Optimization” from Siemens AG, of the research group “Applied Geometry and Discrete Mathematics” of TU München and of the research group “Optimization” of TU Darmstadt. Thank you for a wonderful working atmosphere and collaboration. In the final year in Darmstadt, the quality of the manuscript was improved significantly by the proofreading of Dr. Christopher Hojny, Andreas Schmitt, Oliver Habeck, Frederic Matter and Prof. Dr. Marc E. Pfetsch. Thank you very much for the effort. 

Special thanks goes to the SCIP group, in particular to my former supervisor Dr. Ambros Gleixner, to Dr. Stefan Vigerske for the algorithmic support and to my supervisor Prof. Dr. Marc E. Pfetsch. I am also very grateful to Prof. Dr. Oliver Kolb for his support in the early phase of the thesis. 

Last but not least, my biggest thanks are for my entire family, in particular my parents who support me since my birth, my parents in law for the love in the last years, my wife Di who supported me during my whole studies and our kid Yishi who accompanied almost the whole phase of my doctoral studies. 

vii

<!-- page 8 -->



<!-- page 9 -->

# **Contents** 

|**1**|**Intr**|**oductio**|**n**|**1**|
|---|---|---|---|---|
||1.1|Water|supply networks . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|1|
||1.2|Multip|le objectives of optimal operation of water supply networks . . . . . . .|4|
||1.3|Previo|us work . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|4|
||1.4|Introd|uction to mixed integer nonlinear programming<br>. . . . . . . . . . . . .<br>i|6|
|||1.4.1|Definition . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|6|
|||1.4.2|Solvers and algorithms . . . . . . . . . . . . . . . . . . . . . . . . . . .|7|
||1.5|Outlin|e of the thesis . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|8|
|**2**|**Mo**|**deling**|**Optimal Operation of Water Supply Networks by MINLP**|**11**|
||2.1|Optim|ization model . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|11|
|||2.1.1|Optimization horizon and network topology . . . . . . . . . . . . . . .|11|
|||2.1.2|Pressure . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|13|
|||2.1.3|Constraints . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|13|
|||2.1.4|Real and imaginary flow . . . . . . . . . . . . . . . . . . . . . . . . . .|18|
|||2.1.5|Objective<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|20|
|||2.1.6|Summary of the model . . . . . . . . . . . . . . . . . . . . . . . . . . .|21|
||2.2|Reform|ulation and presolving<br>. . . . . . . . . . . . . . . . . . . . . . . . . . .|22|
|||2.2.1|Contracting subsequent pipes . . . . . . . . . . . . . . . . . . . . . . .|22|
|||2.2.2|Breaking symmetry in pump stations . . . . . . . . . . . . . . . . . . .|23|
|||2.2.3|Contracting pipe-valve-sequences . . . . . . . . . . . . . . . . . . . . .|24|
|||2.2.4|Fixing and propagating_𝑧_variables . . . . . . . . . . . . . . . . . . . .|25|
|||2.2.5|Handling special cases for junctions without demand . . . . . . . . . .|25|
|**3**|**Solv**|**ing Op**|<br>**timal Operation of Water Supply Networks in a Fixed Point of Time **|**29**|
||3.1|The m   i|odel in a fixed point of time . . . . . . . . . . . . . . . . . . . . . . . . .|29|
||3.2|Global|solution approach . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|31|
|||3.2.1|Branch-and-bound . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|31|
|||3.2.2|Outer approximation . . . . . . . . . . . . . . . . . . . . . . . . . . . .|31|
|||3.2.3|Primal solutions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|32|
||3.3|Comp|utational experiments<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . .|33|
|||3.3.1|Instances<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|33|
|||3.3.2|Experimental setup . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|33|



ix

<!-- page 10 -->

##### _Contents_ 

|||3.3.3<br>Computational results . . . . . . . . . . . . . . . . . . . . . . .|. . . .<br>34|
|---|---|---|---|
||3.4|Concluding remarks . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . .<br>36|
|**4**|**Acc**|**eleration of Solving MINLPs by Symbolic Computation**|**39**|
||4.1|Introduction and motivation . . . . . . . . . . . . . . . . . . . . . . . .|. . . .<br>39|
||4.2|Model . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . <br>i|. . . .<br>41<br>|
|||4.2.1<br>Network description and classification . . . . . . . . . . . . . .|. . . .<br>41|
|||4.2.2<br>Unique solvability<br>. . . . . . . . . . . . . . . . . . . . . . . . .|. . . .<br>43|
||4.3|Symbolic computation<br>. . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . .<br>49|
||4.4|Computational results . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . .<br>53|
|**5**|**Con**|**vex Hull of Graphs of Polynomial Functions**|**59**|
||5.1|Literature survey<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . .<br>59|
||5.2|Basic ideas of this chapter<br>. . . . . . . . . . . . . . . . . . . . . . . . .|. . . .<br>61|
||5.3|Convex hull of graphs of polynomial functions over a polytope . . . . .|. . . .<br>65|
|||5.3.1<br>Preliminary definitions . . . . . . . . . . . . . . . . . . . . . . .|. . . .<br>65|
|||5.3.2<br>Locally and globally convex points . . . . . . . . . . . . . . . .|. . . .<br>67|
|||5.3.3<br>Globally convex boundary points . . . . . . . . . . . . . . . . .|. . . .<br>68|
|||5.3.4<br>Tight and loose hyperplanes . . . . . . . . . . . . . . . . . . . .|. . . .<br>88|
|||5.3.5<br>Extendability . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . .<br>91|
|||5.3.6<br>Convex hull that only consists of tight halfspaces . . . . . . . .|. . . .<br>98|
||5.4|Bivariate polynomial functions: a case study . . . . . . . . . . . . . . .|. . . .<br>105|
||5.5|Computational results . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . .<br>119|
|**6**|**Con**|**clusion and Outlook**|**129**|
|**Lis**|**t of**|**Figures**|**131**|
|**Lis**|**t of**|**Tables**|**133**|
|**Lis**|**t of**|**Algorithms**|**133**|
|**Bi**|**bliog**|**raphy**|**137**|



x

<!-- page 11 -->

# **Chapter 1** 

# **Introduction** 

Water is one of the most important substances in our life. Clean drinking water is essential to human and other forms of life. Water also plays a significant role in economies, for it works as a solvent for many chemical substances, e.g., 70% of freshwater is consumed by agriculture. 

Water treatment has been critical for a long time. Each country or city has its own requirements which determine treatment needs. A few hundred years ago, a good water supply system was even one of the marks of an advanced civilization. 

We introduce in Section 1.1 the definition of water supply and water supply networks, while Section 1.2 contains details on the objective for optimal operation of water supply networks (OOWSN). A literature survey for related problems follows in Section 1.3. Afterwards, we give a short introduction to the mathematical method _mixed integer nonlinear programming_ in Section 1.4. At the end there is an outline of the thesis. Parts of this chapter have been published in [Hua11]. 

### **1.1 Water supply networks** 

Water supply is a provision of public utilities, commercial organizations, communities etc. and usually supplied by a system of pipes and pumps. One of the best-known examples is our drinking water systems. In 2010, about 84% of the global population (6 _._ 74 billion people) had access to a piped water supply through house connections or through an improved water source other than in-house, including standpipes, “water kiosks”, protected springs and protected wells<sup>1</sup> . 

Water supply systems get water from a variety of locations, including groundwater, surface water (lakes and rivers), and from the sea through desalination. These water sources cannot be used directly in most cases. The water must be purified, e.g., disinfected through chlorination or sometimes fluoridated. Treated water then either flows by gravity or is pumped to reservoirs. 

Another key concept in water supply systems is the water pressure. Water pressure varies in different locations of a distribution system. In poorly managed systems, water pressure can be so low as to result in only a trickle of water or so high that it leads to damaged plumbing 

> 1Progress on Sanitation and Drinking-water: 2010 Update, UNICEF, WHO/UNICEF Joint Monitoring Programme for Water Supply and Sanitation 

1

<!-- page 12 -->

##### _Chapter 1 Introduction_ 

fixtures and waste of water. Pressure in an urban water system is typically maintained either by a tank serving an urban area, by pumping the water up into a tower and relying on gravity to maintain a constant pressure, or by pumps at the water treatment plant and repeater pump stations. 

A water supply system is infrastructure for the collection, transmission, treatment, storage, and distribution of water for homes, commercial establishments, industry, and irrigation, as well as for such public needs as fire fighting and street flushing. Of all municipal services, provision of potable water is perhaps the most vital. People depend on water for drinking, cooking, washing, carrying away wastes, and other domestic needs. Water supply systems must also meet requirements for public, commercial, and industrial activities. In all cases, the water must fulfill both quality and quantity requirements<sup>2</sup> . 

A water supply system is also a system of engineered hydraulic components which provide water supply. A water supply system typically includes: 

1. Sources of raw water, e.g., from a lake, a river, or groundwater. 

2. Water treatment facilities, which purify raw water to clean water, e.g., drinking water or industrial water. 

3. Pipelines, which are used to transfer treated water. 

4. Water storage facilities, such as reservoirs, water tanks, or water towers. 

5. Additional water pressurizing components, such as pumping stations. 

6. A network for distribution of water to the consumers. 

7. Valves, which can be active, partially active or inactive. 

The water supply network that this thesis deals with is a part of the overall larger water supply system. Firstly, we will assume that all water to be transferred is purified and treated. For our intended purposes, we need not know where the raw water comes from and how it is purified etc. The network can get water from reservoirs, some foreign water companies and sometimes even protected springs and protected wells. However, if raw water is supplied, we only add the purifying cost to its price. 

Our water supply network contains the following six components: 

1. Reservoirs, water companies, or protected springs and wells. These all contain treated water. Water from companies is usually more expensive, but nearer to some consumers or tanks. 

> 2Encyclopedia Britannica. 2010. Encyclopedia Britannica Online. 13 Oct. 2010 

2

<!-- page 13 -->

_1.1 Water supply networks_ 

2. Pump stations. A pump station contains at least one pump. Several pumps in the same pump station can be connected in parallel or in series. Serially connected pumps increase the pressure one after another, and pumps connected in parallel increase the total flow rate. 

3. Tanks. Tanks are intermediate storages of water with limited capacity. 

4. Consumers. Consumers are given with demand (flow rate) which is estimated stochastically or empirically, usually given in a short time period, e.g., one hour. 

5. Valves. An inactive (turned off) valve shuts off a subnetwork, i.e., controls the flow direction. A partially active valve reduces the pressure between two connected components. 

6. Pipelines. Water is transferred through pipelines, which experience pressure loss according to material, length, and diameter of pipes and according to the flow rate of water. 



**Figure 1.1:** An example of a possible water supply network 

In Figure 1.1 there is an example of a hypothetical water supply network. In this network, pump _𝐵_ 1 and pump _𝐵_ 2 have been connected in parallel and if at least one of these is active, water will be pumped from reservoir _𝐵_ . The price of water from our water factory may be more expensive than water from reservoirs _𝐴_ and _𝐵_ . But sometimes, it could be beneficial to pump more required water from the water factory rather than from reservoirs _𝐴_ or _𝐵_ . The demands in our consumers 1 _,_ 2 _,_ 3 could deviate from the estimated amount, this may cause either oversupply or undersupply. Such cases can be handled with water tanks of flexible height. 

The main task of operative planning of a water supply network is finding a pump configuration for all pumps in all pump stations so that the quantity requirements will be fulfilled. This problem can be treated as a multiobjective optimization problem. The next section gives more details for the multiple objectives. 

3

<!-- page 14 -->

_Chapter 1 Introduction_ 

### **1.2 Multiple objectives of optimal operation of water supply networks** 

There are several objectives for optimal operation of water supply networks: 

1. Safe operation. The entire system should be safe. Operating components according to the manufacturer’s recommendations should lead to less problems and malfunctions. 

2. Full supply of consumers (robust supply). For a complete configuration, we should estimate the amount of demand for several short time periods in the future. But it is impossible to estimate them exactly. Thus we want to avoid situations in which water supply is scheduled from water tanks that are empty at the planned supply time. We also want to avoid situations in which tanks are overfilled due to overestimated consumer demand. In addition, we should also consider circumstances such as broken pumps and damaged pipes, under which the system as a whole must still function. 

3. Minimal costs for water and energy. Pump configurations are executed by companies or public utilities. The more they pay for water and energy, the less the companies earn and the more financial problems the public utilities and communities have. 

4. As few as possible pump switches. For technical reasons the pumps should not be switched too frequently. Switching too frequently reduces the life cycle and the efficiency of pumps. The efficiency of energy transformation from electrical energy to kinetic energy (flow rate) and potential energy (pressure) is extremely low during starting and ending. 

### **1.3 Previous work** 

A systematic introduction to water supply and the distribution systems can be found in [WK07]. As described in Chapter 10 there, in the early days of water supply computer modeling, simulations were primarily used to solve design problems. At that time, operators preferred measuring pressures and flows in the field rather than working with complicated computer programs. Recent advances in software technology have made models more powerful and easier to use. As a result, operations personnel have accepted computer as a tool to help them in keeping the supply networks running smoothly. 

From the literature point of view, a very early work with computer programs can be found in [WS73]. In this work, a detailed convex NLP was formulated and the Jacobian Differential Algorithm was developed to solve the NLP which is a generalized eliminating procedure and computationally feasible. The team implemented the algorithm with 25 subroutines. However, with the computational ability almost half of a century ago, very limited network size and constraint type can be handled. 

A little more recent work for large-scale water supply networks can be found in [DLMY95]. The results there indicated that the combination of using an LP procedure and a graph algorithm 

4

<!-- page 15 -->

_1.3 Previous work_ 

is a very versatile tool for solving operation of large-scale water supply networks. Note that this work does not consider water pressure and pump scheduling. Meanwhile, a survey of research on optimal operation of water supply networks can be found in [ZS89]. 

Including optimal operation of water supply networks, there are also works with additional purposes, e.g., considering water quality [SM00] as well as considering preemptive priorities [BZBY08]. 

The most similar model to which we detail in Chapter 2 can be found in Burgschweiger et al. [BGS05]. In their work, the operative planning problem of water supply networks has been modeled as a pure NLP without integer variables. After that, a NLP solver has been used which usually ensures only locally optimal solutions. Very similar to this work, Blaszczyk et al. [BMA14] have modeled the optimal operation problem using NLP as well and solved it with the barrier method by extending solver Ipopt [Ipo]. 

Bragalli et al. [BDLLT06; BDLLT08; BDLLT12] published several related work to water supply networks. They have an MINLP model to make the choice of a diameter for each pipe, while other design properties are considered to be fixed, e.g., the network topology and pipe lengths. This kind of water network design problem is another big class of water supply network problems to compare with optimal operation problem. Their model contains discrete variables selecting from a set of commercially-available diameters. Water flows and pressures must respect the hydraulic constraints, and the total cost which only depends on the selected diameters should be minimized. In their work, they have tried several approaches to solve the MINLP, e.g., directly with BONMIN or solving MIP approach using piecewise-linear approximations. 

In addition, gas networks, which also contain pumps (or compressors) and valves and should consider pressure, are very similar to the water supply networks. Martin et al. [MMM06] developed an MINLP model to optimize the flow of the gas and to use the compressors costefficiently such that all demands of the gas network are satisfied. But instead of solving the MINLP directly, techniques for a piecewise-linear approximation (see e.g., [BF76; LW01]) of the nonlinearities have been used to the model resulting in a large MIP. The remaining work is then to solve the MIP. The same approach has also be extended by [KLLMMOOR12] to solve operation of water supply networks. Morsi [Mor13] has compared the two problems in his PhD thesis in 2013. 

For the most recent works, Perrière et al. [PJNN14] used an integer linear programming (ILP) tool for the MINLP. Another work is [FT15] where a second-order cone relaxation for the original MINLP model was proposed and solved to demonstrate the effectiveness in computing the optimal pump schedules and water flows. 

Until now, we discussed mainly work with a focus on combinatorial aspects with a final goal of global optimization. There is also research focusing on numerical mathematics and continuous optimization by research group Martin and research group Lang [DGKLMM11; DKL15; KLB10; DKL10; GKLLMM11]. In these works differential equations for simulation purpose were underlying and should to be solved. In addition, sensitivity information for gradient-based optimization tools were provided. As a member of the research group Lang, Kolb [Kol11] finished his PhD thesis in 2011. 

5

<!-- page 16 -->

_Chapter 1 Introduction_ 

Indeed, MINLP is the most effective approach for water supply network problems recently. Recalling all previous work mentioned in this section, on the one hand, some of them used approximation already by modeling such that a subproblem, usually NLP. This reduces the solution quality due to the less precise model. ON the other hand, piecewise-linear approximations reduced the MINLP to be a MIP. First of all, the MIP with much more binary variables is not always easier solvable than the orgiginal MINLP. In addition, depending on the approximation parameter, very similar approximated MIPs could have very different optimal solutions. Other approaches such as sequential quadratic programming (SQP) [DGKLMM11] which extended a continuous treatment of binary control variables may handle the MINLP as well, but only ensures local optima. 

Due to the significant improvement to mixed integer nonlinear programming solvers in recent years, larger and larger problems can be solved to optimality or near-optimality. We have then a chance of trying to develop an MINLP model as precise as possible, i.e., fewer relaxation and approximation comparing with the previous works. In this thesis, we try to solve it directly with our available MINLP solver and to get a global optimum if possible. To compare with previous work, we model in a more precise way and solve the modeled MINLP directly. This will definitely increase the solution quality for final operation. In addition, the approach with global optimality with gap information always verifies the solution quality numerically as well. 

### **1.4 Introduction to mixed integer nonlinear programming** 

In this section we introduce definition, complexity, applications and solvers to mixed integer nonlinear programming (MINLP). 

#### **1.4.1 Definition** 

##### **Definition 1.1 (Mixed Integer Nonlinear Program)** 

An optimization problem of the form 



is a _Mixed Integer Nonlinear Program (MINLP)_ , where _𝐼_ is the index set of constraints with _|𝐼|_ = _𝑚_ , _𝐽_ is the index set of all variables with _|𝐽|_ = _𝑛_ , _𝐽_<sup>_′_</sup> _⊆ 𝐽_ is the index set of integer variables, _𝑑 ∈_ R<sup>_𝑛_</sup> , _𝑔𝑖_ : R<sup>_𝑛_</sup> _↦→_ R, for all _𝑖 ∈ 𝐼_ , and _𝐿 ∈_ (R _∪{−∞}_ )<sup>_𝑛_</sup> _, 𝑈 ∈_ (R _∪{∞}_ )<sup>_𝑛_</sup> are lower and upper bounds on the variables. 

We call this MINLP in standard form. Note that an MINLP can have a nonlinear objective function, but it can easily be transferred to the standard form by introducing additional constraint(s) and variable(s). 

6

<!-- page 17 -->

_1.4 Introduction to mixed integer nonlinear programming_ 

If all of the constraint functions _𝑔𝑖_ are convex, the problem is known as a convex MINLP, otherwise it is known as a nonconvex MINLP. When all of the _𝑔𝑖_ are affine, we have a mixed integer linear program (MIP). Since MIP-solving is _𝒩𝒫_ -hard [Sch03, Volume A, Chapter 5] and MIP is a special case of MINLP, solving MINLP is at least _𝒩𝒫_ -hard. When _𝐽_<sup>_′_</sup> = _∅_ , i.e., there are no integer variables, the problem becomes a nonlinear program (NLP). And if all of the _𝑔𝑖_ are affine and _𝐽_<sup>_′_</sup> = _∅_ , we have a linear program (LP), which has been shown to be solvable in polynomial time by the ellipsoid method (see Khachian [Kha79]) and by interior point methods (see e.g., Karmarkar [Kar84]). Thus, both the integrality as well as the nonconvexity of _𝑔𝑖_ increase the complexity of solving an MINLP. 

However, MINLP can not be solved exactly in general. Since neither the input nor the output of a Turing machine can be an irrational number, the solution of the simple constraint _𝑥_<sup>2</sup> = 2 _, 𝑥 ≥_ 0, which is an irrational number _√_ 2, cannot be computed or recognized by the Turing machine. On the other hand, no decimal presentation of a value of _𝑥_ can be verified to be an exact solution. 

Plenty of optimization problems can be modeled as mixed integer programming (MIP) problems. However, for some applications, in particular in the field of some physical engineering systems, e.g., for gas network problems and for the operative planning of water supply networks, linear constraints cannot model the physical behavior accurately enough. In these cases we should model them as mixed integer nonlinear programming problems. MINLP has a wide range of applications, such as computational biology, computational chemistry, engineering design, etc. A survey of applications of MINLP can be found in Grossmann and Kravanja [GK97]. 

#### **1.4.2 Solvers and algorithms** 

This overview is based on the presentation given in Bussieck and Vigerske [BV10]. One of the earliest commercial softwares package that could solve MINLP problems was SCICONIC in the mid 1970’s (see also Forrest and Tomlin [FT07]). Instead of handling nonlinearities directly, Special-Ordered-Set constraints [BF76] were used to represent low dimensional nonlinear constraints by a piecewise linear approximation and thus allowed to use mixed integer programming (MIP) to get solutions to an approximation of the MINLP. In the mid 1980’s Grossmann and Kocis developed DICOPT, a general purpose algorithm for convex MINLP based on the outer approximation method [DG86]. After that, a number of academic and commercial codes for convex MINLP were released. To solve nonconvex MINLPs to global optimality, the first general purpose solvers were alphaBB [AM95], BARON [TS02a; Sah96], and GLOP [SP99], all based on convexification techniques for nonconvex constraints. 

As presented in [BV10], algorithms for solving MINLPs are often built by combining algorithms from Linear Programming, Integer Programming, and Nonlinear Programming, e.g., branch-and-bound, outer-approximation, local search, and global optimization. Most of the solvers implement one (or several) of the following three algorithmic ideas [BV10]: 

- Branch-and-bound solvers that use NLP relaxations. These solvers are e.g., BONMIN [BBCCGLLLMSW08] (in B-BB mode), MINLP_BB [Ley01] and SBB [Oai]. For all these solvers, 

7

<!-- page 18 -->

_Chapter 1 Introduction_ 

the NLP relaxation is obtained by relaxing the integrality conditions, thus it may be a nonconvex NLP. Since the NLP solver used to solve the NLP relaxation usually ensures only locally optimal solutions, these solvers work only as heuristics in case of a nonconvex MINLP. 

- (Sequential) MIP-based solvers that replace the nonlinear functions by a linear relaxation. In an outer-approximation algorithm [DG86; FL94], a relaxation is obtained by using (sub)gradient-based linearizations of _𝑔𝑖_ ( _𝑥_ ) at solution points of NLP subproblems. The resulting MIP relaxation is then solved by an MIP solver. Solvers in this class are e.g., BONMIN (in B-OA mode) and DICOPT [GVVRK02; Oai]. Since (sub)gradient-based linearizations yield an outer-approximation only for convex MINLPs, these solvers are only applicable for convex MINLPs. In contrast to outer-approximation based algorithms, an extended cutting plane algorithm solves a sequence of MIP relaxations which encapsulate optimal solutions and are improved by using cutting planes. This algorithm is implemented by the solver AlphaECP [WP95; WP02]. 

- Branch-and-cut solvers that integrate the linearization of _𝑔𝑖_ ( _𝑥_ ) into a branch-and-cut process. In this process, an LP relaxation is successively solved, new linearizations are generated to improve the relaxation, and integrality constraints are enforced by branching on integer variables. Solvers which use gradient-based linearizations are e.g., AOA [RB09], BONMIN (in B-QG mode) and FilMINT [ALL06]. Gradient-based linearizations ensure global optimality only for convex MINLPs. 

For nonconvex MINLPs, convexification techniques can be used to compute linear underestimators of nonconvex functions. However, the additional convexification step may require branching on continuous variables in nonconvex terms (also called spatial branching). Such a branch-and-cut algorithm is implemented by e.g., BARON [TS02a; TS04], Couenne [BLLMW09] and SCIP [Ach07; BHV12; Vig12; BG12; Gle15]. 

### **1.5 Outline of the thesis** 

This thesis is structured as follows. 

Chapter 2 gives a nonconvex MINLP model of the water supply network planning problem. In Chapter 3 we give a description of the static model which is the static version of the dynamic model introduced in Chapter 2. After that computational experiments show that the realworld instances can be solved to global optimality. However, computational results at the end of Chapter 4 and Chapter 5 show us that the instances with whole dynamic model are still very hard to solve. 

In Chapter 4 we present theory and algorithms to simplify the derived MINLP after detecting passive sub-network. The simplified MINLP is easier to solve. 

After that, in Chapter 5 we investigate first the characteristics of the convex hull of graphs of polynomial functions over a polytope. Based on the theoretical proofs, we develop algorithms 

8

<!-- page 19 -->

_1.5 Outline of the thesis_ 

to find tighter convex relaxations for the nonconvex polynomial objective functions in the MINLP model. The tighter convex relaxations improve the dual bound significantly and also helps solver to find better solution. 

Finally in Chapter 6, we summarize our results and contributions and give a short outline of possible future research. 

9

<!-- page 20 -->



<!-- page 21 -->

# **Chapter 2** 

# **Modeling Optimal Operation of Water Supply Networks by Mixed Integer Nonlinear Programming** 

In this chapter we present an MINLP model of our water supply network planning problem in Section 2.1. In Section 2.2, we introduce some simplification techniques as preprocessing steps for the original model without changing the optimality. 

### **2.1 Optimization model** 

The network abstraction of our model and the notation of variables are based on [BGS05] and [Wal03]. The basic notation used in the model is given in Table 2.1. 

#### **2.1.1 Optimization horizon and network topology** 

Since our model is a time-expanded network which covers physical and technical network behavior, we consider a planning period of length _𝑇_ (typically one day, i.e., 24 hours) in discrete time, _𝑡_ = 1 _,_ 2 _, . . . , 𝑇_ with start status _𝑡_ = 0. We refer to the subinterval ( _𝑡 −_ 1 _, 𝑡_ ) as period _𝑡_ which has length Δ _𝑡_ . In our model, typically we set Δ _𝑡_ = 1 hour, so there are 24 periods. 

Our network model is based on a digraph _𝐺_ = ( _𝒩 , 𝒜_ ), where the nodes represent junctions _𝒥_ , reservoirs _ℛ_ and tanks _𝒯_ , i.e., 



and the arcs represent pipe segments _𝒮_ , pump stations _ℱ_ (facilities including pumps and equipment for pumping fluids) and gate valves _𝒱_ , i.e., 



Furthermore, _𝒫_ is the set of all pumps where every _𝑝 ∈𝒫_ is contained in exactly one pump station. 

11

<!-- page 22 -->

##### _Chapter 2 Modeling Optimal Operation of Water Supply Networks by MINLP_ 

**Table 2.1:** Notation for the optimization model. 

|Symbol|Explanation|Value|Unit|
|---|---|---|---|
|_𝑄_|Volumetric flow rate in arcs||_𝑚_<sup>3</sup>_/𝑠_|
|_𝑄_<sup>_𝑟_</sup>|Volumetric flow rate out of reservoirs||_𝑚_<sup>3</sup>_/𝑠_|
|_ℎ_<br>|Pressure potential at nodes (head)||_𝑚_|
|_ℎ_<sup>_𝑙_</sup>|Water fill level in tanks||_𝑚_|
|Δ_ℎ_|Pressure increase at pumps, decrease at valves, pipes||_𝑚_|
|_𝑥_|Pump status|_{_0_,_1_}_||
|_𝑦_|Flow direction|_{_0_,_1_}_||
|_𝑧_|Variables that denote if the head is real or imaginary|_{_0_,_1_}_||
|_𝐷_|Demand flow rate at junctions||_𝑚_<sup>3</sup>_/𝑠_|
|_𝐻_<sup>0</sup>|Geodetic elevation at nodes||_𝑚_<br>|
|_𝑉_|Daily capacity at reservoirs||_𝑚_<sup>3</sup>|
|_𝐿_|Pipe length||_𝑚_|
|_𝑑_|Pipe diameter (bore)||_𝑚_|
|_𝑘_|Pipe roughness||_𝑚_|
|_𝐴_|Pipe cross-sectional area||_𝑚_<sup>2</sup>|
|_𝑓_|Pipe friction coefficient||_−_|
|_𝜆_|Pipe hydraulic loss coefficient||_𝑠_<sup>2</sup>_/𝑚_<sup>5</sup>|
|Δ_𝐻_<sup>max</sup>|Maximal possible pressure increase of pumps||_𝑚_|
|_𝑐_|Constant for characteristic curve of pumps||_𝑠_<sup>2</sup>_/𝑚_<sup>5</sup>|
|_𝜂_|Efficiency of pumps|||
|_𝜌_|Water density|1000|_𝑘𝑔/𝑚_<sup>3</sup><br>|
|_𝑔_|Gravity constant|9_._81|_𝑚/𝑠_<sup>2</sup>|
|Δ_𝑡_|Length of a timeperiod|3600|_𝑠_|
|_𝐶_|Total daily operating cost||Euro|
|_𝐶𝑎_|Total daily operating cost at pump_𝑎_||Euro|
|_𝐾𝑝_|Cost of pump switch for pump_𝑝_||Euro|
|_𝜅𝑡_|Price for electric energy at pump during period_𝑡_||Euro_/𝐽_|
|_𝜔𝑗_|Price of water in reservoir_𝑗_||Euro_/𝑚_<sup>3</sup>|



We denote arcs as _𝑎 ∈𝒜_ or as _𝑖𝑗_ , where _𝑖, 𝑗_ are the tail and head with _𝑖, 𝑗 ∈𝒩_ . For every _𝑗 ∈𝒩_ , let _𝛿_<sup>+</sup> ( _𝑗_ ) be the set of arcs that have head _𝑗_ and _𝛿_<sup>_−_</sup> ( _𝑗_ ) be the set of arcs that have tail _𝑗_ , i.e., 



and 



For an arc _𝑖𝑗_ , a flow from _𝑖_ to _𝑗_ is positive and a flow from _𝑗_ to _𝑖_ is negative. Some arcs (e.g., pumps) may not permit negative flow. 

12

<!-- page 23 -->

_2.1 Optimization model_ 

#### **2.1.2 Pressure** 

Since water is approximately not compressible, pressure _𝑝_ in unit Pa can be expressed as 



where _𝜌_ and _𝑔_ are constants and Δ _ℎ_ is the height of water above the point of measurement or the elevation difference between the two points within the water column. To simplify our model, we can measure pressure only by the _head ℎ_ , which is the sum of the elevation difference Δ _ℎ_ corresponding to the hydrostatic or hydraulic pressure and the geodetic elevation _𝐻_<sup>0</sup> : 



The geodetic elevation is the height above a fixed reference point; here, the mean sea level. 

If some water flows from a reservoir without any external force, the _head_ of this reservoir corresponds to its geodetic elevation. Water can only flow through a junction if the _head_ is no less than the geodetic elevation of the junction. More details are given in Section 2.1.3 and Section 2.1.4. 

#### **2.1.3 Constraints** 

**Junction.** There are two kinds of junctions: junctions with demand (type 1) and junctions without demand (type 2). Recall _𝒥_ which is the set of all junctions, let _𝒥_ 1 be the set of all junctions with demand and _𝒥_ 2 be the set of all junctions without demand. Junctions with demand are actually the consumers. Junctions without demand are included in the network to connect two arcs, e.g. a junction between a pump and a pipe. For junctions, the consumption demands _𝐷𝑗𝑡_ is a nonnegative constant (has value 0 for type 2) and has to be balanced, 



for all _𝑗 ∈𝒥 , 𝑡 ∈{_ 1 _, . . . , 𝑇 }._ 

Moreover, the _head_ at every junction _𝑗 ∈𝒥_ in every time period _𝑡_ has a lower bound. There are some complicated cases for junctions in the network, we discuss them in a separate section intentionally, namely in Section 2.1.4. 

**Reservoir.** Every reservoir _𝑗 ∈ℛ_ has a limited daily capacity _𝑉𝑗_ , from where the pure water flows out with flow rate _𝑄_<sup>_𝑟_</sup> : 



for all _𝑗 ∈ℛ_ . The outflow of every reservoir _𝑗 ∈ℛ_ at every time period _𝑡_ should be balanced:

<!-- page 24 -->

_Chapter 2 Modeling Optimal Operation of Water Supply Networks by MINLP_ 

We assume that reservoirs have a constant pressure value _𝐻𝑗_<sup>0,</sup> 



for all _𝑗 ∈ℛ, 𝑡 ∈{_ 1 _, . . . , 𝑇 }._ 

**Tank.** In our model all tanks are cylinders whose cross sections are invariant with area _𝐴𝑗_ . Flow balance equations at tank _𝑗 ∈𝒯_ involve the tank inflow, which depends on _ℎ𝑗,𝑡−_ 1 and _ℎ𝑗,𝑡_ , 



for all _𝑗 ∈𝒯 , 𝑡 ∈{_ 1 _, . . . , 𝑇 }._ For every tank _𝑗 ∈𝒯_ in time _𝑡 ∈{_ 1 _, . . . , 𝑇 }_ with actual water fill level _ℎ_<sup>_𝑙_</sup> _𝑗𝑡_<sup>_∈_[</sup><sup>_𝐹_</sup> _𝑗_<sup>min</sup> _, 𝐹𝑗_<sup>max</sup> ] and geodetic elevation _𝐻𝑗_<sup>0, the</sup><sup>_headℎ𝑗𝑡_should fulfill:</sup> 



**Pipe.** In every pipe _𝑎_ = _𝑖𝑗 ∈𝒮_ , the hydraulic friction causes a pressure loss, 



for all _𝑎 ∈𝒮, 𝑡 ∈{_ 1 _, . . . , 𝑇 }_ . 

The law of Darcy-Weisbach which has been expressed in [BGS05] and in [Wal03], presents the pressure loss in water pipes 



where _𝜆𝑎_ is the hydraulic loss coefficient which depends on the length _𝐿𝑎_ , the diameter _𝑑𝑎_ , and the friction coefficient _𝑓𝑎_ for every pipe _𝑎 ∈𝒮_ : 



The friction coefficient _𝑓𝑎_ which has highly nonlinear dependency on the flow rate _𝑄𝑎_ is taken into account by simulation software, see, e.g., EPANET [Epa], but appears to be too detailed for an optimization model. 

We use the law of Prandtl-Kármán 



which eliminates the dependency on _𝑄𝑎_ by assuming large Reynolds number and is a good approximation for hydraulically rough pipes. It tends to underestimate the induced flow for small pressure differences, hence yielding conservative solutions. The roughness parameter _𝜀𝑎_ only depends on the inner pipe surface. Since _𝑓𝑎_ is flow-independent, it follows _𝜆𝑎_ is constant for every pump _𝑎 ∈𝒮_ . For more details on mathematical modeling of the physics of pressure loss, see, e.g., [BGS04]. 

14

<!-- page 25 -->

_2.1 Optimization model_ 







<!-- Start of picture text -->
(a) Connected in parallel (b) Connected in series<br><!-- End of picture text -->

**Figure 2.1:** Example of pump stations 

**Pump station.** In our model pump stations may contain one single pump or several pumps. Pumps in the same pump station can be connected in parallel (Figure 2.1a) or in series (Figure 2.1b). Serially connected pumps increase the pressure one after another, and parallelly connected pumps increase the total flow rate and increase the pressure by an amount determined by the weakest pump of the group. 

In our model we only consider pump stations which connect pumps in parallel. If a pump station has all pumps inactive, it functions as a completely closed valve: no flow through it and no pressure restriction. A pump station _𝑎_ = _𝑖𝑗 ∈ℱ_ that has more than one pump active in time _𝑡 ∈{_ 1 _, . . . , 𝑇 }_ increases the pressure by some nonnegative amount Δ _ℎ𝑎𝑡_ , 



For a given pump, the flow rate depends on the differential pressure or head developed by the pump. Such pumps have a curve of pump flow rate versus pump head, called characteristic curve, usually provided by the vendor. Let Δ _ℎ𝑝𝑡_ be the head of pump _𝑝 ∈𝒫_ in time _𝑡_ and _𝑄𝑝𝑡_ be the flow rate. The characteristic curve [Epa] for pumps with fixed speed can be approximated by 



where Δ _𝐻𝑝_<sup>max</sup> and _𝑐𝑝_ are two positive constants derived from the characteristic curve. Note that Δ _𝐻_<sup>max</sup> is the maximal possible pressure increase the pump can produce. 

Let _𝑄_<sup>min</sup> _𝑝_ and _𝑄_<sup>max</sup> _𝑝_ be the lower and upper bound of the flow rate of pump _𝑝 ∈𝒫_ during operation. If _𝑄_<sup>min</sup> _𝑝 >_ 0, the variable _𝑄𝑝𝑡_ is semi-continuous, i.e., we have _𝑄𝑝𝑡 ∈{_ 0 _} ∪_ [ _𝑄_<sup>min</sup> _𝑝 , 𝑄_<sup>max</sup> _𝑝_ ]. The main task of our operative planning problem is to decide the activity status and further the flow rate of all pumps _𝑝 ∈ℱ_ during time period _𝑡 ∈{_ 1 _, . . . , 𝑇 }_ . For every pump we define a binary variable _𝑥𝑖𝑡 ∈{_ 0 _,_ 1 _}_ , where _𝑥𝑝𝑡_ = 1 if and only if pump _𝑝_ is active in time period _𝑡_ . The flow rate _𝑄𝑝𝑡_ of pump _𝑝 ∈𝒫_ during time period _𝑡 ∈{_ 1 _, . . . , 𝑇 }_ fulfills

<!-- page 26 -->

_Chapter 2 Modeling Optimal Operation of Water Supply Networks by MINLP_ 

The flow rate in pump station _𝑎 ∈ℱ_ in time _𝑡_ is the sum of the flow rate of every pump _𝑝 ∈𝒫𝑎_ : 



where _𝒫𝑎 ⊂𝒫_ is the set of all pumps contained in pump station _𝑎_ . 

If pump _𝑝_ in pump station _𝑎_ is active, it should produce the same head Δ _ℎ𝑎𝑡_ as the head between the two sides of _𝑎_ , but if it is inactive, it works just like a valve and its pressure differential Δ _ℎ𝑝𝑡_ does not have to be equal to Δ _ℎ𝑎𝑡_ . For this purpose and in order to model them with linear constraints, we use a big-M formulation. 

##### **Remark 2.1** 

For clarity of presentation, we use the same constant _𝑀_ in all big-M constraints of our model. In our computations we choose _𝑀_ for each constraint individually as small as possible, depending on the bounds of the variables involved. 

For every pump _𝑝_ in pump station _𝑎_ and every time _𝑡_ , we have 



If _𝑥𝑝𝑡_ = 1, i.e., pump _𝑝_ is active in time _𝑡_ , then Δ _ℎ𝑎𝑡_ = Δ _ℎ𝑝𝑡_ , i.e., the pump generates the same pressure increase as needed by the pump station. Otherwise if _𝑥𝑝𝑡_ = 0, the constraint (2.12) will be fulfilled by all means. 

For technical reasons we should have as few pump switches as possible. Pump _𝑝_ in time _𝑡_ has been switched if and only if 



Fortunately, one part of our objective is to minimize the number of pump switches, hence we can model the pump switch with two inequalities and an auxiliary variable Δ _𝑥𝑝𝑡_ : 



Apparently, since Δ _𝑥𝑝𝑡_ is not constrained by other constraints and has positive coefficient in the objective of a minimizing problem, an optimal solution fulfills 



For a given pump _𝑝_ , the efficiency _𝜂𝑝𝑡_ in time _𝑡_ depends on the flow rate _𝑄𝑝𝑡_ . Similar to the characteristic curve, every pump has an efficiency curve of efficiency versus flow rate provided by the vendor. The efficiency curve can be approximated with three segments (see example in Figure 2.2): 



where _𝑎𝑝_ 1 _, 𝑎𝑝_ 2 _, 𝑎𝑝_ 3 _, 𝑏𝑝_ 1 _, 𝑏𝑝_ 2 _, 𝑏𝑝_ 3 _, 𝑄𝑝_ 1 _, 𝑄𝑝_ 2 _, 𝑄𝑝_ 3 are given coefficients for pump _𝑝_ . 

16

<!-- page 27 -->

_2.1 Optimization model_ 



<!-- Start of picture text -->
𝜂𝑝𝑡<br>1 -<br>0 𝑄𝑝 1 𝑄𝑝 2 𝑄𝑝 3 𝑄𝑝𝑢𝑚𝑝𝑝𝑡<br><!-- End of picture text -->

**Figure 2.2:** An example of how the pump efficiency depends on the flow rate 

**Valve.** The pressure in valve _𝑎_ = _𝑖𝑗 ∈𝒱_ is decreased by some controlled amount Δ _ℎ𝑎𝑡_ , 



for all _𝑎_ = _𝑖𝑗 ∈𝒱, 𝑡 ∈{_ 1 _, . . . , 𝑇 }_ , and the sign condition 



for all _𝑎_ = _𝑖𝑗 ∈𝒱, 𝑡 ∈{_ 1 _, . . . , 𝑇 }_ guarantees the consistency of the pressure decrease. 

However, the algorithm in this thesis used to solve MINLP performs better if the given MINLP has as few nonlinearities as possible. For this purpose, we replace the nonlinear constraints (2.15) by including a binary variable _𝑦𝑎𝑡 ∈{_ 0 _,_ 1 _}_ to determine the direction of the flow in valve _𝑎_ and time _𝑡_ . The flow rate _𝑄𝑎𝑡_ is not negative if _𝑦𝑎𝑡_ = 1 and not positive if _𝑦𝑎𝑡_ = 0. Note that in case of _𝑄𝑎𝑡_ = 0, the both values for _𝑦𝑎𝑡_ are allowed. Let [Δ _ℎ_<sup>min</sup> _𝑎 ,_ Δ _ℎ_<sup>max</sup> _𝑎_ ] be the domain of Δ _ℎ𝑎𝑡_ and [ _𝑄_<sup>min</sup> _𝑎 , 𝑄_<sup>max</sup> _𝑎_ ] be the domain of _𝑄𝑎𝑡_ with _𝑄_<sup>min</sup> _𝑎 <_ 0 _, 𝑄_<sup>max</sup> _𝑎 >_ 0 (otherwise we need no direction variable any more). Then (2.15) can be replaced by 





In (2.16) we have Δ _ℎ𝑎𝑡_ = _ℎ𝑖𝑡 − ℎ𝑗𝑡 ≥_ 0 _, 𝑄𝑎𝑡 ≥_ 0 if _𝑦𝑎𝑡_ = 1 and Δ _ℎ𝑎𝑡_ = _ℎ𝑖𝑡 − ℎ𝑗𝑡 ≤_ 0 _, 𝑄𝑎𝑡 ≤_ 0 if _𝑦𝑎𝑡_ = 0. Hence (2.15) is equivalent to (2.14) and (2.16). In addition, in case of _𝑄𝑎𝑡_ = 0, the valve is closed completely and the head difference _ℎ𝑖𝑡 − ℎ𝑗𝑡_ is not constrained any more. In our model valves have two types of functionalities: 

- Gate valves. 

For every valve the constraint (2.15) must be fulfilled. Assume in a solution we have _𝑄𝑎𝑡_ = 0 but Δ _ℎ𝑎𝑡̸_ = 0. In this case, we close the valve completely, and at the same time the pressure difference is not controlled any more. It works like a gate to block the flow. 

17

<!-- page 28 -->

_Chapter 2 Modeling Optimal Operation of Water Supply Networks by MINLP_ 

- Pressure decrease valves. 

Again, the consistency constraint (2.15) must be fulfilled. Assume in a solution we have Δ _ℎ𝑎𝑡_ and _𝑄𝑎𝑡_ are both positive or both negative, i.e., water flows through the valve with some pressure loss. In this case, we close the valve partially in order to decrease the pressure with _|_ Δ _ℎ𝑎𝑡|_ . 

##### **Remark 2.2** 

For those constraints in the following discussion which present the network in a single time period, we omit time horizon to simplify the discussion. Note that they have the same form and are appropriate for every time period. 

#### **2.1.4 Real and imaginary flow** 

In Section 2.1.2 we mentioned that we can measure pressure by _head_ H on every node in the network, and in Section 2.1.3 there are _head_ variables _ℎ𝑖𝑡_ defined for the _head_ at node _𝑖_ and in time _𝑡_ , where node _𝑖_ can be a junction with demand (consumer), a junction with no demand, a reservoir, or a tank. Note that pressure really exists in a node only if there is water flowing through it (if it is a junction) or if there is water stored in it (if it is a reservoir or a tank). Since in our model tanks<sup>1</sup> and reservoirs are never empty, the pressure in tank and in reservoir always exists. 

As explained above, different pressure levels at the ends of a pipe induce nonzero flow according to the law of Darcy-Weisbach as given by equation (2.7). However, this only holds if water is indeed present at the high-pressure node. With active elements like closed valves or inactive pumps, pipes have no water flow. In this case, strict enforcement of (2.7) leads to a physically unsound model. 

As an example, consider the subnetwork shown in Figure 2.3 taken from the real-world instance in Figure 3.3 introduced in Section 3.3.1. An elevated tank _𝑡_ 1 is connected to the network via valve _𝑘_ 1. Pipe _𝑠_ 3 leads downwards, i.e., _𝐻𝑗_<sup>0</sup> 2<sup>_> 𝐻_</sup> _𝑗_<sup>0</sup> 1<sup>. Suppose now valve</sup><sup>_𝑘_1 is closed.</sup> By flow balance, _𝑄𝑠_ 3 = 0, and for (2.7) to hold we need _ℎ𝑗_ 1 = _ℎ𝑗_ 2, i.e., the head at _𝑗_ 1 must lie strictly above its geodetic height. In reality, however, the subnetwork functions as if _𝑠_ 3, _𝑗_ 2, _𝑘_ 1, and _𝑡_ 1 were not present, hence _ℎ𝑗_ 1 = _𝐻𝑗_<sup>0</sup> 1<sup>might be a valid state.</sup> 

We call head levels at nodes without flowing water and the flow that would be induced by these head levels according to the law of Darcy-Weisbach _imaginary_ as opposed to _real_ . In the above example, the incorrect assumption was to enforce equation (2.7) although the head at _𝑗_ 2 is imaginary in solutions with closed valve _𝑘_ 1. 

##### **Remark 2.3** 

So far we have not seen this distinction being made in the literature. Although it may be that depending on the structure of the network all head levels can be validly assumed to be real, we believe this to be a potential source for harmful modeling gaps. Note that this distinction is 

1Tanks could be empty in the reality, but in our model, we never let tanks be empty in order to safeguard against the underestimation of consumers’ demands. 

18

<!-- page 29 -->

_2.1 Optimization model_ 



<!-- Start of picture text -->
t1<br>t1<br>j2<br>k1<br>s3<br>s1 s2<br>j1<br><!-- End of picture text -->

**Figure 2.3:** Subnetwork with imaginary flow for closed valve _𝑘_ 1. 

equally necessary for the full-scale operative planning problem and can be made by the same constraints proposed here. 

We introduce a binary variable _𝑧𝑗_ at each node _𝑗 ∈𝒩_ to distinguish between real ( _𝑧𝑗_ = 1) and imaginary ( _𝑧𝑗_ = 0) heads. The variable _𝑧𝑗_ is forced to be 1 if the head is strictly greater than its geodetic height, 



or if flow passes through _𝑗_ , i.e., 



for all _𝑎 ∈ 𝛿_ ( _𝑗_ ). Water supply networks are usually operated such that water sources such as reservoirs and tanks are never completely empty and may be assumed as real, so we set _𝑧𝑗_ = 1 for all _𝑗 ∈ℛ∪𝒯_ . 

Furthermore, we need to model how water is propagated along pipes. If a pipe _𝑖𝑗_ is horizontal then water is present at _𝑖_ if and only if it is present at _𝑗_ , i.e., 



for all _𝑖𝑗 ∈𝒮_ with _𝐻𝑖_<sup>0=</sup><sup>_𝐻_</sup> _𝑗_<sup>0. For pipes with nonzero slope two implications hold. First, if the</sup> geodetically higher node, node _𝑖_ , say, is real, so is the lower node _𝑗_ , 



Second, if the lower node _𝑗_ is real and contains water with higher pressure than _𝐻𝑖_<sup>0, then also</sup><sup>_𝑖_</sup> must be real,

<!-- page 30 -->

_Chapter 2 Modeling Optimal Operation of Water Supply Networks by MINLP_ 

Finally, we enforce equation (2.7), the law of Darcy-Weisbach, between (and only between) real nodes by 

and 



for all pipes _𝑎_ = _𝑖𝑗 ∈𝒮_ . 

##### **Remark 2.4** 

Note that both in reality and in our model a node may be real in spite of zero flow through the node: _𝑧𝑗_ = 1 and _𝑄𝑎_ = 0 for all _𝑎 ∈ 𝛿_ ( _𝑗_ ). As an example, imagine an additional, closed valve at node _𝑗_ 1 in Figure 2.3, while valve _𝑘_ 1 is open. Then pipe _𝑠_ 3 would be completely filled with water from the tank, hence nodes _𝑗_ 1 and _𝑗_ 2 would be real. At the same time, the water column in the pipe yields pressure _ℎ𝑗_ 1 = _ℎ𝑗_ 2 and so the law of Darcy-Weisbach is satisfied by zero flow, _𝑄𝑠_ 3 = 0. 

#### **2.1.5 Objective** 

Because of constraints (2.9), Δ _ℎ𝑝𝑡_ in objective (2.24) can be replaced by Δ _𝐻𝑝_<sup>max</sup> _− 𝑐𝑝𝑄_<sup>2</sup> _𝑝𝑡_<sup>. The</sup> energy cost per time unit (second) of pump _𝑝_ in time _𝑡_ is presented [Epa] as 



Since _𝜅𝑡, 𝜌, 𝑔,_ Δ _𝐻𝑝_<sup>max</sup> and _𝑐𝑝_ are constant and the value of _𝜂𝑝𝑡_ depends only on _𝑄𝑝𝑡_ , _𝐶𝑝𝑡_ is a univariate function of _𝑄𝑝𝑡_ . 

The goal is to minimize the sum of the energy cost from pumps and the cost of water from reservoirs as well as the “cost”, i.e., the number of pump switches. The objective is therefore 



Consider _𝜂𝑝𝑡_ again, which is the denominator of _𝐶𝑝𝑡_ . The efficiency curve of efficiency versus flow rate can be approximated with three segments, see the example in Figure 2.2 again. If the flow rate is very small, e.g., _< 𝑄𝑝_ 1 or very big, e.g., _> 𝑄𝑝_ 2, the efficiency is then very low which implies that the energy cost _𝐶𝑝𝑡_ is very high. For this purpose, we restrict the flow rate further into the interval [ _𝑄𝑝_ 1 _, 𝑄𝑝_ 2]. After that, we need only one segment for the efficiency curve. Since the segment is almost parallel to the x-axis, we can handle the efficiency as a constant. For that, we should make slight change to _𝑄_<sup>min</sup> _𝑝_ and _𝑄_<sup>max</sup> _𝑝_ which are the lower and upper bound of the flow rate and used in (2.10). Note that the first part and the third are linear, which are convex and concave, with the concave function Δ _𝐻𝑝_<sup>max</sup> _𝑄𝑝𝑡 − 𝑐𝑝𝑄_<sup>3</sup> _𝑝𝑡_<sup>, we have a concave objective.</sup> 

20

<!-- page 31 -->

_2.1 Optimization model_ 

Although the objective contains several parts, we need not to handle the optimization problem as a multiobjective optimization problem, since there is real cost in every part of the objective. More details about multiobjective optimization can be found in [Ehr05]. 

An equivalent objective to (2.24) is 



which is linear. 

#### **2.1.6 Summary of the model** 

Let TP = _{_ 1 _, . . . , 𝑇 }_ be the set of all time periods. The complete nonconvex MINLP now reads 

The original objective (2.24) is nonlinear, which is also nonconvex. The further nonlinear constraints are quadratic constraints (2.7) as well as constraints (2.9). Except for these, all other constraints are linear. For integrality conditions there are binary variables _𝑥𝑝𝑡_ for pump status, binary variables _𝑦𝑎𝑡_ for flow direction in valves as well as binary variables _𝑧𝑖𝑡_ which denote if the head is real or imaginary. 

21

<!-- page 32 -->

_Chapter 2 Modeling Optimal Operation of Water Supply Networks by MINLP_ 

### **2.2 Reformulation and presolving** 

This section outlines a set of straightforward problem-specific presolving steps that help to reduce both size and difficulty of given instances of type (2.26). The reductions explained in the following are exact in the sense that a feasible solution is cut off only if another essentially identical solution remains. 

#### **2.2.1 Contracting subsequent pipes** 

Suppose a zero demand junction _𝑗_ is incident with two pipes, one entering _𝑖𝑗_ , and one leaving _𝑗𝑘_ . Flow balance enforces _𝑄𝑖𝑗_ = _𝑄𝑗𝑘_ =: _𝑄_<sup>˜</sup> and if nonzero flow passes through _𝑗_ the DarcyWeisbach equations read _ℎ𝑖 − ℎ𝑗_ = _𝜆𝑖𝑗_ sgn( _𝑄_<sup>˜</sup> ) _𝑄_<sup>˜2</sup> and _ℎ𝑗 − ℎ𝑘_ = _𝜆𝑗𝑘_ sgn( _𝑄_<sup>˜</sup> ) _𝑄_<sup>˜2</sup> . These two constraints are equivalent to 



and 



We want to exploit this to replace pipes _𝑖𝑗_ and _𝑗𝑘_ by a new, aggregated pipe _𝑖𝑘_ with friction coefficient _𝜆𝑖𝑗_ + _𝜆𝑗𝑘_ and consequently remove junction _𝑗_ from the network. 

In case nonzero flow _𝑄_<sup>˜</sup> _̸_ = 0 is guaranteed to pass through the pipe, we only need to ensure satisfiability of _ℎ𝑗_ ⩾ _𝐻𝑗_<sup>0by</sup> 



To account for _𝑄_<sup>˜</sup> = 0, however, we need to keep variable _𝑧𝑗_ in the model, since it may be zero even if _𝑧𝑖_ = _𝑧𝑘_ = 1. (As an example consider the case that junction _𝑗_ is located much higher than _𝑖_ and _𝑘_ and can hence block flow even if water is available at _𝑖_ and _𝑘_ .) 

Darcy-Weisbach holds if and only if all three nodes _𝑖_ , _𝑗_ , and _𝑘_ have real head, i.e., constraint (2.22) becomes 



Constraints ((2.17) _−_ (2.21)) involving _𝑧𝑗_ remain unchanged. To ensure (2.27) if _𝑗_ is real, we add constraint 



The cases of two pipes entering or leaving a zero demand junction work analogously. Pipe sequences with several inner nodes _𝑖𝑗_ 1 _, 𝑗_ 1 _𝑗_ 2 _, . . . , 𝑗𝑁 𝑘_ can be treated similarly – for each inner node we only need to add its _𝑧_ variable to ((2.22)a) and include constraint (2.28). 

Note that these presolving steps do not just yield a smaller problem, but most importantly removes nonlinear equations of type (2.7). 

22

<!-- page 33 -->

_2.2 Reformulation and presolving_ 







<!-- Start of picture text -->
(a) Before contracting (b) After contracting<br><!-- End of picture text -->

**Figure 2.4:** Contracting pipe sequences 

#### **2.2.2 Breaking symmetry in pump stations** 

As we mentioned in Section 2.1, in our model we have only pump stations whose pumps are connected in parallel, see example in Figure 2.1a. For pump _𝑝𝑖_ and pump _𝑝𝑗_ in the same pump station, we say that _𝑝𝑖_ can replace _𝑝𝑗_ if _𝑝𝑖_ and _𝑝𝑗_ have the same characteristic curve and the domain of the flow rate of _𝑝𝑗_ is contained in the domain of the flow rate of _𝑝𝑖_ . Further if _𝑝𝑖_ and _𝑝𝑗_ have the same domain of flow rate, they can replace each other, in this case we say _𝑝𝑖_ and _𝑝𝑗_ are equivalent. For an arbitrary pump configuration Ψ1 which sets _𝑝𝑖_ inactive and sets _𝑝𝑗_ active in time _𝑡_ , we can easily find another pump configuration Ψ2 which makes small changes to Ψ1: set _𝑝𝑖_ active and set _𝑝𝑗_ inactive in time _𝑡_ . These two pump configurations are apparently equivalent except for the pump status of _𝑝𝑖_ and _𝑝𝑗_ . In this case, we call Ψ1 and Ψ2 symmetric pump configurations. 

Let _𝑎 ∈ℱ_ be a pump station which contains pumps _ℱ𝑎_ = _{𝑝_ 1 _, 𝑝_ 2 _, . . . , 𝑝𝑛}, 𝑛 ≥_ 2 _, 𝑛 ∈_ N. Let _{𝑖_ 1 _, 𝑖_ 2 _, . . . , 𝑖𝑠} ⊆{_ 1 _,_ 2 _, . . . , 𝑛},_ 2 _≤ 𝑠 ≤ 𝑛_ be an index set of pumps (we call it also priority set) in _ℱ𝑎_ and for each _𝑗,_ 1 _≤ 𝑗 ≤ 𝑠 −_ 1, pump _𝑝𝑖𝑗_ can replace pump _𝑝𝑖𝑗_ +1. In order to avoid symmetric pump configurations, we set priority to these pumps: for every _𝑘 ∈_ N with 1 _≤ 𝑘 ≤ 𝑠 −_ 1, pump _𝑝𝑖𝑘_ can only be set to be active if at the same time all _𝑝𝑖𝑞_ have been set to be active, _𝑞 ∈_ N, _𝑘< 𝑞 ≤ 𝑠_ . Let _𝑥𝑝𝑖𝑗 𝑡 ∈{_ 0 _,_ 1 _}_ be the pump status of pump _𝑝𝑖𝑗_ in time _𝑡_ where 1 means active and 0 means inactive, after setting the priority of pump status we have 



In Model (2.26), one part of the objective (2.24) is to minimize the number of pump switches. Since changing the pump status locally can change the number of pump switches, we are concerned if the priority set of pumps can violate the optimality of Model (2.26). 

##### **_Theorem 2.5_** 

_Let_ Ψ1 _be a pump configuration corresponding to an optimal solution 𝑠_ 1 _of Model (2.26). There exists a pump configuration_ Ψ2 _which also corresponds to an optimal solution 𝑠_ 2 _and fulfills all priority requirements (2.29) of pumps._ 

**Proof.** We assume that Ψ1 does not fulfill all priority requirements of pumps, otherwise we need only to set Ψ2 := Ψ1. 

Let _𝑡_ be time with _𝑡 ∈{_ 1 _, . . . , 𝑇 }_ . For every given priority set _{𝑖_ 1 _, 𝑖_ 2 _, . . . , 𝑖𝑠}_ of pumps to a pump station, we count how many of them in Ψ1 have been set to be inactive in time _𝑡_ . Let _𝑟_ 

23

<!-- page 34 -->

_Chapter 2 Modeling Optimal Operation of Water Supply Networks by MINLP_ 

be the number of inactive pumps in this priority set in time _𝑡_ , we then set the first _𝑟_ pumps in this priority set for Ψ2 to be inactive and the rest of them to be active. For pumps which appear in none of the priority sets, we copy the status of Ψ1 into Ψ2. Thus Ψ2 is a pump configuration corresponding to a feasible solution _𝑠_ 2 which may contain different number of pump switches to _𝑠_ 1. 



Now we only need to prove that the number of pump switches in Ψ2 is not more than the number of pump switches in Ψ1. For every time _𝑡_ and every priority set _{𝑖_ 1 _, 𝑖_ 2 _, . . . , 𝑖𝑠}_ , let _𝑟_ 1 be the number of inactive pumps in this priority set in time _𝑡_ and _𝑟_ 2 be the number of inactive pumps in this priority set in time _𝑡_ + 1. Then the number of pump switches of all pumps in this priority set is at least _|𝑟_ 1 _− 𝑟_ 2 _|_ . Since Ψ2 has set the first _𝑟_ 1 pumps inactive in time _𝑡_ and set the first _𝑟_ 2 pumps inactive in time _𝑡_ + 1, the number of pump switches is exactly _|𝑟_ 1 _− 𝑟_ 2 _|_ . Hence _𝑠_ 2 has not more pump switches than _𝑠_ 1, the optimality of _𝑠_ 1 follows that _𝑠_ 2 is optimal. _2_ 

As a result, solving Model (2.26) with priority sets does not affect its optimality and the priority set (2.29) reduces the search space for feasible choices of active pumps significantly from 2<sup>_𝑠_</sup> to _𝑠_ + 1. Solving MINLP needs branching on integer variables in general, the priority sets can decrease the number of branching. 

#### **2.2.3 Contracting pipe-valve-sequences** 

Suppose a pipe _𝑖𝑗 ∈𝒮_ and a valve _𝑗𝑘 ∈𝒱_ are connected by a zero demand junction _𝑗_ . Flow balance enforces _𝑄𝑖𝑗_ = _𝑄𝑗𝑘_ =: _𝑄_<sup>˜</sup> . Figure 2.5 shows the feasible values of pressure loss _ℎ𝑘 − ℎ𝑖_ versus _𝑄_<sup>˜</sup> . While the Darcy-Weisbach equation forces the pressure loss along the pipe onto the dashed line, the valve allows for larger pressure loss in absolute value. The feasible region is hence a union of two convex sets, the dotted area for backward flow and the shaded area for forward flow. 

This can be exploited replacing pipe _𝑖𝑗_ and valve _𝑗𝑘_ by a new arc _𝑎_ = _𝑖𝑘_ and relaxing valve constraints (2.16a) and (2.16b) and pipe constraints (2.7) and (2.22) to 



for flow direction as before, 



for the minimum pressure loss, and 



24

<!-- page 35 -->

_2.2 Reformulation and presolving_ 



<!-- Start of picture text -->
hk − hi<br>q ˜<br><!-- End of picture text -->

**Figure 2.5:** Feasible values of pressure loss versus flow through a pipe-valve-sequence _𝑖𝑗 ∈𝒮_ , _𝑗𝑘 ∈𝒱_ . 

and 



for the relaxed Darcy-Weisbach equation. 

This reduction replaces the nonconvex, nonconcave constraint (2.7) by a convex quadratic constraint ((2.7)a). Again, other combinations of arc directions work analogously. 

#### **2.2.4 Fixing and propagating** _𝑧_ **variables** 

At junctions with nonzero demand, flow balance requires nonzero flow on at least one incident arc. Trivially, (2.18) implies that the head is real: 



Using these fixings and the water sources known to be real, some of the constraints ((2.19) _−_ (2.21)) may then become redundant or can be used to fix further _𝑧_ variables to one. 

#### **2.2.5 Handling special cases for junctions without demand** 

In Section 2.1.4 we mentioned that for a given zero demand junction _𝑖_ we can only require that its head _𝐻𝑖𝑡_ is no less than its geodetic height _𝐻_<sup>¯</sup> _𝑖_ if the head is real, i.e., there is nonzero flow through it. There is an example shown in Figure 2.3 that the constraint _𝐻𝑖𝑡 ≥ 𝐻_<sup>¯</sup> _𝑖_ may change the optimal value if _𝐻𝑖𝑡_ is imaginary. For this, our solution is including a binary variable which denotes if the head is real or imaginary and then using constraints ((2.17)-(2.22)). Now we want to find some special cases for the given junction _𝑗_ and prove in these cases binary variable _𝑧𝑗𝑡_ as well as constraints ((2.17)-(2.22)) for junction _𝑗_ from Model (2.26) are redundant: 

25

<!-- page 36 -->

_Chapter 2 Modeling Optimal Operation of Water Supply Networks by MINLP_ 

- Assume that we have a pipe _𝑎_ whose two connected nodes are _𝑗_ 1 and _𝑗_ 2. Node _𝑗_ 1 is a zero demand junction and besides _𝑎_ , _𝑗_ 1 is only connected with another arc that is not a pipe. In addition, the geodetic height of _𝑗_ 1 is not higher than the geodetic height of _𝑗_ 2, namely _𝐻𝑗_<sup>0</sup> 1<sup>_< 𝐻_</sup> _𝑗_<sup>0</sup> 2<sup>. Otherwise, in case of</sup><sup>_𝐻_</sup> _𝑗_<sup>0</sup> 1<sup>_≥𝐻_</sup> _𝑗_<sup>0</sup> 2<sup>, (2.20) is applicable.</sup> Consider the case _𝑧𝑗_ 2 = 1, _𝐻𝑗_<sup>0</sup> 1<sup>_<𝐻_</sup> _𝑗_<sup>0</sup> 2<sup>follows then flow has enough pressure to reach</sup> node _𝑗_ 1. Then we have _𝑧𝑗_ 1 = 1. On the other hand, if _𝑧𝑗_ 2 = 0, flow balance follows that _𝑄𝑎_ = 0. In this case we have _𝑧𝑗_ 1 = 0. Then we can add the valid constraint 



to Model (2.26). 

- Very similar to the case above, assume that we have a pipe _𝑎_ whose two nodes are _𝑗_ 1 and _𝑗_ 2. _𝑗_ 2 is a zero demand junction and besides _𝑎𝑗_ 2 is only connected with another arc but not a pipe. We assume further that the geodetic height of _𝑗_ 1 is much higher than the geodetic height of _𝑗_ 2, namely _𝐻𝑗_<sup>0</sup> 1<sup>_≫𝐻_</sup> _𝑗_<sup>0</sup> 2<sup>.“Much higher” means here</sup><sup>_𝐻_</sup> _𝑗_<sup>0</sup> 1<sup>_−𝐻_</sup> _𝑗_<sup>0</sup> 2<sup>_>_(</sup><sup>_𝑄_</sup> _𝑎𝑡_<sup>max</sup> )<sup>2</sup> . Assume for some reason we know that the flow direction in _𝑎_ must be from _𝑗_ 1 to _𝑗_ 2. If the head in _𝑗_ 1 is real with _𝑧𝑗_ 1 = 1, then flow is reachable to _𝑗_ 2 which means _𝑧𝑗_ 2 = 1. On the other hand, if _𝑧𝑗_ 2 = 0, flow balance follows that _𝑄𝑎_ = 0. In this case we have _𝑧𝑗_ 1 = 0. Then we can add the valid constraint 



to Model (2.26). 

The simplification techniques above either focus on the reduction of network size which leads to an MINLP with fewer constraints and variables, or focus on changing the structure of integrality and nonlinearity of the Model. Both do not change the feasibility and the optimality of the original model and make the MINLP easier to solve. 

26

<!-- page 37 -->

_2.2 Reformulation and presolving_ 



**Figure 2.6:** Special cases for junctions without demand 

27

<!-- page 38 -->



<!-- page 39 -->

# **Chapter 3** 

# **Solving Optimal Operation of Water Supply Networks in a Fixed Point of Time** 

The full-scale optimal operation task typically covers the time span of one day with hourly demand forecasts for each consumer and comprises the decision when and which pumps are switched on and off, when and which tanks are filled for storage (typically at low demand), when they are deflated again (typically at peak demand), and where water is obtained. 

In this chapter, we focus on solving a stationary version of the planning problem to _𝜀_ -global optimality: Given fixed starting levels of tanks and constant demands of consumers, compute a pump configuration and a feasible flow through the network such as to minimize the variable operational cost incurred by purchase of energy and water. Although this alone does not address the full operative planning task, it arises naturally, e.g., as one-period subproblem in a time-discretized formulation. In heuristic or decomposition-based solution approaches these subproblems may have to be solved iteratively. Not least, the ability to compute proven optimal solutions to these stationary models can help in evaluating and improving heuristic solution techniques. 

The content of Chapter 3 has already be published in [GHHV12]. This chapter is organized as follows. Section 3.1 gives the static model of the optimal operation problem as a _mixed-integer nonlinear program_ (MINLP) which is the static version of the dynamic model introduced in Section 2.1. Section 3.2 explains how this can be solved to globally proven optimality gaps. Section 3.3 presents results of computational experiments conducted on real-world instances provided by our industry partner Siemens AG, Corporate Technology, Modeling, Simulation & Optimization.<sup>1</sup> Finally, Section 3.4 contains concluding remarks. 

### **3.1 The model in a fixed point of time** 

The goal of this chapter is to optimize the operation of a water supply network at a fixed point in time. Given filling levels of tanks and demands of consumers we wish to compute a feasible flow through the network such as to minimize the variable operational cost incurred by purchase of energy and water. In the following, we model this problem as a nonconvex _mixed-integer nonlinear program_ (MINLP). 

> 1http://www.ct.siemens.com/ 

29

<!-- page 40 -->

_Chapter 3 Solving Optimal Operation of Water Supply Networks in a Fixed Point of Time_ 

**Table 3.1:** Variables of the optimization model. 

|variable|interpretation|
|---|---|
|_ℎ𝑗_|pressure potential (head) at node_𝑗∈𝒩_[_𝑚_]|
|Δ_ℎ𝑎_|pressure increase/decrease at pump or pipe_𝑎∈𝒫∪𝒮_[_𝑚_]|
|_𝑄𝑎_|volumetric flow rate in arc_𝑎∈𝒜_[_𝑚_<sup>3</sup>_/𝑠_]|
|_𝑄𝑤_|volumetric outflow rate from water source_𝑤∈𝒲_[_𝑚_<sup>3</sup>_/𝑠_]|
|_𝑥𝑝_|binary indicator whether pump_𝑝∈𝒫_is switched on|
|_𝑦𝑣_|binary indicator for direction of valve_𝑣∈𝒱_|
|_𝑧𝑗_|binary indicator whether head at node_𝑗∈𝒩_is real|



The main difference between the static model and the dynamic model introduced in Section 2.1 is the behavior of tanks. In the dynamic case we consider that the filling level of tanks changes by time and flow. However, for the model in a fixed point of time, we assume that the filling level will not change, then it works as a reservoir. For that we define then the set of water sources _𝒲_ = _𝒯∪ℛ_ which contains all tanks and reservoirs. For every water source _𝑤 ∈𝒲_ , _𝑄𝑤_ denotes the outflow from _𝑤_ , then for the flow balance we have 



Without consideration of time _𝑡_ , Table 3.1 summarizes the variables used in our static optimization model. The complete nonconvex MINLP now reads 



As we discussed before, it features two types of nonlinearities, the Darcy-Weisbach equation (2.7) along each pipe and the energy consumption of pumps in (2.23), both of which are nonconvex. Together with the discrete states encoded in the binary variables this yields a highly nonconvex solution space. 

30

<!-- page 41 -->

_3.2 Global solution approach_ 

### **3.2 Global solution approach** 

The problem formulation given in the previous section is a nonconvex MINLP. Its combination of discrete and continuous nonconvexities – binary decision variables for pump status, valve direction, and imaginary flow plus nonconvex nonlinear terms (2.7) and (2.23) – results in a challenging optimization problem. In the following we describe how well-known algorithmic techniques can be applied to solve them to _𝜀_ -global optimality. 

#### **3.2.1 Branch-and-bound** 

A common methodology to handle nonconvex optimization problems is _branch-and-bound_ [LD60], where the problem is successively divided into smaller subproblems until the individual subproblems are sufficiently easy to solve. Additionally, bounding is used to detect early whether improving solutions can be found in a subproblem and avoid enumerating suboptimal parts of the feasible region. Thereby, bounds on the optimal objective function value are computed from a computationally tractable relaxation of the current subproblem. 

For nonconvex MINLPs, typically an efficiently solvable convex (linear or nonlinear) relaxation is used for _bounding_ , obtained by dropping integrality conditions and replacing nonconvex nonlinear functions by convex estimators [TS04]. _Branching_ (problem division) is done with respect to either discrete variables that take a fractional value in the relaxation’s solution or variables that appear in violated nonconvex constraints. The purpose of the latter is that a reduction of a variable’s domain yields tighter convex estimators, which in turn may allow to cut off the infeasible solution from the relaxation. 

Solvers that implement branch-and-bound algorithms for general MINLPs are BARON [TS04], Couenne [BLLMW09], LINDO API [LS09], and SCIP [Ach09; Vig12] etc. By default, all of them employ a linear relaxation. 

We used the solver SCIP, a framework for solving constraint integer programs by a branch-andbound algorithm. Arguably, from the solvers listed above, it provides the strongest support for solving mixed-integer programs (MIPs), which is necessary to address the combinatorial aspect of our optimization problem. Its state-of-the-art MIP features include cutting plane separators, primal heuristics, domain propagation algorithms, and support for conflict analysis [Ach07; Ach09]. SCIP has been extended to handle also nonlinear constraints since a few years [BHV12; Vig12]. 

#### **3.2.2 Outer approximation** 

For the nonlinear functions _𝑄𝑎 ↦→ 𝜆𝑎_ sgn( _𝑄𝑎_ ) _𝑄_<sup>2</sup> _𝑎_<sup>from constraint (2.7) and</sup><sup>_𝑄𝑝↦→_Δ</sup><sup>_𝐻_</sup> _𝑝_<sup>max</sup> _𝑄𝑝 − 𝑐𝑝𝑄_<sup>3</sup> _𝑝_<sup>from constraint (2.23), SCIP generates a linear outer approximation along their convex and</sup> concave envelopes. If the relaxation’s solution violates nonlinear constraints, the outer approximation is tightened by branching on the flow variables _𝑄𝑎_ and _𝑄𝑝_ . For _𝑄𝑎 ↦→ 𝜆𝑎_ sgn( _𝑄𝑎_ ) _𝑄𝑎_<sup>2,</sup> this is illustrated in Figure 3.1. For further details, we refer to [Vig12]. 

31

<!-- page 42 -->

_Chapter 3 Solving Optimal Operation of Water Supply Networks in a Fixed Point of Time_ 



<!-- Start of picture text -->
1.0 1.0 1.0<br>0.5 0.5 0.5<br>0.0 0.0 0.0<br>�0.5 �0.5 �0.5<br>�0.5 0.0 0.5 1.0 f �0.5 0.0 0.5 1.0 f �0.5 0.0 0.5 1.0 f<br><!-- End of picture text -->

**Figure 3.1:** Linear outer approximation of the nonlinear function _𝑄𝑎 ↦→ 𝜆𝑎_ sgn( _𝑄𝑎_ ) _𝑄_<sup>2</sup> _𝑎_<sup>and the effect of</sup> branching on _𝑄𝑎_ . 

To improve performance, SCIP uses the constraints to propagate a reduction in one variable’s domain to other variables. For example, if the bounds on variable Δ _ℎ𝑎_ in constraint Δ _ℎ𝑎_ = _𝜆𝑎_ sgn( _𝑄𝑎_ ) _𝑄_<sup>2</sup> _𝑎_<sup>are reduced to [Δ</sup><sup>_ℎ𝑎_</sup> _<u>,</u>_ Δ _ℎ𝑎_ ], the bounds of _𝑄𝑎_ can be tightened to 



which allows for a tighter linear outer approximation. Similarly, tighter bounds for Δ _ℎ𝑎_ may be deduced from domain reductions for _𝑄𝑎_ . 

#### **3.2.3 Primal solutions** 

Although in theory, it suffices to collect feasible solutions of the relaxation at leaves of the branchand-bound tree, in practice, it is highly beneficial to apply heuristic procedures interleaved with the global search. Finding good solutions early in the search allows the user to stop the solution early if he is already satisfied with the achieved solution quality. Algorithmically, better primal bounds allow the branch-and-bound tree to be pruned earlier and can hence improve solver performance. 

SCIP uses several primal heuristics to find feasible solutions early in the search. First, SCIPs default MIP primal heuristics [Ber06; Ber14] are applied to find a point that is feasible for the linear relaxation plus the integrality requirements, but may violate some of the nonlinear constraints. Subsequently, the binary variables ( _𝑥_ , _𝑦_ , _𝑧_ ) are fixed to their value in this solution and the resulting nonlinear program (NLP) is solved to local optimality using Ipopt [WB06]. If the NLP is feasible, any solution is also feasible for the original MINLP. 

Second, SCIP employs various large neighbourhood search heuristics extended from MIP to MINLP [Ber06; BHPV11; Ber14] or specifically designed for MINLP [BG10; BG12]. These heuristics use the relaxation solution or previously found feasible solutions to construct a hopefully easier sub-MINLP by restricting the search space, e.g., via variable fixings. The reduced problem is then partially solved by a separate SCIP instance. 

32

<!-- page 43 -->

_3.3 Computational experiments_ 



<!-- Start of picture text -->
tank04 pipe35 junction31 tank01<br>junction21 pipe23 junction22<br>pipe33 junction30 pipe32<br>junction29 Pipe_P12 J_P12 pump12 tank02_2tank02 tank03_2tank03 junction33<br>pipe31 junction24 Pipe_P09 Pipe_P10 J_P09 J_P10 pump10 pump09 junction23 pipe29 pipe30<br>Pipe_P11 J_P11 pump11<br>junction32 pipe34 junction16<br>J_P7 J_P6 J_P4 J_P2 Pipe_P7Pipe_P6 Pipe_P4Pipe_P2 pipe10 junction20 pipe14 pipe13 valve05<br>pump01 pump02 pump03 pump04<br>reservoir01 junction10<br>junction01 pipe016 pipe11 junction18 pipe17 junction19<br>pump08 pump07 pump06 pump05<br>J_P8 J_P5 J_P3 J_P1 Pipe_P8 Pipe_P5 Pipe_P3Pipe_P1 pipe15 junction15 pipe12 junction11 Junction12<br>junction13<br>junction14<br>pipe24<br>valve04<br>valve07<br>valve02 valve03<br>pipe22<br>valve06<br>pipe18<br>pipe19<br>pipe20 pipe21<br><!-- End of picture text -->

**Figure 3.2:** Schematic diagram of water supply network n25p22a18 with 25 nodes (1 reservoir, 4 tanks, 20 junctions), 4 consumers, 22 pipes, 12 pumps, and 6 valves. 

### **3.3 Computational experiments** 

#### **3.3.1 Instances** 

This section presents the results of our computational experiments on two networks provided by our industry partner Siemens AG. Figure 3.2 shows a small water supply network n25p22a18 on 25 nodes (1 reservoir, 4 tanks, 20 junctions), 4 consumers, 22 pipes, 12 pumps, and 6 valves. The second network n88p64a64 on 88 nodes (15 reservoirs, 11 tanks, 62 junctions), 22 consumers, 64 pipes, 55 pumps, and 9 valves is depicted in Figure 3.3. Each network comes with hourly demand forecast for one day. Both are real-world water supply networks. 

#### **3.3.2 Experimental setup** 

The goal of our experiments was to investigate whether and how fast the stationary version of the operative planning problem in form of the MINLP model (3.2) can be solved to _𝜀_ -global optimality and to evaluate the computational impact of the presolving reductions described in Section 2.2. 

Exemplarily, we selected the demand forecasts for 0-1 am (low demand), 6-7 am (first peak demand), 12-1 pm (medium demand), and 6-7 pm (second peak demand). The results for these scenarios were representative for the other hours. 

For the tank levels, we considered two scenarios. In the _medium tank level scenario_ , we assume all tanks to be half-full; in this case, a large portion of the demand may be satisfied by emptying the tanks only, without significant pump activity. However, such a solution will 

33

<!-- page 44 -->

_Chapter 3 Solving Optimal Operation of Water Supply Networks in a Fixed Point of Time_ 



**Figure 3.3:** Schematic diagram of water supply network instance n88p64a64 with 88 nodes (15 reservoirs, 11 tanks, 62 junctions), 22 consumers, 64 pipes, 55 pumps, and 9 valves. 

be very greedy and also the difficulty of the MINLPs may be reduced. Therefore, for a second test, we select the tanks that—if the first solution was implemented—would run empty first and set them to their minimum filling level, hence only allowing for inflow into these tanks; for network n25p22a18 we reset the first, for n88p64a64 we reset the first four tanks that would run empty to their minimum filling levels. We refer to this as _low tank level scenario_ . 

For our experiments we solely used academic software that is available in source code. We ran SCIP 2.1.1 [Sci] with SoPlex 1.6.0 [Sop] as LP solver, Ipopt 3.10.1 [Ipo] as NLP solver, CppAD 20110101.5 [Cpp] as expression interpreter for evaluating nonlinear functions, and Zimpl 3.2 [Zim] as modeling language. SCIP was run with default settings and a time limit of one hour. We conducted the experiments on an AMD Opteron 6174 with 2.2 GHz and 128 GB RAM. Note that the computations were executed before the result has been published in [GHHV12]. Since all MINLP instances have been solved within time limit, we do not repeat the computations again. All other computations in this thesis have been finished with the recent version of SCIP. 

#### **3.3.3 Computational results** 

First, we evaluate the impact of the problem-specific presolving steps described in Section 2.2. After these steps new MINLP instances are prepared. Table 3.2 shows how these help to reduce the size of the problems in number of variables “vars”, binary variables “bin”, number of 

34

<!-- page 45 -->

_3.3 Computational experiments_ 

**Table 3.2:** Problem sizes without and with problem-specific presolving as described in Section 2.2. 

|network|wi|thout p|resolvin|g|w|ith pr|esolvin|g|
|---|---|---|---|---|---|---|---|---|
||vars|bin|cons|nlin|vars|bin|cons|nlin|
|n25p22a18|145|28|332|42|139|24|322|40|
|n88p64a64|561|99|1098|171|542|81|982|170|



constraints “cons” and number of nonlinear constraints “nlin”. Note that the problem reductions apply to the structure of the network and are independent of demand forecast or tank levels. The numbers given are computed before applying SCIP’s presolving. Fixed variables and bound constraints are not counted. The largest reduction occurs in the number of binary variables, which are reduced by 14% and 18%, respectively. The number of nonlinear constraints is only slightly reduced. 

Table 3.3 compares running times and number of branch-and-bound nodes explored by SCIP when solving to optimality with a tolerance of 10<sup>_−_6</sup> . It can be seen that the scenarios for the smaller instance n25p22a18 can all be solved within one second and can only improve minimally when using presolving. The most difficult instances are the low tank level scenarios for the larger network n88p64a64. Here, both solution time and number of branch-andbound nodes decrease drastically when applying presolving. Due to smaller branch-and-bound trees, the instances are solved faster by a factor between 3.8 and 89.5. The only slowdown occurs on “0-1 am med” and “6-7 am med” because SCIP’s primal heuristics do not find the optimal solution at the root node anymore. Nevertheless, these are solved within less than two seconds. All in all, the presolving steps presented in Section 2.2 proved highly beneficial in our experiments. 

Finally, Table 3.4 presents our computational results for the presolved instances in more detail. From column “objval” listing the objective value of the optimal solution found, we can confirm the expectation that the low tank level scenarios always require more pumps being active, except for demand “6-7 pm” in n25p22a18, where the objective value remains at the same level. In all cases, the “low” scenarios take at least as long as the “med” scenarios. In particular for n88p64a64, this seems to explain why the “med” scenarios are computationally much easier: a solution with no active pumps is feasible and can be found and proven to be optimal very fast. 

The last three columns analyze the solution progress in more detail, giving the time to find a first feasible solution, the time to achieve a proven primal-dual gap of 5%, and the time until an optimal solution is found. A gap of 5% is always reached within 2.4 seconds except for n88p64a64 “12-1 pm low”, where it takes 16.7 seconds. In almost all cases, the optimal solution is found at the very end of the solution process. For the instance n88p64a64 “6-7 pm low” with longest running time of 104 seconds, however, the situation is reversed: the optimal solution is found already after 1.5 seconds and SCIP spends the remaining time to prove its 

35

<!-- page 46 -->

_Chapter 3 Solving Optimal Operation of Water Supply Networks in a Fixed Point of Time_ 

**Table 3.3:** Running times and number of branch-and-bound nodes to optimal solution without and with presolving as described in Section 2.2. 

||scenar|io|without p|resolving|with pr|esolving|
|---|---|---|---|---|---|---|
||demands|tanks|time|nodes|time|nodes|
||0-1 am|med|0.7s|247|0.4s|67|
|||low|0.9s|663|0.8s|85|
|18|6-7 am|med|0.6s|219|0.4s|60|
|2a||low|1.0s|478|0.8s|77|
|5p2|12-1 pm|med|0.5s|76|0.6s|76|
|n2||low|1.0s|239|0.9s|172|
||6-7 pm|med|0.5s|54|0.5s|80|
|||low|0.4s|54|0.5s|80|
||0-1 am|med|0.4s|1|1.1s|75|
|||low|11.2s|3518|1.1s|16|
|64|6-7 am|med|0.6s|1|1.6s|181|
|4a||low|595.4s|334128|12.8s|5495|
|8p6|12-1 pm|med|3.6s|1044|2.4s|430|
|n8||low|1941.4s|1195329|21.7s|6738|
||6-7 pm|med|4.2s|1413|1.0s|85|
|||low|399.8s|236966|104.0s|64940|



optimality. 

### **3.4 Concluding remarks** 

This chapter has presented a small contribution to the task of optimal, i.e., energy- and costminimal, optimal operation of water supply networks. The research in this chapter has focused on a stationary version of this challenging optimization problem and aimed at _𝜀_ -globally optimal solution techniques. The MINLP model used is detailed in the sense that it incorporates the nonlinear physical laws as well as the discrete decisions involved. 

Through computational experiments on instances from industry, we demonstrated that the stationary models presented can be solved to global optimality within small running times using problem-specific presolving and a state-of-the-art MINLP solution algorithm. On one hand, this verified the correctness of instance data and the modeling; one the other hand, the research in this chapter shows us that we can also hope that we my reach the global optimality to the dynamic model (2.26). 

36

<!-- page 47 -->

_3.4 Concluding remarks_ 

**Table 3.4:** Detailed computational results for water supply networks n25p22a18 and n88p64a64 after presolving as described in Section 2.2. 

||scenar|io||optimalit|y||time||
|---|---|---|---|---|---|---|---|---|
||demands|tanks|objval|time|nodes|first sol|5%gap|best sol|
||0-1 am|med|42.63|0.4s|67|0.2s|0.4s|0.4s|
|||low|64.55|0.8s|85|0.5s|0.6s|0.8s|
|18|6-7 am|med|42.51|0.4s|60|0.2s|0.2s|0.4s|
|2a||low|62.82|0.8s|77|0.5s|0.7s|0.8s|
|p2|12-1 pm|med|60.54|0.6s|76|0.3s|0.6s|0.6s|
|n25||low|72.78|0.9s|172|0.8s|0.8s|0.9s|
||6-7 pm|med|60.54|0.5s|80|0.1s|0.2s|0.5s|
|||low|60.54|0.5s|80|0.1s|0.2s|0.5s|
||0-1 am|med|0|1.1s|75|1.1s|1.1s|1.1s|
|||low|4.45|1.1s|16|0.7s|1.1s|0.7s|
|64|6-7 am|med|0|1.6s|181|1.6s|1.6s|1.6s|
|4a||low|118.76|12.8s|5495|0.6s|0.9s|12.8s|
|8p6|12-1 pm|med|0|2.4s|430|2.4s|2.4s|2.4s|
|n8||low|86.58|21.7s|6738|12.2s|16.7s|21.7s|
||6-7 pm|med|0|1.0s|85|1.0s|1.0s|1.0s|
|||low|51.24|104.0s|64940|0.8s|1.0s|1.5s|



37

<!-- page 48 -->



<!-- page 49 -->

# **Chapter 4** 

# **Acceleration of Solving MINLPs by Symbolic Computation** 

This chapter is concerned with solving a subNLP of the MINLP model (2.26) which corresponds to a subnetwork of the entire network for the optimal operation of pressurized water supply networks. Subnetworks which contain only pipes and junctions yield a constrained nonlinear system (CNS, a nonlinear program without objective). We show how the CNS can be replaced by a single (or a few) nonlinear constraint(s) after variable elimination without changing the feasible region and how faster the MINLPs can be solved after the replacement. 

### **4.1 Introduction and motivation** 

Recall all components contained in a general water supply network. They are pumps in pump stations, valves, pipes, junctions (some are related to customers), reservoirs and tanks. Getting an operation which yields available and reliable water supply is the same as finding a configuration for all pumps and values. From the point view of mathematical programming, a configuration corresponds to fixing those configuration variables with reasonable values. We call the other variables _passive variables_ since we cannot set their values by configurations. These are the variables for pipes, junctions, reservoirs and tanks. Furthermore, reservoirs are usually connected to pumps directly, the outflow from them depends actually on the status of pumps which corresponds to configuration variables. In addition, the fill level of tanks varies with time. It follows that a subnetwork that contains only pipes and junctions can be regarded as a passive and static network. An example of such a subnetwork is shown in Figure 4.1. In this subnetwork, only two junctions are connected with the rest of the network: we call them _joint junctions_ . Variables and constraints which are related to this subnetwork form a constrained nonlinear system (CNS) and a subset of the MINLP for the optimal operation problem. 

During the survey of literature we found some research for the similar subnetworks, mainly focuses on uniqueness of solutions as well as algorithms. Birkhoff et al. [BD56] have already started to observe the uniqueness property in the 1950s. After that, Collins et al. [CCVHLKJL78] presented a pair of different optimization models both of which are equivalent to the CNS. Hence solving CNS is equivalent to solving convex optimization problems. Similarly, Maugis [Mau77] gave a reduction for this particular CNS to a strictly convex problem which always contains a 

39

<!-- page 50 -->

_Chapter 4 Acceleration of Solving MINLPs by Symbolic Computation_ 



<!-- Start of picture text -->
s(in) t(out)<br><!-- End of picture text -->

**Figure 4.1:** A semi-passive subnetwork 

unique solution. Thus the property of unique solvablity has been shown to have a reasonable complexity. Similarly, Ríos-Mercado et al. [RMWSB02] have proved the unique solvablity property for gas networks. A most recent work about algorithmic results for general potentialbased flows can be seen in [GPSSS17]. To compare with the literature above, we prove the unique solvablity property in a topological way. 

Note that the variables in the CNS which also appear in the other constraints of the MINLP are only the variables for the joint junctions. The variables for other junctions and for pipes are passive variables, if these can be eliminated, i.e., there exists an equivalent CNS which contains all variables for the joint junctions while the original and the equivalent CNS both have the same feasible region for the variables of joint junctions. Thus the current CNS can then be replaced by the new CNS in the MINLP. If the new CNS has less variables or even less nonlinearities, the replacement reduces the dimension or the complexity of the original MINLP. In the following we show that we can always reduce the original MINLP by replacing CNSs which are related to such subnetworks by their equivalent CNSs that have some variables eliminated and contain therefore less constraints (nonlinearities). We call the new MINLP _reduced_ MINLP. 

Chapter 4 is organized as follows. Section 4.2 describes a CNS model related to these subnetworks which forms a subproblem of the model introduced in Section 2.1. After that, we prove that the CNS has exactly one unique solution by fixing the value of a selected variable. In addition, for every variable of the CNS, there exists a function which maps the selected variable to this variable. The proof is given in Section 4.2. 

Section 4.3 employs symbolic computation to get these functions. In this section, we design first an algorithm to split the original CNS in several similar polynomial equation systems which are a precondition for symbolic computation. In the following, we eliminate all median variables by computing the Gröbner bases of the corresponding polynomial equation systems and get the function in symbolic form by computing the roots of univariate polynomials. 

Section 4.4 presents results of computational experiments. Unfortunately, the exact functions found in Section 4.3 are so complicated that the MINLP solver SCIP cannot use them directly. However, polynomials with degree 2 can fit these exact univariate functions with quite accept- 

40

<!-- page 51 -->

_4.2 Model_ 

able errors. Instead of using totally exact CNSs to replace the original CNSs to get a reduced MINLP, we use approximated CNSs to get an approximated MINLP. Our computations have verified the correctness of approximated MINLPs and shown that the new MINLPs are much easier to solve. 

### **4.2 Model** 

#### **4.2.1 Network description and classification** 

The network we are observing in this chapter is a connected subnetwork of a water supply network. Let _𝐺_ = ( _𝒩 , 𝒜_ ) be a given water supply network defined in Section 2.1.1. In this chapter we work essentially with subnetworks _𝐺𝑠_ = ( _𝒩𝑠, 𝒜𝑠_ ) _⊂ 𝐺_ with the following properties: 

- _𝒩𝑠 ⊂𝒥⊂𝒩_ contains only _junctions 𝑗_ and _𝒜𝑠 ⊂𝒮⊂𝒜_ contains only _pipes 𝑎_ , 

- For all _𝑖, 𝑗 ∈𝒩𝑠_ , if _𝑎_ = ( _𝑖, 𝑗_ ) _∈𝒜_ , then _𝑎_ is a pipe and _𝑎 ∈𝒜𝑠_ , 

- There are exactly two junctions, say inflow note _𝑠_ and outflow note _𝑡_ , which are connected to the remaining graph, 

- _𝐺𝑠_ is connected. 

We call the graph _𝐺𝑠_ a semi-passive subnetwork. Later we will give the reason for the name. After that, we can define the remaining graph _𝐺_<sup>_′_</sup> = ( _𝒩_<sup>_′_</sup> _, 𝒜_<sup>_′_</sup> ) with _𝒩_<sup>_′_</sup> = ( _𝒩∖𝒩𝑠_ ) _∪{𝑠, 𝑡}_ and _𝒜_<sup>_′_</sup> = _𝒜∖𝒜𝑠_ . 

An example of such a subnetwork is shown in Figure 4.1. In general, we regard the graph as an undirected graph since the flow direction in pipes is not determined. However, for formulating the constraints with mathematical programming we want to define a direction which does not prescribe the direction of flow through this element, but only indicates the meaning of a positive flow. 

Recall the variables and constraints related to this subnetwork which have been introduced in the full MINLP model in Section 2.1.1. Each pipe _𝑎_ carries a signed flow _𝑄𝑎_ and on each junction _𝑗_ , the pressure is measured by head _ℎ𝑗_ . 

##### **Remark 4.1** 

As a tradition for the discussion of the network flow problems, we use _𝑠_ to denote the source node and _𝑡_ for the sink node. As a result, we use _𝑡_<sup>_′_</sup> to denote time in this chapter. 

Our model is a time-expanded network. We consider a planning period of length T (typically one day, i.e., 24 hours) in discrete time, _𝑡_<sup>_′_</sup> = 1 _,_ 2 _, . . . , 𝑇_ with start time _𝑡_<sup>_′_</sup> = 0. In general, the variables _𝑄𝑎𝑡′_ and _ℎ𝑗𝑡′_ are time-dependent. In this chapter, we restrict attention only to these subnetworks. All related constraints are only related to one time period. Note that all constraints which are discussed in this chapter are time-independent. Thus we omit the time _𝑡_<sup>_′_</sup> for all variables to simplify our discussion. 

41

<!-- page 52 -->

_Chapter 4 Acceleration of Solving MINLPs by Symbolic Computation_ 

At each junction _𝑗 ∈𝒩𝑠_ except of the two special nodes _𝑠_ and _𝑡_ , the flow balance equation 



has already been defined in Section 2.1. Junctions with positive demand _𝐷𝑗 >_ 0 correspond to consumers, all others satisfy _𝐷𝑗_ = 0. 

In addition, the total inflow _𝑄𝑠_ into _𝑠_ from the remaining graph can be defined as 



Similarly, the total inflow _𝑄𝑡_ into _𝑡_ from the remaining graph can be defined. With a slight modification of (2.1), we get the flow balance equations for _𝑠_ and _𝑡_ 



where _𝑗_ = _𝑠_ or _𝑗_ = _𝑡_ and _𝐷𝑗_ a constant. Adding flow balance equations (2.1) for all _𝑗 ∈ 𝒩𝑠 ∖{𝑠, 𝑡}_ and (4.1) for _𝑗 ∈{𝑠, 𝑡}_ , it follows then 



Since _𝐷_ is a nonnegative constant, either _𝑄𝑠_ or _𝑄𝑡_ should be nonnegative and one can decide the value of the other. Usually, we regard a nonzero _𝑄𝑠_ or _𝑄𝑡_ to be inflow if they are positive or outflow if they are negative. 

To simplify our discussion, we call _𝑠_ the inflow node and _𝑡_ the outflow node without loss of generality. Note that the signs of _𝑄𝑠_ and _𝑄𝑡_ are not restricted from the name of _𝑠_ and _𝑡_ . 

The flow of water through a pipe _𝑎_ = ( _𝑖, 𝑗_ ) is a function of the pressure levels _ℎ𝑖_ and _ℎ𝑗_ at its ends. The pressure loss along the pipe is described by the law of _Darcy-Weisbach_ 



which has been defined in Section 2.1. 

In addition, the head at each node should be no less than its geodetic height _𝐻𝑗_<sup>0if the head is</sup> real: 



Consider the constraints ((2.1), (2.7), (4.1)) related to a given semi-passive subnetwork _𝐺𝑠_ , the head variables _ℎ𝑗_ do not appear in ((2.1), (4.1)) and only appear pairwise in (2.7). For any solution of constraints ((2.1), (2.7), (4.1), (4.2)), increasing the head at every node by _ℎ_<sup>_′_</sup> _>_ 0 will construct a new solution since all increased _ℎ𝑗_ will fulfill the constraints ((2.7), (4.2)) as well. 

42

<!-- page 53 -->

_4.2 Model_ 

##### **Remark 4.2** 

To model the full water network we need additional constraints for the operation of components pumps, valves, reservoirs and tanks. In this chapter, we first restrict our attention to subnetworks that do not contain these components. Therefore the constraints above suffice to model the behavior of these subnetworks. For a full description of the overall subnetwork see e.g., [GHHV12; Hua11; BGS05]. 

In the following discussion we ignore the constraints (4.2) first and consider them again at the end of this section. 

#### **4.2.2 Unique solvability** 

In the following, we are concerned with solving the constrained nonlinear system CNS( _𝐺𝑠_ ). 

##### **Definition 4.3 (CNS(** **_𝐺𝑠_ ))** 

Given a semi-passive network _𝐺𝑠_ , we define CNS( _𝐺𝑠_ ) as a constrained nonlinear system containing constraints ((2.1), (2.7), (4.1)) and set _ℎ𝑠_ = 0. They are summarized as 



As we discussed above, the head variables _ℎ𝑗_ appear pairwise in CNS( _𝐺𝑠_ ). To eliminate solutions which have the same value of _𝑄𝑎_ , we fix _ℎ𝑠_ = 0. It follows then 



for every node _𝑗 ∈𝒩𝑠_ , which means that the value of _ℎ𝑗_ is the head difference between node _𝑗_ and node _𝑠_ . 

Consider a semi-passive subnetwork in the entire water supply network again. To operate the water supply network means to find a feasible configuration of pumps and valves. However, the semi-passive subnetwork does not contain any pump and valve which we can control. From the natural point of view, if the network operates with _𝑄𝑠_ = _𝑄_<sup>0</sup> _𝑠_<sup>for a constant</sup><sup>_𝑄_0</sup> _𝑠_<sup>_∈_R, there</sup> has to be a unique solution for CNS( _𝐺𝑠_ ). We verify this mathematically with the following theorem. 

##### **_Theorem 4.4 (Unique Solvability of CNS(𝐺𝑠))_** 

_For a given semi-passive subnetwork 𝐺𝑠 and any constant 𝑄_<sup>0</sup> _𝑠_<sup>_∈_R</sup><sup>_, CNS(𝐺𝑠) has a unique solution_</sup> _with 𝑄𝑠_ = _𝑄_<sup>0</sup> _𝑠_<sup>_.Furthermore, for every node 𝑗there exists a continuous, decreasing or constant_</sup> _function_ 



43

<!-- page 54 -->

_Chapter 4 Acceleration of Solving MINLPs by Symbolic Computation_ 



<!-- Start of picture text -->
j'<br>i'<br>s i j t<br><!-- End of picture text -->

**Figure 4.2:** A semi-passive subnetwork in tree structure 

_which maps the inflow 𝑄𝑠 into node 𝑠 from the remaining graph to the head ℎ𝑗 at node 𝑗; for every arc 𝑎 there exists a continuous function_ 



_which maps the inflow 𝑄𝑠 into node 𝑠 from the remaining graph to the flow 𝑄𝑎 through pipe 𝑎. The function 𝑔𝑎 is either constant or monotonic. To be increasing or decreasing depends on the definition of the direction for positive flow._ 

**Proof.** Let _𝐺𝑠_ be the given semi-passive subnetwork with _𝑚_ := _|𝒜𝑠| , 𝑛_ := _|𝒩𝑠|_ . Since _𝐺𝑠_ is connected we have _𝑚 ≥ 𝑛 −_ 1 which is equivalent to _𝑚 − 𝑛_ + 1 _≥_ 0. Define _𝑥_ := _𝑚 − 𝑛_ + 1 then we have _𝑥 ∈_ N0 _, 𝑥 ≥_ 0. Note that for connected graph, _𝑥_ denotes the number of cycles. 

Now we want to prove that all semi-passive subnetworks with _𝑚 − 𝑛_ + 1 = _𝑥_ = 0 _,_ 1 _,_ 2 _, . . ._ possess the properties with mathematical induction over _𝑥_ . 

The first step is to prove the theorem is true for the case _𝑥_ = 0. Consider the subnetworks with _𝑚 − 𝑛_ +1 = _𝑥_ = 0, i.e., _𝑚_ = _𝑛 −_ 1. In this case the graph is a tree, see e.g., Figure 4.2. For every arc _𝑎 ∈𝒜𝑠_ , removing _𝑎_ yields two disjoint connected graphs: the left graph _𝐺_<sup>_𝑙_</sup> _𝑎_<sup>=(</sup><sup>_𝒩_</sup> _𝑎_<sup>_𝑙, 𝒜𝑙_</sup> _𝑎_<sup>)</sup> with _𝑠 ∈𝒩𝑎_<sup>_𝑙_and the right graph</sup><sup>_𝐺𝑟_</sup> _𝑎_<sup>=(</sup><sup>_𝒩_</sup> _𝑎_<sup>_𝑟, 𝒜𝑟_</sup> _𝑎_<sup>).For every arc</sup><sup>_𝑎_, we discuss first how the</sup> value of _𝑄𝑎_ depends on _𝑄𝑠_ . Since the graph has a tree structure, this is a unique path from _𝑠_ to _𝑡_ . For every arc _𝑎_ in this graph there are two cases: 

- Arc _𝑎_ is not on the path from _𝑠_ to _𝑡_ , see e.g., arc _𝑎_ = _𝑖_<sup>_′_</sup> _𝑗_<sup>_′_</sup> in Figure 4.2. Due to flow balance, the flow on arc _𝑎_ , i.e., from _𝑖_<sup>_′_</sup> to _𝑗_<sup>_′_</sup> has to be equal to the total demand of all nodes of _𝐺_<sup>_𝑟_</sup> _𝑎_<sup>.</sup> It follows that 

_𝑄𝑎_ = ∑︁ _𝐷𝑛_ =: _𝐷𝑎_<sup>_𝑟._</sup> _𝑛∈𝒩𝑎_<sup>_𝑟_</sup> Flow _𝑄𝑎_ is a constant since _𝐷𝑎_<sup>_𝑟_is a constant.</sup> 

- Arc _𝑎_ is an arc on the path from _𝑠_ to _𝑡_ , see e.g., arc _𝑎_ = _𝑖𝑗_ in Figure 4.2. The left graph _𝐺_<sup>_𝑙_</sup> _𝑎_ has inflow _𝑄𝑠_ and total demand _𝐷𝑎_<sup>_𝑙_:=∑︀</sup> _𝑛∈𝒩𝑎_<sup>_𝑙𝐷𝑛_, the remaining flow from</sup><sup>_𝐺_</sup> _𝑎_<sup>_𝑙_which</sup> flows from _𝑖_ to _𝑗_ is then 



- _𝑎_<sup>_._</sup> 

44

<!-- page 55 -->

_4.2 Model_ 

Note that we may define the flow direction from _𝑗_ to _𝑖_ to be the positive direction, then we would have 



Obviously, for both cases there exists a function _𝑔𝑎_ for every arc _𝑎_ which fulfills the corresponding properties. 

Now we discuss how the value of _ℎ𝑗_ depends on _𝑄𝑠_ . For every node _𝑗 ∈𝒩_ , there is a unique path from _𝑠_ to _𝑗_ since _𝐺𝑠_ is a tree. Let the path be _𝑛_ 0 _, 𝑛_ 1 _, . . . , 𝑛𝑝_ with _𝑛_ 0 = _𝑠_ , _𝑛𝑝_ = _𝑗_ and _𝑝 ∈_ N. The arcs on the path are _𝑎𝑟_ = ( _𝑛𝑟−_ 1 _, 𝑛𝑟_ ) for all _𝑟 ∈{_ 1 _, . . . , 𝑝}_ . Moreover, we can split the set _𝑆_ := _{_ 1 _, . . . , 𝑝}_ into two sets _𝑆_ 1 and _𝑆_ 2 so that _𝑆_ 1 _∪ 𝑆_ 2 = _𝑆_ and _𝑆_ 1 _∩ 𝑆_ 2 = _∅_ and for every _𝑟 ∈ 𝑆_ 1 it holds _𝑡 ∈ 𝐺_<sup>_𝑙_</sup> _𝑎𝑟_<sup>and for every</sup><sup>_𝑟∈𝑆_2it holds</sup><sup>_𝑡∈𝐺𝑟_</sup> _𝑎𝑟_<sup>.The function</sup><sup>_𝑓𝑗_can be</sup> represented as 



Note that _𝑓𝑗_ is a decreasing function if _𝑆_ 2 _̸_ = _∅_ or a constant function otherwise. Setting _𝑄𝑠_ = _𝑄_<sup>0</sup> _𝑠_<sup>yieldstheuniquesolutionofCNS(</sup><sup>_𝐺𝑠_).Untilnowweprovedthatthe</sup> theorem is true for _𝑥_ = _𝑚 − 𝑛_ + 1 = 0, i.e., for all graphs with _𝑚_ = _𝑛 −_ 1. Suppose that the theorem is true for all graphs with _𝑥_ = _𝑘_ , i.e., _𝑚_ = _𝑛 −_ 1 + _𝑘, 𝑘 ∈_ N0. We need only to prove that the theorem is also true for all graphs with _𝑥_ = _𝑘_ + 1, i.e., _𝑚_ = ( _𝑛 −_ 1 + _𝑘_ ) + 1 = _𝑛_ + _𝑘_ . 

Let _𝐺𝑠_ be a semi-passive subnetwork of type _𝑚_ = _𝑛_ + _𝑘_ , then _𝐺𝑠_ contains at least one circle since connected networks are circle-free if and only if _𝑚_ = _𝑛 −_ 1. 

In general, _𝑠_ does not have to be contained in a cycle, see e.g., Figure 4.4. All neighboring arcs ( _𝑠, 𝑠𝑟_ ) to _𝑠_ are not contained in a circle, for _𝑟_ = 1 _, . . . , 𝑛𝑐_ , _𝑛𝑐_ is a constant with _𝑛𝑐 ≥_ 1. Consider all possible paths from _𝑠_ to _𝑡_ . All of these contain exactly one of the arcs ( _𝑠, 𝑠𝑟_ ) for _𝑟_ = 1 _, . . . , 𝑛𝑐_ . Without loss of generality, ( _𝑠, 𝑠_ 1) is contained in path(s) from _𝑠_ to _𝑡_ . Since every ( _𝑠, 𝑠𝑟_ ) is not contained in a cycle, the flow _𝑄_ ( _𝑠,𝑠𝑟_ ) can be calculated to be a fixed value as we have shown during proving the case of _𝑥_ = 0. For any _𝑟̸_ = 1, removing ( _𝑠, 𝑠𝑟_ ) leads to two subgraphs. The subgraphs which contains node _𝑠𝑟_ contains neither _𝑠_ nor _𝑡_ . All flow and head variables can be solved trivially. After we remove all arcs ( _𝑠, 𝑠𝑟_ ) with _𝑟̸_ = 1, node _𝑠_ is connected only to ( _𝑠, 𝑠_ 1). Now we remove arc ( _𝑠, 𝑠_ 1) and set _𝑠_ 1 to be the new inflow note with _𝑄𝑠_ 1 = _𝑄𝑠 − 𝑄_ ( _𝑠,𝑠_ 1) so that we generate an equivalent new CNS problem. Note that we moved the inflow node from _𝑠_ to _𝑠_ 1. After doing the procedure above recursively, we will move inflow note to a note which is contained in a cycle. 

45

<!-- page 56 -->

_Chapter 4 Acceleration of Solving MINLPs by Symbolic Computation_ 



<!-- Start of picture text -->
s s1 s s1<br>q<br>qs - q<br>q<br>(a) A network with circles (b) Remove an arc to reduce a circle<br><!-- End of picture text -->

**Figure 4.3:** Semi-passive subnetworks 

Now we need only to discuss the case that _𝑠_ is contained in a cycle. See an example in Figure 4.3a, from _𝑠_ there is an arc _𝑎_ = ( _𝑠, 𝑠_ 1) contained in a circle. 

For any given network _𝐺𝑠_ as shown in Figure 4.3a, we construct an auxiliary network _𝐺_<sup>_𝑜_</sup> _𝑠_<sup>as</sup> shown in Figure 4.3b by 

- removing arc ( _𝑠, 𝑠_ 1), 

- setting the demand of (the original) _𝑡_ for _𝐺𝑠_ in _𝐺_<sup>_𝑜_</sup> _𝑠_<sup>to be</sup><sup>_𝐷−𝑄𝑠_with total demand</sup><sup>_𝐷_,</sup> 

- • setting _𝑠_ for _𝐺𝑠_ as _𝑠_ for _𝐺_<sup>_𝑜_</sup> _𝑠_<sup>with inflow</sup><sup>_𝑄𝑠−𝑞_by introducing new variable</sup><sup>_𝑞_with</sup><sup>_𝑞∈_R</sup> and setting _𝑠_ 1 as _𝑡_ for _𝐺_<sup>_𝑜_</sup> _𝑠_<sup>with inflow</sup><sup>_𝑞_.</sup> 

Note that _𝐺_<sup>_𝑜_</sup> _𝑠_<sup>is still connected since (</sup><sup>_𝑠, 𝑠_1) is contained in a circle.For any given</sup><sup>_𝑄𝑠∈_R</sup> (inflow of _𝑠_ in _𝐺_ ), _𝐺_<sup>_𝑜_</sup> _𝑠_<sup>is a semi-passive subnetwork of type</sup><sup>_𝑚_=</sup><sup>_𝑛_+</sup><sup>_𝑘−_1 with inflow</sup><sup>_𝑄𝑠−𝑞_.</sup> With the induction hypothesis, for the head _ℎ_<sup>_𝑜_</sup> _𝑠_ 1<sup>at</sup><sup>_𝑠_1in</sup><sup>_𝐺_</sup> _𝑠_<sup>_𝑜_there exists a function</sup><sup>_𝑓_</sup> _𝑠_<sup>_𝑜_</sup> 1<sup>with</sup> _ℎ_<sup>_𝑜_</sup> _𝑠_ 1<sup>=</sup><sup>_𝑓_</sup> _𝑠_<sup>_𝑜_</sup> 1<sup>(</sup><sup>_𝑄𝑠−𝑞_) which is a continuous, decreasing or constant function. With</sup><sup>_𝑎_= (</sup><sup>_𝑠, 𝑠_1) in</sup> _𝐺_ , let _𝑝𝑎_ be the pressure loss function of pipe _𝑎_ in _𝐺_ , then we have _ℎ𝑠_ 1 = _−𝑝𝑎_ ( _𝑄𝑎_ ). For _𝑞 ∈_ R a given constant, let _𝑄𝑠 − 𝑞_ be the inflow into _𝑠_ for _𝐺_<sup>_𝑜_</sup> _𝑠_<sup>.The unique solution of CNS(</sup><sup>_𝐺𝑜_</sup> _𝑠_<sup>) is</sup> equivalent to a solution of CNS( _𝐺𝑠_ ) if and only if 



For a given _𝑄𝑠_ the value of _𝑞_ satisfies 



Since _𝑓𝑠_<sup>_𝑜_</sup> 1<sup>is a continuous, constant or decreasing function, then for a fixed given</sup><sup>_𝑄𝑠_,</sup><sup>_𝑓_</sup> _𝑠_<sup>_𝑜_</sup> 1<sup>(</sup><sup>_𝑄𝑠−𝑞_)</sup> is then a continuous, constant or increasing function of _𝑞_ . Together with _𝑝𝑎_ which is a continuous, 

46

<!-- page 57 -->

_4.2 Model_ 



<!-- Start of picture text -->
s2<br>s1<br>t<br>s<br>s3<br><!-- End of picture text -->

**Figure 4.4:** No neighboring arcs of _𝑠_ contained in a circle 

strictly increasing function, then _𝐹_ is a continuous, strictly increasing function of _𝑞_ . Because of lim _𝑞→∞ 𝐹_ ( _𝑞_ ) = _∞_ and lim _𝑞→−∞ 𝐹_ ( _𝑞_ ) = _−∞_ , _𝐹_ ( _𝑞_ ) = 0 has one and only one solution. Note that _𝐹_ has an inverse function _𝐹_<sup>_−_1</sup> which is also a continuous and increasing function. We now set _𝑞_ := _𝐹_<sup>_−_1</sup> (0), the unique solution of CNS( _𝐺_<sup>_𝑜_</sup> _𝑠_<sup>) with inflow</sup><sup>_𝑄𝑠−𝑞_and</sup><sup>_𝑄𝑎_=</sup><sup>_𝑞_is the</sup> unique solution of CNS( _𝐺𝑠_ ) with inflow _𝑄𝑠_ . 

Consider the function _𝐹_ again. Since _𝑓𝑠_<sup>_𝑜_</sup> 1<sup>and</sup><sup>_𝑝𝑎_both have inverse functions, there exists a</sup> function _𝑓_<sup>¯</sup> such that 

_𝑄𝑠_ = ( _𝑓𝑠_<sup>_𝑜_</sup> 1<sup>)</sup><sup>_−_1(</sup><sup>_−𝑝𝑎_(</sup><sup>_𝑞_)) +</sup><sup>_𝑞_=:</sup><sup>_𝑓_¯(</sup><sup>_𝑞_)</sup><sup>_,_</sup> 

where _𝑓_<sup>¯</sup> is a continuous, increasing function that maps _𝑞_ to _𝑄𝑠_ and has the inverse function _𝑓_ ¯<sup>_−_1</sup> . For _𝑞_ with _𝐹_ ( _𝑞_ ) = 0 it follows 



Function _𝑓_<sup>˜</sup> is then a continuous, increasing function that maps _𝑄𝑠_ to _𝑄𝑠 − 𝑞_ . 

From our induction hypothesis, for every node _𝑗_ in _𝐺_<sup>_𝑜_</sup> _𝑠_<sup>there exists</sup><sup>_𝑓_</sup> _𝑗_<sup>_𝑜_that maps</sup><sup>_𝑄𝑠−𝑞_to</sup><sup>_ℎ𝑗_,</sup> then _𝑓𝑗_ := _𝑓𝑗_<sup>_𝑜∘𝑓_˜maps</sup><sup>_𝑄𝑠_to</sup><sup>_ℎ𝑗_which is continuous, decreasing or constant. Analogously, for</sup> every arc _𝑎_ in _𝐺_<sup>_𝑜_</sup> _𝑠_<sup>there exists</sup><sup>_𝑔_</sup> _𝑎_<sup>_𝑜_that maps</sup><sup>_𝑄𝑠−𝑞_to</sup><sup>_𝑄𝑎_which is continuous, either constant</sup> or monotonic. Then the function _𝑔𝑎_ := _𝑔𝑎_<sup>_𝑜∘𝑓_˜has the same property as</sup><sup>_𝑔_</sup> _𝑎_<sup>_𝑜_.</sup> For the arc _𝑎_ = ( _𝑠, 𝑠_ 1) which is not contained in _𝐺_<sup>_𝑜_</sup> _𝑠_<sup>, the function</sup><sup>_𝑓_¯</sup><sup>_−_1 which maps</sup><sup>_𝑄𝑠_to</sup><sup>_𝑄𝑎_</sup> is continuous, increasing. Again, setting _𝑄𝑠_ = _𝑄_<sup>0</sup> _𝑠_<sup>yields the unique solution.</sup> _2_ 

Until now we know that for a given semi-passive subnetwork _𝐺𝑠_ with _𝑄𝑠_ = _𝑄_<sup>0</sup> _𝑠_<sup>_∈_R and</sup> _ℎ𝑠_ = _𝐻𝑠 ∈_ R, where _𝑄𝑠_ and _𝐻𝑠_ are constants, we can solve CNS( _𝐺𝑠_ ) first and then add _𝐻𝑠_ to _ℎ𝑗_ for all nodes _𝑗_ to get the unique potential solution. The potential solution is a solution for the subnetwork if it fulfills all constraints (4.2). Otherwise there exists no solution. Note that increasing _𝐻𝑠_ may turn a violated potential solution into a solution, when _𝑄𝑠_ is fixed. Only with appropriate flow at the inflow node _𝐺𝑠_ we will have at most one solution, this is why we called _𝐺𝑠_ a semi-passive network. 

47

<!-- page 58 -->

_Chapter 4 Acceleration of Solving MINLPs by Symbolic Computation_ 

Assume that all functions _𝑓𝑗_ and _𝑔𝑎_ in Theorem 4.4 are known for a semi-passive network _𝐺𝑠_ . All constraints ((2.1), (2.7), (4.1), (4.2)) related to _𝐺𝑠_ in the entire MINLP can be replaced by 



for all junctions _𝑗_ in _𝐺𝑠_ , the single constraint for the flow 



and the single constraint for the head 



Note that there are only three variables _𝑄𝑠, 𝑄𝑡_ and _ℎ𝑠_ in ((4.3), (4.4), (4.5)) which also appear in the constraints related to the remaining graph. To solve the MINLP, we do not have to know the value of _𝑄𝑎_ for all arcs _𝑎_ in _𝐺𝑠_ if there are no other constraints on these variables. 

**Detection of redundant constraints** In the entire MINLP every variable is bounded. Let [ _𝑄_<sup>min</sup> _𝑠 , 𝑄_<sup>max</sup> _𝑠_ ] be the domain of _𝑄𝑠_ . For every node _𝑗_ , _𝑓𝑗_ is a continuous, decreasing or constant function. Hence it follows that 



Note that _𝑓𝑗_ ( _𝑄𝑠_<sup>max</sup> ) and _𝑓𝑗_ ( _𝑄𝑠_<sup>min</sup> ) are constants which can be obtained by solving CNS( _𝐺𝑠_ ) with _𝑄𝑠_ = _𝑄_<sup>max</sup> _𝑠_ or _𝑄𝑠_ = _𝑄_<sup>min</sup> _𝑠_ . The fulfillment of constraint (4.5) implies a lower bound of _ℎ𝑠_ by 



With _ℎ𝑠 ≥ 𝐻𝑠_<sup>0, the constant max</sup><sup>_{𝐻_</sup> _𝑠_<sup>0</sup><sup>_, 𝐻_</sup> _𝑡_<sup>0</sup><sup>_−𝑓𝑡_(</sup><sup>_𝑄_min</sup> _𝑠_ ) _}_ is a lower bound of _ℎ𝑠_ . With this, for every node _𝑗 ∈𝒩_ \ _{𝑠, 𝑡}_ , a lower bound of _ℎ𝑗_ can be found by 



As _𝐻_<sup>¯</sup> _𝑗_ is a constant, we can compare it with _𝐻𝑗_<sup>0. It is clear that for every node</sup><sup>_𝑗∈𝒩𝑠_\</sup><sup>_{𝑠, 𝑡}_,</sup> the constraint 



of type (4.3) is redundant if 



48

<!-- page 59 -->

_4.3 Symbolic computation_ 

### **4.3 Symbolic computation** 

As we discussed at the end of Section 4.2.2, to replace constraints ((2.1), (2.7), (4.1), (4.2)) by constraints ((4.3), (4.4), (4.5)), we need to know the function _𝑓𝑗_ for every node _𝑗_ in a semi-passive network _𝐺𝑠_ . Consider CNS( _𝐺𝑠_ ) again. For every arc _𝑎_ there is a function _𝑔𝑎_ with _𝑄𝑎_ = _𝑔𝑎_ ( _𝑄𝑠_ ), where _𝑔𝑎_ is continuous, decreasing, increasing or constant. The flow direction through arc _𝑎_ , which corresponds to the sign of _𝑄𝑎_ , is said to be decided with inflow _𝑄𝑠 ∈ℐ_ := [ _𝑄_<sup>1</sup> _𝑠_<sup>_, 𝑄_2</sup> _𝑠_<sup>] if</sup> _𝑄𝑎 ≤_ 0 or _𝑄𝑎 ≥_ 0 for all _𝑄𝑠 ∈ℐ_ . Since one of _𝑔𝑎_ ( _𝑄_<sup>1</sup> _𝑠_<sup>) and</sup><sup>_𝑔𝑎_(</sup><sup>_𝑄_2</sup> _𝑠_<sup>) is the maximum and the</sup> other is the minimum of _𝑄𝑎_ , the flow direction is decided if and only if 



With this property we make the following definition. 

**Definition 4.5 (Flow direction decided domain)** A domain _ℐ_ := [ _𝑄_<sup>1</sup> _𝑠_<sup>_, 𝑄_2</sup> _𝑠_<sup>] with two constants</sup><sup>_𝑄_1</sup> _𝑠_<sup>_, 𝑄_2</sup> _𝑠_<sup>_∈_R is said to be a</sup><sup>_flow direction decided_</sup> _domain_ if for every arc _𝑎 ∈𝒜𝑠_ it holds 



Note that such a flow direction decided domain always exists. Because for any _𝑄_<sup>0</sup> _𝑠_<sup>_∈_R</sup> a given constant, there exists an _𝜀>_ 0 so that for every arc _𝑎_ , either _𝑄𝑎_ = _𝑔𝑎_ ( _𝑄𝑠_ ) _≤_ 0 or _𝑄𝑎_ = _𝑔𝑎_ ( _𝑄𝑠_ ) _≥_ 0 for all _𝑄𝑠 ∈_ [ _𝑄_<sup>0</sup> _𝑠_<sup>_, 𝑄𝑠_+</sup><sup>_𝜀_], i.e., the sign of</sup><sup>_𝑄𝑎_for every arc</sup><sup>_𝑎_is decided for</sup> _𝑄𝑠 ∈_ [ _𝑄_<sup>0</sup> _𝑠_<sup>_, 𝑄_0</sup> _𝑠_<sup>+</sup><sup>_𝜀_]. Since CNS(</sup><sup>_𝐺𝑠_) has a unique solution with fixed</sup><sup>_𝑄𝑠_, every NLP solver may</sup> find the solution. For a given flow direction decided domain [ _𝑄_<sup>1</sup> _𝑠_<sup>_, 𝑄_2</sup> _𝑠_<sup>], the sign of</sup><sup>_𝑄𝑎_, which is</sup> _𝑆𝑎 ∈{−_ 1 _,_ 1 _}_ , can be determined as 



With the sign assignment _𝑆𝑎 ∈{−_ 1 _,_ 1 _}_ for every _𝑎 ∈𝒜𝑠_ , CNS( _𝐺𝑠_ ) becomes 



which is a system of polynomial equations SPE _𝑆_ ( _𝐺𝑠_ ). In this system, we regard _𝑄𝑠_ , _𝜆𝑎_ and _𝑆𝑎_ as constants or parameter and all _𝑄𝑎_ , _ℎ𝑗_ as variables. Note that _𝑄𝑡_ can be eliminated since it depends only on value of _𝑄𝑠_ . 

Before we solve SPE _𝑆_ ( _𝐺𝑠_ ), we look at the definitions and theorems concerning varieties and ideals. These are taken from the book of Cox et al. [CLO92]. 

49

<!-- page 60 -->

_Chapter 4 Acceleration of Solving MINLPs by Symbolic Computation_ 

##### **Definition 4.6 (Ideal)** 

Let _𝑘_ be a field. A subset _𝐼 ⊂ 𝑘_ [ _𝑥_ 1 _, 𝑥_ 2 _, . . . , 𝑥𝑛_ ] of the polynomial ring _𝑘_ [ _𝑥_ 1 _, 𝑥_ 2 _, . . . , 𝑥𝑛_ ] is an _ideal_ if it satisfies: 

- 0 _∈ 𝐼_ ; 

- if _𝑓, 𝑔 ∈ 𝐼_ , then _𝑓_ + _𝑔 ∈ 𝐼_ ; 



##### **Definition 4.7 (Affine variety and polynomial ideal)** 

Let _𝑘_ be a field and _𝑓_ 1 _, 𝑓_ 2 _, . . . , 𝑓𝑠_ be polynomials in _𝑘_ [ _𝑥_ 1 _, 𝑥_ 2 _, . . . , 𝑥𝑛_ ] _._ Then we set 



We call **V** ( _𝑓_ 1 _, 𝑓_ 2 _, . . . , 𝑓𝑠_ ) the _affine variety_ defined by _𝑓_ 1 _, 𝑓_ 2 _, . . . , 𝑓𝑠_ . Further we set 



Note that _𝐼_ := _⟨𝑓_ 1 _, . . . , 𝑓𝑠⟩_ is an ideal, a proof can be found in the book of Cox et al. [CLO92]. We denote also **V** ( _𝐼_ ) = **V** ( _𝑓_ 1 _, 𝑓_ 2 _, . . . , 𝑓𝑠_ ) as the affine variety defined by _𝑓_ 1 _, 𝑓_ 2 _, . . . , 𝑓𝑠_ . From that book we have also the following theorem. 

##### **_Theorem 4.8 (Elimination and Extension Theory)_** 

_Let 𝐼 be a polynomial ideal with 𝐼_ = _⟨𝑓_ 1 _, . . . , 𝑓𝑠⟩⊂_ C[ _𝑥_ 1 _, 𝑥_ 2 _, . . . , 𝑥𝑛_ ] _where_ **_V_** ( _𝐼_ ) _is not an empty set. Assume there exists 𝑝𝑖_ ( _𝑥𝑖_ ) _∈_ C[ _𝑥𝑖_ ] _such that 𝑝𝑖_ ( _𝑥𝑖_ ) _∈ 𝐼 for one 𝑖 ∈{_ 1 _, . . . , 𝑛}. It follows then_ 

- _if 𝑥_ ¯ _𝑖 ∈_ C _with 𝑝𝑖_ (¯ _𝑥𝑖_ ) = 0 _, then there exists_ ( _𝑥_ 1 _, 𝑥_ 2 _, . . . , 𝑥𝑛_ ) _∈_ **_V_** ( _𝐼_ ) _such that 𝑥𝑖_ = _𝑥_ ¯ _𝑖;_ 

- _for any_ ( _𝑥_ 1 _, 𝑥_ 2 _, . . . , 𝑥𝑛_ ) _∈_ **_V_** ( _𝐼_ ) _, it holds 𝑝𝑖_ ( _𝑥𝑖_ ) = 0 _._ 

_Furthermore,_ **_V_** ( _𝐼_ ) _is a finite set if and only if there exists 𝑝𝑖_ ( _𝑥𝑖_ ) _∈_ C[ _𝑥𝑖_ ] _with 𝑝𝑖_ ( _𝑥𝑖_ ) _∈ 𝐼 for any 𝑖 ∈{_ 1 _, . . . , 𝑛}._ 

Note that Theorem 4.8 may not be true if we replace C by R, since R is not algebraically closed, e.g., the polynomial _𝑥_<sup>2</sup> + 1 _∈_ R[ _𝑥_ ] has no root in R but has a root in C. However, the ideal _𝐼_ can be selected so that all _𝑓𝑖 ∈_ R[ _𝑥_ 1 _, 𝑥_ 2 _, . . . , 𝑥𝑛_ ] _⊂_ C[ _𝑥_ 1 _, 𝑥_ 2 _, . . . , 𝑥𝑛_ ]. 

Consider the system of polynomial equations SPE _𝑆_ ( _𝐺𝑠_ ) with a given flow direction decided domain _ℐ_ again. Let _𝑓_<sup>˙</sup> 1 _, 𝑓_<sup>˙</sup> 2 _, . . . , 𝑓_<sup>˙</sup> _𝑠_ be all polynomials in SPE _𝑆_ ( _𝐺𝑠_ ) which generate an ideal _𝐼_ = _⟨𝑓_<sup>˙</sup> 1 _, . . . , 𝑓_<sup>˙</sup> _𝑠⟩_ . The set _𝑉_ ( _𝐼_ ) is not an empty set since for parameter _𝑄𝑠 ∈ℐ_ the corresponding CNS( _𝐺𝑠_ ) has a solution which is also of solution of SPE _𝑆_ ( _𝐺𝑠_ ). According to Theorem 4.4, for any fixed given _𝑄𝑠_ the polynomial system SPE _𝑆_ ( _𝐺𝑠_ ) has a unique solution. We handle _𝑄𝑠_ as symbolic parameter but not a parameter. Then Theorem 4.8 implies that the corresponding set 

50

<!-- page 61 -->

_4.3 Symbolic computation_ 

_𝑉_ ( _𝐼_ ) is finite while _𝐼_ is generated by all polynomials in SPE _𝑆_ ( _𝐺𝑠_ ) Then for every variable _ℎ𝑗_ or _𝑄𝑎_ , polynomials of the form _𝑝𝑗_ ( _ℎ𝑗_ ) or _𝑝𝑎_ ( _𝑄𝑎_ ) can be found by computing the Gröbner bases with appropriately chosen monomial orderings [Laz83]. There are several software packages, e.g., Maple [Map] and Singular [DGPS12] which can compute Gröbner bases and can check whether the affine variety of a given polynomial system is a finite set. Examples of applications using Maple can be found in [MG94; GDS94; Zac96; RlRmL14; GKZ90]. 

On the one hand, all of _𝑝𝑗_ ( _ℎ𝑗_ ) and _𝑝𝑎_ ( _𝑄𝑎_ ) can be regarded as univariate functions which contain symbolic parameter _𝑄𝑠_ , every root of _𝑝𝑗_ ( _ℎ𝑗_ ) and _𝑝𝑎_ ( _𝑄𝑎_ ) is a function that maps _𝑄𝑠_ to _ℎ𝑗_ or to _𝑄𝑎_ . On the other hand, for any fixed _𝑄𝑠 ∈ℐ_ , the unique solution for CNS( _𝐺𝑠_ ) in Theorem 4.4 is a solution for SPE _𝑆_ ( _𝐺𝑠_ ) as well. It implies that _ℎ𝑗_ = _𝑓𝑗_ ( _𝑄𝑠_ ) is a root for _𝑝𝑗_ ( _ℎ𝑗_ ) for all _𝑄𝑠 ∈ℐ_ and for all nodes _𝑗_ . Similarly, _𝑄𝑎_ = _𝑔𝑎_ ( _𝑄𝑠_ ) is a root for _𝑝𝑎_ ( _𝑄𝑎_ ) for all _𝑄𝑠 ∈ℐ_ and for all arcs _𝑎_ . According to Abel-Ruffini theorem [Sko11], there is no algebraic solution to the general univariate polynomial equations of degree five or higher with arbitrary coefficients. It is clear that the roots for a general univariate polynomial can be found if and only if the degree is no more than 4. Assume that the degree of _𝑝𝑗_ ( _ℎ𝑗_ ) is _𝑑𝑗 ≤_ 4 (in our instance we have _𝑑𝑗_ = 4), then all _𝑑𝑗_ roots _𝑟_ 1 _, 𝑟_ 2 _, . . . , 𝑟𝑑𝑗_ can be found by using Maple or Singular. Note that every _𝑟𝑖_ can be regarded as a function that maps _𝑄𝑠_ to _ℎ𝑗_ if all other parameters are given as constants. With any fixed _𝑄_<sup>¯</sup> _𝑠 ∈ℐ_ , the unique solution of CNS( _𝐺𝑠_ ) can be found by using any NLP solver, e.g. SCIP. 

Let _𝑟_ 1 _, . . . , 𝑟𝑑𝑗_ be the _𝑑𝑗_ roots of polynomial _𝑝𝑗_ ( _ℎ𝑗_ ). Since any _𝑟𝑗_ can be regarded as univariate function of _𝑄𝑠_ , Theorem 4.4 and Theorem 4.8 imply together that there exists exactly one ¯ _𝑗 ∈{_ 1 _, . . . , 𝑑𝑗}_ such that _𝑓𝑗_ ( _𝑄𝑠_ ) = _𝑟_ ¯ _𝑗_ ( _𝑄𝑠_ ) in domain _ℐ_ . 

Now we can to find _𝑟_ ¯ _𝑗_ with an algorithm. Let _𝜀 ∈_ R+ be the accuracy parameter of the NLP solver and _ℎ_<sup>¯</sup> _𝑗_ be the value of _ℎ𝑗_ in the solution. If there exists a<sup>¯</sup> _𝑗 ∈{_ 1 _,_ 2 _, . . . , 𝑑𝑗}_ such that _𝑟_ ¯ _𝑗_ ( _𝑄_<sup>¯</sup> _𝑠_ ) _− ℎ_<sup>¯</sup> _𝑗_ ⃒⃒⃒ _≤ 𝜀_ and _𝑟𝑗_ ( _𝑄_<sup>¯</sup> _𝑠_ ) _− ℎ_<sup>¯</sup> _𝑗_ ⃒⃒⃒ _> 𝜀_ for all _𝑗 ∈{_ 1 _,_ 2 _, . . . , 𝑑𝑗}_ \ _{_<sup>¯</sup> _𝑗},_ then we can set 



since _𝑟_ ¯ _𝑗_ is the unique candidate. We call the solution with _𝑄𝑠_ = _𝑄_<sup>¯</sup> _𝑠_ a _distinction solution_ . Similarly, all other functions _𝑓𝑗_ and _𝑄𝑎_ in domain _ℐ_ can be found if the degree of the corresponding polynomial is no more than 4 and a distinction solution can be found. 

Let [ _𝑄_<sup>min</sup> _𝑠 , 𝑄_<sup>max</sup> _𝑠_ ] be the domain of _𝑄𝑠_ . Recall that all constraints ((2.1), (2.7), (4.1), (4.2)) related to _𝐺𝑠_ in the entire MINLP can be replaced by constraints ((4.3), (4.4), (4.5)), where only functions _𝑓𝑗_ appear in these new constraints. We design algorithm 4.1 to compute _𝑓𝑗_ symbolically for an arbitrarily selected node _𝑗_ . In this algorithm, in the first part, we split the original domain [ _𝑄_<sup>min</sup> _𝑠 , 𝑄_<sup>max</sup> _𝑠_ ] to a set of sub-domains such that in every sub-domain is a flow direction decided domain. After that, we compute _𝑓𝑗_ in every sub-domain separately. The correctness of the theorem is proved. 

##### **_Theorem 4.9 (Correctness of Algorithm 4.1)_** 

_Algorithm 4.1 finds 𝑓𝑗 as defined in Theorem 4.4 if the algorithm terminates with “success”._ 

51

<!-- page 62 -->

_Chapter 4 Acceleration of Solving MINLPs by Symbolic Computation_ 

- **Algorithm 4.1:** Symbolic computation to get _𝑓𝑗_ **Input** : A semi-passive subnetwork _𝐺𝑠_ , domain [ _𝑄_<sup>min</sup> _𝑠 , 𝑄_<sup>max</sup> _𝑠_ ] for _𝑄𝑠_ and node _𝑗_ **Output** : Function _𝑓𝑗_ related to Theorem 4.4 for _𝑄𝑠 ∈_ [ _𝑄𝑠_<sup>min</sup> _, 𝑄_<sup>max</sup> _𝑠_ ] 

- **1** Initialize _𝒮_ := _{_ [ _𝑄_<sup>min</sup> _𝑠 , 𝑄_<sup>max</sup> _𝑠_ ] _}_ ; 

- **2** Get the solution of CNS( _𝐺𝑠_ ) with _𝑄𝑠_ = _𝑄_<sup>min</sup> _𝑠_ and _𝑄𝑠_ = _𝑄_<sup>max</sup> _𝑠_ using an NLP solver. Let _𝑄_<sup>´</sup> _𝑎_ and _𝑄_<sup>`</sup> _𝑎_ be the value of _𝑄𝑎_ for every arc _𝑎_ in the solution with _𝑄𝑠_ = _𝑄_<sup>min</sup> _𝑠_ and _𝑄𝑠_ = _𝑄_<sup>max</sup> _𝑠_ , respectively. 

- **3 for** _𝑎 ∈𝒜𝑠_ **do 4 if** _𝑄_<sup>´</sup> _𝑎 · 𝑄_<sup>`</sup> _𝑎 <_ 0 **then 5** Solve CNS( _𝐺𝑠_ ) with additional constraint _𝑄𝑎_ = 0, let _𝑄_<sup>¯</sup> _𝑠_ be the value of _𝑄𝑠_ in the unique solution; 

- **6** Get the interval _ℐ𝑎 ∈𝒮_ which is [ _𝑄_ 1 _, 𝑄_ 2) (or [ _𝑄_ 1 _, 𝑄_ 2]) and contains _𝑄_<sup>¯</sup> _𝑠_ ; **7 if** _𝑄_<sup>¯</sup> _𝑠 ∈_ ( _𝑄_ 1 _, 𝑄_ 2) **then 8** Replace _ℐ𝑎_ by [ _𝑄_ 1 _, 𝑄_<sup>¯</sup> _𝑠_ ) and [ _𝑄_<sup>¯</sup> _𝑠, 𝑄_ 2) (or [ _𝑄_<sup>¯</sup> _𝑠, 𝑄_ 2]) in _𝒮_ ; 

- **9 end** 

- **10 end 11 end 12 for** _every ℐ𝑖 ∈𝒮_ **do 13** Get sign assignment _𝑆_ according to (4.6) for _𝑄𝑠 ∈ℐ𝑖_ , construct the corresponding SPE _𝑆_ ( _𝐺𝑠_ ) ; 

- **14** Get _𝑝𝑗_ ( _ℎ𝑗_ ) by computing Gröbner bases ; 

- **15 if** _𝑝𝑗_ ( _ℎ𝑗_ ) _does_ **_not_** _exist_ **then** 

- **16** Report **“not a finite set”** and **stop** 

- **17 end** 

- **18** Let _𝑑𝑗_ be the degree ; **19 if** _𝑑𝑗 >_ 4 **then** 

- **20** Report **“degree too high”** and **stop** 

- **21 end** 

- **22** Compute roots _𝑟_ 1 _, . . . , 𝑟𝑑𝑗_ ; **23 while** _true_ **do** 

- **24** Choose a _𝑄_<sup>¯</sup> _𝑠 ∈ℐ𝑖_ (randomly) and compute the solution of CNS( _𝐺𝑠_ ) with _𝑄𝑠_ = _𝑄_<sup>¯</sup> _𝑠_ ; **25 if** _the solution is a distinction solution_ **then 26** Get<sup>¯</sup> _𝑗_ and set _𝑓𝑗_ ( _𝑄𝑠_ ) _|𝑄𝑠∈ℐ𝑖_ := _𝑟_ ¯ _𝑗_ ( _𝑄𝑠_ ); 

- **27 break** 

- **28 end** 

- **29 end** 

##### **30 end** 

**31** Report “success” and return _𝑓𝑗_ 

52

<!-- page 63 -->

_4.4 Computational results_ 

**Proof.** The algorithm initializes a set of domains which contains only the initial domain [ _𝑄_<sup>min</sup> _𝑠 , 𝑄_<sup>max</sup> _𝑠_ ]. The domain [ _𝑄_<sup>min</sup> _𝑠 , 𝑄_<sup>max</sup> _𝑠_ ] may not be a flow direction decided domain. It is not, the sign of some _𝑄𝑎_ has been changed. Due to the monotonicity of _𝑔𝑎_ , the sign can be changed at most once, which is equivalent to _𝑄_<sup>´</sup> _𝑎 · 𝑄_<sup>`</sup> _𝑎 <_ 0, where _𝑄_<sup>´</sup> _𝑎_ and _𝑄_<sup>`</sup> _𝑎_ are defined and found in Algorithm 4.1. 

The first for-loop splits [ _𝑄_<sup>min</sup> _𝑠 , 𝑄_<sup>max</sup> _𝑠_ ] into several domains which are disjoint, flow direction decided and their union is exactly [ _𝑄_<sup>min</sup> _𝑠 , 𝑄_<sup>max</sup> _𝑠_ ]. 

Consider any arc _𝑎_ with _𝑄_<sup>´</sup> _𝑎 · 𝑄_<sup>`</sup> _𝑎 <_ 0. Note that _𝑔𝑎_ has an inverse function which maps _𝑄𝑎_ to _𝑄𝑠_ , CNS( _𝐺𝑠_ ) has a unique solution if we fix _𝑄𝑎_ = 0. The solution can be computed by any NLP solver. Let _𝑄_<sup>¯</sup> _𝑠_ be the value of _𝑄𝑠_ in the unique solution such that _𝑄𝑎_ = _𝑔𝑎_ ( _𝑄_<sup>¯</sup> _𝑠_ ) = 0. There will be only one interval _ℐ𝑎 ∈𝒮_ which contains _𝑄_<sup>¯</sup> _𝑠_ . After splitting _ℐ𝑎_ into two intervals according to _𝑄_<sup>¯</sup> _𝑠_ , the sign of _𝑄𝑎_ is decided for all domains in _𝒮_ for _𝑄𝑠_ . 

The first for-loop terminates and _𝒮_ contains at most _|𝒜𝑠|_ domains. 

The second for-loop computes the function _𝑓𝑗_ . In every iteration, the function _𝑓𝑗_ for _𝑄𝑠 ∈ℐ𝑖_ is computed separately. The termination with “success” indicates that the univariate polynomial _𝑝𝑗_ ( _ℎ𝑗_ ) exists, its degree _𝑑𝑗_ is not more than 4 and a distinction solution can be found for every iteration. By composition of all _𝑓𝑗_ ( _𝑄𝑠_ ) _|𝑄𝑠∈ℐ𝑖_ we get the continuous function _𝑓𝑗_ for _𝑄𝑠 ∈_ [ _𝑄_<sup>min</sup> _𝑠 , 𝑄_<sup>max</sup> _𝑠_ ]. _2_ 

### **4.4 Computational results** 

This section presents results of our computational experiments. For our experiments we ran SCIP 5.0.1 [Sci] with SoPlex 3.1.0 [Sop] as LP solver, CppAD 20160000.1 [Cpp] as expression interpreter for evaluating nonlinear functions for our nonconvex NLPs and MINLPs, Ipopt 3.12 [Ipo] as NLP solver. We used Maple 16 for all symbolic computations. SCIP was run with default settings and a time limit of one hour and a gap limit of 10<sup>_−_5</sup> . We conducted the experiments on an Intel(R) Xeon(R) CPU E5-1620 v4 with 3.5 GHz, 10240 KB cache, and 128 GB RAM. 

Our computational experiments are based on the instance n25p22a18 which has been introduced in Section 3.3.1 while Figure 3.2 shows the network topology. 

Figure 4.5 shows a real-world semi-passive subnetwork which is contained in network n25p22a18. For this subnetwork, without loss of generality, we define _junction01_ to be the node _𝑠_ and then _junction13_ is the node _𝑡_ . In this subnetwork, there are only two junctions with a nonzero demand _𝐷𝑗_ . Let the demands be _𝐷_ 1 and _𝐷_ 2. For this subnetwork, as we discussed before, we can replace constraints ((2.1), (2.7), (4.1), (4.2)) which are contained in the original MINLP by constraints ((4.3), (4.4), (4.5)). First we can detect if some of the constraints of type (4.3) are redundant, using the strategy described at the end of Section 4.2.2. In this subnetwork with all given demand combinations ( _𝐷_ 1 _, 𝐷_ 2), for every node _𝑗 ∈𝒩𝑠 ∖{𝑠, 𝑡}_ , the constraint (4.3) is a redundant constraint. For the replacement we need only to get the function _𝑓𝑡_ . For this subnetwork with all demand combinations, _𝑓𝑡_ can be found successfully by using Algorithm 4.1 while Maple 16 has been used for all symbolic computations and SCIP has been used as a global 

53

<!-- page 64 -->

##### _Chapter 4 A_ _<mark>ccelera</mark> ti_ _<mark>o</mark>_ _~~<mark>n of</mark> Sol~~ ving MINL_ _<mark>Ps by</mark> Sy_ _<mark>mbo</mark> lic Computation_ 

solver. A part of _𝑓𝑡_ for a demand combination is shown in Figure 4.6. 



<!-- Start of picture text -->
pipe14<br>valve05<br>pipe10<br>junction20<br>pipe13<br>junction10<br>pipe016 pipe11 pipe17<br>junction01 junction18 junction19<br>Junction12<br>pipe15 junction15 pipe12 junction11<br>junction13<br>junction14<br>pipe18<br>pipe19<br>pipe21<br>pipe20<br><!-- End of picture text -->

**Figure 4.5:** A semi-passive subnetwork contained in water supply network n25p22a18 



**Figure 4.6:** A part of function _𝑓𝑡_ 

Unfortunately, these _𝑓𝑡_ can not be used by our MINLP solver SCIP efficiently. However, we can use polynomials of _𝑄𝑠_ to fit _𝑓𝑡_ by using, e.g., the method of least squares. Since SCIP has nice performance to handle quadratic constraints [BHV12], we first try quadratic polynomials in the form of _𝑓_<sup>˜</sup> _𝑡_ = _𝑐_ 0 + _𝑐_ 1 _𝑄𝑠_ + _𝑐_ 2 _𝑄_<sup>2</sup> _𝑠_<sup>to fit</sup><sup>_𝑓𝑡_.The computed result is shown in Table 4.1.</sup> Maple 16 needs less than 10 seconds to get all parameters ( _𝑐_ 0 _, 𝑐_ 1 _, 𝑐_ 2). 

1 

54

<!-- page 65 -->

_4.4 Computational results_ 

**Table 4.1:** Polynomial fitting of the function _𝑓𝑡_ and the errors. 

|_𝐷_1|_𝐷_2|_𝑐_0|_𝑐_1|_𝑐_2|max error (-)|max error (+)|
|---|---|---|---|---|---|---|
|90|25.2|0.067|-4.466|123.711|-0.0006|0.0005|
|90|36|0.076|-4.745|123.711|-0.0005|0.0005|
|90|43.2|0.083|-4.931|123.711|-0.0005|0.0005|
|90|46.8|0.087|-5.024|123.712|-0.0005|0.0005|
|90|86.4|0.134|-6.047|123.713|-0.0009|0.0010|
|90|111.6|0.170|-6.698|123.715|-0.0014|0.0017|
|90|115.2|0.176|-6.791|123.715|-0.0015|0.0018|
|90|122.4|0.188|-6.978|123.716|-0.0016|0.0020|
|90|126|0.193|-7.071|123.716|-0.0016|0.0020|
|90|133.2|0.206|-7.257|123.717|-0.0018|0.0022|
|90|147.6|0.232|-7.630|123.719|-0.0021|0.0029|



After that, the maximal error of the polynomial fitting can be computed by solving the NLPs 



The maximal errors are shown in Table 4.1. The total maximal error is less than 0 _._ 003 meter which can be ignored with comparison to the measurement errors. As a result, these polynomials can replace _𝑓𝑡_ in our further computations. 

The test instance is given with a demand of 24 hours. Let _𝑃_ [ _𝑖, 𝑗_ ] denote the modeled operation problem from hour _𝑖_ to _𝑗_ with 0 _≤ 𝑖< 𝑗 ≤_ 24. We call [ _𝑖, 𝑗_ ] the _planning period_ . In the following, we want to compare the original MINLP model (2.26) which we have introduced in Section 2.1 and the simplified MINLP obtained by replacing constraints ((2.1), (2.7), (4.1), (4.2)) by constraints ((4.3), (4.4), (4.5)) in the original MINLP. Since the new MINLP has less variables and constraints, we call it _reduced_ MINLP. Table 4.2 shows how the replacement helps to reduce the size of presolved MINLPs by SCIP in number of variables “vars”, binary variables “bin”, number of constraints “cons” and number of nonlinear constraints “nlin” for selected planning periods. 

Finally, Table 4.3 presents the computational results for the 24 original MINLPs and the corresponding simplified and approximated MINLPs which model the operation problems for the first _𝑖_ hours with _𝑖_ = 1 _, . . . ,_ 24. For every MINLP we set a time limit of an hour. In column “gap (time)” the time has been displayed if the gap limit has been reached within an hour; otherwise the time limit has been reached, only the current gap needs to be displayed. From the table we see that there are more simplified MINLPs which can be solved to optimality within 

55

<!-- page 66 -->

##### _Chapter 4 Acceleration of Solving MINLPs by Symbolic Computation_ 

**Table 4.2:** Problem sizes for the original and reduced MINLPs for water supply network n25p22a18 

|MINLP|wit|hout re|placeme|nt|wi|th rep|laceme|nt|
|---|---|---|---|---|---|---|---|---|
||vars|bin|cons|nlin|vars|bin|cons|nlin|
|P[0, 1]|101|14|135|39|80|13|113|32|
|P[0, 2]|222|29|304|79|180|27|260|65|
|P[0, 12]|1442|179|1994|479|1190|168|1730|395|
|P[0, 24]|2905|359|4021|958|2389|336|3481|790|
|MINLP|withou|t replac|ement||with r|eplace|ment||
||vars<br>bi|n<br>co|ns<br>nli|n|vars<br>bi|n<br>co|ns<br>nli|n|



one hour than original MINLPs. If both cannot be solved to optimality, the gap for the simplified MINLP is much less than the gap for the original MINLP. 

56

<!-- page 67 -->

_4.4 Computational results_ 

**Table 4.3:** Detailed computational results with the original and reduced MINLPs for water supply network n25p22a18, computed by SCIP 5.0.1 

|MINLP||origi|nal||with repl|acement|
|---|---|---|---|---|---|---|
||primal|dual|(time) gap|primal|dual|(time) gap|
|P[0, 1]|50.77|50.77|(0.44) 0|50.77|50.77|(0.1) 0|
|P[0, 2]|125.83|125.83|(1.42) 0|125.83|125.83|(0.96) 0|
|P[0, 3]|185.2|185.2|(5.61) 1.68e-08|185.2|185.2|(2.52) 1.23e-08|
|P[0, 4]|233.55|233.55|(350.97) 9.02e-08|233.55|233.55|(64.19) 2.35e-08|
|P[0, 5]|282.44|282.44|(20.23) 0|282.44|282.44|(547.32) 9.77e-08|
|P[0, 6]|341.15|341.15|(51.53) 0|341.15|341.15|(14.63) 7.24e-08|
|P[0, 7]|392.85|392.85|(26.57) 0|392.85|392.85|4.658e-07|
|P[0, 8]|448.79|448.79|(376.7) 3.91e-08|448.79|448.79|2.575e-07|
|P[0, 9]|534.48|534.48|(176.51) 0|534.48|534.48|(1056.9) 0|
|P[0, 10]|671.47|671.47|(465.89) 0|671.47|671.47|(230.46) 0|
|P[0, 11]|768.8|768.8|(1396.85) 0|768.8|768.8|(78.44) 8.05e-08|
|P[0, 12]|870.98|870.96|2.37186e-05|870.98|870.98|(112) 0|
|P[0, 13]|935.85|898.91|0.0411002|935.85|935.85|(578.07) 0|
|P[0, 14]|991.83|960.96|0.0321309|991.83|991.83|(183.54) 0|
|P[0, 15]|1055.73|949.15|0.112285|1055.73|1055.73|(553.88) 0|
|P[0, 16]|1130.53|1013.99|0.114935|1130.53|1130.53|(2535.95) 9.76e-08|
|P[0, 17]|1228.14|1128.73|0.0880757|1228.14|1228.14|(438.49) 0|
|P[0, 18]|1352.26|1158.17|0.167585|1352.09|1351.34|0.000553345|
|P[0, 19]|1401.82|1222.86|0.146347|1401.82|1400.89|0.000662269|
|P[0, 20]|1453.89|1280.42|0.135482|1453.89|1447.68|0.00428762|
|P[0, 21]|1547.68|1339.51|0.155409|1533.84|1514.23|0.0129535|
|P[0, 22]|1982.49|1383.74|0.4327|1701.89|1663.46|0.0231068|
|P[0, 23]|1909.44|1547.66|0.2338|1883.77|1818.38|0.0359563|
|P[0, 24]|2593.78|2227.87|0.16424|2590.18|2518|0.0286644|



57

<!-- page 68 -->

_Chapter 4 Acceleration of Solving MINLPs by Symbolic Computation_ 



<!-- Start of picture text -->
original MINLP, primal<br>original MINLP, dual<br>reduced MINLP, primal<br>reduced MINLP, dual<br>12 13 14 15 16 17 18 19 20 21 22 23 24<br>hours that modeled MINLP contains<br>cost<br><!-- End of picture text -->

**Figure 4.7:** Comparison of primal and dual bounds by solving the original and reduced MINLPs for water supply network n25p22a18, computed by SCIP 5.0.1 

58

<!-- page 69 -->

# **Chapter 5** 

# **Convex Hull of Graphs of Polynomial Functions** 

In Chapter 3 we explained that the MINLP solver SCIP can handle nonlinear terms like _𝑥_<sup>2</sup> or _𝑥_ 1 _· 𝑥_ 2. Based on that, SCIP may handle all types of polynomial functions since we may substitute all the nonlinear terms into the form _𝑥_<sup>2</sup> or _𝑥_ 1 _· 𝑥_ 2. However, the resulting outer approximation could be very loose. We will show this by computations at the end of this chapter. Vigerske [Vig12] gives a list of polynomial functions which can be directly handled by SCIP. For a further instance which we will present later in this chapter, we use bivariate polynomial functions to approximate energy cost of pumps. These polynomial functions do not fulfill the conditions mentioned in [Vig12]. Thus, SCIP does not generate outer approximation for them directly. These functions appear however directly in the objective and bad outer approximations lead to bad dual bounds. 

In our MINLP algorithm we only add linear constraints into the LP relaxation such that the original feasible region is contained in the corresponding outer-approximation. For constraints with polynomial functions the feasible region corresponds to the graph of them. The research motivation is that linear constraints getting directly by observing the feasible region of bivariate polynomial constraints will be tighter than those getting for substituted nonlinear constraints. Note that variables appearing in nonlinear terms in MINLP applications are usually boxconstrained. In this chapter, we investigate first the convex hull of graphs of polynomial functions over a polytope. This convex hull is usually formed by infinitely many halfspaces. For these halfspaces we define and show which of them are “efficient” and which are not. This study is for general polynomial functions of dimension _𝑛_ . 

Based on the complete theory we go back to our application and design algorithms to compute “efficient” halfspaces and add them into our MINLP. Computations show that these halfspaces improve the dual bounds significantly. 

### **5.1 Literature survey** 

Tawarmalani and Sahinidis [TS04; TS05] have shown that for the usual global branch-and-bound approach for nonconvex MINLP, a construction of sharp relaxations is essential. Recalling the definition, the tightest convex outer-approximation of a nonconvex set is obtained by the convex 

59

<!-- page 70 -->

##### _Chapter 5 Convex Hull of Graphs of Polynomial Functions_ 

hull relaxation. A detailed theoretical observation on such relaxations has been achieved in the 1970s [Roc70], and more recently in the current century [HUL01; Ber09]. Typically, these convex relaxations are obtained by replacing each nonconvex term individually by convex underestimators or concave overestimators. Plenty of computational results showed that the tighter the convex relaxation is, the tighter the bound is. Consider a nonconvex feasible region defined by a nonconvex function over a convex compact domain with a function type that is frequently used for formulating MINLPs. By definition, finding the convex hull of the nonconvex graph is equivalent to finding the convex and concave envelope of the function. There is very limited availability of formulae for these envelopes due to the fact that the standard representation of envelopes is equivalent to a nonconvex optimization problem that is intractable, in general [JMW08]. Despite of the strong requirement of the quality of outer-approximations, very little literature can be found, even only for general polynomial functions. 

However, instead of handling general functions directly, there are several works on the construction of the convex hulls for problems with special structures. Jach et al. [JMW08] have shown how to reduce the problems of determining a convex envelope to lower-dimensional optimization problems when the underlying function is indefinite and ( _𝑛 −_ 1)-convex. This allows to describe the convex envelope of a variety of two-dimensional functions. Boland et al. [BDKMR17] have investigated the gap between the McCormick relaxation and convex hull for bilinear functions. For bivariate functions with a fixed convexity behavior, Ballerstein et al. [BMV13] have shown how to construct underestimators. Lundell et al. [LW09] have given strategies to find convex underestimation for signomial functions. For supermodular functions and disjunctive functions, Tawarmalani et al. [TRX13] have derived explicit characterizations of their corresponding envelopes. In addition, convex envelopes of 

- multilinear functions over a unit hypercube and over special discrete sets [She97], 

- lower semi-continuous functions defined over compact convex sets [KS13], 

- monomials of odd degree [LP03], 

- edge-concave functions [MF05], 

- low-dimensional quadratic forms [AB10], 

- bilinear, fractional and other bivariate functions over general polytopes [Loc16], 

- some quadratic functions over the n-dimensional unit simplex [Loc15], 

- bivariate functions over polytopes [LS14], 

- lower semi-continuous functions [TS02b], 

- products of convex and component-wise concave functions [KS12], 

- trilinear monomials with mixed sign domains [MF04] 

60

<!-- page 71 -->

_5.2 Basic ideas of this chapter_ 



<!-- Start of picture text -->
(a) The graph of a polynomial function and a piece of the boundary (b) A subgraph on the boundary<br><!-- End of picture text -->

**Figure 5.1:** Investigating the boundary of the graph of a polynomial function 

are presented, respectively. In this chapter, we focus on the characteristics of the convex hull of graphs of general polynomial functions over a polytope. 

### **5.2 Basic ideas of this chapter** 

Consider the following example in R<sup>3</sup> . Let _𝑓_ ( _𝑥, 𝑦_ ) = _𝑥_<sup>2</sup> _−_ 5 _𝑥𝑦_ + _𝑦_<sup>2</sup> be a polynomial function over the domain _𝑋_ = _{_ ( _𝑥, 𝑦_ ) _∈_ [ _−_ 3 _,_ 10] _×_ [ _−_ 3 _,_ 10] _}_ . For the constraint _𝑧_ = _𝑥_<sup>2</sup> _−_ 5 _𝑥𝑦_ + _𝑦_<sup>2</sup> , the feasible region, denoted by _𝒮_ , is shown in Figure 5.1a which corresponds to the graph of _𝑓_ over domain _𝑋_ . Recalling our MINLP algorithms, we add linear constraints to strengthen the LP relaxation. For any hyperplane _𝐻_ in R<sup>3</sup> defined in the form _{_ ( _𝑥, 𝑦, 𝑧_ ) _| 𝑧_ = _𝑎𝑥_ + _𝑏𝑦_ + _𝑐}_ with constants _𝑎, 𝑏, 𝑐 ∈_ R, _𝐻_ is said to be a linear underestimator to _𝑓_ over _𝑋_ if 



Graphically, it means that the corresponding downward closed halfspace completely contains the graph of _𝑓_ over _𝑋_ . 

In contrast to general MINLP algorithms, we want to find such linear underestimators directly. They are expected to strengthen the LP relaxation. The intuition is that we only want to consider such hyperplanes _𝐻_ that support the graph, otherwise we can move it upwardly until the new generated hyperplane intersects the graph. 

In other words, we say a linear underestimators _𝐻_ is _below_ (see Definition 5.16) the graph _𝒮_ . Thus _𝐻_ is said to be _valid_ . 

61

<!-- page 72 -->

_Chapter 5 Convex Hull of Graphs of Polynomial Functions_ 



<!-- Start of picture text -->
(a) The view of the graph and a linear underestimator (b) The view from the other side<br><!-- End of picture text -->

**Figure 5.2:** A linear underestimator which supports two boundary points of the graph of a polynomial function 

To find linear underestimators _𝐻_ , we study the intersection points _𝐻 ∩𝒮_ . After a series of preliminary definitions in Section 5.3.1, we define locally and globally convex points in Section 5.3.2. A point ( _𝑥_<sup>0</sup> _, 𝑦_<sup>0</sup> _, 𝑧_<sup>0</sup> ) on the graph is said to be locally convex if there exists _𝐻 ∋_ ( _𝑥_<sup>0</sup> _, 𝑦_<sup>0</sup> _, 𝑧_<sup>0</sup> ) and _𝐻_ is below the graph of _𝑓_ over a neighborhood of ( _𝑥_<sup>0</sup> _, 𝑦_<sup>0</sup> _, 𝑧_<sup>0</sup> ). A point ( _𝑥_<sup>1</sup> _, 𝑦_<sup>1</sup> _, 𝑧_<sup>1</sup> ) on the graph is said to be globally convex if there exists _𝐻 ∋_ ( _𝑥_<sup>1</sup> _, 𝑦_<sup>1</sup> _, 𝑧_<sup>1</sup> ) and _𝐻_ is below _𝒮_ . 

The hyperplane _𝐻_<sup>_𝑡_</sup> = _{_ ( _𝑥, 𝑦, 𝑧_ ) _| 𝑧_ = 9 _𝑥 −_ 30 _𝑦 −_ 90 _}_ , shown as the yellow hyperplane in Figure 5.2, can be verified to be a linear underestimator for _𝑓_ over _𝑋_ . The hyperplane _𝐻_<sup>_𝑡_</sup> intersects _𝒮_ in two points ( _−_ 3 _, −_ 3 _, −_ 27) and (10 _,_ 10 _, −_ 300). Hence ( _−_ 3 _, −_ 3 _, −_ 27) and (10 _,_ 10 _, −_ 300) both are globally convex points. Note that they both are boundary points of _𝒮_ . 

Consider further a point ( _𝑥_<sup>0</sup> _, 𝑦_<sup>0</sup> _, 𝑧_<sup>0</sup> ) such that the corresponding domain point ( _𝑥_<sup>0</sup> _, 𝑦_<sup>0</sup> ) is an interior point of _𝑋_ . As we will show in Section 5.3.2, to check if ( _𝑥_<sup>0</sup> _, 𝑦_<sup>0</sup> _, 𝑧_<sup>0</sup> ) is globally convex, we need only to check if the corresponding tangent plane is below _𝒮_ . However, in practice, it is quite hard to find those globally convex points such that the corresponding domain points are interior points of _𝑋_ . In addition, the property of global convexity usually depends on the domain. On the one hand, any locally convex point may become globally convex if the domain size is small enough. On the other hand, a globally convex point with respect to the current domain could be only locally convex for a larger domain. Note that in the example above _𝑓_ is neither convex nor concave over _𝑋_ . 

Now we move our attention to those globally convex points for which the corresponding domain points are on the boundary of _𝑋_ . Consider the subgraph with restriction _𝑦_ = _−_ 3, which is presented as 



62

<!-- page 73 -->

_5.2 Basic ideas of this chapter_ 



<!-- Start of picture text -->
(a) Subtangent plane (b) Globally convex boundary point in R 2<br><!-- End of picture text -->

**Figure 5.3:** Example for a globally convex boundary point 

This subgraph is shown as the red curve in Figure 5.1a. Since _𝑦_ = _−_ 3 is satisfied for any point in the red subgraph, after projecting the space _{_ ( _𝑥, −_ 3 _, 𝑧_ ) _} ⊂_ R<sup>3</sup> to the space _{_ ( _𝑥, 𝑧_ ) _} ⊂_ R<sup>2</sup> , we get an isomorphic two-dimensional curve in R<sup>2</sup> 



In general, we show at the beginning of Section 5.3.3 that certain subgraphs on the boundary can be projected to an isomorphic graph in a space with lower dimension. The one-dimensional curve is shown as the red curve in Figure 5.1b. Note that the corresponding function _𝑓_<sup>˜</sup> is a univariate function. Fortunately, the study of the convexity of univariate functions is much easier than that for bivariate functions. In the example _𝑓_<sup>˜</sup> has domain [ _−_ 3 _,_ 10] and is a convex function over [ _−_ 3 _,_ 10]. 

According to the definition of globally convex points, any point _𝑥_<sup>_*_</sup> _∈_ [ _−_ 3 _,_ 10] in Figure 5.1b is globally convex in the projected space R<sup>2</sup> . Theorem 5.12 implies that for any such _𝑥_<sup>_*_</sup> , because _𝑥_<sup>_*_</sup> is globally convex in the projected space, the boundary point ( _𝑥_<sup>_*_</sup> _, −_ 3) in _𝑋_ is also globally convex in the original space. This means there exists a hyperplane _𝐻 ∋_ ( _𝑥_<sup>_*_</sup> _, −_ 3 _, 𝑓_ ( _𝑥_<sup>_*_</sup> _, −_ 3)) and _𝐻_ is below _𝒮_ . Consider the case _𝑥_<sup>_*_</sup> = 0. Then (0 _, −_ 3 _,_ 9) is a globally convex point. Figure 5.3b shows that in the projected space R<sup>2</sup> , the tangent plane, shown as the green line, is the unique underestimator. The corresponding line in R<sup>3</sup> , shown as the green line in Figure 5.3a, is then _{_ ( _𝑥, −_ 3 _,_ 15 _𝑥_ +9) _| 𝑥 ∈_ R _}_ which is defined as subtangent plane in Section 5.3.3. Corollary 5.13 implies that every linear underestimator _𝐻_ with _𝐻 ∋_ (0 _, −_ 3 _,_ 9) satisfies 



which means any valid hyperplane which contains (0 _, −_ 3 _,_ 9) always contains the green line. 

63

<!-- page 74 -->

_Chapter 5 Convex Hull of Graphs of Polynomial Functions_ 

The blue line _{_ ( _𝑥, −_ 3 _,_ 9 _𝑥_ ) _| 𝑥 ∈_ R _}_ in Figure 5.2a is a subtangent plane on ( _−_ 3 _, −_ 3 _, −_ 27), as defined in Section 5.3.3. We can verify that the yellow hyperplane is the affine hull of the blue line and the point (10 _,_ 10 _, −_ 300), i.e., 

_𝐻_<sup>_𝑡_</sup> = _{_ ( _𝑥, 𝑦, 𝑧_ ) _| 𝑧_ = 9 _𝑥 −_ 30 _𝑦 −_ 90 _}_ = aff _{{_ ( _𝑥, −_ 3 _,_ 9 _𝑥_ ) _| 𝑥 ∈_ R _}, {_ (10 _,_ 10 _, −_ 300) _}} ._ 

For any point (10 _,_ 10 _, 𝑧_<sup>1</sup> ) with _𝑧_<sup>1</sup> _< −_ 300, we can also verify that 



is also a linear underestimator. By comparing _𝐻_<sup>_𝑡_</sup> and _𝐻_<sup>_𝑙_</sup> we have 



From the intuition, we prefer _𝐻_<sup>_𝑡_</sup> since the resulting relaxation is tighter. For this purpose we define tight and loose hyperplanes in Section 5.3.4. In general, a valid hyperplane _𝐻_<sup>_𝑙_</sup> is definitely loose if there exists another valid hyperplane _𝐻_<sup>_𝑡_</sup> which preserves all intersection points and intersects in additional point(s) with _𝒮_ , which means 



This is a sufficient but not necessary condition for loose hyperplanes. Using Lemma 5.26 in Section 5.3.4 we verify that the yellow hyperplane in Figure 5.2a is a tight hyperplane. 

After that, in Section 5.3.5 we prove for every loose hyperplane _𝐻_<sup>_𝑙_</sup> that there exists a tight hyperplane _𝐻_<sup>_𝑡_</sup> that preserves intersection points with 



We call the corresponding halfspaces tight or loose halfspaces. Note that in the example above we have _𝐻_<sup>_𝑡_</sup> _∩ 𝐻_<sup>_𝑙_</sup> = _{_ ( _𝑥, −_ 3 _,_ 9 _𝑥_ ) _| 𝑥 ∈_ R _}_ which is the blue line in Figure 5.2a. Graphically, we can rotate _𝐻_<sup>_𝑙_</sup> around the blue line as axis to generate _𝐻_<sup>_𝑡_</sup> . The rotation approach is the basic idea of a few proofs in this section. 

Finally, in Section 5.3.6, we prove that to form the convex hull of _𝒮_ using halfspaces, we only need tight hyperplanes. In other words, any loose hyperplane is proved to be redundant. 

In Section 5.3 we only include theoretical results. We cannot use them to solve MINLP directly. In Section 5.4 we develop algorithms to compute tight hyperplanes for the graph of bivariate polynomial functions with degree up to 3 over a polygon in R<sup>2</sup> . Note that the domain does not have to be box-constrained. In the algorithms, we first find all globally convex domain points on the boundary. This is very tractable since we only need to find globally convex points in the graph of univariate polynomial functions with degree 3 over a closed interval in R. Based on those globally convex domain points, the algorithms find a series of tight halfspaces. Computations in Section 5.5 show that these tight halfspaces improve the dual bounds significantly. 

64

<!-- page 75 -->

_5.3 Convex hull of graphs of polynomial functions over a polytope_ 

### **5.3 Convex hull of graphs of polynomial functions over a polytope** 

#### **5.3.1 Preliminary definitions** 

Let _𝑚, 𝑛 ∈_ N and _𝑋 ⊂_ R<sup>_𝑛_</sup> be a polytope defined by the intersection of finitely many halfspaces, i.e., _𝑋_ := _{_ **x** = ( _𝑥_ 1 _, . . . , 𝑥𝑛_ )<sup>_𝑇_</sup> _∈_ R<sup>_𝑛_</sup> _| 𝑎_<sup>_𝑇_</sup> _𝑗_<sup>**x**</sup><sup>_≤𝑏𝑗, 𝑗_=1</sup><sup>_, . . . , 𝑚}_,where</sup><sup>_𝑎𝑗∈_R</sup><sup>_𝑛, 𝑏𝑗∈_R</sup> for _𝑗_ = 1 _, . . . , 𝑚_ . Then, for a given polynomial function _𝑓_ : _𝑋 →_ R with _𝑓 ∈_ R[ **x** ], the image of the function _𝐹_ : _𝑋 →_ R<sup>_𝑛_+1</sup> , **x** _↦→_ ( **x** _, 𝑓_ ( **x** )) defines the graph of _𝑓_ . Note that some of definitions and properties are also suitable for general differentiable functions. But in this chapter we focus on polynomial functions. 

In this section, we study the convex hull of the set 



Define projection functions _𝜋_ **x** : R<sup>_𝑛_</sup> _×_ R _→_ R<sup>_𝑛_</sup> _,_ ( **x** _, 𝑧_ ) _↦→_ **x** and _𝜋𝑧_ : R<sup>_𝑛_</sup> _×_ R _→_ R _,_ ( **x** _, 𝑧_ ) _↦→ 𝑧_ . For every point ( **x** _, 𝑓_ ( **x** )) _∈𝒮_ , **x** = _𝜋_ **x** (( **x** _, 𝑓_ ( **x** ))) is the corresponding domain point. 

##### **_Theorem 5.1_** 

_Let 𝑆 ⊂_ R<sup>_𝑛_+1</sup> _be a compact set. Then the convex hull of 𝑆 is a compact set which is the intersection of all closed halfspaces containing 𝑆._ 

**Proof.** This can be directly derived from Corollary 5.33 and 5.83 of the book [AB06]. _2_ 

Without loss of generality, we assume _𝑋_ be to full-dimensional, otherwise we can reduce the dimension by eliminating variables until the new equivalent _𝑋_ is full-dimensional in R<sup>_𝑑_</sup> for _𝑑 ≤ 𝑛_ . Furthermore, with suitable preprocessing, every hyperplane _𝑎_<sup>_𝑇_</sup> _𝑗_<sup>**x**=</sup><sup>_𝑏𝑗_in</sup><sup>_𝑋_corresponds</sup> to a facet of _𝑋_ . 

Let _𝜕𝑋_ := _{_ **x** _∈ 𝑋 | ∃𝑗, 𝑎_<sup>_𝑇_</sup> _𝑗_<sup>**x**=</sup><sup>_𝑏𝑗}_denote the boundary of</sup><sup>_𝑋_and let int</sup><sup>_𝑋_:=</sup><sup>_𝑋∖𝜕𝑋_</sup> denote the interior of _𝑋_ . For _𝑟 ∈_ R+, denote the closed ball of radius _𝑟_ centered at the point **x**<sup>0</sup> by _𝐵𝑟_ ( **x**<sup>0</sup> ) = _{_ **x** _∈_ R<sup>_𝑛_</sup> _| ‖_ **x** _−_ **x**<sup>0</sup> _‖_ 2 _≤ 𝑟}_ . A hyperplane in R<sup>_𝑛_+1</sup> through point ( **x**<sup>0</sup> _, 𝑧_<sup>0</sup> ) with _𝑧_<sup>0</sup> = _𝑓_ ( **x**<sup>0</sup> ) and normal vector **n**<sup>0</sup> _∈_ R<sup>_𝑛_</sup> _,_ **n**<sup>0</sup><sup>_̸_</sup> = 0 can be defined as 



The tangent plane to _𝑓_ at ( **x**<sup>0</sup> _, 𝑓_ ( **x**<sup>0</sup> )) is _𝑇_ ( **x**<sup>0</sup> ) := _𝐻_ ( **x**<sup>0</sup> _, ∇𝑓_ ( **x**<sup>0</sup> )). The downward closed halfspace associated with hyperplane _𝐻_ ( **x**<sup>0</sup> _,_ **n**<sup>0</sup> ) is then 



The upward closed halfspace _𝐻_<sup>^</sup> ( **x**<sup>0</sup> _,_ **n**<sup>0</sup> ) is defined similarly. 

Hyperplanes _𝐻_ ( **x**<sup>0</sup> _,_ **n**<sup>0</sup> ) are called _nonvertical_ (to space R<sup>_𝑛_</sup> ), since _𝜋_ **x** ( _𝐻_ ( **x**<sup>0</sup> _,_ **n**<sup>0</sup> )) = R<sup>_𝑛_</sup> . Analogously, a _vertical_ hyperplane in R<sup>_𝑛_+1</sup> through point ( **x**<sup>0</sup> _, 𝑧_<sup>0</sup> ) with _𝑧_<sup>0</sup> = _𝑓_ ( **x**<sup>0</sup> ) and normal vector **n**<sup>0</sup> _∈_ R<sup>_𝑛_</sup> can be defined as 



65

<!-- page 76 -->

_Chapter 5 Convex Hull of Graphs of Polynomial Functions_ 

Then the left closed halfspace associated to _𝐻_<sup>_⊥_</sup> ( **x**<sup>0</sup> _,_ **n**<sup>0</sup> ) is defined by 



and the right closed halfspace _𝐻_<sup>`</sup><sup>_⊥_</sup> ( **x**<sup>0</sup> _,_ **n**<sup>0</sup> ) is defined similarly. For any halfspace _𝐻_ in R<sup>_𝑛_+1</sup> , let _𝑔_<sup>_𝐻_</sup> denote a map which maps a halfspace to its corresponding hyperplane. 

##### **_Lemma 5.2_** 

_Let 𝑓 ∈_ R[ **x** ] _be a polynomial function over 𝑋 and let 𝒮 be the graph of 𝑓 as defined above. Let conv_ ( _𝒮_ ) _be the convex hull of 𝒮, then it holds_ 



**Proof.** Theorem 5.1 implies that conv( _𝒮_ ) = _𝑆_<sup>_′_</sup> . 

We discuss first halfspaces in _𝑆_<sup>_′_</sup> with corresponding hyperplanes which are nonvertical. For every _𝐻_<sup>ˇ1</sup> there exists an affine function _𝑔_ 1 : R<sup>_𝑛_</sup> _→_ R such that _𝐻_<sup>ˇ1</sup> = _{_ ( **x** _, 𝑧_ ) _| 𝑧 ≥ 𝑔_ 1( **x** ) _}_ . Consider any _𝐻_<sup>ˇ1</sup> with _𝐻_<sup>ˇ1</sup> _⊃𝒮_ , _𝐻_<sup>1</sup> = _𝑔_<sup>_𝐻_</sup> ( _𝐻_<sup>ˇ1</sup> ) = _{_ ( **x** _, 𝑧_ ) _| 𝑧_ = _𝑔_ 1( **x** ) _}_ and _𝐻_<sup>1</sup> _∩𝒮_ = _∅_ , i.e., the corresponding hyperplane does not support _𝒮_ . It implies that _𝑓_ ( **x** ) _> 𝑔_ 1( **x** ) for all **x** _∈ 𝑋_ . The function _𝑓_ ( **x** ) _− 𝑔_ 1( **x** ) attains a minimal value _𝑑_ 1 _∈_ R+ over _𝑋_ since _𝑋_ is compact. It implies that _𝐻_<sup>ˇ2</sup> denoted by _{_ ( **x** _, 𝑧_ ) _| 𝑔_ 1( **x** ) _− 𝑑_ 1 _≥_ 0 _}_ fulfills _𝐻_<sup>ˇ2</sup> _⊃𝒮_ but _𝐻_<sup>2</sup> _∩𝒮̸_ = _∅_ for _𝐻_<sup>2</sup> = _{_ ( **x** _, 𝑧_ ) _| 𝑔_ 1( **x** ) _− 𝑑_ 1 = 0 _}_ . Note that _𝐻_<sup>ˇ2</sup> ⊊ _𝐻_<sup>ˇ1</sup> , which means to form _𝑆_<sup>_′_</sup> , every _𝐻_<sup>ˇ</sup> is redundant if the corresponding _𝐻_ = _𝑔_<sup>_𝐻_</sup> ( _𝐻_<sup>ˇ</sup> ) satisfies _𝐻 ∩𝒮_ = _∅_ . This implies that 



This is also true for every upward closed halfspaces. 

Now we discuss halfspaces in _𝑆_<sup>_′_</sup> with corresponding hyperplanes which are vertical. Note that for every _𝑗 ∈{_ 1 _, . . . , 𝑚}_ , _{_ ( **x** _, 𝑧_ ) _| 𝑎_<sup>_𝑇_</sup> _𝑗_<sup>**x**</sup><sup>_≤𝑏𝑗}_has the form of</sup><sup>_𝐻_´</sup><sup>_⊥_with</sup><sup>_𝐻_´</sup><sup>_⊥⊃𝒮_. For any</sup> other _𝐻_<sup>´</sup><sup>_⊥_</sup> with _𝐻_<sup>´</sup><sup>_⊥_</sup> _⊃𝒮_ or _𝐻_<sup>`</sup><sup>_⊥_</sup> with _𝐻_<sup>`</sup><sup>_⊥_</sup> _⊃𝒮_ we have either 

or 



66

<!-- page 77 -->

_5.3 Convex hull of graphs of polynomial functions over a polytope_ 

Together with the result for all halfspaces in _𝑆_<sup>_′_</sup> with corresponding hyperplanes which are nonvertical, it implies that _𝑆_<sup>_′_</sup> = _𝑆_<sup>_′′_</sup> . _2_ 

In this section, we want to find a set of halfspaces that all contain _𝒮_ and the intersection of them is the convex hull of _𝒮_ . Lemma 5.2 shows that we can restrict attention to nonvertical halfspaces whose corresponding hyperplane intersects the graph. 

##### **Remark 5.3** 

Obviously, _𝒮_ is bounded because of Theorem 5.1. Due to symmetry, we only need to consider the downward closed part of the convex hull since the upward closed part is equivalent to the downward closed part of function _−𝑓_ . 

#### **5.3.2 Locally and globally convex points** 

##### **Definition 5.4 (Locally convex points)** 

A point ( **x**<sup>0</sup> _, 𝑓_ ( **x**<sup>0</sup> )) _∈𝒮_ is a _locally convex point_ if there exists _𝜀>_ 0, **n**<sup>0</sup> _∈_ R<sup>_𝑛_</sup> such that 



In this case, the domain point **x**<sup>0</sup> is the corresponding locally convex domain point. 

Let _𝒮_<sup>ˇ</sup><sup>_𝑙_</sup> _∈𝒮_ denote the set of all locally convex points and _𝑋_<sup>ˇ</sup><sup>_𝑙_</sup> = _𝜋_ **x** ( _𝒮_<sup>ˇ</sup><sup>_𝑙_</sup> ) the corresponding domain points. 

##### **_Lemma 5.5_** 

_Let_ **x**<sup>0</sup> _∈_ int _𝑋. If_ **x**<sup>0</sup> _is a locally convex domain point, then the gradient vector ∇𝑓_ ( **x**<sup>0</sup> ) _is the unique normal vector_ **n**<sup>0</sup> _to_ **x**<sup>0</sup> _fulfilling (5.1)._ 

**Proof.** Consider the function _𝑔_ **n** 0( **x** ) = _𝑓_ ( **x** ) _−_ ( **n**<sup>0</sup> _·_ ( **x** _−_ **x**<sup>0</sup> ) + _𝑓_ ( **x**<sup>0</sup> )) for **n**<sup>0</sup> _∈_ R<sup>_𝑛_</sup> and defined on _𝑋_ . The point ( **x**<sup>0</sup> _, 𝑓_ ( **x**<sup>0</sup> )) is locally convex if and only if there exists _𝜀>_ 0 such that _𝑔_ **n** 0( **x** ) _≥_ 0 over _𝑋 ∩ 𝐵𝜀_ ( **x**<sup>0</sup> ). Using “Taylor’s Formula in Several Variables” for _𝑔_ **n** 0( **x** ) at **x**<sup>0</sup> (see the book [Edw94]), _𝑔_ **n** 0( **x** ) may attain a local minimum 0 at **x**<sup>0</sup> if and only if **n**<sup>0</sup> = _∇𝑓_ ( **x**<sup>0</sup> ). This implies the result. _2_ 

##### **Definition 5.6 (Globally convex points and valid halfspaces)** 

A point ( **x**<sup>0</sup> _, 𝑓_ ( **x**<sup>0</sup> )) _∈𝒮_ is a _globally convex point_ if there exist an **n**<sup>0</sup> _∈_ R<sup>_𝑛_</sup> such that 



Furthermore, we call _𝐻_<sup>ˇ</sup> ( **x**<sup>0</sup> _,_ **n**<sup>0</sup> ) a _valid_ halfspace, _𝐻_ ( **x**<sup>0</sup> _,_ **n**<sup>0</sup> ) and **n**<sup>0</sup> the corresponding valid hyperplane and valid normal vector, respectively. The point **x**<sup>0</sup> is the corresponding globally convex domain point. 

Further we define _𝒮_<sup>ˇ</sup><sup>_𝑔_</sup> as the set of all globally convex points and _𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> = _𝜋_ **x** ( _𝒮_<sup>ˇ</sup><sup>_𝑔_</sup> ) the set of corresponding domain points. 

67

<!-- page 78 -->

_Chapter 5 Convex Hull of Graphs of Polynomial Functions_ 

##### **Remark 5.7** 

The definition of globally convex points is actually equivalent to the definition of generating sets, which can be found in Chapter 4 of the book [LS13]. Due to the different point of view, we keep on using the name defined above in this thesis. 

##### **_Theorem 5.8_** 

_Let_ **x**<sup>0</sup> _∈_ int _𝑋. Then_ **x**<sup>0</sup> _is a globally convex domain point if and only if the tangent hyperplane 𝑇_ ( **x**<sup>0</sup> ) _is valid._ 

**Proof.** It is clear that a globally convex domain point **x**<sup>0</sup> must also be a locally convex domain point. The result is then followed from Lemma 5.5, since **n**<sup>0</sup> is the unique candidate normal vector to satisfy (5.2). _2_ 

For any **x**<sup>0</sup> _∈ 𝑋_ we seek a way to determine if it is a globally convex domain point. For **x**<sup>0</sup> _∈_ int _𝑋_ , we need only to check if _𝑇_ ( **x**<sup>0</sup> ) is valid due to Theorem 5.8. On the other hand, for a boundary domain point **x**<sup>0</sup> _∈ 𝜕𝑋_ , the situation is more complex. We require several additional concepts in this case. 

#### **5.3.3 Globally convex boundary points** 

##### **Remark 5.9** 

For polytope _𝑋_ , every face _𝐹_ possesses a maximal subset _𝐼𝐹 ⊂{_ 1 _, . . . , 𝑚}_ such that 



In this section, we assume that the vertices of _𝑋_ are nondegenerate which means there is no point **x** _∈_ R<sup>_𝑛_</sup> which satisfies _𝑛_ + 1 of the given _𝑚_ inequalities with equality. This implies two properties: 

- For any face _𝐹_ it holds that dim _𝐹_ = _𝑛 −|𝐼𝐹 |_ 



Note that the assumption that _𝑋_ is vertex-nondegenerate is not a necessary condition for this section. However, this assumption makes the notation and description easier. For a vertexdegenerate _𝑋_ , the dimension of any face can be determined by calculating the rank of an auxiliary matrix. Since there are finitely many faces, for any given face _𝐹_ with dim _𝐹 ≤ 𝑛 −_ 2, all faces that contain _𝐹_ of dimension (dim _𝐹_ + 1) can be determined as well. 

Based on this remark, we have the following lemma. Example 5.11 following after its proof illustrates the lemma in a graphical way. 

68

<!-- page 79 -->

_5.3 Convex hull of graphs of polynomial functions over a polytope_ 

**_Lemma 5.10 (Complete Projection based on the smallest face containing_ x**<sup>**0**</sup> **_)_** _Let_ **x**<sup>0</sup> _∈ 𝜕𝑋 and define the index set_ 



_which is nonempty. Let 𝑑_<sup>_′_</sup> = _|𝐼_ **x** 0 _| be the cardinality with_ 1 _≤ 𝑑_<sup>_′_</sup> _≤ 𝑛. Then, the set_ 

_𝑃_ **x** 0 := _{_ **x** _∈_ R<sup>_𝑛_</sup> _| 𝑎_<sup>_𝑇_</sup> _𝑗_<sup>**x**=</sup><sup>_𝑏𝑗for all 𝑗∈𝐼_</sup> **x**<sup>0</sup><sup>_}_</sup> 

_defines an affine set in_ R<sup>_𝑛_</sup> _of dimension 𝑑_ := _𝑛 − 𝑑_<sup>_′_</sup> _. Further, the set 𝐹_ **x** 0 := _𝑃_ **x** 0 _∩ 𝑋 is the smallest face of 𝑋 which contains_ **x**<sup>0</sup> _and has dimension 𝑑._ 

_By permuting variables in_ **x** _if necessary, there exists a bijective linear map_ 



_where_ **x** _𝑑_ = ( _𝑥_ 1 _, . . . , 𝑥𝑑_ )<sup>_𝑇_</sup> _such that_ 



_is the graph of some polynomial function over a polytope._ 



**Proof.** Without loss of generality, we assume _𝐼_ **x** 0 = _{_ 1 _, . . . , 𝑑_<sup>_′_</sup> _}_ . It is clear that _𝐹_ **x** 0 is a face of _𝑋_ with **x**<sup>0</sup> _∈ 𝐹_ **x** 0. Assume that there exists another face _𝐹_ of _𝑋_ with **x**<sup>0</sup> _∈ 𝐹_ ⊊ _𝐹_ **x** 0. Then there exists _𝑗 ∈{𝑑_<sup>_′_</sup> + 1 _, . . . , 𝑚}_ such that _𝑎_<sup>_𝑇_</sup> _𝑗_<sup>**x**0=</sup><sup>_𝑏𝑗_. This is a contradiction to the definition</sup> of _𝐼_ **x** 0. Hence _𝐹_ **x** 0 is the smallest face of _𝑋_ containing **x**<sup>0</sup> . Similar to the preprocessing of half spaces which form _𝑋_ , which shows that _𝐹_ **x** 0 has dimension _𝑑_ . 

Furthermore, we define 



and _𝑏_ **x** 0 = ( _𝑏_ 1 _, 𝑏_ 2 _, . . . , 𝑏𝑑′_ )<sup>_𝑇_</sup> . Then we have 



and _𝑑_<sup>_′_</sup> = rank( _𝐴_ **x** 0) = _𝑛 − 𝑑_ . Via permuting variables, we may assume that the last _𝑑_<sup>_′_</sup> columns of _𝐴_ **x** 0 are linearly independent and form an invertible matrix _𝐴𝐵_ . At the same time the first _𝑑_ columns of _𝐴_ **x** 0 form the matrix _𝐴𝑑_ . By setting **x** _𝐵_ = ( _𝑥𝑑_ +1 _, . . . , 𝑥𝑛_ )<sup>_𝑇_</sup> , we have 



69

<!-- page 80 -->

_Chapter 5 Convex Hull of Graphs of Polynomial Functions_ 

and so 



for all **x** _∈ 𝑃_ **x** 0 with 



for all _𝑖_ = 1 _, . . . , 𝑛 − 𝑑_ where _𝑏_<sup>_′_</sup> = _𝐴_<sup>_−_</sup> _𝐵_<sup>1</sup><sup>_𝑏_</sup><sup>**x**0,</sup><sup>_𝐴′_=</sup><sup>_𝐴−_</sup> _𝐵_<sup>1</sup><sup>_𝐴𝑑_and</sup><sup>_𝐴_</sup> _′𝑖_<sup>is the</sup><sup>_𝑖_-th row of</sup><sup>_𝐴′_,</sup><sup>_𝑐𝑑_+</sup><sup>_𝑗,𝑗_</sup> are constants for _𝑖_ = 1 _, . . . , 𝑛 − 𝑑_ and _𝑗_ = 1 _, . . . , 𝑑_ . Note that the _𝑑_ -dimensional affine set _𝑃_ **x** 0 and R<sup>_𝑑_</sup> are isomorphic. Consider the linear map 



which is bijective since the inverse exists: 



In the following we investigate the graph of function _𝑓_ under the restriction **x** _∈ 𝐹_ **x** 0. The set _𝐹_ **x** 0, function _𝑓_ and point **x**<sup>0</sup> can be _completely_ projected to _𝐹𝑑_ = _𝑔𝑑_ ( _𝐹_ **x** 0), **x** _𝑑_<sup>0=</sup><sup>_𝑔𝑑_(</sup><sup>**x**0)</sup> and _𝑓𝑑_ = _𝑓_ ( **x** _𝑑, 𝑏_<sup>_′_</sup> 1<sup>_−𝐴_</sup> _′_ 1<sup>**x**</sup><sup>_𝑑, . . . , 𝑏′_</sup> _𝑥−𝑑_<sup>_−𝐴_</sup> _′𝑥−𝑑_<sup>**x**</sup><sup>_𝑑_)respectively.Itisclearthat</sup><sup>_𝑓𝑑∈_R[</sup><sup>**x**</sup><sup>_𝑑_]</sup> is a polynomial function and _𝐹𝑑_ is a polytope of dimension _𝑑_ . By comparing coefficients, for every **x** _∈ 𝐹_ **x** 0 it implies that _𝑓_ ( **x** ) = _𝑓𝑑_ ( _𝑔𝑑_ ( **x** )) and for every **x** _𝑑 ∈ 𝐹𝑑_ it implies that _𝑓𝑑_ ( **x** _𝑑_ ) = _𝑓_ ( _𝑔𝑑_<sup>_−_1(</sup><sup>**x**</sup><sup>_𝑑_)). The graph of</sup><sup>_𝑓𝑑_is thus</sup> 



which is the graph of the polynomial function _𝑓𝑑_ over polytope _𝐹𝑑_ . 

The domain point **x**<sup>0</sup> is an extreme point of _𝑋_ if _𝑑_<sup>_′_</sup> = _|𝐼_ **x** 0 _|_ = _𝑛_ . In this case _𝑑_ = 0 and _𝐹𝑑_ = _{_ **x** _𝑑_<sup>0</sup><sup>_}_which contains a single point.It implies that</sup><sup>**x**</sup> _𝑑_<sup>0is also an extreme point of</sup><sup>_𝐹𝑑_.</sup> Otherwise, we are in case of _𝑑_<sup>_′_</sup> _< 𝑛_ . Note that every _𝐹𝑑_ is isomorphic to a face of _𝑋_ . Assume **x** _𝑑_<sup>0is not an interior point of</sup><sup>_𝐹𝑑_. Then there exists a face of</sup><sup>_𝐹𝑑_which contains</sup><sup>**x**</sup> _𝑑_<sup>0. It implies</sup> there exists a face of _𝑋_ which contains **x**<sup>0</sup> . This is a contradiction to the definition of _𝐼_ **x** 0. Thus **x** _𝑑_<sup>0is an interior point in</sup><sup>_𝐹𝑑_.</sup> _2_ 

##### **Example 5.11** 

We look at an example with _𝑛_ = 2, i.e., **x** = ( _𝑥, 𝑦_ ). Consider the polynomial function 



For boundary point **x**<sup>0</sup> = (1 _,_ 4) we get _𝐹_ **x** 0 = _{_ ( _𝑥, 𝑦_ ) _| −_ 4 _≤ 𝑥 ≤_ 4 _, 𝑦_ = 4 _}_ , _𝑔𝑑_ : ( _𝑥, 𝑦_ ) _↦→ 𝑥_ and _𝑔𝑑_<sup>_−_1</sup> : _𝑥 ↦→_ ( _𝑥,_ 4) and _𝑓𝑑_ ( _𝑥_ ) = _−𝑥_<sup>4</sup> + 3 _𝑥_<sup>3</sup> + 35 _𝑥_<sup>2</sup> + 3 _𝑥 −_ 576 as defined in Lemma 5.10. Point ( **x**<sup>0</sup> _, 𝑓_ ( **x**<sup>0</sup> )), set _𝒮_ and a valid hyperplane _{_ ( _𝑥, 𝑦, 𝑧_ ) _| 𝑧_ = 78 _𝑥_ +134 _𝑦−_ 1150 _}_ are shown as the red point, the blue surface and the yellow plane in Figure 5.4a and the corresponding ( **x** _𝑑_<sup>0</sup><sup>_, 𝑓𝑑_(</sup><sup>**x**</sup> _𝑑_<sup>0)) and</sup><sup>_𝒮𝑑_are shown as the red point and the blue curve in Figure 5.4b, respectively.</sup><sup>_♢_</sup> 

70

<!-- page 81 -->

_5.3 Convex hull of graphs of polynomial functions over a polytope_ 



<!-- Start of picture text -->
(a) In space R 𝑛 +1 (b) In space R 𝑑 +1<br><!-- End of picture text -->

**Figure 5.4:** Graph and hyperplane restricted on a face in Example 5.11 and the complete projections 

##### **_Theorem 5.12 (Globally convex boundary points )_** 

_Let_ **x**<sup>0</sup> _∈ 𝜕𝑋. Then_ **x**<sup>0</sup> _is a globally convex domain point of 𝒮 if and only if_ **x** _𝑑_<sup>0=</sup><sup>_𝑔𝑑_(</sup><sup>**x**0)</sup><sup>_is also a_</sup> _globally convex domain point of 𝒮𝑑 with_ 



We go back to Example 5.11. Point **x** _𝑑_<sup>0= 1 is a globally convex domain point of</sup><sup>_𝒮𝑑_since the</sup> tangent plane _{_ ( _𝑥, 𝑧_ ) _| 𝑧_ = _𝑓𝑑_ ( _𝑥_ ) = 78 _𝑥 −_ 614 _}_ (shown as green line in Figure 5.4b) can be verified to be valid. Using the theorem above it implies that (1 _,_ 4) is also globally convex. This is verified by the valid hyperplane _{_ ( _𝑥, 𝑦, 𝑧_ ) _| 𝑧_ = 78 _𝑥_ + 134 _𝑦 −_ 1150 _}_ . 

We prove first the direction “ _⇒_ ” and postpone the direction “ _⇐_ ” after introducing a few further definitions and auxiliary lemmas. 

**Proof (of “** **_⇒_ ”).** Consider the case that **x** _𝑑_<sup>0and</sup><sup>**x**0are both an extreme point in</sup><sup>_𝐹𝑑_and</sup><sup>_𝑋_,</sup> respectively. Then the single point **x** _𝑑_<sup>0</sup><sup>_∈𝐹𝑑_is surely a globally convex domain point since the</sup> single point is a valid hyperplane in that space. 

Otherwise **x** _𝑑_<sup>0is an interior point in</sup><sup>_𝐹𝑑_. Let</sup><sup>**v**= (</sup><sup>_𝑣_1</sup><sup>_, . . . , 𝑣𝑛_)</sup><sup>_𝑇∈_R</sup><sup>_𝑛_be an arbitrary vector.</sup> 

71

<!-- page 82 -->

_Chapter 5 Convex Hull of Graphs of Polynomial Functions_ 

Define a function _𝑔𝑐_ : R<sup>_𝑛_</sup> _→_ R<sup>_𝑑_</sup> , 



where all _𝑐𝑖𝑗_ are defined as in (5.3). We first give and prove the following claim. 

**Claim** Let **n** _∈_ R<sup>_𝑛_</sup> . The following two sets are affinely isomorphic 

_{_ ( **x** _, 𝑧_ ) _| 𝑧_ = _𝑧_<sup>0</sup> + **n** _·_ ( **x** _−_ **x**<sup>0</sup> ) _,_ **x** _∈ 𝑃_ **x** 0 _}_<sup>_∼_</sup> = _{_ ( **x** _𝑑, 𝑧_ ) _| 𝑧_ = _𝑧_<sup>0</sup> + _𝑔𝑐_ ( **n** ) _·_ ( **x** _𝑑 −_ **x** _𝑑_<sup>0)</sup><sup>_,_</sup><sup>**x**</sup><sup>_𝑑∈_R</sup><sup>_𝑑}._(5.4)</sup> 

This implies 

_{_ ( **x** _, 𝑧_ ) _| 𝑧 ≥ 𝑧_<sup>0</sup> + **n** _·_ ( **x** _−_ **x**<sup>0</sup> ) _,_ **x** _∈ 𝑃_ **x** 0 _}_<sup>_∼_</sup> = _{_ ( **x** _𝑑, 𝑧_ ) _| 𝑧 ≥ 𝑧_<sup>0</sup> + _𝑔𝑐_ ( **n** ) _·_ ( **x** _𝑑 −_ **x** _𝑑_<sup>0)</sup><sup>_,_</sup><sup>**x**</sup><sup>_𝑑∈_R</sup><sup>_𝑑}._(5.5)</sup> 

Moreover, the tangent plane on **x** _𝑑_<sup>0defined as</sup> 



satisfies 



72

<!-- page 83 -->

_5.3 Convex hull of graphs of polynomial functions over a polytope_ 

We prove the above claim first. For any **n** = ( **n** 1 _,_ **n** 2 _, . . . ,_ **n** _𝑛_ )<sup>_𝑇_</sup> _∈_ R<sup>_𝑛_</sup> , 



for all **x** _∈ 𝑃_ **x** 0 _,_ **x** _𝑑 ∈_ R<sup>_𝑑_</sup> with **x** _𝑑_ = _𝑔𝑑_ ( **x** ). This implies (5.4) and (5.5) holds analogously. To prove (5.6), it suffices to show 



which is true if for every _𝑥𝑗_ with _𝑗_ = 1 _. . . , 𝑑_ we have 

Since 



we get (5.7) by using the chain rule when computing _𝜕𝑥_<sup>_<u>𝜕𝑓𝑑</u>_</sup> _𝑗_<sup>(</sup><sup>**x**</sup> _𝑑_<sup>0).</sup> 

Equation (5.4) says that for a given hyperplane _𝐻_ ( **x**<sup>0</sup> _,_ **n** ), the graph with restriction **x** _∈ 𝑃_ **x** 0 in R<sup>_𝑛_+1</sup> which is _{_ ( **x** _, 𝑧_ ) _| 𝑧_ = **n** ( **x** _−_ **x**<sup>0</sup> ) _−𝑧_<sup>0</sup> _,_ **x** _∈ 𝑃_ **x** 0 _}_ is affinely isomorphic to the hyperplane 

73

<!-- page 84 -->

_Chapter 5 Convex Hull of Graphs of Polynomial Functions_ 

_𝐻_ ( **x** _𝑑_<sup>0</sup><sup>_, 𝑔𝑐_(</sup><sup>**n**)) in R</sup><sup>_𝑑_+1. Equation (5.5) translates (5.4) to halfspaces, and (5.6) similarly for tangent</sup> hyperplanes. 

Now we are ready to prove the remaining part of “ _⇒_ ”. Let _𝐻_ = _{_ ( **x** _, 𝑧_ ) _| 𝑧_ = _𝑧_<sup>0</sup> + **n**<sup>0</sup> _·_ ( **x** _−_ **x**<sup>0</sup> ) _}_ be the hypothesized hyperplane for showing globally convexity. Similar to the proof of the claim above, it implies that 



Note that if _𝐻_ is valid, then we have _𝐿_ 1 = _𝐹_ **x** 0, which is equivalent to the case that _𝑇𝐼_ **x** 0 ( **x**<sup>0</sup> ) is below _𝒮_ over _𝐹_ **x** 0 and is isomorphic to _𝑅_ 1 = _𝐹𝑑_ . This implies that **x** _𝑑_<sup>0is a globally convex</sup> domain point in R<sup>_𝑑_</sup> . _2_ 

##### **_Corollary 5.13_** 

_Let_ **x**<sup>0</sup> _∈ 𝜕𝑋 with corresponding 𝐼_ **x** 0 _. Define 𝑇𝐼_ **x** 0 ( **x**<sup>0</sup> ) = _𝑇_ ( **x**<sup>0</sup> ) _∩{_ ( **x** _, 𝑧_ ) _| 𝑎𝑖_<sup>_𝑇_</sup><sup>**x**=</sup><sup>_𝑏𝑖, 𝑖∈𝐼_</sup> **x**<sup>0</sup><sup>_}._</sup> _Every valid hyperplane 𝐻 through_ ( **x**<sup>0</sup> _, 𝑓_ ( **x**<sup>0</sup> )) _contains the affine set 𝑇𝐼_ **x** 0 ( **x**<sup>0</sup> ) _, i.e.,_ 



**Proof.** We use all definitions and results from the proof of “ _⇒_ ” of Theorem 5.12. If **x** _𝑑_<sup>0and</sup><sup>**x**0 are both an extreme point in</sup><sup>_𝐹𝑑_and</sup><sup>_𝑋_respectively, then we have</sup> 



Otherwise **x** _𝑑_<sup>0is an interior point in</sup><sup>_𝐹𝑑_. Similar to the proof of Equation (5.4) in the proof of</sup> “ _⇒_ ” of Theorem 5.12, it implies for _𝐻_ = _𝐻_ ( **x**<sup>0</sup> _,_ **n** ) that 



Note that _𝐿_ 2 = _𝐻 ∩{_ ( **x** _, 𝑧_ ) _|_ **x** _∈ 𝑃_ **x** 0 _}_ and 



and thus 



where ( _*_ ) is followed from Theorem 5.8. 



74

<!-- page 85 -->

_5.3 Convex hull of graphs of polynomial functions over a polytope_ 

Recall Example 5.11 again. We have _𝑇𝐼_ **x** 0 ( **x**<sup>0</sup> ) = _{_ ( _𝑥, 𝑦, 𝑧_ ) _| 𝑧_ = 78 _𝑥 −_ 614 _, 𝑦_ = 4 _}_ for the globally convex point **x**<sup>0</sup> = (1 _,_ 4), see the green line in Figure 5.4. Corollary 5.13 shows that every valid hyperplane through ( **x**<sup>0</sup> _, 𝑓_ ( **x**<sup>0</sup> )) contains _𝑇𝐼_ **x** 0 ( **x**<sup>0</sup> ). Note that _𝑇𝐼_ **x** 0 ( **x**<sup>0</sup> ) is an affine set contained in the tangent plane _𝑇_ ( **x**<sup>0</sup> ), we call it a subtangent plane. We give a general definition of subtangent planes that are contained in a valid hyperplane. 

##### **Definition 5.14 (Subtangent planes)** 

Let **x**<sup>0</sup> _∈ 𝜕𝑋_ with corresponding _𝐼_ **x** 0. For every _𝐼 ⊂ 𝐼_ **x** 0, a corresponding _subtangent plane 𝑇𝐼_ ( **x**<sup>0</sup> ) is defined as 



A subtangent plane _𝑇𝐼_ ( **x**<sup>0</sup> ) is _valid_ if there exists a valid hyperplane _𝐻_ with _𝑇𝐼_ ( **x**<sup>0</sup> ) _⊂ 𝐻_ . Note that _𝑇_ ( **x**<sup>0</sup> ) may not be valid and yet _𝑇𝐼_ ( **x**<sup>0</sup> ) is valid by choosing _𝐻̸_ = _𝑇_ ( **x**<sup>0</sup> ). A valid subtangent plane through ( **x**<sup>0</sup> _, 𝑓_ ( **x**<sup>0</sup> )) is said to be _maximally valid_ if there does not exist any other valid subtangent plane _𝑇𝐼 ′_ ( **x**<sup>0</sup> ) such that _𝑇𝐼_ ( **x**<sup>0</sup> ) ⊊ _𝑇𝐼 ′_ ( **x**<sup>0</sup> ). 

We also extend the definition to **x**<sup>0</sup> _∈_ int _𝑋_ since _𝐼_ **x** 0 = _∅_ and _𝑇∅_ ( **x**<sup>0</sup> ) = _𝑇_ ( **x**<sup>0</sup> ) _._ 

Note that since _|𝐼_ **x** 0 _|_ = _𝑑_<sup>_′_</sup> there are 2<sup>_𝑑′_</sup> such subtangent planes and all of them are affine sets. For every _𝐼_ 1 _, 𝐼_ 2 with _𝐼_ 1 _, 𝐼_ 2 _⊂ 𝐼_ **x** 0 it implies that 



and it is clear that 



for _𝐼_ 1 _⊂ 𝐼_ 2 _⊂ 𝐼_ **x** 0. 

Corollary 5.13 shows that every valid hyperplane _𝐻_ through a boundary point ( **x**<sup>0</sup> _, 𝑓_ ( **x**<sup>0</sup> )) satisfies 



Face _𝐹_ **x** 0 of dimension less than _𝑛 −_ 1 is contained in a face of _𝑋_ of higher dimension. Example 5.15 below shows that there could exist another face _𝐹_ **x**<sup>10of</sup><sup>_𝑋_such that</sup><sup>_𝐹_</sup> **x**<sup>10⊋</sup><sup>_𝐹_</sup><sup>**x**0and</sup> there exists also a valid hyperplane _𝐻_<sup>1</sup> with _𝐻_<sup>1</sup> _⊃_ ( _𝑇_ ( **x**<sup>0</sup> ) _∩{_ ( **x** _, 𝑧_ ) _|_ **x** _∈ 𝐹_ **x**<sup>10</sup><sup>_}_).</sup> 

##### **Example 5.15** 

Consider the following example in R<sup>3</sup> . Let _𝑓_ ( _𝑥, 𝑦_ ) = _𝑥_<sup>2</sup> _−_ 5 _𝑥𝑦_ + _𝑦_<sup>2</sup> be the polynomial function over domain _𝑋_ = _{_ ( _𝑥, 𝑦_ ) _∈_ [ _−_ 3 _,_ 10] _×_ [ _−_ 3 _,_ 10] _}_ , shown in Figure 5.6. The inequalities for the halfspaces of _𝑋_ with _𝑥 ≥−_ 3, _𝑦 ≥−_ 3, _𝑥 ≤_ 10 and _𝑦 ≤_ 10 have corresponding index 1 _,_ 2 _,_ 3 and 4, respectively. The graph of _𝑓_ in R<sup>3</sup> is illustrated in Figure 5.5a. The domain point **x**<sup>0</sup> = ( _−_ 3 _, −_ 3) _∈ 𝑋_ is a boundary point with _𝐼_ **x** 0 = _{_ 1 _,_ 2 _}_ . Let _𝐹_ 1 = _{_ ( _𝑥, 𝑦_ ) _| 𝑥_ = _−_ 3 _, −_ 3 _≤ 𝑦 ≤_ 10 _}_ and _𝐹_ 2 = _{_ ( _𝑥, 𝑦_ ) _| −_ 3 _≤ 𝑥 ≤_ 10 _, 𝑦_ = _−_ 3 _}_ be two faces of _𝑋_ containing **x**<sup>0</sup> . The 

75

<!-- page 86 -->

_Chapter 5 Convex Hull of Graphs of Polynomial Functions_ 







<!-- Start of picture text -->
(a) The graph and graph on face(s) (b)  𝑇{ 1 } ( x 0 ) and  𝐻 1<br>(c)  𝑇{ 2 } ( x 0 ) and  𝐻 2 (d)  𝑇{ 1 , 2 } ( x 0 ) and  𝐻 3<br><!-- End of picture text -->

**Figure 5.5:** Example 5.15 for valid subtangent planes and corresponding valid hyperplanes 

graph of _𝑓_ with restriction **x** _∈ 𝐹_ 1 is the red curve in Figure 5.5a and the graph of _𝑓_ with restriction **x** _∈ 𝐹_ 2 is the blue curve in Figure 5.5a. In addition, the 2<sup>2</sup> = 4 subtangent planes are 



Consider the point **x**<sup>1</sup> = (10 _,_ 10) with _𝑓_ ( **x**<sup>1</sup> ) = _−_ 300. In the following, we investigate whether _𝑇∅_ ( **x**<sup>0</sup> ) is valid. It is clear that the point (10 _,_ 10 _,_ 9 _·_ 10 + 9 _·_ 10 + 27) = (10 _,_ 10 _,_ 207) _∈ 𝑇∅_ ( **x**<sup>0</sup> ). Note that the point _𝑃_<sup>1</sup> = ( **x**<sup>1</sup> _, 𝑓_ ( **x**<sup>1</sup> )) = (10 _,_ 10 _, −_ 300) is below _𝑇∅_ ( **x**<sup>0</sup> ) because _𝑃_<sup>1</sup> is below the point (10 _,_ 10 _,_ 207). Hence _𝑇∅_ ( **x**<sup>0</sup> ) is not valid. The subtangent plane _𝑇{_ 1 _}_ ( **x**<sup>0</sup> ) (red line 

76

<!-- page 87 -->

_5.3 Convex hull of graphs of polynomial functions over a polytope_ 



<!-- Start of picture text -->
10<br>5<br>0<br>− 4 − 2 0 2 4 6 8 10<br><!-- End of picture text -->

**Figure 5.6:** Domain _𝑋_ = _{_ ( _𝑥, 𝑦_ ) _∈_ [ _−_ 3 _,_ 10] _×_ [ _−_ 3 _,_ 10] _}_ 

in Figure 5.5b and in Figure 5.5d) is valid since the hyperplane _𝐻_<sup>1</sup> (green plane in Figure 5.5b) with 

_𝐻_<sup>1</sup> = aff _{𝑇{_ 1 _}, {𝑃_<sup>1</sup> _}}_ = _{_ ( _𝑥, 𝑦, 𝑧_ ) _| 𝑧_ = _−_ 30 _𝑥_ + 9 _𝑦 −_ 90 _}_ 

can be verified to be valid and _𝑇{_ 1 _}_ ( **x**<sup>0</sup> ) _⊂ 𝐻_<sup>1</sup> . Similarly, _𝑇{_ 2 _}_ ( **x**<sup>0</sup> ) (blue line in Figure 5.5c and in Figure 5.5d) is valid since the hyperplane _𝐻_<sup>2</sup> (green plane in Figure 5.5c) with 



can be verified to be valid and _𝑇{_ 2 _}_ ( **x**<sup>0</sup> ) _⊂ 𝐻_<sup>2</sup> . Let 



with _{_ ( _−_ 3 _, −_ 3 _, −_ 27) _} ⊂ 𝐻_<sup>3</sup> and _{𝑃_<sup>1</sup> _} ⊂ 𝐻_<sup>3</sup> . The affine set _𝐻_<sup>3</sup> (green plane in Figure 5.5d) can also be verified to be valid. The subtangent plane _𝑇{_ 1 _,_ 2 _}_ ( **x**<sup>0</sup> ) (black point in Figure 5.5d) is valid since _𝑇{_ 1 _,_ 2 _}_ ( **x**<sup>0</sup> ) _⊂ 𝐻_<sup>3</sup> . 

Note that _𝑇{_ 1 _}_ ( **x**<sup>0</sup> ) and _𝑇{_ 2 _}_ ( **x**<sup>0</sup> ), both through ( **x**<sup>0</sup> _, 𝑓_ ( **x**<sup>0</sup> )), are maximally valid subtangent planes. Hence a maximally valid subtangent plane does not have to be unique. _♢_ 

##### **Definition 5.16** 

Let _𝑆_ 1 _, 𝑆_ 2 _⊂_ R<sup>_𝑛_+1</sup> be two sets. For a given domain _𝐷 ⊂_ R<sup>_𝑛_</sup> , _𝑆_ 1 is said to be _(strictly) below 𝑆_ 2 over _𝐷_ if _𝜋_ **x** ( _𝑆_ 1) _∩ 𝜋_ **x** ( _𝑆_ 2) _∩ 𝐷̸_ = _∅_ and for every **x**<sup>0</sup> _∈ 𝜋_ **x** ( _𝑆_ 1) _∩ 𝜋_ **x** ( _𝑆_ 2) _∩ 𝐷_ and _𝑧_<sup>1</sup> _, 𝑧_<sup>2</sup> _∈_ R with ( **x**<sup>0</sup> _, 𝑧_<sup>1</sup> ) _∈ 𝑆_ 1 and ( **x**<sup>0</sup> _, 𝑧_<sup>2</sup> ) _∈ 𝑆_ 2, we have 



In this case we also call _𝑆_ 2 is _(strictly) above 𝑆_ 1 over _𝐷_ . We omit “over _𝐷_ ” if 



77

<!-- page 88 -->

_Chapter 5 Convex Hull of Graphs of Polynomial Functions_ 



**Figure 5.7:** Example of half hyperplanes for Lemma 5.18 and Lemma 5.19 

##### **Remark 5.17** 

In the definition above, the comparison _below_ or _above_ allows the compared sets to have intersection points. Note that for the special case _𝑆_ 1 = _𝑆_ 2, we also have _𝑆_ 1 is above _𝑆_ 2 as well as _𝑆_ 1 is below _𝑆_ 2. 

Note that a hyperplane _𝐻_ is valid if and only if it is below _𝒮_ . In the example shown in Figure 5.11a, _𝐻_<sup>_𝑖_</sup> is below _𝐻_<sup>_𝑗_</sup> over [ _𝑙, 𝑢_ ] for all _𝑖, 𝑗_ with 1 _≤ 𝑖< 𝑗 ≤_ 4 and _𝐻_<sup>_𝑖_</sup> is below _𝒮_ for all _𝑖 ∈{_ 1 _,_ 2 _,_ 3 _,_ 4 _}_ . Note that for any _𝑆_ 1 _, 𝑆_ 2 _, 𝑆_ 3 _⊂_ R<sup>_𝑛_+1</sup> with _𝑆_ 1 is below _𝑆_ 2 over _𝐷_<sup>1</sup> _⊂_ R<sup>_𝑛_</sup> and _𝑆_ 2 is below _𝑆_ 3 over _𝐷_<sup>2</sup> _⊂_ R<sup>_𝑛_</sup> , _𝑆_ 1 is below _𝑆_ 3 over _𝐷_<sup>1</sup> _∩ 𝐷_<sup>2</sup> . 

**_Lemma 5.18 (Half hyperplanes)_** 

_Let_ 





_with the normal vector_ **n**<sup>2</sup> _∈_ R<sup>_𝑛_</sup> _be two nonvertical and nonparallel hyperplanes with an intersection point_ ( **x**<sup>0</sup> _, 𝑧_<sup>0</sup> ) _∈ 𝐻_<sup>1</sup> _∩ 𝐻_<sup>2</sup> _. Let_ 

_𝜋_ **x** ( _𝐻_<sup>1</sup> _∩𝐻_<sup>2</sup> ) = _{_ **x** _∈_ R<sup>_𝑛_</sup> _|𝑧_<sup>0</sup> + **n**<sup>1</sup> _·_ ( **x** _−_ **x**<sup>0</sup> ) = _𝑧_<sup>0</sup> + **n**<sup>2</sup> _·_ ( **x** _−_ **x**<sup>0</sup> ) _}_ = _{_ **x** _∈_ R<sup>_𝑛_</sup> _|_ ( **n**<sup>1</sup> _−_ **n**<sup>2</sup> ) _·_ ( **x** _−_ **x**<sup>0</sup> ) = 0 _}._ 

78

<!-- page 89 -->

_5.3 Convex hull of graphs of polynomial functions over a polytope_ 

_Then 𝐻_<sup>1</sup> _is below 𝐻_<sup>2</sup> _over 𝐿_ := _{_ **x** _∈_ R<sup>_𝑛_</sup> _|_ ( **n**<sup>1</sup> _−_ **n**<sup>2</sup> ) _·_ ( **x** _−_ **x**<sup>0</sup> ) _≤_ 0 _}._ 

_In addition, for any set 𝑆 with 𝑆 ⊂ 𝐿 or 𝑆 ⊂ 𝑅_ := _{_ **x** _∈_ R<sup>_𝑛_</sup> _|_ ( **n**<sup>1</sup> _−_ **n**<sup>2</sup> ) _·_ ( **x** _−_ **x**<sup>0</sup> ) _≥_ 0 _}, either 𝐻_<sup>1</sup> _is below 𝐻_<sup>2</sup> _over 𝑆 or 𝐻_<sup>2</sup> _is below 𝐻_<sup>1</sup> _over 𝑆._ 

**Proof.** For any **x** _∈ 𝐿_ we compare ( **x** _, 𝑧_<sup>1</sup> ) _∈ 𝐻_<sup>1</sup> and ( **x** _, 𝑧_<sup>2</sup> ) _∈ 𝐻_<sup>2</sup> with 



which means _𝐻_<sup>1</sup> is below _𝐻_<sup>2</sup> over _𝐿_ . 

After that, the second part is trivial to prove. 



Note that if we write _𝜋_ **x** ( _𝐻_<sup>1</sup> _∩ 𝐻_<sup>2</sup> ) = _{_ **x** _∈_ R<sup>_𝑛_</sup> _|_ ( **n**<sup>2</sup> _−_ **n**<sup>1</sup> ) _·_ ( **x** _−_ **x**<sup>0</sup> ) = 0 _}_ , then _𝐻_<sup>1</sup> is above _𝐻_<sup>2</sup> over _{_ **x** _∈_ R<sup>_𝑛_</sup> _|_ ( **n**<sup>2</sup> _−_ **n**<sup>1</sup> ) _·_ ( **x** _−_ **x**<sup>0</sup> ) _≤_ 0 _}_ = _{_ **x** _∈_ R<sup>_𝑛_</sup> _|_ ( **n**<sup>1</sup> _−_ **n**<sup>2</sup> ) _·_ ( **x** _−_ **x**<sup>0</sup> ) _≥_ 0 _}_ = R. An example is shown in Figure 5.7. 

##### **_Lemma 5.19_** 

_Consider the set 𝑃_<sup>_𝑛−_1</sup> = _{_ ( **x** _, 𝑧_ ) _| 𝑧_ = _𝑧_<sup>0</sup> + **n**<sup>1</sup> _·_ ( **x** _−_ **x**<sup>0</sup> ) _,_ ( **n**<sup>1</sup> _−_ **n**<sup>2</sup> ) _·_ ( **x** _−_ **x**<sup>0</sup> ) = 0 _} for_ **n**<sup>1</sup> _,_ **n**<sup>2</sup> _∈_ R<sup>_𝑛_</sup> _,_ **n**<sup>1</sup><sup>_̸_</sup> = **n**<sup>2</sup> _and_ **x**<sup>0</sup> _∈ 𝑋, 𝑧_<sup>0</sup> _∈_ R _. Then 𝑃_<sup>_𝑛−_1</sup> _is an affine set of dimension_ ( _𝑛 −_ 1) _. For any compact set 𝑆 ∈_ R<sup>_𝑛_+1</sup> _with 𝜋_ **x** ( _𝑆_ ) _⊂{_ **x** _|_ ( **n**<sup>1</sup> _−_ **n**<sup>2</sup> ) _·_ ( **x** _−_ **x**<sup>0</sup> ) _<_ 0 _} or 𝜋_ **x** ( _𝑆_ ) _⊂{_ **x** _|_ ( **n**<sup>1</sup> _−_ **n**<sup>2</sup> ) _·_ ( **x** _−_ **x**<sup>0</sup> ) _>_ 0 _}, there exists a hyperplane 𝐻 ⊃ 𝑃_<sup>_𝑛−_1</sup> _which is below 𝑆._ 

**Proof.** The set _𝑃_<sup>_𝑛−_1</sup> can be equivalently written as 



which is an intersection of two nonparallel hyperplanes. Hence it is an affine set of dimension ( _𝑛 −_ 1). 

Note that for any ( **x** _, 𝑧_ ) _∈ 𝑆_ , we have **x** _̸ ∈ 𝜋_ **x** ( _𝑃_<sup>_𝑛−_1</sup> ). The affine set aff _{𝑃_<sup>_𝑛−_1</sup> _, {_ ( **x** _, 𝑧_ ) _}}_ is then a nonvertical hyperplane. We take an arbitrary fixed point **x**<sup>_𝑟_</sup> _∈ 𝜋_ **x** ( _𝑆_ ) as a _reference point_ , with an affine set _{_ ( **x**<sup>_𝑟_</sup> _, 𝑧_ ) _| 𝑧 ∈_ R _}_ . For any ( **x** _, 𝑧_ ) _∈ 𝑆_ , aff _{𝑃_<sup>_𝑛−_1</sup> _, {_ ( **x** _, 𝑧_ ) _}}_ has exactly one intersecting point with the affine set _{_ ( **x**<sup>_𝑟_</sup> _, 𝑧_ ) _| 𝑧 ∈_ R _}_ , see examples in Figure 5.7 with ( **x** _, 𝑧_ ) = ( **x**<sup>1</sup> _, 𝑧_<sup>1</sup> ) or ( **x** _, 𝑧_ ) = ( **x**<sup>2</sup> _, 𝑧_<sup>2</sup> ) . Denoting the intersection point by ( **x**<sup>_𝑟_</sup> _, 𝑓_<sup>**x**</sup><sup>_𝑟_</sup> ( **x** )) with 



and _𝑓_<sup>**x**</sup><sup>_𝑟_</sup> : _𝜋_ **x** ( _𝑆_ ) _→_ R. Function _𝑓_<sup>**x**</sup><sup>_𝑟_</sup> is continuous since the affine function above is continuous. Let ( **x**<sup>1</sup> _, 𝑧_<sup>1</sup> ) _∈ 𝑆_ and ( **x**<sup>2</sup> _, 𝑧_<sup>2</sup> ) _∈ 𝑆_ . Then the hyperplane aff _{𝑃_<sup>_𝑛−_1</sup> _, {_ ( **x**<sup>1</sup> _, 𝑧_<sup>1</sup> ) _}}_ is below aff _{𝑃_<sup>_𝑛−_1</sup> _, {_ ( **x**<sup>2</sup> _, 𝑧_<sup>2</sup> ) _}}_ over _𝑆_ if and only if _𝑓_<sup>**x**</sup><sup>_𝑟_</sup> ( **x**<sup>1</sup> ) _≤ 𝑓_<sup>**x**</sup><sup>_𝑟_</sup> ( **x**<sup>2</sup> ), see an example in Figure 5.7. 

Due to the Weierstrass Theorem, we can find ( **x**<sup>_*_</sup> _, 𝑧_<sup>_*_</sup> ) _∈ 𝑆_ such that _𝑓_<sup>**x**</sup><sup>_𝑟_</sup> attains a minimum at **x**<sup>_*_</sup> . Then we have aff _{𝑃_<sup>_𝑛−_1</sup> _, {_ ( **x**<sup>_*_</sup> _, 𝑧_<sup>_*_</sup> ) _}}_ is below aff _{𝑃_<sup>_𝑛−_1</sup> _, {_ ( **x**<sup>_𝑖_</sup> _, 𝑧_<sup>_𝑖_</sup> ) _}}_ for any ( **x**<sup>_𝑖_</sup> _, 𝑧_<sup>_𝑖_</sup> ) _∈ 𝑆_ . This implies that aff _{𝑃_<sup>_𝑛−_1</sup> _, {_ ( **x**<sup>_*_</sup> _, 𝑧_<sup>_*_</sup> ) _}}_ is below any ( **x**<sup>_𝑖_</sup> _, 𝑧_<sup>_𝑖_</sup> ) _∈ 𝑆_ . Hence the hyperplane _𝐻_ := aff _{𝑃_<sup>_𝑛−_1</sup> _, {_ ( **x**<sup>_*_</sup> _, 𝑧_<sup>_*_</sup> ) _}}_ is below _𝑆_ . _2_ 

79

<!-- page 90 -->

_Chapter 5 Convex Hull of Graphs of Polynomial Functions_ 



**Figure 5.8:** A point sequence in the neighborhood of **x**<sup>0</sup> 

With the following lemma we prove that a hyperplane _𝐻_ is valid if and only if _𝐻_ is below _𝒮_ over _𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> . 

##### **_Lemma 5.20_** 

_The hyperplane 𝐻_ ( **x**<sup>0</sup> _,_ **n**<sup>0</sup> ) _is below 𝒮 over 𝑋 if and only if 𝐻_ ( **x**<sup>0</sup> _,_ **n**<sup>0</sup> ) _is below 𝒮 over 𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> _, which means for every_ **x** _∈ 𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> _it satisfies_ 



**Proof.** Direction ” _⇒_ “ simply follows since _𝑋 ⊃ 𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> . 

For the proof of ” _⇐_ “, first consider the optimization problem 



which has a continuous objective function over a compact feasible region. Since _𝑋_ is compact, an optimum always exists due to the Weierstrass Theorem. Due to **x**<sup>0</sup> _∈ 𝑋_ , we have 



The hyperplane _𝐻_ ( **x**<sup>0</sup> _,_ **n**<sup>0</sup> ) is valid if and only if the optimization problem (5.9) has optimal value 0. Note that by assumption, every **x** _∈ 𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> satisfies (5.8) . The hyperplane _𝐻_ ( **x**<sup>0</sup> _,_ **n**<sup>0</sup> ) is valid if the inequality holds also for every **x** _∈ 𝑋 ∖ 𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> . We assume there exists an **x**<sup>_−_</sup> _∈ 𝑋 ∖ 𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> with 



Then the optimization problem (5.9) possesses an optimal solution ( **x**<sup>_*_</sup> _, 𝑧_<sup>_*_</sup> ) with value _<_ 0, i.e., 



Note that **x**<sup>_*_</sup> is a globally convex domain point since _𝐻_ ( **x**<sup>_*_</sup> _,_ **n**<sup>0</sup> ) is valid. This is a contradiction to (5.8) for every **x** _∈ 𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> . It implies then **x**<sup>_−_</sup> does not exist and (5.8) is also satisfied for every _2_ **x** _∈ 𝑋 ∖ 𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> . Hence _𝐻_ ( **x**<sup>0</sup> _,_ **n**<sup>0</sup> ) is a valid hyperplane. 

80

<!-- page 91 -->

_5.3 Convex hull of graphs of polynomial functions over a polytope_ 

**Proof idea of direction “** _⇐_ **” of Theorem 5.12.** Recall Example 5.11. As shown in Figure 5.4b, for _𝒮𝑑_ , ( **x** _𝑑_<sup>0</sup><sup>_, 𝑓𝑑_(</sup><sup>**x**</sup> _𝑑_<sup>0)) = (1</sup><sup>_, −_536) is globally convex. To show Theorem 5.12, we need to prove</sup> that there exists a valid hyperplane through ( **x**<sup>0</sup> _, 𝑓_ ( **x**<sup>0</sup> )) = (1 _,_ 4 _, −_ 536), which is the red point in Figure 5.4a. According to Corollary 5.13, every such hyperplane should contain _𝑇𝐼_ **x** 0 ( **x**<sup>0</sup> ) which is the green line in Figure 5.4a. Note that in this example _𝑇𝐼_ **x** 0 ( **x**<sup>0</sup> ) is an affine set of dimension 1. According to Lemma 5.19, by setting _𝑃_<sup>_𝑛−_1</sup> = _𝑇𝐼_ **x** 0 ( **x**<sup>0</sup> ), for any subset _𝑋_<sup>_′_</sup> _⊂ 𝑋_ with _𝑋_<sup>_′_</sup> _∩ 𝐹_ **x** 0 = _∅_ , there exists a hyperplane _𝐻 ⊃ 𝑇𝐼_ **x** 0 ( **x**<sup>0</sup> ) such that _𝐻_ is below _𝒮_ over _𝑋_<sup>_′_</sup> . 

The proof idea is as follows. After finding a set _𝑃_<sup>_𝑛−_1</sup> as described in Lemma 5.19, we split _𝑋_ into two compact sets _𝑋_<sup>_𝑀_</sup> and _𝑋_<sup>Δ</sup> such that _𝜋_ **x** ( _𝑃_<sup>_𝑛−_1</sup> ) _⊂ 𝑋_<sup>_𝑀_</sup> and _𝑋_<sup>Δ</sup> _∩ 𝜋_ **x** ( _𝑃_<sup>_𝑛−_1</sup> ) = _∅_ as well as _𝑋_ = _𝑋_<sup>_𝑀_</sup> _∪ 𝑋_<sup>Δ</sup> . After that we first find _𝐻_<sup>_*_</sup> _⊃ 𝑃_<sup>_𝑛−_1</sup> such that _𝐻_<sup>_*_</sup> is below _𝒮_ over _𝑋_<sup>_𝑀_</sup> . In addition, we find _𝐻_<sup>_**_</sup> _⊃ 𝑃_<sup>_𝑛−_1</sup> such that _𝐻_<sup>_**_</sup> is below _𝒮_ over _𝑋_<sup>Δ</sup> . According to Lemma 5.18, _𝐻_<sup>_*_</sup> is below _𝐻_<sup>_**_</sup> over _𝑋_ or _𝐻_<sup>_**_</sup> is below _𝐻_<sup>_*_</sup> over _𝑋_ . If _𝐻_<sup>_*_</sup> is below _𝐻_<sup>_**_</sup> over _𝑋_ , then _𝐻_<sup>_*_</sup> is below _𝒮_ over _𝑋_<sup>Δ</sup> . Together with _𝐻_<sup>_*_</sup> is below _𝒮_ over _𝑋_<sup>_𝑀_</sup> , _𝐻_<sup>_*_</sup> is then below _𝒮_ over _𝑋_<sup>_𝑀_</sup> _∪ 𝑋_<sup>Δ</sup> , hence it is valid. Otherwise if _𝐻_<sup>_**_</sup> is below _𝐻_<sup>_*_</sup> over _𝑋_ , _𝐻_<sup>_**_</sup> is then valid. 

The following lemma helps us to find _𝑋_<sup>_𝑀_</sup> and _𝐻_<sup>_*_</sup> as mentioned in the proof idea. 

##### **_Lemma 5.21_** 

_For every_ **x**<sup>0</sup> _∈ 𝑋_ ˇ<sup>_𝑔_</sup> _, there exists an 𝜀>_ 0 _such that 𝑇_ ( **x**<sup>0</sup> ) _is below 𝒮 over 𝑋_ ˇ<sup>_𝑔_</sup> _∩ 𝐵𝜀_ ( **x**<sup>0</sup> ) _. Furthermore, every valid hyperplane 𝐻 through_ ( **x**<sup>0</sup> _, 𝑓_ ( **x**<sup>0</sup> )) _is below 𝑇_ ( **x**<sup>0</sup> ) _over 𝑋._ 

**Proof.** Note that for any **x**<sup>0</sup> _∈_ int _𝑋_ this lemma is clear due to Lemma 5.5 and Theorem 5.8. We need only to consider the case **x**<sup>0</sup> _∈ 𝜕𝑋_ . For a given globally convex domain point **x**<sup>0</sup> _∈ 𝜕𝑋 ∩ 𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> , we want to capture the globally convex domain points in its neighborhood. Let _𝐴, 𝐵 ⊂_ R<sup>_𝑛_+1</sup> be two subsets, then 



if _𝜋𝑧_ ( _𝐴_ ) = R or _𝜋𝑧_ ( _𝐵_ ) = R. 

For a given **x**<sup>0</sup> _∈ 𝜕𝑋_ , every subtangent plane _𝑇𝐽_ ( **x**<sup>0</sup> ) _, 𝐽 ⊂ 𝐼_ **x** 0 fulfills 



by using (5.10) iteratively. 

It implies that _𝜋_ **x** ( _𝑇𝐽_ ( **x**<sup>0</sup> )) _∩ 𝑋_ is a face of _𝑋_ for _𝐽̸_ = _∅_ , denoting by 



We define additionally _𝐹∅_ ( **x**<sup>0</sup> ) := _𝜋_ **x** ( _𝑇_ ( **x**<sup>0</sup> )) _∩ 𝑋_ = _𝑋_ . For every _𝐼 ⊂ 𝐼_ **x** 0 we have 



81

<!-- page 92 -->

_Chapter 5 Convex Hull of Graphs of Polynomial Functions_ 

which follows directly from the definition of subtangent planes. 

For any _𝑇𝐼_ ( **x**<sup>0</sup> ) which is below _𝒮_ , _𝑇_ ( **x**<sup>0</sup> ) is then below _𝒮_ over _𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> _∩ 𝐵𝜀_ ( **x**<sup>0</sup> ) _∩ 𝜋_ **x** ( _𝑇𝐼_ ( **x**<sup>0</sup> )) for any _𝜀>_ 0. It implies that _𝑇_ ( **x**<sup>0</sup> ) is below _𝒮_ over 



Note that 



In the following we need only to prove that for a sufficiently small _𝜀>_ 0 it holds 



which implies the first consequence that _𝑇_ ( **x**<sup>0</sup> ) is below _𝒮_ over _𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> _∩ 𝐵𝜀_ ( **x**<sup>0</sup> ). Before proving (5.11) we first prove that for every **x**<sup>0</sup> _∈ 𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> there exists an _𝜀𝐽 >_ 0 such that any subtangent plane _𝑇𝐽_ ( **x**<sup>0</sup> ) _, 𝐽 ⊂ 𝐼_ **x** 0 that _does not fulfill_ the condition _𝑇𝐽_ ( **x**<sup>0</sup> ) is below _𝒮_ satisfies 



Assume that there does not exist an _𝜀𝐽_ for which (5.12) holds. Then there exists _𝐽 ⊂ 𝐼_ **x** 0 such that _𝑇𝐽_ ( **x**<sup>0</sup> ) does not fulfill _𝑇𝐽_ ( **x**<sup>0</sup> ) is below _𝒮_ and for every _𝜀𝐽 >_ 0 



Recall that _𝐹𝐽_ ( **x**<sup>0</sup> ) is a compact set. There exists then a point sequence ( **x**<sup>_𝑖_</sup> ) _𝑖∈_ N _⊂ 𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> , as shown in Figure 5.8, such that 



for _𝜀𝐽 >_ 0. The point **x**<sup>_𝑖_</sup> for any _𝑖 ∈_ N is a globally convex domain point and a relative interior point in _𝐹𝐽_ ( **x**<sup>0</sup> ). Denoting **x**<sup>_𝑖_</sup> by **y** , the function 



evaluates the validity of the tangent plane _𝑇_ ( **y** ) through ( **y** _, 𝑓_ ( **y** )): Tangent plane _𝑇_ ( **y** ) is valid if and only if _𝐺_ **y** ( **x** ) _≥_ 0 for all **x** _∈ 𝑋_ ; subtangent plane _𝑇𝐽_ ( **y** ) is below _𝒮_ if and only if _𝐺_ **y** ( **x** ) _≥_ 0 for all **x** _∈ 𝐹𝐽_ ( **y** ). Consider the function 



82

<!-- page 93 -->

_5.3 Convex hull of graphs of polynomial functions over a polytope_ 

With “ _⇒_ ” of Theorem 5.12, **y** _∈ 𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> implies that _𝑇𝐽_ ( **y** ) is below _𝒮_ which is equivalent to _𝑇_ ( **y** ) is below _𝒮_ over _𝐹𝐽_ ( **y** ). Thus, _ℎ_ ( **x**<sup>_𝑖_</sup> ) _≥_ 0 for every _𝑖 ∈_ N. For any **y** function _𝐺_ **y** ( **x** ) is a continuous function, it implies _ℎ_ is also continuous since it maps from a compact set to the minimum of _𝐺_ **y** ( **x** ). Together with lim _𝑖→∞_ **x**<sup>_𝑖_</sup> = **x**<sup>0</sup> it implies that _ℎ_ ( **x**<sup>0</sup> ) _≥_ 0. This implies that _𝑇𝐽_ ( **x**<sup>0</sup> ) is below _𝒮_ . This is a contradiction to our assumption. Hence there exists an _𝜀𝐽 >_ 0 such that 



Since we have finitely many subtangent planes through ( **x**<sup>0</sup> _, 𝑓_ ( **x**<sup>0</sup> )), there exists an _𝜀>_ 0 which is the minimum of all _𝜀𝐽_ such that (5.12) holds for every such subtangent plane through ( **x**<sup>0</sup> _, 𝑓_ ( **x**<sup>0</sup> )). 

Recall (5.11) that we are now ready to prove. For any _𝐽 ⊂ 𝐼_ **x** 0 with _𝐽̸_ = _𝐼_ **x** 0, we study now the point set _𝐹𝐽_ ( **x**<sup>0</sup> ) _∩ 𝐵𝜀_ ( **x**<sup>0</sup> ). For any **x** _∈ 𝐹𝐽_ ( **x**<sup>0</sup> ) _∩ 𝐵𝜀_ ( **x**<sup>0</sup> ) we have two cases, either 



or 



Since _𝐽 ⊂ 𝐼_ **x** 0 with _𝐽̸_ = _𝐼_ **x** 0, we have _𝐼_ **x** 0 _∖ 𝐽̸_ = _∅_ . For any **x** _∈ 𝜕_ (︀ _𝐹𝐽_ ( **x** 0) _∩ 𝐵𝜀_ ( **x** 0))︀, there exists _𝑖 ∈ 𝐼_ **x** 0 _∖ 𝐽_ such that **x** _∈_ (︀ _𝜋_ **x** ( _𝑇𝐽 ′_ ( **x** 0)) _∩ 𝑋 ∩ 𝐵𝜀_ ( **x** 0))︀ with _𝐽 ′_ = _𝐽 ∪{𝑖}_ . Together with _𝜋_ **x** ( _𝑇𝐽 ′_ ( **x**<sup>0</sup> )) _⊂ 𝜋_ **x** ( _𝑇𝐽_ ( **x**<sup>0</sup> )) for any _𝐽 ⊂ 𝐽_<sup>_′_</sup> and the definition 



it implies then 



Note that for any sets _𝐴, 𝐵, 𝐶_ it holds 



For any _𝑇𝐽_ which does not fulfill _𝑇𝐽_ is below _𝒮_ , we have then 



83

<!-- page 94 -->

_Chapter 5 Convex Hull of Graphs of Polynomial Functions_ 

Using (5.14) iteratively and together with (5.12), it implies that 



for every _𝐽 ⊂ 𝐼_ **x** 0. This implies _𝑇_ ( **x**<sup>0</sup> ) is below _𝒮_ over 



Now it remains only to prove that every valid hyperplane _𝐻_ through ( **x**<sup>0</sup> _, 𝑓_ ( **x**<sup>0</sup> )) is below _𝑇_ ( **x**<sup>0</sup> ) over _𝑋_ . Assume that _𝐻̸_ = _𝑇_ ( **x**<sup>0</sup> ), otherwise we are done. An example for _𝑛_ = 1 is shown in Figure 5.9. Let _𝑋_ = [ _𝑙, 𝑢_ ] and _𝑙_ , _𝑥_<sup>_𝑚_</sup> and _𝑢_ be globally convex points. Tangent plane _𝑇_ ( _𝑙_ ), shown as the green line, is not valid. However, the example in Figure 5.9 shows that every valid hyperplane through ( _𝑙, 𝑓_ ( _𝑙_ )) is below _𝑇_ ( _𝑙_ ) over _𝑋_ ; it also shows that every hyperplane through ( _𝑙, 𝑓_ ( _𝑙_ )) which is above _𝑇_ ( _𝑙_ ) over _𝑋_ cannot be valid. For interior domain point _𝑥_<sup>_𝑚_</sup> , there does not exist another hyperplane through ( _𝑥_<sup>_𝑚_</sup> _, 𝑓_ ( _𝑥_<sup>_𝑚_</sup> )) which is below _𝑇_ ( _𝑥_<sup>_𝑚_</sup> ), thus there exists at most one valid hyperplane through ( _𝑥_<sup>_𝑚_</sup> _, 𝑓_ ( _𝑥_<sup>_𝑚_</sup> )) which is also implied by Theorem 5.8. For domain point _𝑢_ , _𝑇_ ( _𝑢_ ) is valid. In addition, every hyperplane through ( _𝑢, 𝑓_ ( _𝑢_ )) which is below _𝑇_ ( _𝑢_ ) over _𝑋_ is also valid; every hyperplane through ( _𝑢, 𝑓_ ( _𝑢_ )) which is not _𝑇_ ( _𝑢_ ) and above _𝑇_ ( _𝑢_ ) over _𝑋_ is not valid. 

We go back to the proof for general _𝑛_ . Under the assumption _𝐻̸_ = _𝑇_ ( **x**<sup>0</sup> ), hyperplanes _𝐻_ and _𝑇_ ( **x**<sup>0</sup> ) are not parallel due to the intersection point ( **x**<sup>0</sup> _, 𝑓_ ( **x**<sup>0</sup> )). Similar to the notation in Lemma 5.18, denote 



and 



with **n**<sup>0</sup> _∈_ R<sup>_𝑛_</sup> . Note that since **x**<sup>0</sup> is a boundary point of _𝑋_ , we have either _𝜋_ **x** ( _𝐻 ∩ 𝑇_ ( **x**<sup>0</sup> )) _∩_ int _𝑋̸_ = _∅_ or _𝜋_ **x** ( _𝐻 ∩ 𝑇_ ( **x**<sup>0</sup> )) _∩_ int _𝑋_ = _∅_ . If _𝜋_ **x** ( _𝐻 ∩ 𝑇_ ( **x**<sup>0</sup> )) _∩_ int _𝑋̸_ = _∅_ , then we have _𝐿 ∩_ int _𝑋̸_ = _∅_ and _𝑅 ∩_ int _𝑋̸_ = _∅_ . Lemma 5.18 implies _𝐻_ is above _𝑇_ ( **x**<sup>0</sup> ) over _𝐿_ or _𝑅_ . Without loss of generality, _𝐻_ is above _𝑇_ ( **x**<sup>0</sup> ) over _𝐿_ . Consider the graph of _𝑓_ over _𝐿∩𝐵𝜀_ ( **x**<sup>0</sup> ) _∩_ int _𝑋̸_ = _∅_ for any _𝜀>_ 0. There always exists a point **x**<sup>1</sup> _∈ 𝐿 ∩ 𝐵𝜀_ ( **x**<sup>0</sup> ) _∩_ int _𝑋_ such that ( **x**<sup>1</sup> _, 𝑓_ ( **x**<sup>1</sup> )) is below _𝐻_ . Thus _𝐻_ cannot be valid if _𝜋_ **x** ( _𝐻 ∩ 𝑇_ ( **x**<sup>0</sup> )) _∩_ int _𝑋̸_ = _∅_ . 

Now we consider the case _𝜋_ **x** ( _𝐻 ∩ 𝑇_ ( **x**<sup>0</sup> )) _∩_ int _𝑋_ = _∅_ . There are two cases, either _𝑋 ⊂ 𝐿_ or _𝑋 ⊂ 𝑅_ . Without loss of generality, let _𝑋 ⊂ 𝐿_ . Lemma 5.18 implies that _𝐻_ is either below _𝑇_ ( **x**<sup>0</sup> ) or above _𝑇_ ( **x**<sup>0</sup> ) over _𝑋_ . If _𝐻_ is above _𝑇_ ( **x**<sup>0</sup> ) over _𝑋_ , as we discussed above, using Taylor’s formula, there always exists a point **x**<sup>1</sup> _∈ 𝐵𝜀_ ( **x**<sup>0</sup> ) _∩_ int _𝑋_ such that ( **x**<sup>1</sup> _, 𝑓_ ( **x**<sup>1</sup> )) is below _𝐻_ . Thus _𝐻_ cannot be valid if _𝐻_ is above _𝑇_ ( **x**<sup>0</sup> ) over _𝑋_ . _2_ 

84

<!-- page 95 -->

_5.3 Convex hull of graphs of polynomial functions over a polytope_ 



**Figure 5.9:** Examples to compare hyperplanes and the tangent plane both through a common point 

Now we are ready to prove the direction “ _⇐_ ” of Theorem 5.12. 

**Proof (of “** **_⇐_ ” of Theorem 5.12).** For **x**<sup>0</sup> _∈ 𝜕𝑋_ , as we discussed before, there exists a smallest face _𝐹_ **x** 0 _⊂ 𝑋_ with **x**<sup>0</sup> _∈ 𝐹_ **x** 0. At the end of the proof of “ _⇒_ ” we showed that **x** _𝑑_<sup>0=</sup><sup>_𝑔𝑑_(</sup><sup>**x**0)</sup> is a globally convex domain point of _𝒮𝑑_ if and only if _𝑇𝐼_ **x** 0 ( **x**<sup>0</sup> ) is below _𝒮_ over _𝐹_ **x** 0. We want to show that there exists a valid hyperplane _𝐻 ⊃ 𝑇𝐼_ **x** 0 ( **x**<sup>0</sup> ). An example can be seen in Figure 5.10. Since _𝐹_ **x** 0 is a face of _𝑋_ , there exists vector _𝐶 ∈_ R<sup>_𝑛_</sup> _∖{_ 0 _}_ such that 



see [Sch86]. We define the affine set 



with _𝐹_ **x** 0 _⊂ 𝑋_ **x**<sup>_𝑛_0</sup><sup>_−_1</sup> and dimension _𝑛 −_ 1 and the set 



which satisfies _𝑋_<sup>_𝐿_</sup> _⊃ 𝑋_ . 

Besides ( **x**<sup>0</sup> _, 𝑓_ ( **x**<sup>0</sup> )), the subtangent plane _𝑇𝐼_ **x** 0 ( **x**<sup>0</sup> ) may have other intersection points with _𝒮_ , we denote the set of all intersection points by 



85

<!-- page 96 -->

_Chapter 5 Convex Hull of Graphs of Polynomial Functions_ 

with the corresponding domain set _𝑋𝒯_ **x** 0 = _𝜋_ **x** ( _𝒮𝑇_ **x** 0 ). For any **x**<sup>1</sup> _∈ 𝑋𝒯_ **x** 0 _,_ **x**<sup>1</sup><sup>_̸_</sup> = **x**<sup>0</sup> with ( **x**<sup>1</sup> _, 𝑓_ ( **x**<sup>1</sup> )) _∈ 𝑇_ ( **x**<sup>0</sup> ), we want to prove _𝑇_ ( **x**<sup>0</sup> ) is below _𝑇_ ( **x**<sup>1</sup> ) over _𝐹_ **x** 0. Let _𝑔_ 0 : R<sup>_𝑛_</sup> _→_ R and _𝑔_ 1 : R<sup>_𝑛_</sup> _→_ R be two affine functions such that 



Assume that the statement _𝑇_ ( **x**<sup>0</sup> ) is below _𝑇_ ( **x**<sup>1</sup> ) over _𝐹_ **x** 0 is not true, then for any _𝜀_ 1 _>_ 0 there exists 



with _𝑔_ 0( **x**<sup>2</sup> ) _< 𝑔_ 1( **x**<sup>2</sup> ). Using “Taylor’s Formula in Several Variables”(see the book [Edw94]), there exists **x**<sup>3</sup> which is a linear combination of **x**<sup>1</sup> and **x**<sup>2</sup> such that _𝑔_ 0( **x**<sup>3</sup> ) _> 𝑓_ ( **x**<sup>3</sup> ). This is a contradiction to the condition that _𝑇_ ( **x**<sup>0</sup> ) is below _𝒮_ over _𝐹_ **x** 0. Hence _𝑇_ ( **x**<sup>0</sup> ) is below _𝑇_ ( **x**<sup>1</sup> ) over _𝐹_ **x** 0. 

Consider the affine set 



For any point ( **x**<sup>_𝑓_</sup> _, 𝑧_<sup>_𝑓_</sup> ) with **x**<sup>_𝑓_</sup> _∈ 𝑋 ∖ 𝐹_ **x** 0, aff _{𝑃𝐻_<sup>_𝑛−_1</sup> _, {_ ( **x**<sup>_𝑓_</sup> _, 𝑧_<sup>_𝑓_</sup> ) _}}_ is a nonvertical hyperplane. Consider the linear convex set _{_ ( **x** _, 𝑧_ ) _∈ 𝑇_ ( **x**<sup>1</sup> ) _|_ **x** _∈ 𝑋, 𝑧 ∈_ R _}_ . For any **x**<sup>1</sup> _∈ 𝑋𝒯_ **x** 0 _∖{_ **x**<sup>0</sup> _}_ , there exists a _𝑧_ 1<sup>_𝑓_such that aff</sup><sup>_{𝑃_</sup> _𝐻_<sup>_𝑛−_1</sup> _, {_ ( **x**<sup>_𝑓_</sup> _, 𝑧_ 1<sup>_𝑓_)</sup><sup>_}}_is below</sup><sup>_𝑇_(</sup><sup>**x**1) over</sup><sup>_𝑋_.As a consequence,</sup> there exists _𝑧_<sup>_𝑓_</sup> such that _𝐻_<sup>_*_</sup> = aff _{𝑃𝐻_<sup>_𝑛−_1</sup> _, {_ ( **x**<sup>_𝑓_</sup> _, 𝑧_<sup>_𝑓_</sup> ) _}}_ is below _𝑇_ ( **x**<sup>_*_</sup> ) over _𝑋_ for any **x**<sup>_*_</sup> _∈ 𝑋𝒯_ **x** 0 . Due to Lemma 5.21, there exists a sufficiently small _𝜀_<sup>1</sup> such that _𝐻_<sup>_*_</sup> is below _𝒮_ over _𝑋_ ˇ<sup>_𝑔_</sup> _∩ 𝐵𝜀_ 1( **x**<sup>_*_</sup> ) for any **x**<sup>_*_</sup> _∈ 𝑋𝒯_ **x** 0 . As a result, _𝐻_<sup>_*_</sup> is below _𝒮_ over 



For the set 



the point ( **x**<sup>2</sup> _, 𝑓_ ( **x**<sup>2</sup> )) is below _𝑇𝐼_ **x** 0 ( **x**<sup>0</sup> ) for any **x**<sup>2</sup> _∈ 𝐹_ **x** 0 _∖ 𝑋_<sup>_𝑀_1</sup> . Then there exists an _𝜀_<sup>2</sup> such that _𝐻_<sup>_*_</sup> is below _𝒮_ over _𝐵𝜀_ 2( **x**<sup>2</sup> ) for any **x**<sup>2</sup> _∈ 𝐹_ **x** 0 _∖ 𝑋_<sup>_𝑀_1</sup> . By defining a new set 



as well as 



it implies that _𝐻_<sup>_*_</sup> is below _𝒮_ over _𝑋_<sup>_𝑀_</sup> _∩ 𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> . 

86

<!-- page 97 -->

_5.3 Convex hull of graphs of polynomial functions over a polytope_ 

Consider now _𝑋_<sup>Δ</sup> = _𝑋 ∖_ int _𝑋_<sup>_𝑀_2</sup> Then we have _𝑋_ = _𝑋_<sup>Δ</sup> _∪ 𝑋_<sup>_𝑀_</sup> . Using _𝑋_<sup>Δ</sup> as _𝑆_ in Lemma 5.19, there exists a hyperplane _𝐻_<sup>_**_</sup> which is below _𝒮_ over _𝑋_<sup>Δ</sup> . Finally, since we have _𝐻_<sup>_*_</sup> _⊃ 𝑃𝐻_<sup>_𝑛−_1</sup> and _𝐻_<sup>_**_</sup> _⊃ 𝑃𝐻_<sup>_𝑛−_1</sup> , together with Lemma 5.18, we have two cases by comparing _𝐻_<sup>_*_</sup> and _𝐻_<sup>_**_</sup> . If _𝐻_<sup>_*_</sup> is below _𝐻_<sup>_**_</sup> over _𝑋_ , then _𝐻_<sup>_*_</sup> is below _𝒮_ over 



Due to Lemma 5.20 we have then _𝐻_<sup>_*_</sup> is a valid hyperplane through ( **x**<sup>0</sup> _, 𝑓_ ( **x**<sup>0</sup> )). Otherwise _𝐻_<sup>_**_</sup> is below _𝐻_<sup>_*_</sup> over _𝑋_ . With the same reason _𝐻_<sup>_**_</sup> is a valid hyperplane through ( **x**<sup>0</sup> _, 𝑓_ ( **x**<sup>0</sup> )). Until now we finish the proof. _2_ 



**Figure 5.10:** Example for the proof of Theorem 5.12 

Note that for every extreme point **x**<sup>_𝑒_</sup> _∈ 𝑋_<sup>_𝑒_</sup> _⊂ 𝜕𝑋_ , the corresponding **x** _𝑑_<sup>_𝑒_satisfies</sup><sup>_𝒮𝑑_=</sup><sup>_{_</sup><sup>**x**</sup> _𝑑_<sup>_𝑒}_.</sup> As the single point in that set, **x** _𝑑_<sup>_𝑒_is globally convex which implies the following corollary.</sup> 

87

<!-- page 98 -->

_Chapter 5 Convex Hull of Graphs of Polynomial Functions_ 

##### **_Corollary 5.22_** 

_Every extreme domain point_ **x**<sup>_𝑒_</sup> _∈ 𝑋_<sup>_𝑒_</sup> _is globally convex._ 

#### **5.3.4 Tight and loose hyperplanes** 

Until now, we observed valid subtangent planes through a fixed given point ( **x**<sup>0</sup> _, 𝑓_ ( **x**<sup>0</sup> )). From now on we restrict our attention to valid subtangent planes through ( **x**<sup>0</sup> _, 𝑓_ ( **x**<sup>0</sup> )) that are contained in a fixed given valid hyperplane _𝐻_ . 

##### **Definition 5.23 (** **_𝐻_ -contained subtangent planes through (x**<sup>**0**</sup> **_, 𝑓_ (x**<sup>**0**</sup> **)))** 

Let **x**<sup>0</sup> _∈ 𝜕𝑋_ and _𝐻_ be a valid hyperplane containing ( **x**<sup>0</sup> _, 𝑓_ ( **x**<sup>0</sup> )). A valid subtangent plane _𝑇𝐼_ ( **x**<sup>0</sup> ) _⊂ 𝐻_ is said to be an _𝐻-contained subtangent plane through_ ( **x**<sup>0</sup> _, 𝑓_ ( **x**<sup>0</sup> )). Such a _𝑇𝐼_ ( **x**<sup>0</sup> ) is said to be _maximally valid_ if there does not exist any other _𝐻_ -contained subtangent plane _𝑇𝐼 ′_ ( **x**<sup>0</sup> ) through ( **x**<sup>0</sup> _, 𝑓_ ( **x**<sup>0</sup> )) such that _𝑇𝐼_ ( **x**<sup>0</sup> ) ⊊ _𝑇𝐼 ′_ ( **x**<sup>0</sup> ). 

In Example 5.15, _𝑇{_ 1 _}_ ( **x**<sup>0</sup> ) is an _𝐻_<sup>1</sup> -contained subtangent plane, _𝑇{_ 2 _}_ ( **x**<sup>0</sup> ) is an _𝐻_<sup>2</sup> -contained subtangent plane and _𝑇{_ 1 _,_ 2 _}_ ( **x**<sup>0</sup> ) is an _𝐻_<sup>1</sup> -contained, _𝐻_<sup>2</sup> -contained and _𝐻_<sup>3</sup> -contained subtangent plane. 

We may wonder for which faces _𝐹 ∋_ **x**<sup>0</sup> of _𝑋_ there exists a valid hyperplane _𝐻_ such that _𝐻 ⊃_ ( _𝑇_ ( **x**<sup>0</sup> ) _∩{_ ( **x** _, 𝑧_ ) _|_ **x** _∈ 𝐹 }_ ). We start to answer the question with the following lemma. 

##### **_Lemma 5.24 (Unique maximally valid 𝐻-contained subtangent plane)_** 

_For any_ **x**<sup>0</sup> _∈ 𝜕𝑋 with a valid hyperplane 𝐻 through_ ( **x**<sup>0</sup> _, 𝑓_ ( **x**<sup>0</sup> )) _, there always exists a unique maximally valid 𝐻-contained subtangent plane through_ ( **x**<sup>0</sup> _, 𝑓_ ( **x**<sup>0</sup> )) _, denoted by 𝑇𝐻_<sup>max</sup> ( **x**<sup>0</sup> ) _._ 

**Proof.** We begin the proof with a few definitions. We define first a set of index sets 



The set _ℐ_ **x**<sup>_𝐻_0is not empty since we have</sup><sup>_𝐼_</sup><sup>**x**0</sup><sup>_∈ℐ_</sup> **x**<sup>_𝐻_0. In addition, we define</sup> 



Now we want to prove that _𝑇𝐼𝐻_<sup>max</sup> ( **x**<sup>0</sup> ) is the unique maximally valid _𝐻_ -contained subtangent plane. On the one hand, as we proved before, for any _𝐼_ 1 _⊂ 𝐼_ **x** 0 _, 𝐼_ 2 _⊂ 𝐼_ **x** 0, it holds 



Since _𝑇𝐼_ 1( **x**<sup>0</sup> ) _⊂ 𝐻_ and _𝑇𝐼_ 2( **x**<sup>0</sup> ) _⊂ 𝐻_ , then we have also _𝑇𝐼_ 1 _∩𝐼_ 2( **x**<sup>0</sup> ) _⊂ 𝐻_ . Using this iteratively, it implies that _𝑇𝐼𝐻_<sup>max</sup> ( **x**<sup>0</sup> ) _⊂ 𝐻_ . 

One the other hand, for any _𝐼_ 1 _⊂ 𝐼_ 2 _⊂ 𝐼_ **x** 0 we have _𝑇𝐼_ 1( **x**<sup>0</sup> ) _⊃ 𝑇𝐼_ 2( **x**<sup>0</sup> ). It implies then for any _𝐼 ⊂ 𝐼_ **x** 0 with _𝑇𝐼_ ( **x**<sup>0</sup> ) _⊂ 𝐻_ , we have also _𝑇𝐼_ ( **x**<sup>0</sup> ) _⊂ 𝑇𝐼𝐻_<sup>max</sup> ( **x**<sup>0</sup> ) since _𝐼𝐻_<sup>max</sup> _⊂ 𝐼_ . As a result _𝑇𝐼𝐻_<sup>max</sup> ( **x**<sup>0</sup> ) is a maximally valid _𝐻_ -contained subtangent plane. 

88

<!-- page 99 -->

_5.3 Convex hull of graphs of polynomial functions over a polytope_ 

Assume there exists another maximally valid _𝐻_ -contained subtangent plane _𝑇𝐽_ ( **x**<sup>0</sup> ). Then there exists _𝑗 ∈ 𝐼𝐻_<sup>max</sup> _∖ 𝐽_ . Recall the definition of _ℐ_ **x**<sup>_𝐻_0, for every</sup><sup>_𝐼⊂𝐼_</sup><sup>**x**0with</sup><sup>_𝑇𝐼_(</sup><sup>**x**0)</sup><sup>_⊂𝐻_we</sup> must have _𝑗 ∈ 𝐼_ . It is a contradiction that _𝑇𝐽_ ( **x**<sup>0</sup> ) _⊂ 𝐻_ . Hence _𝑇𝐼𝐻_<sup>max</sup> ( **x**<sup>0</sup> ) =: _𝑇𝐻_<sup>max</sup> ( **x**<sup>0</sup> ) is the unique maximally valid _𝐻_ -contained subtangent plane. 



In Example 5.15, _𝑇{_ 1 _}_ ( **x**<sup>0</sup> ) is the maximally valid _𝐻_<sup>1</sup> -contained subtangent plane, _𝑇{_ 2 _}_ ( **x**<sup>0</sup> ) is the maximally valid _𝐻_<sup>2</sup> -contained subtangent plane and _𝑇{_ 1 _,_ 2 _}_ ( **x**<sup>0</sup> ) is the maximally valid _𝐻_<sup>3</sup> -contained subtangent plane. _𝑇{_ 1 _,_ 2 _}_ ( **x**<sup>0</sup> ) is an _𝐻_<sup>1</sup> -contained and _𝐻_<sup>2</sup> -contained subtangent plane, but neither is maximally valid. 

In Example 5.15, _𝐻_<sup>1</sup> , _𝐻_<sup>2</sup> and _𝐻_<sup>3</sup> are three different valid hyperplanes with corresponding halfspaces _𝐻_<sup>ˇ1</sup> , _𝐻_<sup>ˇ2</sup> and _𝐻_<sup>ˇ3</sup> . Recall that the convex hull of _𝒮_ is the intersection of all halfspaces containing _𝒮_ . Observe that 



It implies that to form the convex hull of _𝒮_ , we do not have to use _𝐻_<sup>ˇ3</sup> . Hence _𝐻_<sup>ˇ3</sup> can be regarded as an “inefficient” halfspace. To discuss which halfspaces are efficient and which are not, we make the following definition. 

##### **Definition 5.25 (Tight and loose hyperplanes)** 

Let _𝐻_ be a valid hyperplane and _𝑋_<sup>_𝐻_</sup> := _𝜋_ **x** ( _𝐻 ∩𝒮_ ) be its associated set of domain points with _𝑋_<sup>_𝐻̸_</sup> = _∅_ . Let 



be the affine hull of the corresponding maximally valid subtangent planes for every **x**<sup>0</sup> _∈ 𝑋_<sup>_𝐻_</sup> . Note that _𝑆_<sup>_𝐻_</sup> _⊂ 𝐻_ with dim _𝑆_<sup>_𝐻_</sup> _≤ 𝑛_ since _𝑇𝐻_<sup>max</sup> ( **x**<sup>0</sup> ) _⊂ 𝐻_ for any **x**<sup>0</sup> _∈ 𝑋_<sup>_𝐻_</sup> . The hyperplane _𝐻_ is said to be a _tight_ hyperplane if dim _𝑆_<sup>_𝐻_</sup> = _𝑛_ . Otherwise, in case of dim _𝑆_<sup>_𝐻_</sup> _< 𝑛_ , _𝐻_ is said to be a _loose_ hyperplane. The corresponding valid halfspace is also said to be tight or loose, respectively. 

For every tight hyperplane _𝐻_ we have _𝑆_<sup>_𝐻_</sup> = _𝐻_ ; for every loose hyperplane _𝐻_ we have _𝑆_<sup>_𝐻_</sup> ⊊ _𝐻_ . Then we can also compute the dimension of _𝑆_<sup>_𝐻_</sup> by using the following lemma. 

##### **_Lemma 5.26_** 

_Let 𝐻 be a valid hyperplane, define_ 



_where 𝑋_<sup>_𝑒_</sup> _is the set of all extreme points of 𝑋. Then we have_ 



89

<!-- page 100 -->

_Chapter 5 Convex Hull of Graphs of Polynomial Functions_ 

Consider Example 5.15 again before we start the proof. Define four points **x**<sup>0</sup> = ( _−_ 3 _, −_ 3), **x**<sup>1</sup> = (10 _,_ 10), **x**<sup>2</sup> = ( _−_ 3 _,_ 10) and **x**<sup>3</sup> = (10 _, −_ 3). Then we have _𝑋_<sup>_𝑒_</sup> = _{_ **x**<sup>0</sup> _,_ **x**<sup>1</sup> _,_ **x**<sup>2</sup> _,_ **x**<sup>3</sup> _}_ . Note that _𝜋_ **x** ( _𝐻_<sup>_𝑖_</sup> _∩𝒮_ ) = _{_ **x**<sup>0</sup> _,_ **x**<sup>1</sup> _}_ for _𝑖_ = 1 _,_ 2 _,_ 3. However, the computations 



show that _𝐻_<sup>1</sup> and _𝐻_<sup>2</sup> are tight but _𝐻_<sup>3</sup> is loose. 

**Proof.** It is clear that _𝑆_<sup>_𝐻_</sup> _⊂ 𝐻_ and _𝐻_ are nonvertical. It implies that 



We prove 

_𝜋_ **x** ( _𝑇𝐻_<sup>max</sup> ( **x**<sup>0</sup> )) _∩ 𝑋_ = _𝜋_ **x** ( _𝑇_ ( **x**<sup>0</sup> ) _∩ 𝐻_ ) _∩ 𝑋._ From the definition of _𝑇𝐻_<sup>max</sup> ( **x**<sup>0</sup> ) we know that there exists _𝐼_<sup>max</sup> _⊂ 𝐼_ **x** 0 with 



Using (5.10) recursively, we have 



which implies that _𝜋_ **x** ( _𝑇𝐻_<sup>max</sup> ( **x**<sup>0</sup> )) _∩ 𝑋_ is a face of _𝑋_ . Note that we have 

_𝜋_ **x** ( _𝑇𝐻_<sup>max</sup> ( **x**<sup>0</sup> )) _∩ 𝑋 ⊂ 𝜋_ **x** ( _𝑇_ ( **x**<sup>0</sup> ) _∩ 𝐻_ ) _∩ 𝑋,_ 

since _𝑇𝐻_<sup>max</sup> ( **x**<sup>0</sup> ) _⊂_ ( _𝑇_ ( **x**<sup>0</sup> ) _∩ 𝐻_ ). Assume that there exists **x**<sup>1</sup> _∈ 𝜋_ **x** ( _𝑇_ ( **x**<sup>0</sup> ) _∩ 𝐻_ ) _∩ 𝑋_ but **x**<sup>1</sup><sup>_̸_</sup> _∈ 𝜋_ **x** ( _𝑇𝐻_<sup>max</sup> ( **x**<sup>0</sup> )). It implies that there exists another face 



of _𝑋_ with _𝜋_ **x** ( _𝑇𝐻_<sup>max</sup> ( **x**<sup>0</sup> )) ⊊ _𝐹_<sup>1</sup> and _𝐹_<sup>1</sup> _⊂ 𝜋_ **x** ( _𝑇_ ( **x**<sup>0</sup> ) _∩ 𝐻_ ). Then there exists a subtangent plane _𝑇𝐼_ ( **x**<sup>0</sup> ) with _𝜋_ **x** ( _𝑇𝐼_ ( **x**<sup>0</sup> )) = _𝐹_<sup>1</sup> and _𝑇𝐻_<sup>max</sup> ( **x**<sup>0</sup> ) ⊊ _𝑇𝐼_ ( **x**<sup>0</sup> ) _⊂ 𝐻_ . This is a contradiction to _𝑇𝐻_<sup>max</sup> ( **x**<sup>0</sup> ) is the maximally valid _𝐻_ -contained subtangent plane. Hence we have 



90

<!-- page 101 -->

_5.3 Convex hull of graphs of polynomial functions over a polytope_ 

As we discussed, _𝜋_ **x** ( _𝑇_ ( **x**<sup>0</sup> ) _∩ 𝐻_ ) _∩ 𝑋_ is a face of _𝑋_ , which implies 

_𝜋_ **x** ( _𝑇_ ( **x**<sup>0</sup> ) _∩ 𝐻_ ) _∩ 𝑋_ = conv _{𝜋_ **x** ( _𝑇_ ( **x**<sup>0</sup> ) _∩ 𝐻_ ) _∩ 𝑋 ∩ 𝑋_<sup>_𝑒_</sup> _}_ = conv _{𝜋_ **x** ( _𝑇_ ( **x**<sup>0</sup> ) _∩ 𝐻_ ) _∩ 𝑋_<sup>_𝑒_</sup> _}._ We then have 



for every **x**<sup>0</sup> _∈ 𝑋_<sup>_𝐻_</sup> = _𝜋_ **x** ( _𝐻 ∩𝒮_ ). It implies 



#### **5.3.5 Extendability** 

Recall Example 5.15 again. Halfspaces _𝐻_<sup>ˇ1</sup> and _𝐻_<sup>ˇ2</sup> are tight and _𝐻_<sup>ˇ3</sup> is loose. We can check that _𝐻_ ˇ<sup>3</sup> ⊊ ( ˇ _𝐻_<sup>1</sup> _∪ 𝐻_ ˇ<sup>2</sup> ) which implies that _𝐻_ ˇ<sup>3</sup> is redundant to form the convex hull of _𝒮_ . We may have the intuition that to form the convex hull of _𝒮_ by intersecting halfspaces containing _𝒮_ , we need only to choose the tight ones. We will verify this hypothesis later. 

The following theorem provides a relation between loose and tight hyperplanes. 

##### **_Theorem 5.27 (Extendability)_** 

_Let 𝐻_<sup>_𝑙_</sup> _be a loose hyperplane. Then there exists a tight hyperplane 𝐻_<sup>_𝑡_</sup> _such that_ 



Before we prove the theorem, consider first the simplest case of dimension _𝑛_ = 1. Let _𝑋_ = [ _𝑙, 𝑢_ ]. Note that _𝑋_ has only two boundary domain points. A valid hyperplane can only be loose if it intersects the graph of _𝑓_ either at ( _𝑙, 𝑓_ ( _𝑙_ )) or at ( _𝑢, 𝑓_ ( _𝑢_ )). An example is shown in Figure 5.11a, _𝐻_<sup>1</sup> , _𝐻_<sup>2</sup> and _𝐻_<sup>3</sup> are loose hyperplanes through ( _𝑙, 𝑓_ ( _𝑙_ )) while _𝐻_<sup>4</sup> is their corresponding tight hyperplane fulfilling Theorem 5.27 since 



implies dim _𝑆_<sup>_𝐻_4</sup> = 1. Actually there are infinitely many loose hyperplanes through ( _𝑙, 𝑓_ ( _𝑙_ )). 

Before we give the details for the proof of Theorem 5.27 for the general case in space R<sup>_𝑛_+1</sup> , we prove first the special case of _𝑛_ = 1. With this proof we illustrate the proof idea for the general case. We give the proof at the end after a few preliminaries. 

91

<!-- page 102 -->

_Chapter 5 Convex Hull of Graphs of Polynomial Functions_ 



<!-- Start of picture text -->
(a) Infinitely many loose hyperplanes through ( ( 𝑙, 𝑓 ( 𝑙 )) (b) Case 1<br>(c) Case 2 𝑎 (d) Case 2 𝑏<br><!-- End of picture text -->

(a) Infinitely many loose hyperplanes through ( ( _𝑙, 𝑓_ ( _𝑙_ )) 

**Figure 5.11:** Example for the proof of Theorem 5.27 for _𝑛_ = 1: loose hyperplanes through ( _𝑙, 𝑓_ ( _𝑙_ )) in dimension _𝑛_ = 1 and the corresponding tight hyperplanes 

**Proof (of Theorem 5.27 for** **_𝑛_ = 1).** For any interior domain point _𝑥 ∈_ ( _𝑙, 𝑢_ ), if a hyperplane _𝐻 ∋_ ( _𝑥, 𝑓_ ( _𝑥_ )) is valid then Lemma 5.5 implies that _𝐻_ = _𝑇_ ( _𝑥_ ). It is clear that _𝑇_ ( _𝑥_ ) is tight if it is valid, thus we only need to consider the boundary domain points. Without loss of generality we consider only loose hyperplanes through ( _𝑙, 𝑓_ ( _𝑙_ )). Actually we need only to prove that there always exists a tight hyperplane through ( _𝑙, 𝑓_ ( _𝑙_ )). Consider the three different examples shown in Figure 5.11b, Figure 5.11c and Figure 5.11d. The three red hyperplanes (lines) _𝐻_<sup>_𝑙_</sup> are all loose hyperplanes since dim _𝑆_<sup>_𝐻𝑙_</sup> = 0 _<_ 1. 

For any _𝑥 ∈_ ( _𝑙, 𝑢_ ] we define _𝐻_ ( _𝑥_ ) := aff _{_ ( _𝑥, 𝑓_ ( _𝑥_ )) _,_ ( _𝑙, 𝑓_ ( _𝑙_ )) _}_ which is a nonvertical hyperplane. Consider any point ( _𝑥_<sup>0</sup> _, 𝑓_ ( _𝑥_<sup>0</sup> )) _̸_ = ( _𝑙, 𝑓_ ( _𝑙_ )) on the graph. The hyperplane _𝐻_ ( _𝑥_<sup>0</sup> ) is below the point set _{_ ( _𝑥_<sup>0</sup> _, 𝑓_ ( _𝑥_<sup>0</sup> )) _}_ . For a fixed given _𝑥_ ¯ _∈_ ( _𝑙, 𝑢_ ), _𝐻_ ( _𝑥_<sup>0</sup> ) has exactly one intersection point with the vertical line _{_ ( _𝑥, 𝑦_ ) _| 𝑥_ = _𝑥_ ¯ _}_ . Thus, there exists a continuous function _𝑔_ : ( _𝑙, 𝑢_ ] _→_ R such that for any _𝑥_<sup>0</sup> _∈_ ( _𝑙, 𝑢_ ], (¯ _𝑥, 𝑔_ ( _𝑥_<sup>0</sup> )) is the intersection point of _𝐻_ ( _𝑥_<sup>0</sup> ) and _{_ ( _𝑥, 𝑦_ ) _|𝑥_ = _𝑥_ ¯ _}_ (black points). Then for any _𝑥_<sup>1</sup> _, 𝑥_<sup>2</sup> _∈_ ( _𝑙, 𝑢_ ], _𝑔_ ( _𝑥_<sup>1</sup> ) _≤ 𝑔_ ( _𝑥_<sup>2</sup> ) implies that _𝐻_ ( _𝑥_<sup>1</sup> ) is below _{_ ( _𝑥_<sup>2</sup> _, 𝑓_ ( _𝑥_<sup>2</sup> )) _}_ . For any _𝑙_<sup>_′_</sup> _∈_ ( _𝑙, 𝑢_ ], there exists 



92

<!-- page 103 -->

_5.3 Convex hull of graphs of polynomial functions over a polytope_ 

It implies then _𝐻_ ( _𝑥_<sup>_*_</sup> ) is below the graph of _𝑓_ over [ _𝑙_<sup>_′_</sup> _, 𝑢_ ]. 

Recall that _𝑓_ is a polynomial function. Since the second derivative _𝑓_<sup>(2)</sup> is a continuous function, there exists an _𝜀>_ 0 such that _𝑓_<sup>(2)</sup> _≤_ 0 or _𝑓_<sup>(2)</sup> _≥_ 0 for all _𝑥 ∈_ [ _𝑙, 𝑙_ + _𝜀_ ]. It implies _𝑓_ is either a concave or a convex function over [ _𝑙, 𝑙_ + _𝜀_ ]. After finding 



_𝐻_ ( _𝑥_<sup>_*_</sup> ) is then below the graph of _𝑓_ over [ _𝑙_ + _𝜀, 𝑢_ ] as discussed above. We then have the following cases all based on _𝐻_ ( _𝑥_<sup>_*_</sup> ): 

- Case 1, _𝑓_ is concave over [ _𝑙, 𝑙_ + _𝜀_ ]. An example is shown in Figure 5.11b. Note that the nonvertical hyperplane aff _{_ ( _𝑙, 𝑓_ ( _𝑙_ )) _,_ (( _𝑙_ + _𝜀_ ) _, 𝑓_ ( _𝑙_ + _𝜀_ )) _}_ is below the graph of _𝑓_ over [ _𝑙, 𝑙_ + _𝜀_ ] and _𝐻_ ( _𝑥_<sup>_*_</sup> ) is below aff _{_ ( _𝑙, 𝑓_ ( _𝑙_ )) _,_ (( _𝑙_ + _𝜀_ ) _, 𝑓_ ( _𝑙_ + _𝜀_ )) _}_ over [ _𝑙, 𝑙_ + _𝜀_ ] by Lemma 5.18. It implies that _𝐻_ ( _𝑥_<sup>_*_</sup> ) is below the graph of _𝑓_ over [ _𝑙, 𝑙_ + _𝜀_ ] _∪_ [ _𝑙_ + _𝜀, 𝑢_ ], thus _𝐻_ ( _𝑥_<sup>_*_</sup> ) is valid. The hyperplane _𝐻_ ( _𝑥_<sup>_*_</sup> ) is tight since 

1 _≥_ dim _𝑆_<sup>_𝐻_(</sup><sup>_𝑥*_)</sup> _≥_ dim aff _{𝑙, 𝑥_<sup>_*_</sup> _}_ = 1 _⇒_ dim _𝑆_<sup>_𝐻_(</sup><sup>_𝑥*_)</sup> = 1 _._ 

- Case 2 _𝑎_ , _𝑓_ is convex over [ _𝑙, 𝑙_ + _𝜀_ ] and the tangent plane _𝑇_ ( _𝑙_ ) is below _𝐻_ ( _𝑥_<sup>_*_</sup> ) over [ _𝑙,_ + _∞_ ). An example is in Figure 5.11c. The tangent plane _𝑇_ ( _𝑙_ ) is below the graph of _𝑓_ over [ _𝑙, 𝑙_ + _𝜀_ ] due to convexity. The tangent plane _𝑇_ ( _𝑙_ ) is below the graph of _𝑓_ over [ _𝑙_ + _𝜀, 𝑢_ ] since _𝑇_ ( _𝑙_ ) is below _𝐻_ ( _𝑥_<sup>_*_</sup> ) over [ _𝑙,_ + _∞_ ) and _𝐻_ ( _𝑥_<sup>_*_</sup> ) is below the graph of _𝑓_ over [ _𝑙_ + _𝜀, 𝑢_ ]. It implies then _𝑇_ ( _𝑙_ ) is valid and _𝑇_ ( _𝑙_ ) is tight since _𝑇ℎ_<sup>max</sup> ( _𝑙_ ) = _𝑇_ ( _𝑙_ ) has dimension 1. 

- Case 2 _𝑏_ , _𝑓_ is convex over [ _𝑙, 𝑙_ + _𝜀_ ] and _𝐻_ ( _𝑥_<sup>_*_</sup> ) is below _𝑇_ ( _𝑙_ ) over [ _𝑙,_ + _∞_ ). An example is in Figure 5.11d. Similar to the analysis in Case 2 _𝑎_ , _𝐻_ ( _𝑥_<sup>_*_</sup> ) is valid. As discussed in Case 1, _𝐻_ ( _𝑥_<sup>_*_</sup> ) is tight if it is valid. 

We have only the three cases above since _𝑇_ ( _𝑙_ ) is either below _𝐻_ ( _𝑥_<sup>_*_</sup> ) or above _𝐻_ ( _𝑥_<sup>_*_</sup> ) over [ _𝑙,_ + _∞_ ) due to Lemma 5.18. _2_ 

**Proof idea of Theorem 5.27.** Now we go back to Theorem 5.27 with an arbitrary _𝑛 ∈_ N. For any loose hyperplane _𝐻_<sup>_𝑙_</sup> , we only need to prove that there always exists another valid hyperplane _𝐻_<sup>_𝑚_</sup> with dim _𝑆_<sup>_𝐻𝑚_</sup> _>_ dim _𝑆_<sup>_𝐻𝑙_</sup> and _𝜋_ **x** ( _𝐻_<sup>_𝑙_</sup> _∩𝒮_ ) = _𝑋_<sup>_𝐻𝑙_</sup> _⊂ 𝑋_<sup>_𝐻𝑚_</sup> = _𝜋_ **x** ( _𝐻_<sup>_𝑚_</sup> _∩𝒮_ ). The corresponding tight hyperplane _𝐻_<sup>_𝑡_</sup> can then be found iteratively. 

To find such an _𝐻_<sup>_𝑚_</sup> with ( _𝐻_<sup>_𝑚_</sup> _∩𝒮_ ) _⊃_ ( _𝐻_<sup>_𝑙_</sup> _∩𝒮_ ) we first construct an affine set _𝑃_ of dimension _𝑛 −_ 1 with _𝑆_<sup>_𝐻𝑙_</sup> _⊂ 𝑃 ⊂ 𝐻_<sup>_𝑙_</sup> . Note that for every valid hyperplane _𝐻 ⊃ 𝑃_ we have dim _𝑆_<sup>_𝐻_</sup> _≥_ dim _𝑆_<sup>_𝐻𝑙_</sup> . We can conclude the proof if we can find a valid hyperplane _𝐻_<sup>_𝑚_</sup> _⊃ 𝑃_ with dim _𝑆_<sup>_𝐻𝑚_</sup> _>_ dim _𝑆_<sup>_𝐻𝑙_</sup> . 

Similar to the proof for the special case _𝑛_ = 1, we split the domain _𝑋_ into two compact sets _𝑋_<sup>1</sup> and _𝑋_<sup>2</sup> with _𝑋_ = _𝑋_<sup>1</sup> _∪ 𝑋_<sup>2</sup> , _𝜋_ **x** ( _𝑃_ ) _∩ 𝑋_<sup>1</sup> = _∅_ and _𝜋_ **x** ( _𝑃_ ) _⊂ 𝑋_<sup>2</sup> . Note that in the proof of the special case _𝑛_ = 1 above we have _𝑃_ = _{_ ( _𝑙, 𝑓_ ( _𝑙_ )) _}_ , _𝑋_<sup>1</sup> = [ _𝑙_ + _𝜀, 𝑢_ ] and _𝑋_<sup>2</sup> = [ _𝑙, 𝑙_ + _𝜀_ ]. 

93

<!-- page 104 -->

##### _Chapter 5 Convex Hull of Graphs of Polynomial Functions_ 

For every point **x**<sup>0</sup> _∈ 𝑋_<sup>1</sup> , _𝐻_ ( **x**<sup>0</sup> ) = aff _{𝑃, {_ ( **x**<sup>0</sup> _, 𝑓_ ( **x**<sup>0</sup> )) _}}_ is a nonvertical hyperplane. By solving an optimization problem we get **x**<sup>_*_</sup> _∈ 𝑋_<sup>1</sup> such that _𝐻_ ( **x**<sup>_*_</sup> ) is below the graph of _𝑓_ over _𝑋_<sup>1</sup> . 

On the other hand, we want to find a hyperplane which is below the graph of _𝑓_ over _𝑋_<sup>2</sup> . Lemma 5.20 yields that a hyperplane is valid if and only if it is below the graph over all globally convex domain points. It is enough to find a hyperplane which is below the graph of _𝑓_ over _𝑋_<sup>2</sup> _∩ 𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> . For that we find a hyperplane _𝐻_<sup>_𝐵_</sup> _⊃ 𝑃_ such that _𝐻_<sup>_𝐵_</sup> is below _𝒮_ over _𝑋_<sup>2</sup> _∩ 𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> . 

At the end, we prove that one of _𝐻_ ( **x**<sup>_*_</sup> ) and _𝐻_<sup>_𝐵_</sup> is valid. Taking the valid one as _𝐻_<sup>_𝑚_</sup> , we prove that it satisfies dim _𝑆_<sup>_𝐻𝑚_</sup> _>_ dim _𝑆_<sup>_𝐻𝑙_</sup> and _𝑋_<sup>_𝐻𝑙_</sup> _⊂ 𝑋_<sup>_𝐻𝑚_</sup> . 



<!-- Start of picture text -->
L<br>R<br><!-- End of picture text -->

**Figure 5.12:** Example for Extendability 

We are now ready to prove Theorem 5.27. 

**Proof (of Theorem 5.27).** We only need to prove that for any loose hyperplane _𝐻_<sup>_𝑙_</sup> there always exists a valid hyperplane _𝐻_<sup>_𝑚_</sup> with dim _𝑆_<sup>_𝐻𝑚_</sup> _>_ dim _𝑆_<sup>_𝐻𝑙_</sup> and _𝜋_ **x** ( _𝐻_<sup>_𝑚_</sup> _∩𝒮_ ) _⊃ 𝜋_ **x** ( _𝐻_<sup>_𝑙_</sup> _∩𝒮_ ). As we discussed in proof idea of Theorem 5.27 above, we first find a corresponding affine set _𝑃_ of dimension _𝑛 −_ 1 and split the domain _𝑋_ into _𝑋_<sup>1</sup> and _𝑋_<sup>2</sup> . 

94

<!-- page 105 -->

_5.3 Convex hull of graphs of polynomial functions over a polytope_ 

Since _𝑆_<sup>_𝐻𝑙_</sup> _⊂ 𝐻_<sup>_𝑙_</sup> is an affine set but not a hyperplane in R<sup>_𝑛_+1</sup> , there exists an affine set _𝑃𝐻_<sup>_𝑛−𝑙_1</sup> of dimension _𝑛 −_ 1 with _𝑆_<sup>_𝐻𝑙_</sup> _⊂ 𝑃𝐻_<sup>_𝑛−𝑙_1</sup> ⊊ _𝐻_<sup>_𝑙_</sup> as well as ( _𝜋_ **x** ( _𝑃𝐻_<sup>_𝑛−𝑙_1)</sup><sup>_∩𝑋𝑒_)</sup><sup>_⊂𝜋_</sup><sup>**x**(</sup><sup>_𝐻𝑙∩𝒮_). For every</sup> point ( **x**<sup>0</sup> _, 𝑧_<sup>0</sup> ) _∈_ R<sup>_𝑛_+1</sup> with **x**<sup>0</sup><sup>_̸_</sup> _∈ 𝜋_ **x** ( _𝑃𝐻_<sup>_𝑛−𝑙_1) and</sup><sup>_𝑧_0</sup><sup>_∈_R,</sup><sup>_𝐻_(</sup><sup>**x**0</sup><sup>_, 𝑧_0) = aff</sup><sup>_{𝑃_</sup> _𝐻_<sup>_𝑛−𝑙_1</sup><sup>_, {_(</sup><sup>**x**0</sup><sup>_, 𝑧_0)</sup><sup>_}}_is</sup> a nonvertical hyperplane in R<sup>_𝑛_+1</sup> . Note that there are infinitely many such _𝑃𝐻_<sup>_𝑛−𝑙_1</sup> if dim _𝑆_<sup>_𝐻𝑙_</sup> _< 𝑛 −_ 1. The set _𝑋_<sup>_𝑒_</sup> _∖ 𝜋_ **x** ( _𝐻_<sup>_𝑙_</sup> _∩𝒮_ ) contains finitely many extreme points of _𝑋_ . The property ( _𝜋_ **x** ( _𝑃𝐻_<sup>_𝑛−𝑙_1)</sup><sup>_∩𝑋𝑒_)</sup><sup>_⊂𝜋_</sup><sup>**x**(</sup><sup>_𝐻𝑙∩𝒮_) implies that</sup><sup>_𝜋_</sup><sup>**x**(</sup><sup>_𝑃_</sup> _𝐻_<sup>_𝑛−𝑙_1)</sup><sup>_∩_(</sup><sup>_𝑋𝑒∖𝜋_</sup><sup>**x**(</sup><sup>_𝐻𝑙∩𝒮_)) =</sup><sup>_∅_. This makes</sup> sure that for any point ( **x**<sup>_𝑒_</sup> _, 𝑧_ ) with **x**<sup>_𝑒_</sup> _∈ 𝑋_<sup>_𝑒_</sup> _∖ 𝜋_ **x** ( _𝐻_<sup>_𝑙_</sup> _∩𝒮_ ) and _𝑧 ∈_ R, _𝐻_ ( **x**<sup>_𝑒_</sup> _, 𝑧_ ) is a nonvertical hyperplane. 

Now we want to split _𝑋_ into two compact sets _𝑋_<sup>1</sup> and _𝑋_<sup>2</sup> with _𝜋_ **x** ( _𝑃𝐻_<sup>_𝑛−𝑙_1)</sup><sup>_∩𝑋_1=</sup><sup>_∅_,</sup> _𝜋_ **x** ( _𝑃𝐻_<sup>_𝑛−𝑙_1)</sup><sup>_⊂𝑋_2 and</sup><sup>_𝑋_=</sup><sup>_𝑋_1</sup><sup>_∪𝑋_2. For that we first consider the following claim that we will</sup> prove later. 

**Claim** _𝑎_ There exists a compact set _𝑋_<sup>_𝑀_</sup> with _𝑋 ∩𝜋_ **x** ( _𝑃𝐻_<sup>_𝑛−𝑙_1)</sup><sup>_⊂_int</sup><sup>_𝑋𝑀_such that a nonvertical</sup> hyperplane _𝐻 ⊃ 𝑃𝐻_<sup>_𝑛−𝑙_1</sup> is below _𝒮_ over _𝑋_<sup>_𝑀_</sup> _∩ 𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> if _𝐻_ is below _𝑇_ ( **x**<sup>0</sup> ) over _𝑋_ for every **x**<sup>0</sup> _∈ 𝜋_ **x** ( _𝐻_<sup>_𝑙_</sup> _∩𝒮_ ). 

Let ( **x**<sup>_𝑃_</sup> _, 𝑓_ ( **x**<sup>_𝑃_</sup> )) _∈ 𝑃𝐻_<sup>_𝑛−𝑙_1. Then there exists a normal vector</sup><sup>**n**</sup><sup>_𝑃∈_R</sup><sup>_𝑛_such that</sup><sup>_𝜋_</sup><sup>**x**(</sup><sup>_𝑃_</sup> _𝐻_<sup>_𝑛−𝑙_1) =</sup> _{_ **x** _|_ **n**<sup>_𝑃_</sup> _·_ ( **x** _−_ **x**<sup>_𝑃_</sup> ) = 0 _}_ . We define 



as well as 



An example for _𝑛_ = 2 is shown in Figure 5.12. 

Recall the definition of _𝑋𝐻_<sup>_𝑒𝑙_inLemma5.26.Wehaveeither</sup><sup>_𝑋𝑒∖_(</sup><sup>_𝑋𝐿∪𝑋_</sup> _𝐻_<sup>_𝑒𝑙_)</sup><sup>_̸_=</sup><sup>_∅_or</sup> _𝑋_<sup>_𝑒_</sup> _∖_ ( _𝑋_<sup>_𝑅_</sup> _∪ 𝑋𝐻_<sup>_𝑒𝑙_)</sup><sup>_̸_=</sup><sup>_∅_. Due to symmetry, it suffices to consider the case</sup><sup>_𝑋𝑒∖_(</sup><sup>_𝑋𝐿∪𝑋_</sup> _𝐻_<sup>_𝑒𝑙_)</sup><sup>_̸_=</sup><sup>_∅_</sup> . After that we set _𝑋_<sup>1</sup> = _𝑋_<sup>_𝐿_</sup> _∖_ int _𝑋_<sup>_𝑀_</sup> and _𝑋_<sup>2</sup> = _𝑋_<sup>_𝑅_</sup> _∪ 𝑋_<sup>_𝑀_</sup> . We have then _𝑋_ = _𝑋_<sup>1</sup> _∪ 𝑋_<sup>2</sup> , _𝜋_ **x** ( _𝑃𝐻_<sup>_𝑛−𝑙_1)</sup><sup>_∩𝑋_1=</sup><sup>_∅_and</sup><sup>_𝜋_</sup><sup>**x**(</sup><sup>_𝑃_</sup> _𝐻_<sup>_𝑛−𝑙_1)</sup><sup>_⊂𝑋_2. Note that</sup><sup>_𝑋_1 and</sup><sup>_𝑋_2 are both compact.</sup> 

**Claim** _𝑏_ There exists a hyperplane _𝐻_<sup>_*_</sup> _⊃ 𝑃𝐻_<sup>_𝑛−𝑙_1</sup> that is valid over _𝑋_<sup>_𝑀_</sup> . In addition, if _𝐻_<sup>_*_</sup> is valid over _𝑋_ then we have dim _𝑆_<sup>_𝐻*_</sup> _>_ dim _𝑆_<sup>_𝐻𝑙_</sup> . 

**Claim** _𝑐_ There exists a hyperplane _𝐻_<sup>_**_</sup> _⊃ 𝑃𝐻_<sup>_𝑛−𝑙_1</sup> that is valid over _𝑋_<sup>1</sup> . In addition, if _𝐻_<sup>_**_</sup> is valid over _𝑋_ then we have dim _𝑆_<sup>_𝐻**_</sup> _>_ dim _𝑆_<sup>_𝐻𝑙_</sup> . 

**Claim** _𝑑_ Either _𝐻_<sup>_*_</sup> or _𝐻_<sup>_**_</sup> is valid. The valid one is the hyperplane _𝐻_<sup>_𝑚_</sup> we are looking for. Now we prove these claims in a sequence, starting with Claim _𝑎_ . According to Lemma 5.21, every valid hyperplane _𝐻_ through ( **x**<sup>0</sup> _, 𝑓_ ( **x**<sup>0</sup> )) is below _𝑇_ ( **x**<sup>0</sup> ) over _𝑋_ . Let _𝑔𝐻_ denote the affine 

95

<!-- page 106 -->

##### _Chapter 5 Convex Hull of Graphs of Polynomial Functions_ 

function such that _𝐻_ = _{_ ( **x** _, 𝑧_ ) _| 𝑧_ = _𝑔𝐻_ ( **x** ) _,_ **x** _∈_ R<sup>_𝑛_</sup> _}_ . Consider _𝜋_ **x** ( _𝐻_<sup>_𝑙_</sup> _∩𝒮_ ) which is a compact set since _𝐻_<sup>_𝑙_</sup> _∩𝒮_ = _{_ ( **x** _, 𝑧_ ) _| 𝑧_ = _𝑔𝐻 𝑙_ ( **x** ) _,_ **x** _∈ 𝑋} ∩𝒮_ is a compact set. It it clear that _𝜋_ **x** ( _𝐻_<sup>_𝑙_</sup> _∩𝒮_ ) _⊂ 𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> . According to Lemma 5.21, there exists a function _𝑔𝜀_ : _𝜋_ **x** ( _𝐻_<sup>_𝑙_</sup> _∩𝒮_ ) _→_ R such that for any **x**<sup>0</sup> _∈ 𝜋_ **x** ( _𝐻_<sup>_𝑙_</sup> _∩𝒮_ ), _𝑇_ ( **x**<sup>0</sup> ) is below _𝒮_ over _𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> _∩ 𝐵𝜀_ **x** 0 ( **x**<sup>0</sup> ) _,_ where we abbreviate _𝜀_ **x** 0 = _𝑔𝜀_ ( **x**<sup>0</sup> ). The function _𝑔𝜀_ possesses a minimum over _𝜋_ **x** ( _𝐻_<sup>_𝑙_</sup> _∩𝒮_ ). Let _𝜀_<sup>min</sup> be the minimum. It implies that that for any **x**<sup>0</sup> _∈ 𝜋_ **x** ( _𝐻_<sup>_𝑙_</sup> _∩𝒮_ ), _𝑇_ ( **x**<sup>0</sup> ) is below _𝒮_ over _𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> _∩ 𝐵𝜀_ min( **x**<sup>0</sup> ). Define the set 



which is a compact set with _𝜋_ **x** ( _𝐻_<sup>_𝑙_</sup> _∩𝒮_ ) _⊂_ relint _𝐵𝜀_ min( _𝜋_ **x** ( _𝐻_<sup>_𝑙_</sup> _∩𝒮_ )). Further consider the compact set 



Let _𝑔𝑃_ be the affine function such that _𝑃𝐻_<sup>_𝑛−𝑙_1</sup> = _{_ ( **x** _, 𝑧_ ) _| 𝑧_ = _𝑔𝑃_ ( **x** ) _,_ **x** _∈ 𝜋_ **x** ( _𝑃𝐻_<sup>_𝑛−𝑙_1)</sup><sup>_}_.The</sup> validity of _𝐻_<sup>_𝑙_</sup> implies that _𝑔𝑃_ ( **x** ) _≤ 𝑓_ ( **x** ) for all **x** _∈ 𝑋 ∩ 𝜋_ **x** ( _𝑃𝐻_<sup>_𝑛−𝑙_1),</sup><sup>_𝑔𝑃_(</sup><sup>**x**)=</sup><sup>_𝑓_(</sup><sup>**x**)for</sup> all **x** _∈ 𝜋_ **x** ( _𝐻_<sup>_𝑙_</sup> _∩𝒮_ ) and _𝑔𝑃_ ( **x** ) _< 𝑓_ ( **x** ) for all **x** _∈_ (︁ _𝑋 ∩ 𝜋_ **x** ( _𝑃𝐻_<sup>_𝑛−𝑙_1)</sup> )︁ _∖ 𝜋_ **x** ( _𝐻_<sup>_𝑙_</sup> _∩𝒮_ ) _._ Thus, _𝑔𝑃_ ( **x** ) _< 𝑓_ ( **x** ) for all **x** _∈_ (︁ _𝑋 ∩ 𝜋_ **x** ( _𝑃𝐻_<sup>_𝑛−𝑙_1)</sup> )︁ _∖_ relint _𝐵𝜀_ min( _𝜋_ **x** ( _𝐻_<sup>_𝑙_</sup> _∩𝒮_ )). For every valid hyperplane _𝐻 ⊃ 𝑃𝐻_<sup>_𝑛−𝑙_1, there exists a function</sup> 



such that _𝑔𝐻_ ( **x** ) _< 𝑓_ ( **x** ) for all **x** _∈ 𝐵𝜀𝑀_ **x**<sup>0(</sup><sup>**x**0), where</sup><sup>_𝜀_</sup> **x**<sup>_𝑀_0=</sup><sup>_𝑔𝑀_(</sup><sup>**x**0). Note that</sup><sup>_𝑔𝑀_possesses a</sup> minimum _𝜀_<sup>min</sup> _𝑀_ over (︁ _𝑋 ∩ 𝜋_ **x** ( _𝑃𝐻_<sup>_𝑛−𝑙_1)</sup> )︁ _∖_ relint _𝐵𝜀_ min( _𝜋_ **x** ( _𝐻_<sup>_𝑙_</sup> _∩𝒮_ )). After that we define 



Analyzing all points in _𝑋_<sup>_𝑀_</sup> shows Claim _𝑎_ . 

Now we prove Claim _𝑏_ , _𝑐_ and _𝑑_ successively. We first construct a hyperplane _𝐻_<sup>_*_</sup> _⊃ 𝑃𝐻_<sup>_𝑛−𝑙_1</sup> with the property that if _𝐻_<sup>_*_</sup> is valid over _𝑋_ then there exists **x**<sup>_𝑒*_</sup> such that **x**<sup>_𝑒*_</sup> _∈_ (︀ _𝑋 𝑒 ∩ 𝑋_ 1)︀ _∖ 𝑋𝐻𝑒_<sup>_𝑙_</sup> and **x**<sup>_𝑒*_</sup> _∈ 𝑋𝐻_<sup>_𝑒*_. This implies dim</sup><sup>_𝑆𝐻*>_dim</sup><sup>_𝑆𝐻𝑙_. If</sup><sup>_𝐻*_is valid we are done. Otherwise we</sup> finally prove that we are always able to find a hyperplane _𝐻_<sup>_**_</sup> _⊃ 𝑃𝐻_<sup>_𝑛−𝑙_1</sup> which is valid and there exists **x**<sup>_**_</sup> _∈ 𝑋_<sup>1</sup> such that ( **x**<sup>_**_</sup> _, 𝑓_ ( **x**<sup>_**_</sup> )) _∈ 𝐻_<sup>_**_</sup> . This implies also dim _𝑆_<sup>_𝐻*_</sup> _>_ dim _𝑆_<sup>_𝐻𝑙_</sup> . 

In the following, we first find an _𝐻_<sup>_*_</sup> _⊃ 𝑃𝐻_<sup>_𝑛−𝑙_1</sup> which is below _𝒮_ over _𝑋_<sup>_𝑀_</sup> _∩ 𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> . According to Lemma 5.21 above, we only need to find an _𝐻_<sup>_*_</sup> which is below _𝑇_ ( **x**<sup>0</sup> ) over _𝑋_ for every **x**<sup>0</sup> _∈ 𝜋_ **x** ( _𝐻_<sup>_𝑙_</sup> _∩𝒮_ ). Hyperplane _𝐻_ is below _𝑇_ ( **x**<sup>0</sup> ) over _𝑋_ for every **x**<sup>0</sup> _∈ 𝜋_ **x** ( _𝐻_<sup>_𝑙_</sup> _∩𝒮_ ) if and only if _𝐻_ is below _𝑇_ ( **x**<sup>0</sup> ) over _𝑋_<sup>_𝑒_</sup> for every **x**<sup>0</sup> _∈ 𝜋_ **x** ( _𝐻_<sup>_𝑙_</sup> _∩𝒮_ ). This is equivalent to 

96

<!-- page 107 -->

_5.3 Convex hull of graphs of polynomial functions over a polytope_ 

the statement that for every **x**<sup>_𝑒_</sup> _∈ 𝑋_<sup>_𝑒_</sup> it holds _𝑔𝐻_ ( **x**<sup>_𝑒_</sup> ) _≤∇𝑓_ ( **x**<sup>0</sup> ) _·_ ( **x**<sup>_𝑒𝑖_</sup> _−_ **x**<sup>0</sup> ) + _𝑓_ ( **x**<sup>0</sup> ) for all **x**<sup>0</sup> _∈ 𝜋_ **x** ( _𝐻_<sup>_𝑙_</sup> _∩𝒮_ ). Recall the definition of _𝑋𝐻_<sup>_𝑒_definedinLemma5.26withdim</sup><sup>_𝑆𝐻_=</sup> dim aff _{𝑋𝐻_<sup>_𝑒}_for a valid hyperplane</sup><sup>_𝐻_.Any</sup><sup>**x**</sup><sup>_𝑒∈𝑋𝑒_satisfies</sup><sup>**x**</sup><sup>_𝑒∈𝑋_</sup> _𝐻_<sup>_𝑒_if and only if there</sup> exists **x**<sup>0</sup> _∈ 𝜋_ **x** ( _𝐻_<sup>_𝑙_</sup> _∩𝒮_ ) such that _𝑔𝐻_ ( **x**<sup>_𝑒_</sup> ) = _∇𝑓_ ( **x**<sup>0</sup> ) _·_ ( **x**<sup>_𝑒_</sup> _−_ **x**<sup>0</sup> ) + _𝑓_ ( **x**<sup>0</sup> ). We only need to find an _𝐻_<sup>_*_</sup> such that for every **x**<sup>_𝑒_</sup> _∈ 𝑋_<sup>_𝑒_</sup> _𝑔𝐻 *_ ( **x**<sup>_𝑒_</sup> ) _≤∇𝑓_ ( **x**<sup>0</sup> ) _·_ ( **x**<sup>_𝑒𝑖_</sup> _−_ **x**<sup>0</sup> ) + _𝑓_ ( **x**<sup>0</sup> ) holds for all **x**<sup>0</sup> _∈ 𝜋_ **x** ( _𝐻_<sup>_𝑙_</sup> _∩𝒮_ ) and there exists **x**<sup>_𝑒*_</sup> _∈ 𝑋_<sup>_𝑒_</sup> _∖ 𝑋𝐻_<sup>_𝑒𝑙_such that there exists</sup><sup>**x**0</sup><sup>_∈𝜋_</sup><sup>**x**(</sup><sup>_𝐻𝑙∩𝒮_)</sup> such that _𝑔𝐻 *_ ( **x**<sup>_𝑒_</sup> ) = _∇𝑓_ ( **x**<sup>0</sup> ) _·_ ( **x**<sup>_𝑒_</sup> _−_ **x**<sup>0</sup> ) + _𝑓_ ( **x**<sup>0</sup> ). Due to Lemma 5.26, if _𝐻_<sup>_*_</sup> is valid, we have then dim _𝑆_<sup>_𝐻*_</sup> = dim aff _{𝑋𝐻_<sup>_𝑒*} >_dim aff</sup><sup>_{𝑋_</sup> _𝐻_<sup>_𝑒𝑙}_= dim</sup><sup>_𝑆𝐻𝑙_since</sup><sup>_𝑋_</sup> _𝐻_<sup>_𝑒*⊃𝑋_</sup> _𝐻_<sup>_𝑒𝑙∪{_</sup><sup>**x**</sup><sup>_𝑒*}_.</sup> Note that _𝑋_<sup>_𝑒_</sup> _∖_ ( _{𝑋𝐻_<sup>_𝑒𝑙}_)</sup><sup>_∪𝜋_</sup><sup>**x**(</sup><sup>_𝑃_</sup> _𝐻_<sup>_𝑛−𝑙_1))</sup><sup>_̸_=</sup><sup>_∅_. Thus we assume (</sup><sup>_𝑋𝑙∩𝑋𝑒_)</sup><sup>_∖𝑋_</sup> _𝐻_<sup>_𝑒𝑙̸_=</sup><sup>_∅_without</sup> loss of generality. For every **x**<sup>_𝑒𝑖_</sup> _∈ 𝑋_<sup>_𝑙_</sup> _∩ 𝑋_<sup>_𝑒_</sup> and every **x**<sup>0</sup> _∈ 𝑋_ , ( **x**<sup>_𝑒𝑖_</sup> _, 𝑧_<sup>_𝑒𝑖_</sup> ) is a point on _𝑇_ ( **x**<sup>0</sup> ) with _𝑧_<sup>_𝑒𝑖_</sup> = _∇𝑓_ ( **x**<sup>0</sup> ) _·_ ( **x**<sup>_𝑒𝑖_</sup> _−_ **x**<sup>0</sup> ) + _𝑓_ ( **x**<sup>0</sup> ). The affine set _𝐻_ 0<sup>_𝑖_= aff</sup><sup>_{𝑃_</sup> _𝐻_<sup>_𝑛−_1</sup> _, {_ ( **x**<sup>_𝑒𝑖_</sup> _, 𝑧_<sup>_𝑒𝑖_</sup> ) _}}_ is then a hyperplane denoted by _𝐻_ 0<sup>_𝑖_=</sup><sup>_{_(</sup><sup>**x**</sup><sup>_, 𝑧_)</sup><sup>_| 𝑧_=</sup><sup>_𝑔_</sup> _𝐻_ 0<sup>_𝑖_(</sup><sup>**x**)</sup><sup>_}_that depends on</sup><sup>**x**</sup><sup>_𝑒𝑖∈_(</sup><sup>_𝑋𝑙∩𝑋𝑒_)</sup><sup>_∖{𝑋_</sup> _𝐻_<sup>_𝑒𝑙}_</sup> and **x**<sup>0</sup> _∈ 𝑋_ . For a fixed given **y**<sup>_*_</sup> _∈ 𝑋_<sup>_𝑙_</sup> and **x**<sup>_𝑒𝑖_</sup> _∈_ ( _𝑋_<sup>_𝑙_</sup> _∩ 𝑋_<sup>_𝑒_</sup> ) _∖{𝑋𝐻_<sup>_𝑒𝑙}_, there exists a continuous</sup> function 



Since _𝜋_ **x** ( _𝐻_<sup>_𝑙_</sup> _∩𝒮_ ) _⊂ 𝜋_ **x** ( _𝑃𝐻_<sup>_𝑛−_1</sup> ) _∩ 𝑋_ is a compact set, the extreme value theorem of Weierstrass yields that _𝑔𝑓_<sup>_𝑒𝑖_possesses a minimum over</sup><sup>_𝜋_</sup><sup>**x**(</sup><sup>_𝐻∩𝒮_). We set</sup> 



Since we have finitely many **x**<sup>_𝑒𝑖_</sup> _∈_ ( _𝑋_<sup>_𝑙_</sup> _∩ 𝑋_<sup>_𝑒_</sup> ) _∖ 𝑋𝐻_<sup>_𝑒𝑙_, we further set</sup> 



and 



as well as _𝐻_<sup>_*_</sup> = aff _{𝑃𝐻_<sup>_𝑛−𝑙_1</sup><sup>_, {_(</sup><sup>**x**</sup> min<sup>_𝑒𝑖, 𝑧_</sup> _𝑓_<sup>min</sup> ) _}}_ . We then have that _𝐻_<sup>_*_</sup> is above _𝐻_<sup>_𝑙_</sup> over _𝑋_<sup>_𝐿_</sup> and below _𝐻_<sup>_𝑙_</sup> over _𝑋_<sup>_𝑅_</sup> . Furthermore, for every **x**<sup>0</sup> _∈ 𝜋_ **x** ( _𝐻 ∩𝒮_ ), _𝐻_<sup>_*_</sup> is below _𝑇_ ( **x**<sup>0</sup> ) over _𝑋_ since _𝐻_<sup>_*_</sup> is below ( **x**<sup>_𝑒𝑖_</sup> _, 𝑔𝑇_ ( **x** 0)( **x**<sup>_𝑒𝑖_</sup> )) for every **x**<sup>_𝑒𝑖_</sup> _∈ 𝑋_<sup>_𝑒_</sup> . If _𝐻_<sup>_*_</sup> is valid, then we have _𝑋𝐻_<sup>_𝑒*⊃𝑋_</sup> _𝐻_<sup>_𝑒𝑙∪{_</sup><sup>**x**</sup> min<sup>_𝑒𝑖}_with</sup><sup>**x**</sup> min<sup>_𝑒𝑖_</sup> _̸_<sup>_∈𝑋_</sup> _𝐻_<sup>_𝑒𝑙_which implies dim</sup><sup>_𝑆𝐻*>_dim</sup><sup>_𝑆𝐻𝑙_and we are done.</sup> Otherwise _𝐻_<sup>_*_</sup> is not valid. Then there exists **x**<sup>_𝑓_</sup> _∈ 𝑋_<sup>1</sup> such that _𝑔𝐻 *_ ( **x**<sup>_𝑓_</sup> ) _> 𝑓_ ( **x**<sup>_𝑓_</sup> ). Note that for every **y** _∈ 𝑋_<sup>1</sup> , _𝐻_ ( **y** ) = aff _{𝑃𝐻_<sup>_𝑛−𝑙_1</sup><sup>_, {_(</sup><sup>**y**</sup><sup>_, 𝑓_(</sup><sup>**y**))</sup><sup>_}}_is a hyperplane in R</sup><sup>_𝑛_+1written as</sup> _{_ ( **x** _, 𝑧_ ) _| 𝑔𝐻_ ( **y** )( **x** ) _}_ , where _𝑔𝐻_ ( **y** ) is an affine function depending on **y** . Function _𝑔_ ( **y** ) := _𝑔𝐻_ ( **y** )( **x**<sup>_𝑓_</sup> ) is then a continuous function of **y** . Since _𝑋_<sup>1</sup> is a compact set, _𝑔_ ( **y** ) possesses a minimum _𝑔_ ( **y**<sup>_**_</sup> ) over _𝑋_<sup>1</sup> . The corresponding hyperplane _𝐻_<sup>_**_</sup> = aff _{𝑃𝐻_<sup>_𝑛−𝑙_1</sup><sup>_, {_(</sup><sup>**y**</sup><sup>_**, 𝑓_(</sup><sup>**y**</sup><sup>_**_))</sup><sup>_}}_</sup> is then below _𝒮_ over _𝑋_<sup>1</sup> since for every other **y** _∈ 𝑋_<sup>1</sup> , _𝐻_<sup>_**_</sup> is below aff _{𝑃𝐻_<sup>_𝑛−𝑙_1</sup><sup>_, {_(</sup><sup>**y**</sup><sup>_, 𝑓_(</sup><sup>**y**))</sup><sup>_}}_</sup> 

97

<!-- page 108 -->

##### _Chapter 5 Convex Hull of Graphs of Polynomial Functions_ 

over _𝑋_<sup>1</sup> which implies ( **y** _, 𝑓_ ( **y** )) _∈_ aff _{𝑃𝐻_<sup>_𝑛−𝑙_1</sup><sup>_, {_(</sup><sup>**y**</sup><sup>_, 𝑓_(</sup><sup>**y**))</sup><sup>_}}_is above</sup><sup>_𝐻**_.Second, note that</sup> _𝑔𝐻 *_ ( **x**<sup>_𝑓_</sup> ) _> 𝑓_ ( **x**<sup>_𝑓_</sup> ) _≥ 𝑔𝐻 **_ ( **x**<sup>_𝑓_</sup> ) implies _𝐻_<sup>_**_</sup> is below _𝐻_<sup>_*_</sup> over _𝑋_<sup>_𝐿_</sup> . Since _𝐻_<sup>_*_</sup> is valid over _𝑋_<sup>_𝑀_</sup> _∩ 𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> , _𝐻_<sup>_**_</sup> is valid over _𝑋_<sup>_𝐿_</sup> _∩ 𝑋_<sup>_𝑀_</sup> _∩ 𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> . Finally, with Lemma 5.18, _𝐻_<sup>_**_</sup> is above _𝐻_<sup>_𝑙_</sup> over _𝑋_<sup>_𝐿_</sup> since 



Thus _𝐻_<sup>_**_</sup> is below _𝐻_<sup>_𝑙_</sup> over _𝑋_<sup>_𝑅_</sup> . Since _𝐻_<sup>_𝑙_</sup> is valid, _𝐻_<sup>_**_</sup> is valid over _𝑋_<sup>_𝑅_</sup> . As a consequence, _𝐻_<sup>_**_</sup> is valid since _𝐻_<sup>_**_</sup> is valid over _𝑋_<sup>1</sup> _∪_ ( _𝑋_<sup>_𝐿_</sup> _∩ 𝑋_<sup>_𝑀_</sup> _∩ 𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> ) _∪ 𝑋_<sup>_𝑅_</sup> _⊃ 𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> . 

We discussed above that if _𝐻_<sup>_*_</sup> is valid then dim _𝑆_<sup>_𝐻*_</sup> _>_ dim _𝑆_<sup>_𝐻𝑙_</sup> . Otherwise _𝐻_<sup>_**_</sup> is valid, ( **y**<sup>_**_</sup> _, 𝑓_ ( **y**<sup>_**_</sup> )) _∈ 𝐻_<sup>_**_</sup> _∩𝒮_ and ( **y**<sup>_**_</sup> _, 𝑓_ ( **y**<sup>_**_</sup> )) _̸ ∈ 𝑆_<sup>_𝐻𝑙_</sup> together imply that dim _𝑆_<sup>_𝐻**_</sup> _>_ dim _𝑆_<sup>_𝐻𝑙_</sup> . In both cases we set _𝐻_<sup>_𝑚_</sup> as the valid hyperplane and we have dim _𝑆_<sup>_𝐻𝑚_</sup> _>_ dim _𝑆_<sup>_𝐻𝑙_</sup> and _𝜋_ **x** ( _𝐻_<sup>_𝑚_</sup> _∩𝒮_ ) _⊃ 𝜋_ **x** ( _𝐻_<sup>_𝑙_</sup> _∩𝒮_ ). _2_ 

This theorem means that every loose hyperplane can be extended to be a tight hyperplane with the intersecting points preserved. Recall that due to Theorem 5.1, the convex hull of _𝒮_ is the intersection of all closed halfspaces containing _𝒮_ . In the following section we show that we need only those halfspaces whose corresponding hyperplanes are tight. 

#### **5.3.6 Convex hull that only consists of tight halfspaces** 

##### **_Theorem 5.28 (Convex hull of the graph of polynomial functions)_** 

_Let 𝑓 ∈_ R[ **x** ] _be a polynomial function and 𝒮 the graph of 𝑓 over 𝑋 defined as_ 



_The downward closed part_ conv(ˇ _𝒮_ ) = _conv_ ( _{_ ( **x** _, 𝑧_ ) _| 𝑧 ≥ 𝑓_ ( **x** ) _,_ **x** _∈ 𝑋}_ ) _of the convex hull conv_ ( _𝒮_ ) _of 𝒮 can be represented as_ 



_Analogously, we define the upward closed part_ conv(^ _𝒮_ ) = _conv_ ( _{_ ( **x** _, 𝑧_ ) _| 𝑧 ≤ 𝑓_ ( **x** ) _,_ **x** _∈ 𝑋}_ ) _. Then conv_ ( _𝒮_ ) = conv(ˇ _𝒮_ ) _∩_ conv(^ _𝒮_ ) _._ (5.16) 

Before we prove Theorem 5.28 we need the following lemma. 

##### **_Lemma 5.29_** 

_For every point_ **x**<sup>0</sup> _∈ 𝑋, there exists a downward valid hyperplane 𝐻 such that_ 



98

<!-- page 109 -->

_5.3 Convex hull of graphs of polynomial functions over a polytope_ 

**Proof.** First we introduce a few definitions and notes from Jach et al. [JMW08]. The convex envelope of _𝑓_ over _𝑋_ can be defined as 



For any **x**<sup>0</sup> _∈ 𝑋_ , the value vex _𝑋_ [ _𝑓_ ]( **x**<sup>0</sup> ) can be represented by 



The value _𝜇_<sup>0</sup> = vex _𝑋_ [ _𝑓_ ]( **x**<sup>0</sup> ) can be obtained by solving the nonlinear optimization problem (OP **x** 0) 



Without loss of generality, this optimization problem has an optimal solution with _𝜆𝑘 >_ 0 for _𝑘_ = 1 _, . . . , 𝑡_<sup>_′_</sup> and _𝜆𝑘_ = 0 for _𝑘_ = _𝑡_<sup>_′_</sup> + 1 _, . . . , 𝑛_ + 1, where _𝑡_<sup>_′_</sup> is an integer with 1 _≤ 𝑡_<sup>_′_</sup> _≤ 𝑛_ + 1. Then 

Consider the affine set 



If _𝑃_ is a hyperplane, we prove that _𝑃_ is valid. If _𝑃_ is not valid, then there exists ( **x**<sup>_𝑏_</sup> _, 𝑓_ ( **x**<sup>_𝑏_</sup> )) which is below _𝑃_ . Consider first the case **x**<sup>_𝑏_</sup> _∈ 𝑋_ **x** 0, then there exist _𝜆_<sup>_′_</sup> _𝑘_<sup>_≥_0 for</sup><sup>_𝑘_= 1</sup><sup>_, . . . , 𝑡′_</sup> such that 



with 



99

<!-- page 110 -->

_Chapter 5 Convex Hull of Graphs of Polynomial Functions_ 

and 



since ( **x**<sup>_𝑏_</sup> _, 𝑓_ ( **x**<sup>_𝑏_</sup> )) is below _𝑃_ . We set further 



Since the _𝜆𝑘_ are all positive and at least one of _𝜆_<sup>_′_</sup> _𝑘_<sup>is nonzero, we have</sup><sup>_𝛽>_0. Without loss of</sup> generality, we have _𝛽_ = _𝜆_ 1 _/𝜆_<sup>_′_</sup> 1<sup>, then it holds</sup><sup>_𝛽𝜆′_</sup> 1<sup>=</sup><sup>_𝜆_1 and</sup><sup>_𝛽𝜆′_</sup> _𝑘_<sup>_≤𝜆𝑘_for any</sup><sup>_𝑘∈{_2</sup><sup>_, . . . , 𝑡′}_.</sup> Note that 



Hence (OP **x** 0) has a new solution using **x**<sup>_𝑏_</sup> _,_ **x**<sup>2</sup> _, . . . ,_ **x**<sup>_𝑡′_</sup> with coefficients _𝛽, 𝜆_<sup>_′′_</sup> 2<sup>_, . . . , 𝜆′′_</sup> _𝑡_<sup>_′_and</sup> objective 



100

<!-- page 111 -->

_5.3 Convex hull of graphs of polynomial functions over a polytope_ 

We compare now _𝑢_<sup>_′_</sup> and _𝑢_ by computing 



It means that there exists a new solution that decreases the current optimal value strictly which is a contradiction. Hence _𝑃_ is valid. Analogously, for the case **x**<sup>_𝑏̸_</sup> _∈ 𝑋_ **x** 0 we can also prove that _𝑃_ is valid. With the same proof approach it implies that every **x**<sup>_𝑖_</sup> is a globally convex domain point. 

Consider the case _𝑃_ is not a hyperplane with dim( _𝑃_ ) _≤ 𝑛−_ 1. Now we prove that there exists a valid _𝐻_ satisfying _𝑃 ⊂ 𝐻_ . Due to Corollary 5.13, for _𝑖 ∈{_ 1 _, . . . , 𝑡_<sup>_′_</sup> _}_ , any valid hyperplane _𝐻_ which contains ( **x** _𝑖, 𝑓_ ( **x** _𝑖_ )), satisfies also _𝑇𝐼_ **x** _𝑖_ ( **x**<sup>_𝑖_</sup> ) _⊂ 𝐻_ . We only need to consider the case that the points **x**<sup>1</sup> _, . . . ,_ **x**<sup>_𝑡′_</sup> are all boundary domain points. Otherwise for any **x**<sup>_𝑖_</sup> _∈_ int _𝑋_ , _𝐻_ = _𝑇_ ( **x**<sup>_𝑖_</sup> ) is the hyperplane we are looking for. In this case we only have two sub-cases to prove, **x**<sup>0</sup> _∈ 𝜕𝑋_ or **x**<sup>0</sup> _∈_ int _𝑋_ . Both cases imply that _𝑋_ **x** 0 is a face of _𝑋_ . 

First consider the case **x**<sup>0</sup> _∈ 𝜕𝑋_ . Due to Theorem 5.12, by setting _𝐹_ **x** 0 = _𝑋_ **x** 0 there, we find a valid hyperplane _𝐻_ with _𝐹_ **x** 0 _⊂ 𝐻_ . This implies the result. 

Second, the case **x**<sup>0</sup> _∈_ int _𝑋_ remains to be proved. This implies that **x**<sup>0</sup> _∈_ relint( _𝑋_ **x** 0). The definition of valid hyperplanes can be easily extended to “valid affine spaces”. An affine space _𝑃 ∈_ R<sup>_𝑛_+1</sup> of dimension _𝑛_<sup>_′_</sup> _< 𝑛_ is said to be valid if _𝑃_ is below _𝒮_ over _𝑋 ∩ 𝜋_ **x** ( _𝑃_ ). It is clear that _𝑃 ′_ is a valid affine set. Otherwise we can improve the found optimum. Now we only need to prove that there exists a valid plane _𝑃 ′′_ with _𝑃 ′ ⊂ 𝑃 ′′_ and dim( _𝑃 ′′_ ) = _𝑛′_ + 1 since then we can find the valid hyperplane _𝐻_ with required conditions recursively. Consider the set _𝑋_ **x** _′_<sup>0=</sup><sup>_𝜋_</sup><sup>**x**(</sup><sup>_𝑃_</sup> _′_ ) with dim( _𝑋_ **x** _′_<sup>0)=</sup><sup>_𝑛′ −_1.There exists</sup><sup>_𝑛−𝑛′_affine sets</sup> _𝐻_ 1 _′_<sup>_, . . . , 𝐻_</sup> _𝑛′ −𝑛_<sup>_′_such that it can be represented as</sup> 



where there exists a function _𝑔_ 1 such that _𝐻_ 1 _′_<sup>=</sup><sup>_{_</sup><sup>**x**</sup><sup>_∈_R</sup><sup>_𝑛| 𝑔_1(</sup><sup>**x**) = 0</sup><sup>_} ._</sup> Similarly, we define 



101

<!-- page 112 -->

_Chapter 5 Convex Hull of Graphs of Polynomial Functions_ 





Note that **x**<sup>0</sup> is now a boundary point for _𝑋𝐿′_<sup>and for</sup><sup>_𝑋_</sup> _𝑅′_<sup>.Due to Theorem 5.12, there exist</sup> hyperplanes _𝐻_<sup>_𝐿_</sup> and _𝐻_<sup>_𝑅_</sup> such that 

- _𝑃 ′ ⊂_ ( _𝐻 𝐿 ∩ 𝐻 𝑅_ ) 



Let **x**<sup>_𝐿_</sup> _∈_ relint _𝑋𝐿′_<sup>and</sup><sup>**x**</sup><sup>_𝑅∈_relint</sup><sup>_𝑋_</sup> _𝑅′_<sup>betwoarbitrarypointswith(</sup><sup>**x**</sup><sup>_𝐿, 𝑧𝐿_)</sup><sup>_∈𝐻𝐿_and</sup> ( **x**<sup>_𝑅_</sup> _, 𝑧_<sup>_𝑅_</sup> ) _∈ 𝐻_<sup>_𝑅_</sup> points on the hyperplanes, respectively. We further denote 





1. The affine set _𝑃𝐿′′_<sup>is below</sup><sup>_𝑃_</sup> _𝑅′′_<sup>over</sup><sup>_𝑋_</sup> _𝑅′_<sup>. This is equivalent to</sup><sup>_𝑃_</sup> _𝑅′′_<sup>is below</sup><sup>_𝑃_</sup> _𝐿′′_<sup>over</sup><sup>_𝑋_</sup> _𝐿′_<sup>.</sup> 2. The affine set _𝑃𝐿′′_<sup>is above</sup><sup>_𝑃_</sup> _𝑅′′_<sup>over</sup><sup>_𝑋_</sup> _𝑅′_<sup>. This is equivalent to</sup><sup>_𝑃_</sup> _𝑅′′_<sup>is above</sup><sup>_𝑃_</sup> _𝐿′′_<sup>over</sup><sup>_𝑋_</sup> _𝐿′_<sup>.</sup> 

In case 1, both _𝑃𝐿′′_<sup>and</sup><sup>_𝑃_</sup> _𝑅′′_<sup>are valid affine sets and we are finished.</sup> 

To conclude the proof we show that case 2 is not possible. In case 2, _𝑃𝑅′′_<sup>is above</sup><sup>_𝑃_</sup> _𝐿′′_<sup>over</sup> _𝑋𝐿′_<sup>. Take any affine set</sup><sup>_𝑃_</sup> _𝑀′′_<sup>with dim(</sup><sup>_𝑃_</sup> _𝑀′′_<sup>) =</sup><sup>_𝑛′_+ 1,</sup><sup>_𝑃_</sup> _′ ⊂ 𝑃𝑀′′_<sup>and</sup><sup>_𝑃_</sup> _𝑅′′_<sup>being above</sup><sup>_𝑃_</sup> _𝑀′′_<sup>over</sup> _𝑋𝐿′_<sup>as well as</sup><sup>_𝑃_</sup> _𝑀′′_<sup>being above</sup><sup>_𝑃_</sup> _𝐿′′_<sup>over</sup><sup>_𝑋_</sup> _𝐿′_<sup>. Since</sup><sup>_𝑃_</sup> _𝑀′′_<sup>is neither valid in</sup><sup>_𝑋_</sup> _𝐿′_<sup>nor valid in</sup><sup>_𝑋_</sup> _𝐿′_<sup>,</sup> there exist intersection points **x**<sup>_𝑙′_</sup> _∈_ relint _𝑋𝐿′_<sup>with (</sup><sup>**x**</sup><sup>_𝑙′, 𝑓_(</sup><sup>**x**</sup><sup>_𝑙′_))</sup><sup>_∈𝑃_</sup> _𝑀′′_<sup>and</sup><sup>**x**</sup><sup>_𝑟′∈_relint</sup><sup>_𝑋_</sup> _𝑅′_ with ( **x**<sup>_𝑟′_</sup> _, 𝑓_ ( **x**<sup>_𝑟′_</sup> )) _∈ 𝑃𝑀′′_<sup>.</sup> Let _𝑔𝑀_ be a function denoting _𝑃𝑀′′_<sup>=</sup><sup>_{_</sup><sup>**x**</sup><sup>_| 𝑔𝑀_(</sup><sup>**x**) = 0</sup><sup>_}_. There exist</sup><sup>**x**</sup><sup>_𝑙∈_relint</sup><sup>_𝑋_</sup> _𝐿′_<sup>_∩𝐵𝜀_</sup> _𝐿_<sup>(</sup><sup>**x**</sup><sup>_𝑙′_)</sup> and **x**<sup>_𝑟_</sup> _∈_ relint _𝑋𝑅′_<sup>_∩𝐵𝜀_</sup> _𝑅_<sup>(</sup><sup>**x**</sup><sup>_𝑟′_), where</sup><sup>_𝐵𝜀_</sup> _𝐿_<sup>(</sup><sup>**x**</sup><sup>_𝑙′_) and</sup><sup>_𝐵𝜀_</sup> _𝑅_<sup>(</sup><sup>**x**</sup><sup>_𝑟′_) are neighborhoods of</sup><sup>**x**</sup><sup>_𝑙′_and</sup> **x**<sup>_𝑟′_</sup> for _𝜀𝐿 >_ 0 and _𝜀𝑅 >_ 0, respectively, such that • _𝑓_ ( **x**<sup>_𝑙_</sup> ) _< 𝑔𝑀_ ( **x**<sup>_𝑙_</sup> ), i.e., point ( **x**<sup>_𝑙_</sup> _, 𝑓_ ( **x**<sup>_𝑙_</sup> )) is below _𝑃𝑀′′_<sup>,</sup> • _𝑓_ ( **x**<sup>_𝑟_</sup> ) _< 𝑔𝑀_ ( **x**<sup>_𝑟_</sup> ), i.e., point ( **x**<sup>_𝑟_</sup> _, 𝑓_ ( **x**<sup>_𝑟_</sup> )) is below _𝑃𝑀′′_<sup>.</sup> 

102

<!-- page 113 -->

_5.3 Convex hull of graphs of polynomial functions over a polytope_ 

See the graphic example in Figure 5.13 again. 

Recall that _𝜇_<sup>0</sup> is the optimal value of OP **x** 0, then we have _𝑓_ ( **x**<sup>0</sup> ) _> 𝜇_<sup>0</sup> . Consider the new polytope defined by 



It is clear that _𝑆_<sup>0</sup> _⊂_ conv( _𝒮_ ) and ( **x**<sup>0</sup> _, 𝜇_<sup>0</sup> ) _∈_ relint _𝑆_<sup>0</sup> . Consider the LP 



the optimal objective function value _𝜇_<sup>1</sup> fulfills _𝜇_<sup>1</sup> _< 𝜇_<sup>0</sup> which is a contradiction to the optimum _′′ ′′_ of OP **x** 0 since _𝑆_<sup>0</sup> _⊂_ conv _𝒮_ . Thus either _𝑃𝐿_<sup>or</sup><sup>_𝑃_</sup> _𝑅_<sup>is valid.</sup> _2_ 



<!-- Start of picture text -->
L<br>R<br><!-- End of picture text -->

**Figure 5.13:** Example for the proof of Lemma 5.29 

103

<!-- page 114 -->

_Chapter 5 Convex Hull of Graphs of Polynomial Functions_ 

**Proof (of Theorem 5.28).** We show that the following sets are equivalent: 

conv(ˇ _𝒮_ ) = conv( _{_ ( **x** _, 𝑧_ ) _| 𝑧 ≥ 𝑓_ ( **x** ) _,_ **x** _∈ 𝑋}_ ) 



Theorem 5.1 and Lemma 5.2 then imply conv(ˇ _𝒮_ ) = _𝑆_<sup>_′_</sup> = _𝑆_<sup>_′′_</sup> . Note that every tight hyperplane _𝐻_ fulfills _𝐻 ∩𝒮̸_ = _∅_ . For every loose hyperplane _𝐻_ with _𝐻 ∩𝒮̸_ = _∅_ , there exists a tight hyperplane which we proved in Theorem 5.27. Thus, 

_∅̸_ = _{𝐻 | 𝐻_ is downward valid and tight _} ⊂{𝐻 | 𝐻_ is downward valid and _𝐻 ∩𝒮̸_ = _∅}_ and 



For any **x**<sup>0</sup> consider the optimization problem 



By Lemma 5.29 there exists _𝐻_<sup>0</sup> which is downward valid with 



Let ( **x**<sup>0</sup> _, 𝑧_<sup>0</sup> ) _∈ 𝐻_<sup>0</sup> . Then (OP1<sup>**x**0) has the minimum</sup><sup>_𝑧_0 since every downward valid hyperplane</sup> _𝐻_ is below _𝐻_<sup>0</sup> _∩𝒮_ and ( **x**<sup>0</sup> _, 𝑧_<sup>0</sup> ) _∈_ conv( _𝐻_<sup>0</sup> _∩𝒮_ ). Consider the optimization problem 



If _𝐻_<sup>0</sup> is tight, (OP<sup>**x**</sup> 2<sup>0) also has the minimum</sup><sup>_𝑧_0.Otherwise Theorem 5.27 implies that there</sup> exists a tight and valid hyperplane _𝐻_<sup>1</sup> such that 



This implies that ( **x**<sup>0</sup> _, 𝑧_<sup>0</sup> ) _∈_ conv( _𝐻_<sup>1</sup> _∩𝒮_ ) and _𝑧_<sup>0</sup> is the minimum of (OP2<sup>**x**0)sinceevery</sup> downward valid hyperplane _𝐻_ is below _𝐻_<sup>1</sup> _∩𝒮_ . 

Now we proved for every fixed **x**<sup>0</sup> _∈ 𝑋_ that (OP<sup>**x**</sup> 1<sup>0) and (OP</sup><sup>**x**</sup> 2<sup>0) both have the same minimum.</sup> _𝑆_<sup>_′′_</sup> and _𝑆_<sup>_′′′_</sup> are both formed by downward closed halfspaces, _𝑆_<sup>_′′_</sup> = _𝑆_<sup>_′′′_</sup> holds. Equation (5.15) implies then (5.16) due to the symmetry. _2_ 

104

<!-- page 115 -->

_5.4 Bivariate polynomial functions: a case study_ 

Let _ℋ_<sup>ˇ</sup><sup>_◁▷_</sup> be the set of all downward valid and tight hyperplanes and _ℋ_<sup>^</sup><sup>_◁▷_</sup> be the set of all upward valid and tight hyperplanes. Let _ℋ_<sup>ˇ</sup><sup>_◇_</sup> _⊂ ℋ_<sup>ˇ</sup><sup>_◁▷_</sup> and _ℋ_<sup>^</sup><sup>_◇_</sup> _⊂ ℋ_<sup>^</sup><sup>_◁▷_</sup> be two finite sets. **_Corollary 5.30 (Polyhedral relaxation)_** _The set_ 



_is a polyhedral set which fulfills_ 



So far, we gave a description of the convex hull of the graph of polynomial functions. Recalling the definitions and theorems, our work focused mainly on theoretical point of view. Instead of obtaining algorithms to compute valid hyperplanes, we dealt with proof of existence. Indeed, algorithmically, it is very hard to verify if a given hyperplane is valid in a general dimension and for a general degree of polynomial functions. 

In the next section, we concentrate on bivariate polynomial functions with a limited degree. Algorithms are developed to find tight hyperplanes. Computations show that these tight hyperplanes accelerate MINLP solving processes. 

### **5.4 Bivariate polynomial functions: a case study** 

In this section we design algorithms to find finitely many tight valid hyperplanes for the graph of bivariate polynomial functions with degree up to 3. Every given bivariate polynomial function with degree up to 3 has the form 



where all _𝑎𝑖𝑗 ∈_ R are constants and _𝑋 ⊂_ R<sup>2</sup> is the domain which is a polytope. Then _𝑋_ is a convex polygon with _𝑚 ≥_ 3 edges and vertices. Every edge is a line segment as well as a facet of _𝑋_ and every vertex is an extreme point of _𝑋_ . 

Again, we only consider the downward closed part. Recall that _𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> is the set of all globally convex domain points and _𝑋_<sup>ˇ</sup><sup>_𝑙_</sup> is the set of all locally convex domain points. Theoretically, for any **x**<sup>0</sup> _∈_ int _𝑋_ we need only to check if _𝑇_ ( **x**<sup>0</sup> ) is valid. However, in practice, this is not easy even for _𝑓_ given as in (5.17). Instead of getting valid hyperplanes starting from interior domain points, we pay more attention to those boundary domain points. 

Using the result from Section 5.3, the graph of the bivariate polynomial function _𝑓_ on a facet of _𝑋_ is isomorphic to the graph of a univariate polynomial function on a corresponding projected domain. We show later that finding _𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> for univariate polynomial functions with 

105

<!-- page 116 -->

_Chapter 5 Convex Hull of Graphs of Polynomial Functions_ 

degree _≤_ 3 is tractable. Thus we can easily find the set _𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> _∩ 𝜕𝑋_ for bivariate polynomial functions with degree _≤_ 3. In the following we design algorithms which first compute a few hyperplanes that are below _𝒮_ over _𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> _∩ 𝜕𝑋_ . For each of the hyperplanes which are below the boundary of _𝒮_ , we solve a NLP globally either to verify if the hyperplane is valid or to find a valid hyperplane which is parallel to this hyperplane. These NLPs contain only two variables and can be globally solved by SCIP in less than one second. 

Going back to our applications, all of these hyperplanes can be found in an offline way, i.e., before we start to solve the MINLPs. For every instance we need only to calculate these hyperplanes once. Every globally solved NLP above yields a tight valid hyperplane. 

##### **Remark 5.31** 

In this section we discuss hyperplanes and graphs of polynomial functions in R<sup>3</sup> . As before, we use ( _𝑥, 𝑦, 𝑧_ ) to denote a point in R<sup>3</sup> . Similar to Section 5.3, we use **x** = ( _𝑥, 𝑦_ ) _∈_ R<sup>2</sup> to denote domain points and use e.g., **x**<sup>0</sup> = ( _𝑥_ 0 _, 𝑦_ 0) _∈_ R<sup>2</sup> to denote a certain domain point. 

For a boundary point ( _𝑥, 𝑦_ ) _∈ 𝜕𝑋_ there exists at least one facet _𝐹𝑖_ of _𝑋_ with ( _𝑥, 𝑦_ ) _∈ 𝐹𝑖_ . Since _𝐹𝑖_ is a line segment, it must be contained in a line denoted by 



where _𝑎𝑖, 𝑏𝑖, 𝑐𝑖 ∈_ R are constants and at least one of _𝑎𝑖_ and _𝑏𝑖_ is nonzero. Without loss of generality we assume _𝑏𝑖̸_ = 0 (otherwise permute _𝑥_ and _𝑦_ ) and set _𝑏𝑖_ = 1 (otherwise scale _𝑎𝑖, 𝑏𝑖_ and _𝑐𝑖_ ). Facet _𝐹𝑖_ can be then be represented as 



where _𝑥_<sup>min</sup> _𝑖 , 𝑥_<sup>max</sup> _𝑖 ∈_ R are constants with _𝑥_<sup>min</sup> _𝑖 < 𝑥_<sup>max</sup> _𝑖_ . Recalling the definitions in Section 5.3 and using the same notations, we have the projection map 



and its inverse map 



as well as 



where _𝑎, 𝑏, 𝑐, 𝑑_ are constants depending on _𝑎𝑖_ , _𝑐𝑖_ and all _𝑎𝑖𝑗_ . An example has been shown in Figure 5.4 and discussed in Section 5.3. 

106

<!-- page 117 -->

_5.4 Bivariate polynomial functions: a case study_ 

_2_ 

##### **_Corollary 5.32_** 

_A boundary domain point_ ( _𝑥_ 0 _, 𝑦_ 0) _on facet 𝐹𝑖 of 𝑋 is globally convex for 𝒮 if and only if 𝑥_ 0 _is globally convex for the graph of 𝑓𝑖_ ( _𝑥_ ) _over_ [ _𝑥_<sup>min</sup> _𝑖 , 𝑥_<sup>max</sup> _𝑖_ ] _._ 

**Proof.** The result is a special case of Theorem 5.12. 

Let _𝑋_<sup>ˇ</sup> _𝑖_<sup>_𝑙⊂_[</sup><sup>_𝑥_min</sup> _𝑖 , 𝑥_<sup>max</sup> _𝑖_ ] denote the set of all locally convex domain points for the graph of _𝑓𝑖_ ( _𝑥_ ) and _𝑋_<sup>ˇ</sup> _𝑖_<sup>_𝑔⊂𝑋_ˇ</sup> _𝑖_<sup>_𝑙_the set of the globally convex domain points. Note that</sup><sup>_𝑋_ˇ</sup><sup>_𝑔∩𝐹𝑖_=</sup><sup>_𝑔_</sup> _𝑑_<sup>_−_1( ˇ</sup><sup>_𝑋_</sup> _𝑖_<sup>_𝑔_).</sup> Thus, finding _𝑋_<sup>ˇ</sup> _𝑖_<sup>_𝑔_for every</sup><sup>_𝑖∈{_1</sup><sup>_, . . . , 𝑚}_will find</sup><sup>_𝑋_ˇ</sup><sup>_𝑔∩𝜕𝑋_.</sup> 

**_Lemma 5.33_** 

_The set of globally convex domain points 𝑋_<sup>ˇ</sup> _𝑖_<sup>_𝑔⊂_[</sup><sup>_𝑥_</sup> _𝑖_<sup>min</sup> _, 𝑥_<sup>max</sup> _𝑖_ ] _has one of the four following forms_ 



_In the two latter cases, 𝑥_<sup>_mid_</sup> _𝑖 is a constant with 𝑥_<sup>min</sup> _𝑖 < 𝑥_<sup>_mid_</sup> _𝑖 < 𝑥_<sup>max</sup> _𝑖 ._ 

**Proof.** If _𝑎_ = 0, then _𝑓𝑖_ ( _𝑥_ ) is a convex function (if _𝑏 ≥_ 0) or a concave function (if _𝑏 ≤_ 0). For this reason, we only need to consider the case _𝑎̸_ = 0. We first seek the locally convex points _𝑥_ 0 since every globally convex point is also locally convex. Let _𝑓𝑖_<sup>(</sup><sup>_𝑛_)</sup> denote the _𝑛_ th derivative of _𝑓𝑖_ . We have 



Similar to the proof of Lemma 5.5, using Taylor’s Formula, we can easily prove that for any _𝑥 ∈_ ( _𝑥_<sup>min</sup> _𝑖 , 𝑥_<sup>max</sup> _𝑖_ ), _𝑥_ is locally convex if _𝑓𝑖_<sup>(2)</sup> ( _𝑥_ ) = 6 _𝑎𝑥_ + 2 _𝑏>_ 0. Note that the extreme points _𝑥_<sup>min</sup> _𝑖_ and _𝑥_<sup>max</sup> _𝑖_ are globally convex and thus locally convex which is implied by Corollary 5.22. Since _𝑓𝑖_<sup>(2)</sup> ( _𝑥_ ) = 6 _𝑎𝑥_ + 2 _𝑏_ is a monotonic function and has at most one root, depending on the value of _𝑎_ , _𝑏𝑥_<sup>min</sup> _𝑖_ and _𝑥_<sup>max</sup> _𝑖_ , the set of locally convex domain _𝑋_<sup>ˇ</sup> _𝑖_<sup>_𝑙_has one of the following four</sup> forms: 



107

<!-- page 118 -->

##### _Chapter 5 Convex Hull of Graphs of Polynomial Functions_ 

4. _{𝑥_<sup>min</sup> _𝑖 } ∪_ ( _−𝑏/_ 3 _𝑎, 𝑥_<sup>max</sup> _𝑖_ ]. 

We now discuss the set _𝑋_<sup>ˇ</sup> _𝑖_<sup>_𝑔_with the four cases above.</sup> 

1. It is clear that _𝑋_<sup>ˇ</sup> _𝑖_<sup>_𝑔_=</sup><sup>_{𝑥_</sup> _𝑖_<sup>min</sup> _, 𝑥_<sup>max</sup> _𝑖 }_ if _𝑋_<sup>ˇ</sup> _𝑖_<sup>_𝑙_=</sup><sup>_{𝑥_min</sup> _𝑖 , 𝑥_<sup>max</sup> _𝑖 }_ . 

2. If _𝑋_<sup>ˇ</sup> _𝑖_<sup>_𝑙_= [</sup><sup>_𝑥_min</sup> _𝑖 , 𝑥_<sup>max</sup> _𝑖_ ], then _𝑓𝑖_<sup>(2)</sup> ( _𝑥_ ) _≥_ 0 for all _𝑥 ∈_ [ _𝑥_<sup>min</sup> _𝑖 , 𝑥_<sup>max</sup> _𝑖_ ] which implies that _𝑓𝑖_ ( _𝑥_ ) is a convex function with domain [ _𝑥_<sup>min</sup> _𝑖 , 𝑥_<sup>max</sup> _𝑖_ ]. Since _𝑓𝑖_ ( _𝑥_ ) is differentiable, the tangent plane _{_ ( _𝑥, 𝑦_ ) _| 𝑦_ = (3 _𝑎𝑥_<sup>2</sup> 0<sup>+ 2</sup><sup>_𝑏𝑥_0 +</sup><sup>_𝑐_)(</sup><sup>_𝑥−𝑥_0) +</sup><sup>_𝑓𝑖_(</sup><sup>_𝑥_0)</sup><sup>_}_at point (</sup><sup>_𝑥_0</sup><sup>_, 𝑓𝑖_(</sup><sup>_𝑥_0)) for every</sup> _𝑥_ 0 _∈ 𝐹𝑖_ is below the graph of _𝑓𝑖_ over _𝐹𝑖_ . Hence _𝑋_<sup>ˇ</sup> _𝑖_<sup>_𝑔_= [</sup><sup>_𝑥_</sup> _𝑖_<sup>min</sup> _, 𝑥_<sup>max</sup> _𝑖_ ]. 

3. Examples of this case can be seen in Figure 5.14. Note that _𝑋_<sup>ˇ</sup> _𝑖_<sup>_𝑔⊂_[</sup><sup>_𝑥_</sup> _𝑖_<sup>min</sup> _, −𝑏/_ 3 _𝑎_ ) _∪{𝑥_<sup>max</sup> _𝑖 }_ and _{𝑥_<sup>min</sup> _𝑖 , 𝑥_<sup>max</sup> _𝑖 } ⊂ 𝑋_<sup>ˇ</sup> _𝑖_<sup>_𝑔_. Theorem 5.8 implies that</sup><sup>_𝑥_0</sup><sup>_∈_(</sup><sup>_𝑥_</sup> _𝑖_<sup>min</sup> _, −𝑏/_ 3 _𝑎_ ) is globally convex if and only if the corresponding tangent plane _𝑇𝑑_ ( _𝑥_ 0) = _{_ ( _𝑥, 𝑦_ ) _| 𝑦_ = (3 _𝑎𝑥_<sup>2</sup> 0<sup>+ 2</sup><sup>_𝑏𝑥_0+</sup><sup>_𝑐_)(</sup><sup>_𝑥−𝑥_0) +</sup><sup>_𝑓𝑖_(</sup><sup>_𝑥_0)</sup><sup>_}_</sup> 

is valid. Note that _𝑇𝑑_ ( _𝑥_ 0) is below the graph of _𝑓𝑖_ in [ _𝑥_<sup>min</sup> _𝑖 , −𝑏/_ 3 _𝑎_ ]. With _𝑋_<sup>ˇ</sup> _𝑖_<sup>_𝑔_</sup> _⊂_ [ _𝑥_<sup>min</sup> _𝑖 , −𝑏/_ 3 _𝑎_ ) _∪{𝑥_<sup>max</sup> _𝑖 }_ , Lemma 5.20 implies that _𝑥_ 0 _∈_ ( _𝑥_<sup>min</sup> _𝑖 , −𝑏/_ 3 _𝑎_ ) is globally convex if and only if _𝑇𝑑_ ( _𝑥_ 0) is below the point ( _𝑥_<sup>max</sup> _𝑖 , 𝑓𝑖_ ( _𝑥_<sup>max</sup> _𝑖_ )). Define 



such that point ( _𝑥_<sup>max</sup> _𝑖 , 𝑔_ max( _𝑥_ )) _∈ 𝑇𝑑_ ( _𝑥_ ) for any _𝑥 ∈_ [ _𝑥_<sup>min</sup> _𝑖 , −𝑏/_ 3 _𝑎_ ]. The tangent plane _𝑇𝑑_ ( _𝑥_ 0) for _𝑥_ 0 _∈_ [ _𝑥_<sup>min</sup> _𝑖 , −𝑏/_ 3 _𝑎_ ] is below the point ( _𝑥_<sup>max</sup> _𝑖 , 𝑓𝑖_ ( _𝑥_<sup>max</sup> _𝑖_ )) if and only if _𝑔_ max( _𝑥_ 0) _≤ 𝑓𝑖_ ( _𝑥_<sup>max</sup> _𝑖_ ). Thus we only need to compare _𝑔_ max( _𝑥_ 0) and _𝑓𝑖_ ( _𝑥_<sup>max</sup> _𝑖_ ). Consider the first derivative of _𝑔_ max( _𝑥_ ) 



Thus, _𝑔_ max is strictly increasing on [ _𝑥_<sup>min</sup> _𝑖 , −𝑏/_ 3 _𝑎_ ) since we have _𝑔_ max<sup>(1)(</sup><sup>_𝑥_)</sup><sup>_>_0 for any</sup><sup>_𝑥∈_</sup> [ _𝑥_<sup>min</sup> _𝑖 , −𝑏/_ 3 _𝑎_ ); similarly _𝑔_ max is strictly decreasing on ( _−𝑏/_ 3 _𝑎, 𝑥_<sup>max</sup> _𝑖_ ) since _𝑔_ max<sup>(1)(</sup><sup>_𝑥_)</sup><sup>_<_0</sup> for any _𝑥 ∈_ [ _𝑥_<sup>min</sup> _𝑖 , −𝑏/_ 3 _𝑎_ ). It is then clear that 



Now we compare _𝑔_ max( _𝑥_<sup>min</sup> _𝑖_ ) and _𝑓𝑖_ ( _𝑥_<sup>max</sup> _𝑖_ ). If _𝑔_ max( _𝑥_<sup>min</sup> _𝑖_ ) _> 𝑓𝑖_ ( _𝑥_<sup>max</sup> _𝑖_ ), see an example in Figure 5.14a, we have _𝑔_ max( _𝑥_ ) _> 𝑓𝑖_ ( _𝑥_<sup>max</sup> _𝑖_ ) for all _𝑥 ∈_ ( _𝑥_<sup>min</sup> _𝑖 , −𝑏/_ 3 _𝑎_ ). Hence no point in ( _𝑥_<sup>min</sup> _𝑖 , −𝑏/_ 3 _𝑎_ ) is globally convex, which implies _𝑋_<sup>ˇ</sup> _𝑖_<sup>_𝑔_=</sup><sup>_{𝑥_</sup> _𝑖_<sup>min</sup> _, 𝑥_<sup>max</sup> _𝑖 }_ . Otherwise we have _𝑔_ max( _𝑥_<sup>min</sup> _𝑖_ ) _≤ 𝑓𝑖_ ( _𝑥_<sup>max</sup> _𝑖_ ), see an example in Figure 5.14b. Consider the strictly increasing function _𝑔_ max( _𝑥_ ) _− 𝑓𝑖_ ( _𝑥_<sup>max</sup> _𝑖_ ) over ( _𝑥_<sup>min</sup> _𝑖 , −𝑏/_ 3 _𝑎_ ), with _𝑔_ max( _𝑥_<sup>min</sup> _𝑖_ ) _− 𝑓𝑖_ ( _𝑥_<sup>max</sup> _𝑖_ ) _≤_ 0 and _𝑔_ max( _−𝑏/_ 3 _𝑎_ ) _− 𝑓𝑖_ ( _𝑥_<sup>max</sup> _𝑖_ ) _>_ 0. This function has exactly one real root over [ _𝑥_<sup>min</sup> _𝑖 , −𝑏/_ 3 _𝑎_ ), say _𝑥_<sup>mid</sup> _𝑖_ . Then we have _𝑋_<sup>ˇ</sup> _𝑖_<sup>_𝑔_= [</sup><sup>_𝑥_</sup> _𝑖_<sup>min</sup> _, 𝑥_<sup>mid</sup> _𝑖_ ] _∪{𝑥_<sup>max</sup> _𝑖 }_ if _𝑥_<sup>min</sup> _𝑖 < 𝑥_<sup>mid</sup> _𝑖_ and _𝑋_<sup>ˇ</sup> _𝑖_<sup>_𝑔_=</sup><sup>_{𝑥_</sup> _𝑖_<sup>min</sup> _, 𝑥_<sup>max</sup> _𝑖 }_ if _𝑥_<sup>min</sup> _𝑖_ = _𝑥_<sup>mid</sup> _𝑖_ . 

108

<!-- page 119 -->

_5.4 Bivariate polynomial functions: a case study_ 

4. Similar to case 3, we need only to know whether the polynomial function of _𝑥_ 



has a real root over _𝑥 ∈_ ( _−𝑏/_ 3 _𝑎, 𝑥_<sup>max</sup> _𝑖_ ). If the root exists, say _𝑥_<sup>mid</sup> _𝑖_ , then we have _𝑋_ ˇ _𝑖_<sup>_𝑔_=</sup><sup>_{𝑥_</sup> _𝑖_<sup>min</sup> _} ∪_ [ _𝑥_<sup>mid</sup> _𝑖 , 𝑥_<sup>max</sup> _𝑖_ ]; otherwise, we have _𝑋_<sup>ˇ</sup> _𝑖_<sup>_𝑔_=</sup><sup>_{𝑥_</sup> _𝑖_<sup>min</sup> _, 𝑥_<sup>max</sup> _𝑖 }_ as well. _2_ 







<!-- Start of picture text -->
(a) Case 1 (b) Case 2<br><!-- End of picture text -->

**Figure 5.14:** Examples for globally and locally convex domain points 

Considering the four cases, the set of globally convex points _𝑋_<sup>ˇ</sup> _𝑖_<sup>_𝑔⊂_[</sup><sup>_𝑥_</sup> _𝑖_<sup>min</sup> _, 𝑥_<sup>max</sup> _𝑖_ ] has either two points, or is an interval plus a point, or an interval. Since the projection function _𝑔𝑑_<sup>_−_1</sup> is bijective, the set of globally convex points on _𝐹𝑖_ , denoted by _𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> _∩ 𝐹𝑖_ = _𝑔𝑑_<sup>_−_1( ˇ</sup><sup>_𝑋_</sup> _𝑖_<sup>_𝑔_), also consists</sup> of either two extreme points, or is a line segment in R<sup>2</sup> plus an extreme point, or a line segment in R<sup>2</sup> . Note that every extreme point of _𝑋_ is globally convex. We call an extreme point an _isolated_ extreme point if it is not contained in a line segment that consists of globally convex boundary domain points only. We then get the following lemma easily. 

##### **_Lemma 5.34_** 

_The set 𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> _∩ 𝜕𝑋 of globally convex boundary domain points for the graph of 𝑓_ ( _𝑥, 𝑦_ ) _over the polytope 𝑋 ∈_ R<sup>2</sup> _is a union of 𝑚_ 1 _line segments and 𝑚_ 2 _isolated extreme points with 𝑚_ 1 _, 𝑚_ 2 _∈_ N0 _, 𝑚_ 1 _≤ 𝑚 and 𝑚_ 2 _≤ 𝑚._ 

Let _𝐿_ 1 _, 𝐿_ 2 _, . . . , 𝐿𝑚_ 1 be the _𝑚_ 1 line segments and **x** 1<sup>_𝑒,_</sup><sup>**x**</sup> 2<sup>_𝑒, . . . ,_</sup><sup>**x**</sup> _𝑚_<sup>_𝑒_</sup> 2<sup>be the</sup><sup>_𝑚_2isolated extreme</sup> points. With this notation we have 



Furthermore, let _𝒮𝐿𝑖_ be the graph of _𝑓_ ( _𝑥, 𝑦_ ) on _𝐿𝑖_ with 



109

<!-- page 120 -->

_Chapter 5 Convex Hull of Graphs of Polynomial Functions_ 



**Figure 5.15:** Hyperplane that intersects _𝒮𝐿𝑖_ , _𝒮𝐿𝑗_ and below them 

for every _𝑖 ∈{_ 1 _, . . . , 𝑚}_ and let 

_𝒮𝑋 𝑒_ = _{_ ( _𝑥, 𝑦, 𝑧_ ) _| 𝑧_ = _𝑓_ ( _𝑥, 𝑦_ ) _,_ ( _𝑥, 𝑦_ ) _∈ 𝑋_<sup>_𝑒_</sup> _}._ 

In the following, for any ( _𝑥_ 0 _, 𝑦_ 0) _∈ 𝐿𝑖_ , we show that there exists a hyperplane _𝐻_ through ( _𝑥_ 0 _, 𝑦_ 0 _, 𝑓_ ( _𝑥_ 0 _, 𝑦_ 0)) such that _𝐻_ is below _𝒮𝐿𝑖_ over _𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> _∩ 𝜕𝑋_ . In Lemma 5.36 we have more details included. We show later in Theorem 5.37 that either _𝐻_ is a tight valid hyperplane or a tight valid hyperplane _𝐻_<sup>_*_</sup> can be found very easily which is parallel to _𝐻_ . 

To find the hyperplane _𝐻_ with the properties described above, we first prove Lemma 5.35, which implies that for any _𝐿𝑗_ there exists a hyperplane _𝐻𝑖_<sup>_𝑗_which is below</sup><sup>_𝒮_over</sup><sup>_𝐿𝑖∪𝐿𝑗_</sup> with _𝑖, 𝑗 ∈{_ 1 _, . . . , 𝑚_ 1 _}, 𝑖̸_ = _𝑗_ . Using this result, we show that a hyperplane _𝐻_ through ( _𝑥_ 0 _, 𝑦_ 0 _, 𝑓_ ( _𝑥_ 0 _, 𝑦_ 0)) exists such that _𝐻_ is below _𝒮𝐿𝑗_ for any _𝑗 ∈{_ 1 _, . . . , 𝑚_ 1 _}, 𝑖̸_ = _𝑗_ . In addition, a hyperplane _𝐻_ can be found that it is below ( **x** _𝑘_<sup>_𝑒, 𝑓_(</sup><sup>**x**</sup> _𝑘_<sup>_𝑒_)) for any</sup><sup>_𝑘∈{_1</sup><sup>_, . . . , 𝑚_1</sup><sup>_}_.</sup> 

##### **_Lemma 5.35_** 

_For any 𝐿𝑖 and 𝐿𝑗 with 𝑖, 𝑗 ∈{_ 1 _, . . . , 𝑚_ 1 _}, 𝑖̸_ = _𝑗 and for any_ ( _𝑥_ 0 _, 𝑦_ 0) _∈ 𝐿𝑖, there exists a hyperplane 𝐻 through_ ( _𝑥_ 0 _, 𝑦_ 0 _, 𝑓_ ( _𝑥_ 0 _, 𝑦_ 0)) _with 𝐻 ∩𝒮𝐿𝑗̸_ = _∅ and 𝐻 is below 𝒮𝐿𝑖 and 𝒮𝐿𝑗 . Moreover, such a hyperplane 𝐻 is unique for any_ ( _𝑥_ 0 _, 𝑦_ 0) _∈ 𝐿𝑖 ∖ 𝑋_<sup>_𝑒_</sup> _._ 

110

<!-- page 121 -->

_5.4 Bivariate polynomial functions: a case study_ 

**Proof.** An example is shown in Figure 5.15. The two blue curves are _𝒮𝐿𝑖_ and _𝒮𝐿𝑗_ . We need to find a hyperplane _𝐻_ through ( _𝑥_ 0 _, 𝑦_ 0 _, 𝑓_ ( _𝑥_ 0 _, 𝑦_ 0)) that intersects both _𝒮𝐿𝑖_ and _𝒮𝐿𝑗_ and at the same time _𝐻_ is below them. 

For the special case ( _𝑥_ 0 _, 𝑦_ 0) _∈ 𝐿𝑗_ , we can easily check that _𝐻_ = _𝑇_ ( _𝑥_ 0 _, 𝑦_ 0), i.e., the tangent plane at ( _𝑥_ 0 _, 𝑦_ 0) fulfills all the conditions. In this case _𝐻_ is not unique. 

Assume that ( _𝑥_ 0 _, 𝑦_ 0) _̸ ∈ 𝐿𝑗_ . We discuss the case ( _𝑥_ 0 _, 𝑦_ 0) _∈ 𝐿𝑖 ∖ 𝑋_<sup>_𝑒_</sup> , e.g., ( _𝑥_ 0 _, 𝑦_ 0) = ( _𝑥_ 1 _, 𝑦_ 1) in Figure 5.15. Corollary 5.13 implies that a hyperplane _𝐻_ through ( _𝑥_ 0 _, 𝑦_ 0 _, 𝑓_ ( _𝑥_ 0 _, 𝑦_ 0)) which is below _𝒮𝐿𝑖_ contains the subtangent plane 



which is the lower left green line in Figure 5.15. Denote _𝑃_ 0 = ( _𝑥_ 0 _, 𝑦_ 0 _, 𝑓_ ( _𝑥_ 0 _, 𝑦_ 0)). For every point _𝑃𝑗_ = ( _𝑥𝑗, 𝑦𝑗, 𝑧𝑗_ ) _∈𝒮𝐿𝑗_ , we define _𝐻_ (Ł( _𝑥_ 0 _, 𝑦_ 0) _, 𝑃𝑗_ ) = aff _{_ Ł( _𝑥_ 0 _, 𝑦_ 0) _, {𝑃𝑗}}_ which is a hyperplane below _𝑃𝑗_ . Similar to the proof of Theorem 5.27, there exists a point _𝑃_<sup>_*_</sup> _∈𝒮𝐿𝑗_ such that _𝐻_<sup>_*_</sup> = _𝐻_ (Ł( _𝑥_ 0 _, 𝑦_ 0) _, 𝑃_<sup>_*_</sup> ) is below _𝒮𝐿𝑗_ . Note that _𝐻_<sup>_*_</sup> is unique since it is associated to the objective value of an optimization problem introduced in Theorem 5.27 which always has an optimum. 

Finally, we discuss the case ( _𝑥_ 0 _, 𝑦_ 0) _∈ 𝐿𝑖 ∩ 𝑋_<sup>_𝑒_</sup> , e.g., ( _𝑥_ 0 _, 𝑦_ 0) = ( _𝑥_ 2 _, 𝑦_ 2) in Figure 5.15. Consider a line Ł<sup>_𝑙_</sup> ( _𝑥_ 0 _, 𝑦_ 0) _⊂{_ ( _𝑥, 𝑦, 𝑧_ ) _|_ ( _𝑥, 𝑦_ ) _∈_ aff _{𝐿𝑖}}_ through ( _𝑥_ 0 _, 𝑦_ 0 _, 𝑓_ ( _𝑥_ 0 _, 𝑦_ 0)) which is below Ł( _𝑥_ 0 _, 𝑦_ 0) defined by (5.18) such that ( _𝑥, 𝑦_ ) _∈ 𝐿𝑖_ . In the example in Figure 5.15, Ł<sup>_𝑙_</sup> ( _𝑥_ 0 _, 𝑦_ 0) is the red line and Ł( _𝑥_ 0 _, 𝑦_ 0) is the upper right green line. Every hyperplane _𝐻_ which contains Ł<sup>_𝑙_</sup> ( _𝑥_ 0 _, 𝑦_ 0) is through ( _𝑥_ 0 _, 𝑦_ 0 _, 𝑓_ ( _𝑥_ 0 _, 𝑦_ 0)) and below _𝒮𝐿𝑖_ . Similar to the discussion above, there exists a point _𝑃_<sup>_*_</sup> _∈𝒮𝐿𝑗_ such that _𝐻_<sup>_*_</sup> = aff _{_ Ł<sup>_𝑙_</sup> ( _𝑥_ 0 _, 𝑦_ 0) _, {𝑃𝑗}}_ is below _𝒮𝐿𝑗_ . Note that for every fixed chosen Ł<sup>_𝑙_</sup> ( _𝑥_ 0 _, 𝑦_ 0) there exists a unique _𝐻_<sup>_*_</sup> . However, we have infinitely many Ł<sup>_𝑙_</sup> ( _𝑥_ 0 _, 𝑦_ 0) to choose. _2_ 

Now we discuss how to algorithmically find _𝐻_ which fulfills Lemma 5.35. Note that for ( _𝑥_ 0 _, 𝑦_ 0) _∈ 𝐿𝑖∩𝑋_<sup>_𝑒_</sup> we may choose Ł<sup>_𝑙_</sup> ( _𝑥_ 0 _, 𝑦_ 0) = Ł( _𝑥_ 0 _, 𝑦_ 0) which can be computed easily. For any ( _𝑥_ 0 _, 𝑦_ 0) _∈ 𝐿𝑖_ we compute a hyperplane _𝐻_ that fulfills Lemma 5.35 and satisfies _𝐻 ⊃_ Ł( _𝑥_ 0 _, 𝑦_ 0) which is a line defined in (5.18). This is equivalent to finding a point ( _𝑥_<sup>_*_</sup> _, 𝑦_<sup>_*_</sup> ) _∈ 𝐿𝑗_ such that _𝐻_ = aff _{_ Ł( _𝑥_ 0 _, 𝑦_ 0) _, {_ (( _𝑥_<sup>_*_</sup> _, 𝑦_<sup>_*_</sup> ) _, 𝑓_ ( _𝑥_<sup>_*_</sup> _, 𝑦_<sup>_*_</sup> )) _}}_ is below _𝒮𝐿𝑗_ . Consider the two lines aff _{𝐿𝑖}_ and aff _{𝐿𝑗}_ . They are either not parallel or parallel. Examples for both cases are in Figure 5.16. As mentioned before, for the case ( _𝑥_ 0 _, 𝑦_ 0) _∈ 𝐿𝑗_ , we set _𝐻_ = _𝑇_ ( _𝑥_ 0 _, 𝑦_ 0) and we are done. Otherwise, let 



and 



Define _𝑓𝐿𝑖_ ( _𝑥_ ) = _𝑓_ ( _𝑥, 𝑎𝑖𝑥_ + _𝑏𝑖_ ) for _𝑥 ∈_ [ _𝑥_<sup>min</sup> _𝑖 , 𝑥_<sup>max</sup> _𝑖_ ] and define _𝑓𝐿𝑗_ ( _𝑥_ ) = _𝑓_ ( _𝑥, 𝑎𝑗𝑥_ + _𝑏𝑗_ ) for _𝑥 ∈_ [ _𝑥_<sup>min</sup> _𝑗 , 𝑥_<sup>max</sup> _𝑗_ ]. _𝑓𝐿𝑖_ ( _𝑥_ ) and _𝑓𝐿𝑗_ ( _𝑥_ ) are univariate functions with degree up to 3. The 

111

<!-- page 122 -->

_Chapter 5 Convex Hull of Graphs of Polynomial Functions_ 





(a) aff _{𝐿𝑖}_ and aff _{𝐿𝑗}_ are not parallel (b) aff _{𝐿𝑖}_ and aff _{𝐿𝑗}_ are parallel 

**Figure 5.16:** Two lines aff _{𝐿𝑖}_ and aff _{𝐿𝑗}_ can be parallel or not parallel 

line Ł _𝑖_ ( _𝑥_ 0 _, 𝑦_ 0) = _𝑇_ ( _𝑥_ 0 _, 𝑦_ 0) _∩{_ ( _𝑥, 𝑦, 𝑧_ ) _|_ ( _𝑥, 𝑦_ ) _∈_ aff _{𝐿𝑖}}_ for _𝑥_ 0 _∈_ [ _𝑥_<sup>min</sup> _𝑖 , 𝑥_<sup>max</sup> _𝑖_ ] with _𝑦_ 0 = _𝑎𝑗𝑥_ 0 + _𝑏𝑗_ can also be represented as Ł _𝑖_ ( _𝑥_ 0 _, 𝑦_ 0) = _{_ ( _𝑥, 𝑦, 𝑧_ ) _| 𝑥 ∈_ R _, 𝑦_ = _𝑎𝑖𝑥_ + _𝑏𝑖, 𝑧_ = _𝑓𝐿_<sup>_′_</sup> _𝑖_<sup>(</sup><sup>_𝑥_0)(</sup><sup>_𝑥−𝑥_0) +</sup><sup>_𝑓𝐿_</sup> _𝑖_<sup>(</sup><sup>_𝑥_0)</sup><sup>_}._</sup> (5.19) Analogously, for every _𝑥_ 1 _∈_ [ _𝑥_<sup>min</sup> _𝑗 , 𝑥_<sup>max</sup> _𝑗_ ] and _𝑦_ 1 = _𝑎𝑗𝑥_ 1 + _𝑏𝑗_ , we get 

Ł _𝑗_ ( _𝑥_ 1 _, 𝑦_ 1) = _{_ ( _𝑥, 𝑦, 𝑧_ ) _| 𝑥 ∈_ R _, 𝑦_ = _𝑎𝑗𝑥_ + _𝑏𝑗, 𝑧_ = _𝑓𝐿_<sup>_′_</sup> _𝑗_<sup>(</sup><sup>_𝑥_1)(</sup><sup>_𝑥−𝑥_1) +</sup><sup>_𝑓𝐿_</sup> _𝑗_<sup>(</sup><sup>_𝑥_1)</sup><sup>_}._</sup> 

First we discuss the case that aff _{𝐿𝑖}_ and aff _{𝐿𝑗}_ are not parallel, see an example in Figure 5.16a. Since _𝑎𝑖̸_ = _𝑎𝑗_ , the intersection of aff _{𝐿𝑖}_ and aff _{𝐿𝑗}_ is ( _𝑥𝑖𝑗, 𝑦𝑖𝑗_ ) with 



Consider the point _𝑃𝑖𝑗_ = ( _𝑥𝑖𝑗, 𝑦𝑖𝑗, 𝑧𝑖𝑗_ ) with _𝑧𝑖𝑗_ = _𝑓𝐿_<sup>_′_</sup> _𝑖_<sup>(</sup><sup>_𝑥_0)(</sup><sup>_𝑥𝑖𝑗−𝑥_0) +</sup><sup>_𝑓𝐿_</sup> _𝑖_<sup>(</sup><sup>_𝑥_0). We can check</sup> that _𝑃𝑖𝑗 ∈_ Ł _𝑖_ ( _𝑥_ 0 _, 𝑦_ 0) which implies that _𝑃𝑖𝑗 ∈ 𝐻_ for every _𝐻_ that fulfills Lemma 5.35. Since _𝐻_ also intersects _𝒮𝐿𝑗_ , finding _𝐻_ fulfilling Lemma 5.35 is equivalent to finding a point _𝑃_<sup>_*_</sup> _∈𝒮𝐿𝑗_ such that aff _{_ Ł _𝑖_ ( _𝑥_ 0 _, 𝑦_ 0) _, {𝑃_<sup>_*_</sup> _}}_ is below _𝒮𝐿𝑗_ . Consider the function 



for _𝑥 ∈_ [ _𝑥_<sup>min</sup> _𝑗 , 𝑥_<sup>max</sup> _𝑗_ ]. Note that the point ( _𝑥_ 1 _, 𝑎𝑗𝑥_ 1 + _𝑏𝑗, 𝑔𝑗_ ( _𝑥_ 1)) lies in line Ł _𝑗_ ( _𝑥_ 1 _, 𝑦_ 1) for _𝑥_ 1 _∈_ [ _𝑥_<sup>min</sup> _𝑗 , 𝑥_<sup>max</sup> _𝑗_ ]. As we analyzed before by considering the sign of the first derivative, _𝑔𝑗_ ( _𝑥_ ) is a strictly decreasing function if _𝑥𝑖𝑗 < 𝑥_<sup>min</sup> _𝑗_ and is a strictly increasing function if 

112

<!-- page 123 -->

_5.4 Bivariate polynomial functions: a case study_ 



<!-- Start of picture text -->
(a) For case  𝑧𝑖𝑗 < 𝑔𝑗 ( 𝑥 min 𝑗 )  < 𝑔𝑗 ( 𝑥 max 𝑗 ) (b) For case  𝑔𝑗 ( 𝑥 max 𝑗 )  < 𝑔𝑗 ( 𝑥 min 𝑗 )  < 𝑧𝑖𝑗<br>(c) For case  𝑧𝑖𝑗 < 𝑔𝑗 ( 𝑥 max 𝑗 )  < 𝑔𝑗 ( 𝑥 min 𝑗 ) (d) For case  𝑔𝑗 ( 𝑥 min 𝑗 )  < 𝑔𝑗 ( 𝑥 max 𝑗 )  < 𝑧𝑖𝑗<br><!-- End of picture text -->

**Figure 5.17:** Example for the 4 cases in the proof of Lemma 5.35 

_𝑥𝑖𝑗 > 𝑥_<sup>max</sup> _𝑗_ . There are no other cases since _𝑥𝑖𝑗̸ ∈_ [ _𝑥_<sup>min</sup> _𝑗 , 𝑥_<sup>max</sup> _𝑗_ ]. In both cases we have _𝑔𝑗_ ( _𝑥_<sup>min</sup> _𝑗_ ) _̸_ = _𝑔𝑗_ ( _𝑥_<sup>max</sup> _𝑗_ ). We compare _𝑧𝑖𝑗_ , _𝑔𝑗_ ( _𝑥_<sup>min</sup> _𝑗_ ) and _𝑔𝑗_ ( _𝑥_<sup>max</sup> _𝑗_ ). If _𝑧𝑖𝑗_ is between _𝑔𝑗_ ( _𝑥_<sup>min</sup> _𝑗_ ) and _𝑔𝑗_ ( _𝑥_<sup>max</sup> _𝑗_ ), i.e., _𝑔𝑗_ ( _𝑥_<sup>min</sup> _𝑗_ ) _≤ 𝑧𝑖𝑗 ≤ 𝑔𝑗_ ( _𝑥_<sup>max</sup> _𝑗_ ) or _𝑔𝑗_ ( _𝑥_<sup>max</sup> _𝑗_ ) _≤ 𝑧𝑖𝑗 ≤ 𝑔𝑗_ ( _𝑥_<sup>min</sup> _𝑗_ ), then the increasing or decreasing function _𝑔𝑗_ ( _𝑥_ ) _− 𝑧𝑖𝑗_ has a unique root _𝑥_<sup>_*_</sup> _∈_ [ _𝑥_<sup>min</sup> _𝑗 , 𝑥_<sup>max</sup> _𝑗_ ] with _𝑔𝑗_ ( _𝑥_<sup>_*_</sup> ) _− 𝑧𝑖𝑗_ = 0. Note that since _𝑔𝑗_ ( _𝑥_ ) is a polynomial function of degree up to 3, _𝑥_<sup>_*_</sup> can be computed very easily. It implies that the line Ł _𝑗_ ( _𝑥_<sup>_*_</sup> _, 𝑦_<sup>_*_</sup> ) with _𝑦_<sup>_*_</sup> = _𝑎𝑗𝑥_<sup>_*_</sup> + _𝑏𝑗_ contains also _𝑃𝑖𝑗_ and 



is a hyperplane which fulfills Lemma 5.35. 

Otherwise, if _𝑧𝑖𝑗_ is not between _𝑔𝑗_ ( _𝑥_<sup>min</sup> _𝑗_ ) and _𝑔𝑗_ ( _𝑥_<sup>max</sup> _𝑗_ ), we have the following four cases 1. _𝑧𝑖𝑗 < 𝑔𝑗_ ( _𝑥_<sup>min</sup> _𝑗_ ) _< 𝑔𝑗_ ( _𝑥_<sup>max</sup> _𝑗_ ), 2. _𝑔𝑗_ ( _𝑥_<sup>max</sup> _𝑗_ ) _< 𝑔𝑗_ ( _𝑥_<sup>min</sup> _𝑗_ ) _< 𝑧𝑖𝑗_ , 

113

<!-- page 124 -->

_Chapter 5 Convex Hull of Graphs of Polynomial Functions_ 





Examples for the four cases are shown in Figure 5.17. In the first two cases we set 



In the last two cases we set 



For all four cases, the line aff _{𝑃_<sup>_*_</sup> _, 𝑃_<sup>_𝑖𝑗_</sup> _}_ , shown as the red line in the corresponding subgraphs, is below _𝒮𝐿𝑗_ (the corresponding blue curve). We then have _𝐻_ = aff _{_ Ł _𝑖_ ( _𝑥_ 0 _, 𝑦_ 0) _, {𝑃_<sup>_*_</sup> _}} ⊃_ aff _{𝑃_<sup>_*_</sup> _, 𝑃_<sup>_𝑖𝑗_</sup> _}_ which fulfills Lemma 5.35 and is the hyperplane we are looking for. 

Now it only remains to discuss the case that aff _{𝐿𝑖}_ and aff _{𝐿𝑗}_ are parallel, see an example in Figure 5.16b. Note that _𝑎𝑖_ = _𝑎𝑗_ and for any _𝑥_ 1 _∈_ [ _𝑥_<sup>min</sup> _𝑗 , 𝑥_<sup>max</sup> _𝑗_ ] with _𝑦_ 1 = _𝑎𝑗𝑥_ 1 + _𝑏𝑗_ , Ł _𝑗_ ( _𝑥_ 1 _, 𝑦_ 1) is contained in the hyperplane _{_ ( _𝑥, 𝑦, 𝑧_ ) _| 𝑦_ = _𝑎𝑗𝑥_ + _𝑏𝑗}_ . The other hyperplane _{_ ( _𝑥, 𝑦, 𝑧_ ) _| 𝑦_ = _𝑎𝑖𝑥_ + _𝑏𝑖}_ which contains Ł _𝑖_ ( _𝑥_ 0 _, 𝑦_ 0) is parallel to the hyperplane _{_ ( _𝑥, 𝑦, 𝑧_ ) _| 𝑦_ = _𝑎𝑗𝑥_ + _𝑏𝑗}_ . It implies that aff _{_ Ł _𝑖_ ( _𝑥_ 0 _, 𝑦_ 0) _,_ Ł _𝑗_ ( _𝑥_ 1 _, 𝑦_ 1) _}_ is a hyperplane if and only if Ł _𝑖_ ( _𝑥_ 0 _, 𝑦_ 0) and Ł _𝑗_ ( _𝑥_ 1 _, 𝑦_ 1) are parallel. This is equivalent to _𝑓𝐿_<sup>_′_</sup> _𝑗_<sup>(</sup><sup>_𝑥_1)=</sup><sup>_𝑓_</sup> _𝐿_<sup>_′_</sup> _𝑖_<sup>(</sup><sup>_𝑥_0).Notethat</sup><sup>_𝑓𝐿_</sup> _𝑗_<sup>(</sup><sup>_𝑥_)isa</sup> convex function for _𝑥 ∈_ [ _𝑥_<sup>min</sup> _𝑗 , 𝑥_<sup>max</sup> _𝑗_ ] and is a polynomial function with degree up to 3. Then _𝑓𝐿_<sup>_′_</sup> _𝑗_<sup>(</sup><sup>_𝑥_) is an increasing function with</sup><sup>_𝑓_</sup> _𝐿_<sup>_′_</sup> _𝑗_<sup>(</sup><sup>_𝑥_</sup> _𝑗_<sup>min</sup> ) _< 𝑓𝐿_<sup>_′_</sup> _𝑗_<sup>(</sup><sup>_𝑥_</sup> _𝑗_<sup>max</sup> ). Compare _𝑓𝐿_<sup>_′_</sup> _𝑖_<sup>(</sup><sup>_𝑥_0),</sup><sup>_𝑓_</sup> _𝐿_<sup>_′_</sup> _𝑗_<sup>(</sup><sup>_𝑥_</sup> _𝑗_<sup>min</sup> ) and _𝑓𝐿_<sup>_′_</sup> _𝑗_<sup>(</sup><sup>_𝑥_</sup> _𝑗_<sup>max</sup> ). If _𝑓𝐿_<sup>_′_</sup> _𝑗_<sup>(</sup><sup>_𝑥_</sup> _𝑗_<sup>min</sup> ) _≤ 𝑓𝐿_<sup>_′_</sup> _𝑖_<sup>(</sup><sup>_𝑥_0)</sup><sup>_≤𝑓_</sup> _𝐿_<sup>_′_</sup> _𝑗_<sup>(</sup><sup>_𝑥_</sup> _𝑗_<sup>max</sup> ), then the function _𝑓𝐿_<sup>_′_</sup> _𝑗_<sup>(</sup><sup>_𝑥_)</sup><sup>_−𝑓_</sup> _𝐿_<sup>_′_</sup> _𝑖_<sup>(</sup><sup>_𝑥_0)</sup> has a unique root _𝑥_<sup>_*_</sup> for _𝑥 ∈_ [ _𝑥_<sup>min</sup> _𝑗 , 𝑥_<sup>max</sup> _𝑗_ ]. The function _𝑓𝐿_<sup>_′_</sup> _𝑗_<sup>(</sup><sup>_𝑥_)isapolynomialfunction</sup> with degree up to 2, for which we can easily compute the root _𝑥_<sup>_*_</sup> . In this case we set _𝑃_<sup>_*_</sup> = ( _𝑥_<sup>_*_</sup> _, 𝑎𝑗𝑥_<sup>_*_</sup> + _𝑏𝑗, 𝑓𝐿𝑗_ ( _𝑥_<sup>_*_</sup> )). See the example in Figure 5.16b again. Otherwise if _𝑓𝐿_<sup>_′_</sup> _𝑖_<sup>(</sup><sup>_𝑥_0)</sup><sup>_<_</sup> _𝑓𝐿_<sup>_′_</sup> _𝑗_<sup>(</sup><sup>_𝑥_</sup> _𝑗_<sup>min</sup> ) we set _𝑃_<sup>_*_</sup> = ( _𝑥_<sup>min</sup> _𝑗 , 𝑎𝑗𝑥_<sup>min</sup> _𝑗_ + _𝑏𝑗, 𝑓𝐿𝑗_ ( _𝑥_<sup>min</sup> _𝑗_ )) and if _𝑓𝐿_<sup>_′_</sup> _𝑖_<sup>(</sup><sup>_𝑥_0)</sup><sup>_>𝑓_</sup> _𝐿_<sup>_′_</sup> _𝑗_<sup>(</sup><sup>_𝑥_</sup> _𝑗_<sup>max</sup> ) we set _𝑃_<sup>_*_</sup> = ( _𝑥_<sup>max</sup> _𝑗 , 𝑎𝑗𝑥_<sup>max</sup> _𝑗_ + _𝑏𝑗, 𝑓𝐿𝑗_ ( _𝑥_<sup>max</sup> _𝑗_ )). Examples for both cases are shown in Figure 5.18. We can easily prove that the line aff _{_ Ł _𝑖_ ( _𝑥_ 0 _, 𝑦_ 0) _, {𝑃_<sup>_*_</sup> _}} ∩{_ ( _𝑥, 𝑦, 𝑧_ ) _|_ ( _𝑥, 𝑦_ ) _∈_ aff _{𝐿𝑗}}_ , shown as the red line in the corresponding subgraphs, is below _𝒮𝐿𝑗_ (the corresponding blue curve). Thus _𝐻_ = aff _{_ Ł _𝑖_ ( _𝑥_ 0 _, 𝑦_ 0) _, {𝑃_<sup>_*_</sup> _}}_ fulfills the requirements of Lemma 5.35 and is the hyperplane we are looking for. Consequently, for all cases above, we can always find a unique point _𝑃_<sup>_*_</sup> _∈𝒮𝐿𝑗_ such that _𝐻_ = aff _{_ Ł _𝑖_ ( _𝑥_ 0 _, 𝑦_ 0) _, {𝑃_<sup>_*_</sup> _}}_ fulfills Lemma 5.35. Note that _𝑃𝑖_<sup>min</sup> = ( _𝑥_<sup>min</sup> _𝑖 , 𝑎𝑖𝑥_<sup>min</sup> _𝑖_ + _𝑏𝑖, 𝑓𝐿𝑖_ ( _𝑥_<sup>min</sup> _𝑖_ )) and _𝑃𝑖_<sup>max</sup> = ( _𝑥_<sup>max</sup> _𝑖 , 𝑎𝑖𝑥_<sup>max</sup> _𝑖_ + _𝑏𝑖, 𝑓𝐿𝑖_ ( _𝑥_<sup>max</sup> _𝑖_ )) are two different points on _𝒮𝐿𝑖_ . Since _𝑃𝑖_<sup>min</sup> , _𝑃𝑖_<sup>max</sup> and _𝑃_<sup>_*_</sup> do not lie on the same line, we set _𝐻_ = aff _{𝑃𝑖_<sup>min</sup> _, 𝑃𝑖_<sup>max</sup> _, 𝑃_<sup>_*_</sup> _}_ . We can compute _𝐻_ by solving a system of linear equations. The algorithm is summarized in Algorithm 5.1. 

Define _𝜕𝒮_ = _{_ ( _𝑥, 𝑦, 𝑧_ ) _|_ ( _𝑥, 𝑦_ ) _∈ 𝜕𝑋, 𝑧_ = _𝑓_ ( _𝑥, 𝑦_ ) _}_ and for each _𝑖 ∈{_ 1 _, . . . , 𝑚}_ and the corresponding facet _𝐹𝑖_ we further define _𝒮𝐹𝑖_ = _{_ ( _𝑥, 𝑦, 𝑧_ ) _|_ ( _𝑥, 𝑦_ ) _∈ 𝐹𝑖, 𝑧_ = _𝑓_ ( _𝑥, 𝑦_ ) _}_ . 

##### **_Lemma 5.36_** 

_For any 𝐿𝑖 ⊂ 𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> _∩ 𝜕𝑋 with 𝑖 ∈{_ 1 _, . . . , 𝑚_ 1 _} and for any_ ( _𝑥_ 0 _, 𝑦_ 0) _∈ 𝐿𝑖 ⊂ 𝐹𝑖, there exists a hyperplane 𝐻_ 

114

<!-- page 125 -->

_5.4 Bivariate polynomial functions: a case study_ 

|**Al**<br>the|**gorithm 5.1:**Algorithm that computes a hyperplane that intersects_𝒮𝐿𝑖_,_𝒮𝐿𝑗_and is below<br>m|
|---|---|
|**I**<br>**O**|**nput**: Line segments_𝐿𝑖_and_𝐿𝑗_with_𝑖, 𝑗∈{_1_, . . . , 𝑚_1_}_, a point**x**<sup>0 </sup>= (_𝑥_0_, 𝑦_0)_∈𝐿𝑖_<br>**utput**:The unique hyperplane_𝐻_(**x**<sup>0</sup>_, 𝐿𝑖, 𝐿𝑗_)with_𝐻⊃_Ł_𝑖_(_𝑥_0_, 𝑦_0),_𝐻∩𝒮𝐿𝑗̸_ =_∅_and_𝐻_<br>is below_𝒮𝐿𝑖_and_𝒮𝐿𝑗_|
|**1 if**|aff_{𝐿𝑖} and_aff_{𝐿𝑗} are not parallel_**then**<br>|
|**2**<br>**3**|**if x**<sup>0</sup> _∈𝐿𝑗_**then**<br>return_𝑇_(**x**0)|
|**4**|**end**<br>|
|**5**|Compute the intersection point(_𝑥𝑖𝑗, 𝑦𝑖𝑗_), value_𝑔𝑗_(_𝑥_<sup>min</sup><br>_𝑗_<br>)and_𝑔𝑗_(_𝑥_<sup>max</sup><br>_𝑗_<br>);|
|**6**|Compute_𝑧𝑖𝑗_=_𝑓_<sup>_′_</sup><br>_𝐿𝑖_<sup>(</sup><sup>_𝑥_0)(</sup><sup>_𝑥𝑖𝑗−𝑥_0) +</sup><sup>_𝑓𝐿_</sup>_𝑖_<sup>(</sup><sup>_𝑥_0) and set</sup><sup>_𝑃𝑖𝑗_= (</sup><sup>_𝑥𝑖𝑗, 𝑦𝑖𝑗, 𝑧𝑖𝑗_);</sup>|
|**7**|**if** _𝑔𝑗_(_𝑥_<sup>min</sup><br>_𝑗_<br>)_≤𝑧𝑖𝑗≤𝑔𝑗_(_𝑥_<sup>max</sup><br>_𝑗_<br>)_or 𝑔𝑗_(_𝑥_<sup>max</sup><br>_𝑗_<br>)_≤𝑧𝑖𝑗≤𝑔𝑗_(_𝑥_<sup>min</sup><br>_𝑗_<br>)**then**<br>|
|**8**|Compute the unique root_𝑥_<sup>_*_ </sup>of_𝑔𝑗_(_𝑥_)_−𝑧𝑖𝑗_= 0for_𝑥∈_[_𝑥_<sup>min</sup><br>_𝑗_<br>_, 𝑥_<sup>max</sup><br>_𝑗_<br>];|
|**9**|Set_𝑃_<sup>_*_ </sup>= (_𝑥_<sup>_*_</sup>_, 𝑎𝑗𝑥_<sup>_*_ </sup>+_𝑏𝑗, 𝑓𝐿𝑗_(_𝑥_<sup>_*_</sup>))|
|**10**|**end**|
|**11**|**if** _𝑧𝑖𝑗< 𝑔𝑗_(_𝑥_<sup>min</sup><br>_𝑗_<br>)_< 𝑔𝑗_(_𝑥_<sup>max</sup><br>_𝑗_<br>)_or 𝑔𝑗_(_𝑥_<sup>max</sup><br>_𝑗_<br>)_< 𝑔𝑗_(_𝑥_<sup>min</sup><br>_𝑗_<br>)_< 𝑧𝑖𝑗_**then**|
|**12**|Set_𝑃_<sup>_*_ </sup>= (_𝑥_<sup>min</sup><br>_𝑗_<br>_, 𝑎𝑗𝑥_<sup>min</sup><br>_𝑗_<br>+_𝑏𝑗, 𝑓𝐿𝑗_(_𝑥_<sup>min</sup><br>_𝑗_<br>))|
|**13**|**end**<br><br>|
|**14**<br>**15**|**if** _𝑧𝑖𝑗< 𝑔𝑗_(_𝑥_<sup>max</sup><br>_𝑗_<br>)_< 𝑔𝑗_(_𝑥_<sup>min</sup><br>_𝑗_<br>)_or 𝑔𝑗_(_𝑥_<sup>min</sup><br>_𝑗_<br>)_< 𝑔𝑗_(_𝑥_<sup>max</sup><br>_𝑗_<br>)_< 𝑧𝑖𝑗_**then**<br>Set_𝑃_<sup>_*_ </sup>= (_𝑥_<sup>max</sup><br>_𝑗_<br>_, 𝑎𝑗𝑥_<sup>max</sup><br>_𝑗_<br>+_𝑏𝑗, 𝑓𝐿𝑗_(_𝑥_<sup>max</sup><br>_𝑗_<br>))|
|**16**|**end**|
|**17 e**|**nd**|
|**18 e**|**lse**<br> <br><br> <br><br>  <br>|
|**19**|Compute_𝑓_<sup>_′_</sup><br>_𝐿𝑗_<sup>(</sup><sup>_𝑥_min</sup><br>_𝑗_<br>)_, 𝑓_<sup>_′_</sup><br>_𝐿𝑗_<sup>(</sup><sup>_𝑥_max</sup><br>_𝑗_<br>)and_𝑓_<sup>_′_</sup><br>_𝐿𝑖_<sup>(</sup><sup>_𝑥_0);</sup>|
|**20**|**if** _𝑓_<sup>_′_</sup><br>_𝐿𝑗_<sup>(</sup><sup>_𝑥_min</sup><br>_𝑗_<br>)_≤𝑓_<sup>_′_</sup><br>_𝐿𝑖_<sup>(</sup><sup>_𝑥_0)</sup><sup>_≤𝑓′_</sup><br>_𝐿𝑗_<sup>(</sup><sup>_𝑥_max</sup><br>_𝑗_<br>)**then**|
|**21**|Compute the unique root_𝑥_<sup>_*_ </sup>of_𝑓_<sup>_′_</sup><br>_𝐿𝑗_<sup>(</sup><sup>_𝑥_)</sup><sup>_−𝑓′_</sup><br>_𝐿𝑖_<sup>(</sup><sup>_𝑥_0) for</sup><sup>_𝑥∈_[</sup><sup>_𝑥_min</sup><br>_𝑗_<br>_, 𝑥_<sup>max</sup><br>_𝑗_<br>];|
|**22**|Set_𝑃_<sup>_*_ </sup>= (_𝑥_<sup>_*_</sup>_, 𝑎𝑗𝑥_<sup>_*_ </sup>+_𝑏𝑗, 𝑓𝐿𝑗_(_𝑥_<sup>_*_</sup>)).|
|**23**|**end**<br>|
|**24**|**if** _𝑓_<sup>_′_</sup><br>_𝐿𝑖_<sup>(</sup><sup>_𝑥_0)</sup><sup>_< 𝑓′_</sup><br>_𝐿𝑗_<sup>(</sup><sup>_𝑥_min</sup><br>_𝑗_<br>)**then**<br><br><br>|
|**25**|Set_𝑃_<sup>_*_ </sup>= (_𝑥_<sup>min</sup><br>_𝑗_<br>_, 𝑎𝑗𝑥_<sup>min</sup><br>_𝑗_<br>+_𝑏𝑗, 𝑓𝐿𝑗_(_𝑥_<sup>min</sup><br>_𝑗_<br>))|
|**26**|<br><br><br><br><br><br><br>**end**|
|**27**|**if** _𝑓_<sup>_′_</sup><br>_𝐿𝑗_<sup>(</sup><sup>_𝑥_max</sup><br>_𝑗_<br>)_< 𝑓_<sup>_′_</sup><br>_𝐿𝑖_<sup>(</sup><sup>_𝑥_0)</sup><sup>**then**</sup>|
|**28**|Set_𝑃_<sup>_*_ </sup>= (_𝑥_<sup>max</sup><br>_𝑗_<br>_, 𝑎𝑗𝑥_<sup>max</sup><br>_𝑗_<br>+_𝑏𝑗, 𝑓𝐿𝑗_(_𝑥_<sup>max</sup><br>_𝑗_<br>))|
|**29**|**end**|
|**30 e**|**nd**|
|**31** C|omputeŁ_𝑖_(_𝑥_0_, 𝑦_0)|



**32** Compute _𝐻_ (( _𝑥_ 0 _, 𝑦_ 0) _, 𝐿𝑖, 𝐿𝑗_ ) = aff _{_ Ł _𝑖_ ( _𝑥_ 0 _, 𝑦_ 0) _, {𝑃_<sup>_*_</sup> _}}_ and return _𝐻_ (( _𝑥_ 0 _, 𝑦_ 0) _, 𝐿𝑖, 𝐿𝑗_ ) 

115

<!-- page 126 -->

_Chapter 5 Convex Hull of Graphs of Polynomial Functions_ 





(a) For the case _𝑓𝐿_<sup>_′_</sup> _𝑖_<sup>(</sup><sup>_𝑥_0)</sup><sup>_< 𝑓_</sup> _𝐿_<sup>_′_</sup> _𝑗_<sup>(</sup><sup>_𝑥_</sup> _𝑗_<sup>min</sup> ) (b) For the case _𝑓𝐿_<sup>_′_</sup> _𝑖_<sup>(</sup><sup>_𝑥_0)</sup><sup>_> 𝑓_</sup> _𝐿_<sup>_′_</sup> _𝑗_<sup>(</sup><sup>_𝑥_</sup> _𝑗_<sup>max</sup> ) **Figure 5.18:** Two cases by _𝑓𝐿_<sup>_′_</sup> _𝑖_<sup>(</sup><sup>_𝑥_0)</sup><sup>_̸ ∈_[</sup><sup>_𝑓_</sup> _𝐿_<sup>_′_</sup> _𝑗_<sup>(</sup><sup>_𝑥_</sup> _𝑗_<sup>min</sup> ) _, 𝑓𝐿_<sup>_′_</sup> _𝑗_<sup>(</sup><sup>_𝑥_</sup> _𝑗_<sup>max</sup> )] in Algorithm 5.1 

_1. either with 𝐻_ = _𝑇_ ( _𝑥_ 0 _, 𝑦_ 0) 



_such that 𝐻 ⊃_ Ł _𝑖_ ( _𝑥_ 0 _, 𝑦_ 0) _. In addition, 𝐻 is below 𝒮 over_ ( _𝑥, 𝑦_ ) _∈ 𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> _∩ 𝜕𝑋._ 

**Proof.** We develop an algorithm to find the hyperplane _𝐻_ . 

Denote aff _{𝐹𝑖}_ = _{_ ( _𝑥, 𝑦_ ) _| 𝑎𝑖𝑥_ + _𝑏𝑖𝑥_ = _𝑐𝑖}_ with three constants _𝑎𝑖, 𝑏𝑖, 𝑐𝑖 ∈_ R. Since _𝐹𝑖_ is a facet of _𝑋_ , we have _𝑋 ⊂{_ ( _𝑥, 𝑦_ ) _| 𝑎𝑖𝑥_ + _𝑏𝑖𝑥 ≥ 𝑐𝑖}_ or _𝑋 ⊂{_ ( _𝑥, 𝑦_ ) _| 𝑎𝑖𝑥_ + _𝑏𝑖𝑥 ≤ 𝑐𝑖}_ . Lemma 5.18 implies that for any two nonvertical _𝐻_ 1 _, 𝐻_ 2 with _𝐻_ 1 _⊃_ Ł _𝑖_ ( _𝑥_ 0 _, 𝑦_ 0) and _𝐻_ 2 _⊃_ Ł _𝑖_ ( _𝑥_ 0 _, 𝑦_ 0), either _𝐻_ 1 is below _𝐻_ 2 over _𝑋_ or _𝐻_ 2 is below _𝐻_ 1 over _𝑋_ . Recall that _𝑋_ ˇ<sup>_𝑔_</sup> _∩ 𝜕𝑋_ = _𝐿_ 1 _∪· · · ∪ 𝐿𝑚_ 1 _∪{_ **x** 1<sup>_𝑒, . . . ,_</sup><sup>**x**</sup> _𝑚_<sup>_𝑒_</sup> 2<sup>_}_.For every</sup><sup>_𝐿𝑗_with</sup><sup>_𝑗̸_=</sup><sup>_𝑖_and</sup><sup>_𝑗∈{_1</sup><sup>_, . . . , 𝑚_1</sup><sup>_}_,</sup> compute _𝐻𝑗_<sup>_𝐿_=</sup><sup>_𝐻_((</sup><sup>_𝑥_0</sup><sup>_, 𝑦_0)</sup><sup>_, 𝐿𝑖, 𝐿𝑗_) as output of Algorithm 5.1.For every</sup><sup>**x**</sup> _𝑗_<sup>_𝑒_with</sup><sup>**x**</sup> _𝑗_<sup>_𝑒_</sup> _̸_<sup>_∈𝐹𝑖_</sup> and _𝑗 ∈{_ 1 _, . . . , 𝑚_ 2 _}_ , compute _𝐻𝑗_<sup>_𝑒_=aff</sup><sup>_{_Ł</sup><sup>_𝑖_(</sup><sup>_𝑥_0</sup><sup>_, 𝑦_0)</sup><sup>_, {_(</sup><sup>**x**</sup> _𝑗_<sup>_𝑒, 𝑓_(</sup><sup>**x**</sup> _𝑗_<sup>_𝑒_))</sup><sup>_}}_whichisanonvertical</sup> hyperplane since ( **x** _𝑗_<sup>_𝑒, 𝑓_(</sup><sup>**x**</sup> _𝑗_<sup>_𝑒_))</sup><sup>_̸ ∈_Ł</sup><sup>_𝑖_(</sup><sup>_𝑥_0</sup><sup>_, 𝑦_0) and</sup><sup>**x**</sup> _𝑗_<sup>_𝑒_</sup> _̸_<sup>_∈𝐹𝑖_. Consider the set</sup> 



of finitely many hyperplanes that all contain Ł _𝑖_ ( _𝑥_ 0 _, 𝑦_ 0). There exists _𝐻_<sup>_*_</sup> _∈ℋ_ ( _𝑥_ 0 _, 𝑦_ 0) such that _𝐻_<sup>_*_</sup> is below _𝐻_ over _𝑋_ for every _𝐻 ∈ℋ_ ( _𝑥_ 0 _, 𝑦_ 0). The hyperplane _𝐻_<sup>_*_</sup> is below _𝒮𝐹𝑖_ since Ł _𝑖_ ( _𝑥_ 0 _, 𝑦_ 0) _⊂ 𝐻_<sup>_*_</sup> which is below _𝒮𝐹𝑖_ . The hyperplane _𝐻_<sup>_*_</sup> is below every _𝒮𝐹𝑗_ with _𝑗̸_ = _𝑖_ since _𝐻_<sup>_*_</sup> is below _𝐻𝑗_<sup>_𝐿_over</sup><sup>_𝐹𝑗⊂𝑋_and</sup><sup>_𝐻_</sup> _𝑗_<sup>_𝐿_is below</sup><sup>_𝒮𝐹_</sup> _𝑗_<sup>. Similarly,</sup><sup>_𝐻*_is below every (</sup><sup>**x**</sup> _𝑗_<sup>_𝑒, 𝑓_(</sup><sup>**x**</sup> _𝑗_<sup>_𝑒_))</sup> since _𝐻_<sup>_*_</sup> is below _𝐻𝑗_<sup>_𝑒_over</sup><sup>_𝑋∋_</sup><sup>**x**</sup> _𝑗_<sup>_𝑒_. Thus</sup><sup>_𝐻*_is below</sup><sup>_𝒮_over (</sup><sup>_𝑥, 𝑦_)</sup><sup>_∈𝑋_ˇ</sup><sup>_𝑔∩𝜕𝑋_.</sup> 

116

<!-- page 127 -->

_5.4 Bivariate polynomial functions: a case study_ 

If _𝐻_<sup>_*_</sup> = _𝐻𝑘_<sup>_𝐿_for some</sup><sup>_𝑘∈{_1</sup><sup>_, . . . , 𝑚_1</sup><sup>_}_, Algorithm 5.1 implies that either</sup><sup>_𝐻*_=</sup><sup>_𝑇_(</sup><sup>_𝑥_0</sup><sup>_, 𝑦_0)</sup> or there exists a point **x** _𝑘 ∈ 𝐿𝑘_ with **x** _𝑘̸ ∈ 𝐹𝑖_ and ( **x** _𝑘, 𝑓_ ( **x** _𝑘_ )) _∈ 𝐻_<sup>_*_</sup> . Otherwise if _𝐻_<sup>_*_</sup> = _𝐻𝑘_<sup>_𝑒_,</sup> there exists a point **x** _𝑘 ∈ 𝑋_<sup>_𝑒_</sup> with **x** _𝑘̸ ∈ 𝐹𝑖_ and ( **x** _𝑘, 𝑓_ ( **x** _𝑘_ )) _∈ 𝐻_<sup>_*_</sup> . In all cases either _𝐻_ = _𝑇_ ( _𝑥_ 0 _, 𝑦_ 0) or ( **x** _𝑘, 𝑓_ ( **x** _𝑘_ )) _∈_ ( _𝐻 ∩ 𝜕𝒮_ ) _∖𝒮𝐹𝑖̸_ = _∅_ . _2_ 

##### **_Theorem 5.37_** 

_For any 𝐿𝑖 ⊂ 𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> _∩ 𝜕𝑋 with 𝑖 ∈{_ 1 _, . . . , 𝑚_ 1 _} and for any_ ( _𝑥_ 0 _, 𝑦_ 0) _∈ 𝐿𝑖 ⊂ 𝐹𝑖, a hyperplane 𝐻_<sup>_*_</sup> _which fulfills Lemma 5.36 is either a tight valid hyperplane or there exists a tight valid hyperplane 𝐻_<sup>_**_</sup> _which is parallel to 𝐻_<sup>_*_</sup> _. Furthermore, 𝐻_<sup>_*_</sup> _is always a tight valid hyperplane if the Hessian matrix is negative semidefinite, i.e., it satisfies_ 



_for all_ ( _𝑥, 𝑦_ ) _∈_ int _𝑋._ 

**Proof.** Denote _𝐻_<sup>_*_</sup> = _{_ ( _𝑥, 𝑦, 𝑧_ ) _| 𝑧_ = _𝑎𝑖𝑥_ + _𝑏𝑖𝑦_ + _𝑐𝑖}_ with _𝑎𝑖, 𝑏𝑖, 𝑐𝑖 ∈_ R. Consider the optimization problem 



that has a minimum _𝑧_<sup>_*_</sup> , since _𝑋_ is a compact set and _𝑓_ ( _𝑥, 𝑦_ ) _−_ ( _𝑎𝑖𝑥_ + _𝑏𝑖𝑦_ + _𝑐𝑖_ ) is a continuous function. Note that _𝑧_<sup>_*_</sup> _≤_ 0 since _𝒮∩ 𝐻_<sup>_*̸_</sup> = _∅_ . The hyperplane _𝐻_<sup>_*_</sup> is valid if and only if _𝑧_<sup>_*_</sup> = 0. The maximally valid subtangent plane _𝑇𝐻_<sup>max</sup> ( _𝑥_ 0 _, 𝑦_ 0) is Ł _𝑖_ ( _𝑥_ 0 _, 𝑦_ 0) and there exists another point ( _𝑥_ 1 _, 𝑦_ 1 _, 𝑧_ 1) _∈𝒮∩ 𝐻_<sup>_*_</sup> with ( _𝑥_ 1 _, 𝑦_ 1 _, 𝑧_ 1) _̸ ∈_ aff _{_ Ł _𝑖_ ( _𝑥_ 0 _, 𝑦_ 0) _}_ . Recalling the definition of tight valid hyperplanes in Section 5.3, we have 



which implies 



Hence _𝑆_<sup>_𝐻*_</sup> is a hyperplane which implies _𝐻_<sup>_*_</sup> is a tight valid hyperplane. Otherwise we have _𝑧_<sup>_*_</sup> _<_ 0 with solution ( _𝑥_<sup>_*_</sup> _, 𝑦_<sup>_*_</sup> ). Note that ( _𝑥_<sup>_*_</sup> _, 𝑦_<sup>_*_</sup> ) must be an interior point of _𝑋_ since _𝐻_<sup>_*_</sup> is below _𝒮_ over _𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> _∩ 𝜕𝑋_ . We have then _𝑇_ ( _𝑥_<sup>_*_</sup> _, 𝑦_<sup>_*_</sup> ) = _𝑎𝑖𝑥_ + _𝑏𝑖𝑦_ + _𝑐𝑖_ + _𝑧_<sup>_*_</sup> which is a tight valid hyperplane and is parallel to _𝐻_<sup>_*_</sup> . 

Every globally convex interior point is also a locally convex interior point. According to [Edw94] and Lemma 5.5, ( _𝑥_ 0 _, 𝑦_ 0) satisfies _𝐻_ ( _𝑓_ )( _𝑥_ 0 _, 𝑦_ 0) _⪰_ 0. If (5.20) is satisfied for all ( _𝑥, 𝑦_ ) _∈_ int _𝑋_ then we have _𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> _∩_ int _𝑋_ = _∅_ which implies that _𝐻_<sup>_*_</sup> is below _𝒮_ over _𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> . Lemma 5.20 implies that _𝐻_<sup>_*_</sup> is valid. As we discussed above, _𝐻_<sup>_*_</sup> is tight if it is valid. _2_

<!-- page 128 -->

##### _Chapter 5 Convex Hull of Graphs of Polynomial Functions_ 

The hyperplanes fulfilling Lemma 5.36 are _potentially_ tight valid hyperplanes since we only need to check if the corresponding optimization problem (OP<sup>min</sup> _𝐻_<sup>_*_) has the minimum</sup><sup>_𝑧*_=0.</sup> Until now we have only considered _potentially_ tight valid hyperplanes that contain Ł _𝑖_ ( _𝑥_ 0 _, 𝑦_ 0) for an ( _𝑥_ 0 _, 𝑦_ 0) in an _𝐿𝑖_ . In order to show that there exists other _potentially_ tight valid hyperplanes _𝐻_ which are below _𝑓_ ( _𝑥, 𝑦_ ) over _𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> _∩ 𝜕𝑋_ we give the following definition. 

##### **Definition 5.38 (Potentially tight valid hyperplanes of type** **_𝐴_ and type** **_𝐵_ )** 

A hyperplane which fulfills Lemma 5.36 is a _potentially tight_ valid hyperplanes of _type 𝐴_ . A hyperplane _𝐻_ is a _potentially tight_ valid hyperplane of _type 𝐵_ if 

- _𝐻_ is below _𝑓_ ( _𝑥, 𝑦_ ) over _𝑋_<sup>ˇ</sup><sup>_𝑔_</sup> _∩ 𝜕𝑋_ , 

- it satisfies _𝜋_ **x** ( _𝐻 ∩ 𝜕𝒮_ ) _⊂ 𝑋_<sup>_𝑒_</sup> and _|𝐻 ∩ 𝜕𝒮| ≥_ 3 and 

- there does not exist _𝐿𝑖_ with **x**<sup>_𝑒_</sup> _∈ 𝐿𝑖_ and **x**<sup>_𝑒_</sup> _∈ 𝜋_ **x** ( _𝐻 ∩ 𝜕𝒮_ ) such that _𝐻 ⊃_ Ł _𝑖_ ( **x**<sup>_𝑒_</sup> ). 

Due to the last condition in the definition of potentially tight valid hyperplanes of type _𝐵_ , the set of potentially tight valid hyperplanes of type _𝐴_ and the set of type _𝐵_ are disjoint. 

##### **_Corollary 5.39_** 

_Let 𝐻_<sup>_*_</sup> _be a potentially tight valid hyperplane of type 𝐵. Then 𝐻_<sup>_*_</sup> _is either a tight valid hyperplane or there exists a tight valid hyperplane 𝐻_<sup>_**_</sup> _which is parallel to 𝐻_<sup>_*_</sup> _. Furthermore, 𝐻_<sup>_*_</sup> _is always a tight valid hyperplane if every_ ( _𝑥, 𝑦_ ) _∈_ int _𝑋 satisfies (5.20)._ 

**Proof.** The proof is the same as the proof of Theorem 5.37. 

_2_ 

Now we discuss how to compute potentially tight valid hyperplanes _𝐻_<sup>_**_</sup> of type _𝐵_ algorithmically. Note that every such _𝐻_ satisfies _𝜋_ **x** ( _𝐻 ∩ 𝜕𝒮_ ) _⊂ 𝑋_<sup>_𝑒_</sup> and _|𝐻 ∩ 𝜕𝒮| ≥_ 3. As every three points **x**<sup>_𝑖_</sup> _,_ **x**<sup>_𝑗_</sup> _,_ **x**<sup>_𝑘_</sup> _∈ 𝑋_<sup>_𝑒_</sup> with 1 _≤ 𝑖< 𝑗< 𝑘 ≤ 𝑚_ do not lie on a same line, it implies that _𝐻_<sup>_𝑖𝑗𝑘_</sup> = aff _{_ ( **x**<sup>_𝑖_</sup> _, 𝑓_ ( **x**<sup>_𝑖_</sup> ) _,_ ( **x**<sup>_𝑗_</sup> _, 𝑓_ ( **x**<sup>_𝑗_</sup> ) _,_ ( **x**<sup>_𝑘_</sup> _, 𝑓_ ( **x**<sup>_𝑘_</sup> ) _}_ is a hyperplane. There are (︀ _𝑚_ 3 )︀ such hyperplanes _𝐻_<sup>_𝑖𝑗𝑘_</sup> . We can easily prove that a given _𝐻_<sup>_𝑖𝑗𝑘_</sup> is a potentially tight valid hyperplane _𝐻_<sup>_**_</sup> of type _𝐵_ if and only if 

- for every **x**<sup>_𝑙_</sup> _∈ 𝑋_<sup>_𝑒_</sup> , _𝐻_<sup>_𝑖𝑗𝑘_</sup> is below ( **x**<sup>_𝑙_</sup> _, 𝑓_ ( **x**<sup>_𝑙_</sup> )); 

- for every _𝐿𝑖_ , _𝐻_<sup>_𝑖𝑗𝑘_</sup> is below _𝒮𝐿𝑖_ , for this we need only to compare the curve _𝒮𝐿𝑖_ defined by a polynomial of degree up to 3 and the line segment _𝐻_<sup>_𝑖𝑗𝑘_</sup> _∩{_ ( **x** _, 𝑧_ ) _|_ **x** _∈ 𝐿𝑖}_ ; 

- for any _𝐿𝑘_ containing **x**<sup>_𝑠_</sup> , _𝑠 ∈{𝑖, 𝑗, 𝑘}_ , check if it fulfills Ł _𝑖_ ( **x**<sup>_𝑙_</sup> ) _̸ ⊂ 𝐻_<sup>_𝑖𝑗𝑘_</sup> . 

All the three conditions above can be checked easily. Thus we design Algorithm 5.3 to compute potentially tight valid hyperplanes of type _𝐵_ . 

The proof of Lemma 5.36 describes an algorithm to compute the unique potentially tight valid hyperplane _𝐻_<sup>_*_</sup> of type _𝐴_ that contains Ł _𝑖_ ( **x** 0), denoted by _𝐻_<sup>_*_</sup> ( **x** 0 _, 𝐿𝑖_ ). Note that we cannot omit _𝐿𝑖_ in the notation since there may exist **x** _𝑘 ∈ 𝑋_<sup>_𝑒_</sup> with **x** _𝑘 ∈ 𝐿𝑖_ , **x** _𝑘 ∈ 𝐿𝑗_ , _𝑖̸_ = _𝑗_ 

118

<!-- page 129 -->

_5.5 Computational results_ 

and _𝐻_<sup>_*_</sup> ( **x** _𝑘, 𝐿𝑖_ ) _̸_ = _𝐻_<sup>_*_</sup> ( **x** _𝑘, 𝐿𝑗_ ). For any **x** 1 _∈ 𝐿𝑗_ with **x** 1 _̸_ = **x** 0, _𝐻_<sup>_*_</sup> ( **x** 0 _, 𝐿𝑖_ ) = _𝐻_<sup>_*_</sup> ( **x** 1 _, 𝐿𝑗_ ) if and only if _𝐻_<sup>_*_</sup> ( **x** 0 _, 𝐿𝑖_ ) _⊃_ Ł _𝑗_ ( **x** 1). On the other hand, for every three points **x**<sup>_𝑖_</sup> _,_ **x**<sup>_𝑗_</sup> _,_ **x**<sup>_𝑘_</sup> _∈ 𝑋_<sup>_𝑒_</sup> , we use the algorithm above to check if _𝐻_<sup>_𝑖𝑗𝑘_</sup> = aff _{_ ( **x**<sup>_𝑖_</sup> _, 𝑓_ ( **x**<sup>_𝑖_</sup> ) _,_ ( **x**<sup>_𝑗_</sup> _, 𝑓_ ( **x**<sup>_𝑗_</sup> ) _,_ ( **x**<sup>_𝑘_</sup> _, 𝑓_ ( **x**<sup>_𝑘_</sup> ) _}_ is a potentially tight valid hyperplane _𝐻_<sup>_**_</sup> of type _𝐵_ . If yes, denote it by _𝐻_<sup>_**_</sup> ( _𝑖, 𝑗, 𝑘_ ). Let **x**<sup>_𝑖′_</sup> _,_ **x**<sup>_𝑗′_</sup> _,_ **x**<sup>_𝑘′_</sup> _∈ 𝑋_<sup>_𝑒_</sup> be three points such that _𝐻_<sup>_𝑖′𝑗′𝑘′_</sup> is a potentially tight valid hyperplane of type _𝐵_ with _{_ **x**<sup>_𝑖′_</sup> _,_ **x**<sup>_𝑗′_</sup> _,_ **x**<sup>_𝑘′_</sup> _}̸_ = _{_ **x**<sup>_𝑖_</sup> _,_ **x**<sup>_𝑗_</sup> _,_ **x**<sup>_𝑘_</sup> _}_ . Then _𝐻_<sup>_**_</sup> ( _𝑖, 𝑗, 𝑘_ ) = _𝐻_<sup>_**_</sup> ( _𝑖_<sup>_′_</sup> _, 𝑗_<sup>_′_</sup> _, 𝑘_<sup>_′_</sup> ) if and only if all the points _{_ ( **x**<sup>_𝑙_</sup> _, 𝑓_ ( **x**<sup>_𝑙_</sup> )) _| 𝑙 ∈{𝑖, 𝑗, 𝑘, 𝑖_<sup>_′_</sup> _, 𝑗_<sup>_′_</sup> _, 𝑘_<sup>_′_</sup> _}}_ are on a same hyperplane. 

##### **Definition 5.40 (Tight valid hyperplanes of type** **_𝐴_ and type** **_𝐵_ )** 

A tight valid hyperplane _𝐻_<sup>_*_</sup> is a tight valid hyperplane of type _𝐴_ if _𝐻_<sup>_*_</sup> is also a potentially tight valid hyperplane of type _𝐴_ or _𝐻_<sup>_*_</sup> is parallel to a potentially tight valid hyperplanes of type _𝐴_ . Similarly, a tight valid hyperplane _𝐻_<sup>_**_</sup> is a tight valid hyperplane of type _𝐵_ if _𝐻_<sup>_**_</sup> is also a potentially tight valid hyperplane of type _𝐵_ or _𝐻_<sup>_**_</sup> is parallel to a potentially tight valid hyperplane of type _𝐵_ . 

For any _𝑖 ∈{_ 1 _, . . . , 𝑚_ 1 _}_ , let _𝑋𝑖 ⊂ 𝐿𝑖_ be a set of finitely many points. Algorithm 5.2 computes a set of tight valid hyperplanes of type _𝐴_ . Let _𝑁_ 2 _∈_ N be the upper bound of the number of tight valid hyperplanes of type _𝐵_ we want to have. Algorithm 5.3 computes a set of tight valid hyperplanes of type _𝐵_ . 

### **5.5 Computational results** 

Recall the complete MINLP model (2.26) introduced in Section 2.1. All nonlinearities and integrality conditions can be handled by the solver SCIP directly. Note that in that model, we just consider pumps with fixed speed because of the two real-world instances introduced in Section 3.3. 

In many water supply networks, there are variable speed pumps. For them the characteristic diagrams often involve the relative speed _𝜔_ . In [Hae08; Kol11], the pressure increase is approximated by 



where _𝛼_ 0 _𝑝_ , _𝛼_ 1 _𝑝_ and _𝛼_ 2 _𝑝_ are constants derived from the characteristic curve for pump _𝑝_ . 

Figure 5.19 shows the characteristic curves for pump _𝑝_ with variable speed, in cases of _𝜔_ 1 = 1, _𝜔_ 1 = 0 _._ 8 and _𝜔_ 1 = 0 _._ 6. 

Similar to (2.23), the power consumption of pump _𝑝_ can be approximated as 



Note that the efficiency _𝜂𝑝𝑡_ also depends on _𝑄𝑝𝑡_ and _𝜔𝑝𝑡_ and there exists a function to present it, hence there exists a function _𝑔_ ( _𝑄𝑝𝑡, 𝜔𝑝𝑡_ ) to approximate _𝐶𝑝𝑡_ . 

119

<!-- page 130 -->

_Chapter 5 Convex Hull of Graphs of Polynomial Functions_ 

**Algorithm 5.2:** Algorithm that computes a set of tight valid hyperplanes of type _𝐴_ **Input** : A polynomial function in form (5.17), polytope _𝑋 ⊂_ R<sup>2</sup> as the domain set, the corresponding _𝐿_ 1 _, 𝐿_ 2 _, . . . , 𝐿𝑚_ 1 and _{_ **x** 1<sup>_𝑒, . . . ,_</sup><sup>**x**</sup> _𝑚_<sup>_𝑒_</sup> 2<sup>_}_, point sets</sup><sup>_𝑋_1</sup><sup>_, 𝑋_2</sup><sup>_, . . . , 𝑋𝑚_</sup> 1 **Output** : Set _ℋ_<sup>_𝐴_</sup> of tight valid hyperplanes for _𝒮_ **1** Initialize _ℋ_<sup>_𝐴_</sup> = _ℋ_<sup>_*_</sup> = _∅_ **2 for** _every 𝐿𝑖 ∈{𝐿_ 1 _, 𝐿_ 2 _, . . . , 𝐿𝑚_ 1 _}_ **do 3** Compute _𝐻_<sup>_*_</sup> := _𝐻_ ( **x**<sup>0</sup> _, 𝐿𝑖, 𝐿𝑖′_ ) for an _𝐿𝑖′̸_ = _𝐿𝑖_ using Algorithm 5.1; **4 for** _every_ **x**<sup>0</sup> _∈ 𝐿𝑖_ **do 5 for** _every 𝐿𝑗 ∈{𝐿_ 1 _, . . . , 𝐿𝑚_ 1 _} with 𝐿𝑗̸_ = _𝐿𝑖 and 𝐿𝑗̸_ = _𝐿𝑖′_ **do 6** Compute _𝐻_ ( **x**<sup>0</sup> _, 𝐿𝑖, 𝐿𝑗_ ) using Algorithm 5.1; **7 if** _𝐻_ ( **x**<sup>0</sup> _, 𝐿𝑖, 𝐿𝑗_ ) _is below 𝐻_<sup>_*_</sup> _over 𝑋_ **then 8** Set _𝐻_<sup>_*_</sup> = _𝐻_ ( **x**<sup>0</sup> _, 𝐿𝑖, 𝐿𝑗_ ) **9 end 10 end 11** Compute Ł _𝑖_ ( **x**<sup>0</sup> ) defined by (5.19); **12 for** _every_ **x** _𝑖_<sup>_𝑒∈{_</sup><sup>**x**</sup> 1<sup>_𝑒, . . . ,_</sup><sup>**x**</sup> _𝑚_<sup>_𝑒_</sup> 2<sup>_} with_</sup><sup>**x**</sup> _𝑖_<sup>_𝑒_</sup> _̸_<sup>_∈𝐹𝑖_</sup><sup>**do**</sup> **13** Compute _𝐻_<sup>_′_</sup> = aff _{_ Ł _𝑖_ ( **x**<sup>0</sup> ) _, {_ ( **x** _𝑖_<sup>_𝑒, 𝑓_(</sup><sup>**x**</sup> _𝑖_<sup>_𝑒_))</sup><sup>_}}_;</sup> **14 if** _𝐻_<sup>_′_</sup> _is below 𝐻_<sup>_*_</sup> _over 𝑋_ **then 15** Set _𝐻_<sup>_*_</sup> = _𝐻_<sup>_′_</sup> **16 end 17 end 18** Set _ℋ_<sup>_*_</sup> = _ℋ_<sup>_*_</sup> _∪{𝐻_<sup>_*_</sup> _}_ **19 end 20 end 21 if** _every_ **x** int _𝑋 satisfies (5.20)_ **then 22** Set _ℋ_<sup>_𝐴_</sup> = _ℋ_<sup>_*_</sup> **23 end 24 else 25 for** _every 𝐻_<sup>_*_</sup> = _{_ ( _𝑥, 𝑦, 𝑧_ ) _| 𝑧_ = _𝑎𝑖𝑥_ + _𝑏𝑖𝑦_ + _𝑐} ∈ℋ_<sup>_*_</sup> **do 26** Solve (OP<sup>min</sup> _𝐻_<sup>_*_) and get optimum</sup><sup>_𝑧*_;</sup> **27 if** _𝑧_<sup>_*_</sup> = 0 **then 28** Set _ℋ_<sup>_𝐴_</sup> = _ℋ_<sup>_𝐴_</sup> _∪{𝐻_<sup>_*_</sup> _}_ **29 end 30 else 31** Set _ℋ_<sup>_𝐴_</sup> = _ℋ_<sup>_𝐴_</sup> _∪{{_ ( _𝑥, 𝑦, 𝑧_ ) _| 𝑧_ = _𝑎𝑖𝑥_ + _𝑏𝑖𝑦_ + _𝑐_ + _𝑧_<sup>_*_</sup> _}}_ **32 end 33 end 34 end 35** Return _ℋ_<sup>_𝐴_</sup> 

120

<!-- page 131 -->

_5.5 Computational results_ 

**Algorithm 5.3:** Algorithm that computes a set of tight valid hyperplanes of type _𝐵_ **Input** : A polynomial function in form (5.17), domain set _𝑋 ⊂_ R<sup>2</sup> and _𝑁_ 2 _∈_ N **Output** : A set _ℋ_ of up to _𝑁_ 2 tight (downward closed) valid hyperplanes for _𝒮_ **1** Initialize _ℋ_<sup>_𝐵_</sup> = _ℋ_<sup>_**_</sup> = _∅_ **2 for** _every_ **x**<sup>_𝑖_</sup> _,_ **x**<sup>_𝑗_</sup> _,_ **x**<sup>_𝑘_</sup> _∈ 𝑋_<sup>_𝑒_</sup> _with_ 1 _≤ 𝑖< 𝑗< 𝑘 ≤ 𝑚 and |ℋ_<sup>_**_</sup> _| < 𝑁_ 2 **do 3** Compute _𝐻_<sup>_𝑖𝑗𝑘_</sup> = aff _{_ ( **x**<sup>_𝑖_</sup> _, 𝑓_ ( **x**<sup>_𝑖_</sup> ) _,_ ( **x**<sup>_𝑗_</sup> _, 𝑓_ ( **x**<sup>_𝑗_</sup> ) _,_ ( **x**<sup>_𝑘_</sup> _, 𝑓_ ( **x**<sup>_𝑘_</sup> ) _}_ and set _ℋ_<sup>_′_</sup> = _{𝐻_<sup>_𝑖𝑗𝑘_</sup> _}_ ; **4 for** _every_ **x**<sup>_𝑙_</sup> _∈ 𝑋_<sup>_𝑒_</sup> **do 5 if** _“𝐻_<sup>_𝑖𝑗𝑘_</sup> _is below_ ( **x**<sup>_𝑙_</sup> _, 𝑓_ ( **x**<sup>_𝑙_</sup> )) _” is_ **_false_ then 6** Set _ℋ_<sup>_′_</sup> = _∅_ and **Goto** line 23 **7 end 8 end 9 for** _every 𝐿𝑖 ∈{𝐿_ 1 _, 𝐿_ 2 _, . . . , 𝐿𝑚_ 1 _}_ **do 10 if** _“𝐻_<sup>_𝑖𝑗𝑘_</sup> _is below 𝒮𝐿𝑖” is_ **_false_ then 11** Set _ℋ_<sup>_′_</sup> = _∅_ and **Goto** line 23 **12 end 13 if** _(𝐻_<sup>_𝑖𝑗𝑘_</sup> _∩𝒮𝐿𝑖_ ) _⊂𝒮𝑋 𝑒_ **then 14** Compute the potential unique point ( **x**<sup>_*_</sup> _, 𝑓_ ( **x**<sup>_*_</sup> )) _∈ 𝐻_<sup>_𝑖𝑗𝑘_</sup> _∩𝒮𝐿𝑖_ ; **15 if** ( **x**<sup>_*_</sup> _, 𝑓_ ( **x**<sup>_*_</sup> )) _exists and 𝐻_<sup>_𝑖𝑗𝑘_</sup> _⊃_ Ł _𝑖_ ( **x**<sup>_*_</sup> ) **then 16** Set _ℋ_<sup>_′_</sup> = _∅_ and **Goto** line 23 **17 end 18 end 19 else 20** Set _ℋ_<sup>_′_</sup> = _∅_ and **Goto** line 23 **21 end 22 end 23** Set _ℋ_<sup>_**_</sup> = _ℋ_<sup>_**_</sup> _∪ℋ_<sup>_′_</sup> **24 end 25 if** _every_ **x** _∈_ int _𝑋 satisfies (5.20)_ **then 26** Set _ℋ_<sup>_𝐵_</sup> = _ℋ_<sup>_**_</sup> **27 end 28 else 29 for** _every 𝐻_<sup>_*_</sup> = _{_ ( _𝑥, 𝑦, 𝑧_ ) _| 𝑧_ = _𝑎𝑖𝑥_ + _𝑏𝑖𝑦_ + _𝑐} ∈ℋ_<sup>_**_</sup> **do 30** Solve (OP<sup>min</sup> _𝐻_<sup>_*_) and get optimum</sup><sup>_𝑧*_;</sup> **31 if** _𝑧_<sup>_*_</sup> = 0 **then 32** Set _ℋ_<sup>_𝐵_</sup> = _ℋ_<sup>_𝐵_</sup> _∪{𝐻_<sup>_*_</sup> _}_ **33 end 34 else 35** Set _ℋ_<sup>_𝐵_</sup> = _ℋ_<sup>_𝐵_</sup> _∪{{_ ( _𝑥, 𝑦, 𝑧_ ) _| 𝑧_ = _𝑎𝑖𝑥_ + _𝑏𝑖𝑦_ + _𝑐_ + _𝑧_<sup>_*_</sup> _}}_ **36 end 37 end 38 end 39** Return _ℋ_<sup>_𝐵_</sup> 

121

<!-- page 132 -->

_Chapter 5 Convex Hull of Graphs of Polynomial Functions_ 

**Figure 5.19:** Example of characteristic curve for a pump with variable speed 

Our solver SCIP can solve general nonconvex MIQCP [VG18; BHV12]. As a consequence, constraints consisting of any polynomial function can be handled by SCIP, e.g., by substituting them recursively until they contain only nonlinear terms in form of _𝑥 · 𝑦_ or _𝑥_<sup>2</sup> .<sup>1</sup> 

To enable that SCIP can handle the constraints like (5.22), we try to approximate function _𝑔_ with a polynomial function. Note that characteristic diagrams are usually given by the vendor with a set of measured points. 

For polynomial fitting, on the one hand, we want to keep the degree of polynomials as low as possible. This is very helpful for the outer-approximation algorithms. On the other hand, the degree of polynomials should be high enough so that the approximation error is acceptable. For the computation we got a third real-world instance from Tsinghua University, Department of Hydraulic Engineering. Figure 5.20 shows a small water supply network n9p3a11 in the suburbs of Beijing that contains 9 nodes (1 reservoir, 3 tanks, 5 junctions), 2 consumers, 3 pipes, 9 pumps, and 2 valves. Similar to the other 2 instances showed in Section 3.3.1, the network contains hourly demand forecast for one day. 

All pumps in n9p3a11 are variable speed pumps. With given data for the characteristic diagrams, we get approximated polynomials for energy consumption in form 



with very acceptable approximation errors. Constants _𝐶_ 0 _𝑝_ , _𝐶_ 1 _𝑝_ , _𝐶_ 2 _𝑝_ and _𝐶_ 3 _𝑝_ are found by solving an NLP for every pump _𝑝_ . 

For every constraint of the form _𝐶𝑝𝑡 ≥ 𝑓𝑝_ ( _𝑄𝑝𝑡, 𝜔𝑝𝑡_ ), variables _𝑄𝑝𝑡_ and _𝜔𝑝𝑡_ are box-constrained. The polynomial function _𝑓𝑝_ ( _𝑄𝑝𝑡, 𝜔𝑝𝑡_ ) is exactly in the form of (5.17). Thus, Algorithm 5.2 and Algorithm 5.3 are applicable. For every of the four facets forming the box-constrained domain, we first compute the globally convex domain boundary points on that facet according to the 

1Note that SCIP is already able to handle more complex nonlinear constraints directly, as explained in the latest user manual under http://scip.zib.de 

122

<!-- page 133 -->

_5.5 Computational results_ 



<!-- Start of picture text -->
          tank03              tank02<br>junction03<br>Pipe03<br>pump08<br>junction05 valve02 junction04 valve01<br>pump09<br>tank01<br>pump04<br>pump01 junction01<br>Pipe01<br>Pump05<br>junction02<br>reservoir01        pump02<br>pump06<br>pump03<br>pump07<br>pipe02<br><!-- End of picture text -->

**Figure 5.20:** Schematic diagram of water network instance n9p3a11 with 9 nodes (1 reservoir, 3 tanks, 5 junctions), 2 consumers, 3 pipes, 9 pumps, and 2 valves. 

algorithm introduced in the proof of Lemma 5.33. By case 2 of Lemma 5.33 we compute tight valid hyperplanes of type A based on point _𝑥_<sup>min</sup> _𝑖 , 𝑥_<sup>max</sup> _𝑖_ and ( _𝑥_<sup>min</sup> _𝑖_ + _𝑥_<sup>max</sup> _𝑖_ ) _/_ 2. By case 3 we compute tight valid hyperplanes of type A based on points _𝑥_<sup>min</sup> _𝑖_ and _𝑥_<sup>mid</sup> _𝑖_ . By case 4 we compute tight valid hyperplanes of type A based on points _𝑥_<sup>mid</sup> _𝑖_ and _𝑥_<sup>max</sup> _𝑖_ . In addition, since we have fixed four extreme points, two tight valid hyperplanes of type B are also computed. Finally, depending on the structure of the globally convex domain boundary points, six to eight linear constraints corresponding to tight valid hyperplanes are added for every constraint in the form of _𝐶𝑝𝑡 ≥ 𝑓𝑝_ ( _𝑄𝑝𝑡, 𝜔𝑝𝑡_ ). In the following we show a numerical example for n9p3a11. 

##### **Example 5.41** 

In n9p3a11 there is a pump _𝑝_ with energy consumption constraint in the form of (5.23) 



with domain _𝑋𝑝_ := _{_ ( _𝜔𝑝𝑡, 𝑄𝑝𝑡_ ) _∈_ [0 _._ 85 _,_ 1 _._ 0] _×_ [0 _._ 4 _,_ 0 _._ 7] _}_ . The graph of _𝑓𝑝_ ( _𝑄𝑝𝑡, 𝜔𝑝𝑡_ ) over _𝑋𝑝_ , denoted by _𝒮𝑝_ is shown as the white surface in Figure 5.21. Algorithms in Section 5.4 found six tight hyperplanes in the form of 



where _𝑎, 𝑏, 𝑐_ are coefficients. The coefficients for the six tight hyperplanes are shown in Table 5.1. Note that the validity of each hyperplane has been verified by solving the corresponding NLP (OP<sup>min</sup> _𝐻_<sup>_*_) at the end of Algorithm 5.2 and Algorithm 5.3, respectively.In addition, each tight</sup> hyperplane to _𝒮𝑝_ found above is shown as the yellow hyperplane in Figure 5.21, respectively. _♢_ 

123

<!-- page 134 -->

_Chapter 5 Convex Hull of Graphs of Polynomial Functions_ 





<!-- Start of picture text -->
(a) Graph  𝒮𝑝 and tight hyperplane  𝐻𝑝 1<br><!-- End of picture text -->







<!-- Start of picture text -->
(b) Graph  𝒮𝑝 and tight hyperplane  𝐻𝑝 2<br><!-- End of picture text -->





<!-- Start of picture text -->
(c) Graph  𝒮𝑝 and tight hyperplane  𝐻𝑝 3 (d) Graph  𝒮𝑝 and tight hyperplane  𝐻𝑝 4<br>(e) Graph  𝒮𝑝 and tight hyperplane  𝐻𝑝 5 (f) Graph  𝒮𝑝 and tight hyperplane  𝐻𝑝 6<br><!-- End of picture text -->

**Figure 5.21:** Original feasible region and linear underestimators in Example 5.41 

124

<!-- page 135 -->

_5.5 Computational results_ 

**Table 5.1:** Tight hyperplanes to _𝒮𝑝_ and the corresponding coefficients in Example 5.41 

|Tight hyperplane|_𝑎_|_𝑏_|_𝑐_|
|---|---|---|---|
|_𝐻_<sup>1</sup><br>_𝑝_|72.068325|-5.909471|-37.453828|
|_𝐻_<sup>2</sup><br>_𝑝_<br>|95.828520|-0.365311|-61.693424|
|_𝐻_<sup>3</sup><br>_𝑝_|84.30486|-4.255828|-49.012439|
|_𝐻_<sup>4</sup><br>_𝑝_<br>|88.619212|-2.912092|-53.620247|
|_𝐻_<sup>5</sup><br>_𝑝_|114.01154|2.774008|-81.132173|
|_𝐻_<sup>6</sup><br>_𝑝_|101.726218|1.355564|-68.27948|



The experimental setup is the same as introduced in Section 4.4. Table 5.2 presents the computational results for the 24 original MINLPs and the corresponding MINLPs with extended pump cost relaxation constraints. 

MINLP _𝑃_ [0 _, 𝑖_ ] denotes the operation problems for the first _𝑖_ hours with _𝑖_ = 1 _, . . . ,_ 24. For every MINLP we set a time limit of one hour and gap limit with 10<sup>_−_5</sup> . In column “(time) gap” the time is displayed if the gap limit has been reached within an hour. Otherwise the time limit has been reached, only the current gap needs to be displayed. Note that we only need to calculate the linear constraints one time before we start solving MINLP. This preprocessing only takes a few seconds in total. From the table we see that not only the dual bounds are improved significantly, most primal bounds are also improved for unsolved MINLP for operation of more than 14 hours. 

Recall pump energy consumption constraint _𝐶𝑝𝑡 ≥ 𝑓𝑝_ ( _𝑄𝑝𝑡, 𝜔𝑝𝑡_ ), variable _𝐶𝑝𝑡_ is contained in the objective. Better outer-approximation as well as tighter relaxation will improve the dual bound directly. Our computational results have verified it. A graphic comparison of the primal and dual bounds is shown in Figure 5.22. 

125

<!-- page 136 -->

_Chapter 5 Convex Hull of Graphs of Polynomial Functions_ 

**Table 5.2:** Detailed computational results for MINLPs with extended pump cost relaxation constraints and the original MINLPs for n9p3a11, computed by SCIP 5.0.1 

|MINLP||origina|l|with ext|. pump c|ost rel. cons.|
|---|---|---|---|---|---|---|
||primal|dual|(time) gap|primal|dual|(time) gap|
|P[0, 1]|19.46|19.46|(0.48) 0|19.38|19.38|(0.42) 0|
|P[0, 2]|39.57|39.57|(1.38) 0|39.5|39.5|(1.22) 0|
|P[0, 3]|215|215|(1857.85) 0|215|215|(260.7) 0|
|P[0, 4]|247.63|247.63|(2797.98) 0|247.63|247.63|(1366.6) 0|
|P[0, 5]|324.33|214.13|0.514659|314.94|314.8|0.000470589|
|P[0, 6]|456|163.65|1.78649|404.81|343.41|0.178792|
|P[0, 7]|586.42|237.08|1.47354|586.28|407.72|0.437932|
|P[0, 8]|822.62|253.84|2.24071|782.35|558.13|0.401734|
|P[0, 9]|1113.14|238.28|3.67158|1115|727.98|0.531645|
|P[0, 10]|1494.42|423.74|2.52677|1518.81|940.26|0.615304|
|P[0, 11]|1914.45|379.87|4.03972|1934.06|1146.68|0.686657|
|P[0, 12]|2603.85|461.55|4.64152|2669.16|1451.5|0.838896|
|P[0, 13]|3174.84|546.05|4.81419|3197.05|1690.12|0.891608|
|P[0, 14]|4127.24|442.67|8.3235|3674.65|1882.28|0.952236|
|P[0, 15]|4373.83|526.89|7.30122|4056.38|2073.05|0.956725|
|P[0, 16]|4806.56|643.72|6.46681|4757.25|2354.57|1.02043|
|P[0, 17]|5190.04|736.59|6.04607|5023.09|2616.48|0.919789|
|P[0, 18]|5909.72|504.07|10.724|5636.12|2970.92|0.897098|
|P[0, 19]|6731.29|575.39|10.6987|6393.88|3071.39|1.08175|
|P[0, 20]|7491.98|642.96|10.6524|7014.98|3543.4|0.979729|
|P[0, 21]|7831.22|476.56|15.4329|7439.11|3636.75|1.04554|
|P[0, 22]|8785.58|523.11|15.7948|7998.55|3823.91|1.09172|
|P[0, 23]|8147.78|571.52|13.2562|8124.75|3791.95|1.14263|
|P[0, 24]|8380.79|454.64|17.434|8271.19|4070.3|1.03208|



126

<!-- page 137 -->

_5.5 Computational results_ 



<!-- Start of picture text -->
original MINLP, primal<br>original MINLP, dual<br>MINLP with extended cuts, primal<br>MINLP with extended cuts, dual<br>8 , 000<br>6 , 000<br>4 , 000<br>2 , 000<br>0<br>1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24<br>hours that modeled MINLP contains<br>cost<br><!-- End of picture text -->

**Figure 5.22:** Comparison of primal and dual bounds by solving MINLPs with extended pump cost relaxation constraints and the original MINLPs for n9p3a11 

127

<!-- page 138 -->



<!-- page 139 -->

# **Chapter 6** 

# **Conclusion and Outlook** 

This thesis deals with planning problems for the optimal operation of water supply networks. At the beginning, accompanying a literature survey we argue why we use the MINLP approach to model and to solve the problem. 

Our contribution starts from Chapter 2. In the first part we present a detailed MINLP model. During the verification of computed solutions by our solver we detect modeling errors that cannot be found in any other literature. For that we add additional variables and constraints to correct the model. In the first part we present several reformulation and presolving techniques. These techniques can be utilized once the corresponding network properties are detected. 

For such a nonconvex MINLP problem, there are plenty of works for solutions to local optimality. Our final goal is to reach _𝜀_ -global optimality since the solution quality is expected to be verified. In Chapter 3 we reduce the dynamic version of the operation problem for 24 hours to a version of a fixed point of time. This helps us to verify the model and the data of instances. 

The first major academic contributions of the thesis appear in Chapter 4. There we work on subnetworks that only contain pipes and junctions. These subnetworks appear very commonly since nowadays network design pipes that are contained in cycles are used as backups. This is necessary if a part of the subnetworks have technical interruptions. For a general subnetwork defined there, we prove that the corresponding nonlinear constraints which consist of a nonlinear feasibility problem can always be uniquely solved. Based on the derived theorem, we show that the unique solvability is reached by symbolic computation for our instance using Maple [Map]. However, the exact symbolic solution cannot be used by SCIP directly. Instead, we approximate the functions for the solution above with polynomial fitting. The approximated polynomial function can be handled by SCIP and has very little approximative error. The simplified MINLPs are easier to solve, proved by computational results. 

Although the exact symbolic solution cannot help SCIP directly, it can be very useful e.g., for developing simulation tools. The property of unique solvability may also contribute to develop algorithms to check feasibility of the entire network. 

The second major scientific contribution of the thesis can be found in Chapter 5. The idea comes from the very early computational results for instance n9p3a11, presented in Section 5.5. Even the instance is much smaller and structurally easier than n88p64a64 and n25p22a18, primal solutions cannot always be found rapidly and the dual bounds are also very “bad”. The only difference is that the pumps in this instance can be operated with a variable speed. Due 

129

<!-- page 140 -->

##### _Chapter 6 Conclusion and Outlook_ 

to one more dimension in the characteristic curve, nonconvexities are increased both in the constraints and especially in the objective. Hence the low quality of dual bounds is expectable. During seeking a method to generate better outer-approximation for the nonlinear terms, we found very little literature which can help us. As a consequence, we decide to investigate the description of the convex hull of graphs of polynomial functions over a polytope in the thesis, in particular for dimension _𝑛_ . 

An additional remark is that we only generate additional linear constraints (we call “valid 3D cuts”) before we start solving MINLP. Note that during the branch-and-bound approach the new subproblem contains changed and tighter variable bounds, new valid 3D cuts can be generated adaptively and integrated into the MINLP solving process. We prefer to leave the implementation to be done for real industrial requirement rather than in this research thesis. 

At the end, in addition to the promising results presented in this thesis, we think there are still a lot of topics we can continue the research. First of all, we need better primal solutions. Instead of using general MINLP heuristics, we can try to find special heuristics for our certain problem. Furthermore, according to our computational results, there is still much room for the improvement of dual bounds to verify the quality of solutions. Besides the idea of adaptive refinement of out-approximation of polynomial constraints, decomposition techniques based on Lagrangian relaxation should also help us to improve the dual bounds. 

130

<!-- page 141 -->

# **List of Figures** 

|1.1|An example of a possible water supply network . . . . . . . . . . . . . . . . .|3|
|---|---|---|
|2.1|Example of pump stations<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . .|15|
|2.2|An example of how the pump efficiency depends on the flow rate . . . . . . .|17|
|2.3|Subnetwork with imaginary flow for closed valve_𝑘_1. . . . . . . . . . . . . . .|19|
|2.4|Contracting pipe sequences . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|23|
|2.5|Feasible values of pressure loss versus flow through a pipe-valve-sequence<br>_𝑖𝑗∈𝒮_,_𝑗𝑘∈𝒱_.<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|25|
|2.6|Special cases for junctions without demand . . . . . . . . . . . . . . . . . . . .|27|
|3.1|Linear outer approximation of the nonlinear function_𝑄𝑎↦→𝜆𝑎_sgn(_𝑄𝑎_)_𝑄_<sup>2</sup><br>_𝑎_<sup>and</sup><br>the effect of branching on_𝑄𝑎_. . . . . . . . . . . . . . . . . . . . . . . . . . . .|32|
|3.2|Schematic diagram of water supply network n25p22a18 with 25 nodes<br>(1 reservoir, 4 tanks, 20 junctions), 4 consumers, 22 pipes, 12 pumps, and 6 valves.|33|
|3.3|Schematic diagram of water supply network instancen88p64a64with 88 nodes<br>(15 reservoirs, 11 tanks, 62 junctions), 22 consumers, 64 pipes, 55 pumps, and<br>9 valves.<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|34|
|4.1|A semi-passive subnetwork . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|40|
|4.2|A semi-passive subnetwork in tree structure . . . . . . . . . . . . . . . . . . .|44|
|4.3|Semi-passive subnetworks . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|46|
|4.4|No neighboring arcs of_𝑠_contained in a circle<br>. . . . . . . . . . . . . . . . . .|47|
|4.5|A semi-passive subnetwork contained in water supply networkn25p22a18|54|
|4.6|A part of function_𝑓𝑡_. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|54|
|4.7|Comparison of primal and dual bounds by solving the original and reduced<br>MINLPs for water supply networkn25p22a18, computed by SCIP 5.0.1<br>. .|58|
|5.1|Investigating the boundary of the graph of a polynomial function . . . . . . .|61|
|5.2|A linear underestimator which supports two boundary points of the graph of a<br>polynomial function . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|62|
|5.3|Example for a globally convex boundary point . . . . . . . . . . . . . . . . . .|63|
|5.4|Graph and hyperplane restricted on a face in Example 5.11 and the complete<br>projections . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|71|
|5.5|Example 5.15 for valid subtangent planes and corresponding valid hyperplanes|76|



131

<!-- page 142 -->

##### _List of Figures_ 

|5.6|Domain_𝑋_=_{_(_𝑥, 𝑦_)_∈_[_−_3_,_10]_×_[_−_3_,_10]_}_ . . . . . . . . . . . . . . . . . . .|77|
|---|---|---|
|5.7|Example of half hyperplanes for Lemma 5.18 and Lemma 5.19<br>. . . . . . . . .<br>|78|
|5.8|A point sequence in the neighborhood of**x**<sup>0 </sup>. . . . . . . . . . . . . . . . . . .|80|
|5.9|Examples to compare hyperplanes and the tangent plane both through a common<br>point . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|85|
|5.10|Example for the proof of Theorem 5.12 . . . . . . . . . . . . . . . . . . . . . .|87|
|5.11|Example for the proof of Theorem 5.27 for_𝑛_= 1: loose hyperplanes through<br>(_𝑙, 𝑓_(_𝑙_))in dimension_𝑛_= 1and the corresponding tight hyperplanes . . . . .|92|
|5.12|Example for Extendability<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . .|94|
|5.13|Example for the proof of Lemma 5.29 . . . . . . . . . . . . . . . . . . . . . . .|103|
|5.14|Examples for globally and locally convex domain points . . . . . . . . . . . . .|109|
|5.15|Hyperplane that intersects_𝒮𝐿𝑖_,_𝒮𝐿𝑗_and below them<br>. . . . . . . . . . . . . .|110|
|5.16|Two linesaff_{𝐿𝑖}_andaff_{𝐿𝑗}_can be parallel or not parallel . . . . . . . . . .|112|
|5.17|Example for the4cases in the proof of Lemma 5.35 . . . . . . . . . . . . . . .<br>|113|
|5.18|Two cases by_𝑓_<sup>_′_</sup><br>_𝐿𝑖_<sup>(</sup><sup>_𝑥_0)</sup><sup>_̸ ∈_[</sup><sup>_𝑓′_</sup><br>_𝐿𝑗_<sup>(</sup><sup>_𝑥_min</sup><br>_𝑗_<br>)_, 𝑓_<sup>_′_</sup><br>_𝐿𝑗_<sup>(</sup><sup>_𝑥_max</sup><br>_𝑗_<br>)] in Algorithm 5.1 . . . . . . .|116|
|5.19|Example of characteristic curve for a pump with variable speed<br>. . . . . . . .|122|
|5.20|Schematic diagram of water network instancen9p3a11with 9 nodes (1 reser-<br>voir, 3 tanks, 5 junctions), 2 consumers, 3 pipes, 9 pumps, and 2 valves. . . . .|123|
|5.21|Original feasible region and linear underestimators in Example 5.41 . . . . . .|124|
|5.22|Comparison of primal and dual bounds by solving MINLPs with extended pump<br>cost relaxation constraints and the original MINLPs forn9p3a11<br>. . . . . .|127|



All figures in this thesis were created by the author. For most of the figures, the wonderful Python libs and TEX packages TikZ and PGF by Till Tantau [Tan08] were used. 

132

<!-- page 143 -->

# **List of Tables** 

|2.1|Notation for the optimization model.<br>. . . . . . . . . . . . . . . . . . . . . . .|12|
|---|---|---|
|3.1|Variables of the optimization model. . . . . . . . . . . . . . . . . . . . . . . . .<br>i|30|
|3.2|Problem sizes without and with problem-specific presolving as described in<br>Section 2.2. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|35|
|3.3|Running times and number of branch-and-bound nodes to optimal solution<br>without and with presolving as described in Section 2.2. . . . . . . . . . . . . .|36|
|3.4|Detailed computational results for water supply networksn25p22a18and<br>n88p64a64after presolving as described in Section 2.2.<br>. . . . . . . . . . .|37|
|4.1|Polynomial fitting of the function_𝑓𝑡_and the errors. . . . . . . . . . . . . . . .|55|
|4.2|Problem sizes for the original and reduced MINLPs for water supply network<br>n25p22a18 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|56|
|4.3|Detailed computational results with the original and reduced MINLPs for water<br>supply networkn25p22a18, computed by SCIP 5.0.1 . . . . . . . . . . . . .|57|
|5.1|Tight hyperplanes to_𝒮𝑝_and the corresponding coefficients in Example 5.41<br>.|125|
|5.2|Detailed computational results for MINLPs with extended pump cost relaxation<br>constraints and the original MINLPs forn9p3a11, computed by SCIP 5.0.1 .|126|



133

<!-- page 144 -->



<!-- page 145 -->

# **List of Algorithms** 

|4.1|Symbolic computation to get_𝑓𝑗_. . . . . . . . . . . . . . . . . . . . . . . . . . .<br>52|
|---|---|
|5.1|Algorithm that computes a hyperplane that intersects_𝒮𝐿𝑖_,_𝒮𝐿𝑗_and is below them115|
|5.2|Algorithm that computes a set of tight valid hyperplanes of type_𝐴_. . . . . . .<br>120|
|5.3|Algorithm that computes a set of tight valid hyperplanes of type_𝐵_. . . . . . .<br>121|



135

<!-- page 146 -->

_LIST OF ALGORITHMS_ 

a 

136

<!-- page 147 -->

# **Bibliography** 

[AB06] C. D. Aliprantis and K. C. Border. _Infinite Dimensional Analysis_ . Berlin: Springer, 2006. [AB10] Kurt M. Anstreicher and Samuel Burer. “Computable representations for convex hulls of low-dimensional quadratic forms”. In: _Math. Program_ 124 (1-2), 2010, pp. 33–43. [Ach07] T. Achterberg. “Constraint Integer Programming”. PhD thesis. Technische Universität Berlin, 2007. [Ach09] T. Achterberg. “SCIP: solving constraint integer programs”. English. In: _Mathematical Programming Computation_ 1 (1), 2009, pp. 1–41. doi: 10.1007/s12532-008-0001-1. [ALL06] Kumar Abhishek, Sven Leyffer, and J. T. Linderoth. “FilMINT: An OuterApproximation-Based Solver for Nonlinear Mixed Integer Programs”. In: _Argonne National Laboratory, Mathematics and Computer Science Division_ , 2006. [AM95] I. P. Androulakis and C. D. Maranas. _alphaBB: A Global Optimization Method for General Constrained Nonconvex Problems_ . en. 1995. [BBCCGLLLMSW08] P. Bonami, L. T. Biegler, A. R. Conn, G. Cornuéjols, I. E. Grossmann, C. D. Laird, J. Lee, A. Lodi, F. Margot, N. Sawaya, and A. Wächter. “An algorithmic framework for convex mixed integer nonlinear programs”. In: _Discrete Optimization_ 5 (2), 2008, pp. 186–204. [BD56] Garrett Birkhoff and J. B. Diaz. “Non-linear network problems”. In: _Quarterly of Applied Mathematics_ 13 (4), 1956, pp. 431–443. doi: 10. 1090/qam/77398. [BDKMR17] Natashia Boland, Santanu S. Dey, Thomas Kalinowski, Marco Molinaro, and Fabian Rigterink. “Bounding the gap between the McCormick relaxation and the convex hull for bilinear functions”. In: _Math. Program_ 162 (1-2), 2017, pp. 523–535. 

137

<!-- page 148 -->

##### _Bibliography_ 

|[BDLLT06]|Cristiana Bragalli, Claudia D’Ambrosio, Jon Lee, Andrea Lodi, and Paolo<br>Toth. “An MINLP Solution Method for a Water Network Problem”. In:_Al-_<br>_gorithms - ESA 2006, 14th Annual European Symposium, Zurich, Switzer-_<br>_land, September 11-13, 2006, Proceedings_. Ed. by Yossi Azar and Thomas<br>Erlebach. Vol. 4168. Lecture Notes in Computer Science. Springer, 2006,<br>pp. 696–707.|
|---|---|
|[BDLLT08]|Cristiana Bragalli, Claudia D’Ambrosio, Jon Lee, Andrea Lodi, and Paolo<br>Toth._Water Network Design by MINLP_. Tech. rep. RC24495. IBM, 2008.|
|[BDLLT12]|Cristiana Bragalli, Claudia DâAmbrosio, Jon Lee, Andrea Lodi, and<br>Paolo Toth. “On the optimal design of water distribution networks: a<br>practical MINLP approach”. In:_Optimization and Engineering_13, 2 2012,<br>pp. 219–246. doi:10.1007/s11081-011-9141-7.|
|[Ber06]|T. Berthold. “Primal Heuristics for Mixed Integer Programs”. MA thesis.<br>Technische Universität Berlin, 2006.|
|[Ber09]|D. P. Bertsekas._Convex Optimization Theory_. Athena Scientific, 2009.|
|[Ber14]|Timo Berthold. “Heuristic algorithms in global MINLP solvers”. PhD<br>thesis. 2014, p. 366.|
|[BF76]|E. M. L. Beale and J. J. H. Forrest. “Global optimization using special<br>ordered sets”. In:_Mathematical Programming_10, 1976, pp. 52–59.|
|[BG10]|Timo Berthold and Ambros M. Gleixner. “Undercover – a primal heuris-<br>tic for MINLP based on sub-MIPs generated by set covering”. In:_Pro-_<br>_ceedings of the EWMINLP_. Ed. by Pierre Bonami, Leo Liberti, Andrew J.<br>Miller, and Annick Sartenaer. 2010, pp. 103–112.|
|[BG12]|Timo Berthold and Ambros M. Gleixner._Undercover – a primal MINLP_<br>_heuristic exploring a largest sub-MIP_. ZIB-Report 12-07. http : / /<br>vs24.kobv.de/opus4-zib/frontdoor/index/index/<br>docId/1463/. Zuse Institute Berlin, 2012.|
|[BGS04]|Jens Burgschweiger, Bernd Gnädig, and Marc C. Steinbach._Optimiza-_<br>_tion Models for Operative Planning in Drinking Water Networks_. eng.<br>ZIB-Report 04-48. http://opus4.kobv.de/opus4-zib/<br>frontdoor/index/index/docId/823. Zuse Institute Berlin,<br>2004.|
|[BGS05]|Jens Burgschweiger, Bernd Gnaedig, and Marc Steinbach. “Nonlinear<br>Programming Techniques for Operative Planning in Large Drinking<br>Water Networks”. In:_ZIB-Report_ 05-31, 2005.|



138

<!-- page 149 -->

_Bibliography_ 

|[BHPV11]|Timo Berthold, Stefan Heinz, Marc E. Pfetsch, and Stefan Vigerske.<br>“Large Neighborhood Search beyond MIP”. In:_Proceedings of the 9th_<br>_Metaheuristics International Conference (MIC 2011)_. Ed. by Luca Di<br>Gaspero, Andrea Schaerf, and Thomas Stützle. 2011, pp. 51–60.|
|---|---|
|[BHV12]|Timo Berthold, Stefan Heinz, and Stefan Vigerske. “Extending a CIP<br>framework to solve MIQCPs”. In: _Mixed-integer nonlinear optimiza-_<br>_tion_. Ed. by Jon Lee and Sven Leyffer. Vol. 154. The IMA volumes in<br>Mathematics and its Applications. Springer, 2012, pp. 427–444. doi:<br>10.1007/978-1-4614-1927-3_15.|
|[BLLMW09]|P. Belotti, J. Lee, L. Liberti, F. Margot, and A. Wachter. “Branching and<br>bounds tightening techniques for non-convex MINLP”. In:_Optimization_<br>_Methods and Software_24 (4–5), 2009, pp. 597–634.|
|[BMA14]|Jacek Blaszczyk, Krzysztof Malinowski, and Alnoor Allidina. “Optimal<br>Pump Scheduling By NLP For Large Scale Water Transmission System”.<br>In:_28th European Conference on Modelling and Simulation, ECMS 2014,_<br>_Brescia, Italy, May 27-30, 2014_. Ed. by Flaminio Squazzoni, Fabio Baronio,<br>Claudia Archetti, and Marco Castellani. European Council for Modeling<br>and Simulation, 2014, pp. 501–507.|
|[BMV13]|Martin Ballerstein, Dennis Michaels, and Stefan Vigerske._Linear Un-_<br>_derestimators for bivariate functions with a fixed convexity behavior_. eng.<br>Tech. rep. 13-02. Takustr. 7, 14195 Berlin: ZIB, 2013.|
|[BV10]|Michael R. Bussieck and Stefan Vigerske. “MINLP Solver Software”.<br>2010.|
|[BZBY08]|Mario T. L. Barros, Renato C. Zambon, Paulo S. F. Barbosa, and William<br>W.-G. Yeh. “Planning and Operation of Large-Scale Water Distribution<br>Systems with Preemptive Priorities”. In: _Journal of Water Resources_<br>_Planning and Management_. Vol. 134. May 2008.|
|[CCVHLKJL78]|M Collins, L Cooper, R V. Helgason, J L. Kennington, and L J. Leblanc.<br>“Solving the Pipe Network Analysis Problem Using Optimization Tech-<br>niques”. In:_Management Science_. Vol. 24. Mar. 1978, pp. 747–760.|
|[CLO92]|D. Cox, J. Little, and D. O’Shea._Ideals, Varieties, and Algorithms_. Springer-<br>Verlag, 1992.|
|[Cpp]|_CppAD. A Package for Differentiation of C++ algorithms_. http://<br>www.coin-or.org/CppAD/.|
|[DG86]|M. A. Duran and I. E. Grossman. “An outer-approximation algorithm<br>for a class of mixed-integer nonlinear programs”. In: _Mathematical_<br>_Programming_36, 1986, pp. 307–339.|



139

<!-- page 150 -->

##### _Bibliography_ 

|[DGKLMM11]|Pia Domschke, Björn Geißler, Oliver Kolb, Jens Lang, Alexander Martin,<br>and Antonio Morsi. “Combination of Nonlinear and Linear Optimization<br>of Transient Gas Networks”. In:_INFORMS Journal on Computing_23 (4),<br>2011, pp. 605–617.|
|---|---|
|[DGPS12]|W. Decker, G.-M. Greuel, G. Pfister, and H. Schönemann. “Singular<br>3-1-6 — A computer algebra system for polynomial computations”.<br>http://www.singular.uni-kl.de. 2012.|
|[DKL10]|Pia Domschke, Oliver Kolb, and Jens Lang. “An adaptive model switch-<br>ing and discretization algorithm for gas flow on networks”. In:_Procedia_<br>_Computer Science_1 (1), May 2010, pp. 1331–1340.|
|[DKL15]|Pia Domschke, Oliver Kolb, and Jens Lang. “Adjoint-based error control<br>for the simulation and optimization of gas and water supply networks”.<br>In:_Applied Mathematics and Computation_259, 2015, pp. 1003–1018.|
|[DLMY95]|Ali Diba, Peter W. F. Louie, Manouchehr Mahjoub, and William W-G.<br>Yeh. “Planned Operation of Large-Scale Water-Distribution System”. In:<br>_Water Resources Planning and Management_ 121, 3 1995.|
|[Edw94]|C. H. Edwards._Advanced calculus of several variables / C.H. Edwards, Jr._<br>New York: Dover Publications, INC., 1994.|
|[Ehr05]|Matthias Ehrgott._Multicriteria Optimization (2. ed.)_Springer, 2005, pp. I–<br>XIII, 1–323.|
|[Epa]|_EPANET. A software that models water distribution piping systems_.http:<br>//www.epa.gov/nrmrl/wswrd/dw/epanet.html (ac-<br>cessed March 2012).|
|[FL94]|Roger Fletcher and Sven Leyffer. “Solving mixed integer nonlinear<br>programs by outer approximation”. In:_Math. Program_66, 1994, pp. 327–<br>349.|
|[FT07]|J.J.H. Forrest and J.A. Tomlin. “Branch and bound, integer, and non-<br>integer programming”. In:_Annals of Operations Research_149 (1), 2007,<br>pp. 81–87.|
|[FT15]|Dariush Fooladivanda and Joshua A. Taylor. “Optimal pump scheduling<br>and water flow in water distribution networks”. In:_CDC_. IEEE, 2015,<br>pp. 5265–5271.|
|[GDS94]|Johannes Grotendorst, Juergen Dornseiffer, and Siegfried M. Schoberth.<br>_Symbolic-numeric computation techniques for problem-solving in Physi-_<br>_cal Chemistry and Biochemistry_. Tech. rep. KFA-ZAM-IB-9414. Jülich,<br>Germany: KFA Research Centre, Jülich, 1994, p. 9.|



140

<!-- page 151 -->

_Bibliography_ 

|[GHHV12]|Ambros Gleixner, Harald Held, Wei Huang, and Stefan Vigerske. “To-<br>wards Globally Optimal Operation of Water Supply Networks”. In:_Nu-_<br>_merical Algebra, Control and Optimization_2 (4), 2012, pp. 695–711.|
|---|---|
|[GK97]|I.E. Grossmann and Z. Kravanja. “Mixed-integer nonlinear program-<br>ming: A survey of algorithms and applications”. 1997.|
|[GKLLMM11]|Björn Geißler, Oliver Kolb, Jens Lang, Günter Leugering, Alexander<br>Martin, and Antonio Morsi. “Mixed integer linear models for the opti-<br>mization of dynamical transport networks”. In:_Mathematical Methods of_<br>_Operations Research_73, 3 2011, pp. 339–362. doi:10.1007/s00186-<br>011-0354-5.|
|[GKZ90]|V. P. Gerdt, N. V. Khutornoy, and A. Yu. Zharkov. “Solving algebraic sys-<br>tems which arise as necessary integrability conditions for polynomial-<br>nonlinear evolution equations”. In:_ISSAC ’90: proceedings of the Inter-_<br>_national Symposium on Symbolic and Algebraic Computation: August_<br>_20–24, 1990, Tokyo, Japan_. Ed. by Shunro Watanabe and Morio Nagata.<br>pub-ACM:adr and pub-AW:adr: ACM Press and Addison-Wesley, 1990,<br>pp. 299–299.|
|[Gle15]|Ambros M. Gleixner. “Exact and fast algorithms for mixed-integer non-<br>linear programming”. PhD thesis. Technische Universität Berlin, 2015.|
|[GPSSS17]|Martin Gross, Marc E. Pfetsch, Lars Schewe, Martin Schmidt, and Martin<br>Skutella. “Algorithmic Results for Potential-Based Flows: Easy and Hard<br>Cases”. 2017.|
|[GVVRK02]|Ignacio E. Grossmann, Jagadisan Viswanathan, Aldo Vecchietti, Ramesh<br>Raman, and Erwin Kalvelagen._GAMS/DICOPT: A Discrete Continuous_<br>_Optimization Package_. en. 2002.|
|[Hae08]|C. Haehnlein. “Numerische Modellierung zur Betriebsoptimierung von<br>Wasserverteilnetzen”. PhD thesis. Technische Universität Darmstadt,<br>2008.|
|[Hua11]|Wei Huang. “Operative Planning of Water Supply Networks by Mixed<br>Integer Nonlinear Programming”. MA thesis. Freie Universität Berlin,<br>2011.|
|[HUL01]|Jean-Baptiste Hiriart-Urruty and Claude Lemarechal._Fundamentals of_<br>_Convex Analysis_. Jan. 2001, pp. 163–208.|
|[Ipo]|_Ipopt. Interior Point Optimizer_. http://www.coin-or.org/<br>Ipopt/.|
|[JMW08]|Matthias Jach, Dennis Michaels, and Robert Weismantel. “The Convex<br>Envelope of (n–1)-Convex Functions”. In:_SIAM Journal on Optimization_<br>19 (3), 2008, pp. 1451–1466.|



141

<!-- page 152 -->

##### _Bibliography_ 

|[Kar84]|N. Karmarkar. “A New Polynomial–Time Algorithm for Linear Program-<br>ming”. In:_Combinatorica_4, 1984, pp. 373–395.|
|---|---|
|[Kha79]|L. G. Khachian. “A polynomial time algorithm for linear programming”.<br>In:_Soviet Math. Dokl._20, 1979, pp. 191–194.|
|[KLB10]|Oliver Kolb, Jens Lang, and Pia Bales. “An implicit box scheme for<br>subsonic compressible flow with dissipative source term”. In:_Numerical_<br>_Algorithms_53 (2-3), 2010, pp. 293–307.|
|[KLLMMOOR12]|Katrin Klamroth, Jens Lang, Günter Leugering, Alexander Martin, An-<br>tonio Morsi, Martin Oberlack, Manfred Ostrowski, and Roland Rosen.<br>_Mathematical Optimization of Water Networks_. Vol. 162. International<br>Series of Numerical Mathematics. Basel: Birkhäuser-Science, 2012.|
|[Kol11]|Oliver Kolb. “Simulation and Optimization of Gas and Water Supply<br>Networks”. PhD thesis. Technische Universität Darmstadt, 2011.|
|[KS12]|Aida Khajavirad and Nikolaos V. Sahinidis. “Convex envelopes of prod-<br>ucts of convex and component-wise concave functions”. In:_J. Global_<br>_Optimization_52 (3), 2012, pp. 391–409.|
|[KS13]|Aida Khajavirad and Nikolaos V. Sahinidis. “Convex envelopes gen-<br>erated from finitely many compact convex sets”. In: _Math. Program_<br>137 (1-2), 2013, pp. 371–408.|
|[Laz83]|D. Lazard. “Gröbner Bases, Gaussian Elimination and Resolution of<br>Systems of Algebraic Equations”. In:_Proc. European Computer Algebra_<br>_Conference, EUROCAL ’83, LNCS 162_. Ed. by J. A. van Hulzen. London:<br>Springer Verlag, 1983, pp. 146–156.|
|[LD60]|Ailsa H. Land and Alison G. Doig. “An automatic method for solving<br>discrete programming problems”. In:_Econometrica_28, 1960, pp. 497–520.|
|[Ley01]|S. Leyffer. “Integrating SQP and branch-and-bound for mixed integer<br>nonlinear programming”. In:_Computational Optimization and Applica-_<br>_tions_18, 2001, pp. 295–309.|
|[Loc15]|Marco Locatelli. “Convex Envelopes of Some Quadratic Functions over<br>the n-Dimensional Unit Simplex”. In: _SIAM Journal on Optimization_<br>25 (1), 2015, pp. 589–621.|
|[Loc16]|Marco Locatelli. “Polyhedral subdivisions and functional forms for the<br>convex envelopes of bilinear, fractional and other bivariate functions<br>over general polytopes”. In:_J. Global Optimization_66 (4), 2016, pp. 629–<br>668.|



142

<!-- page 153 -->

_Bibliography_ 

|[LP03]|Leo Liberti and Constantinos C. Pantelides. “Convex Envelopes of Mono-<br>mials of Odd Degree”. In:_J. of Global Optimization_25, 2 2003, pp. 157–<br>168. doi:10.1023/A:1021924706467.|
|---|---|
|[LS09]|Youdong Lin and Linus Schrage. “The global solver in the LINDO API”.<br>In:_Optimization Methods & Software_24 (4–5), 2009, pp. 657–668. doi:<br>10.1080/10556780902753221.|
|[LS13]|Marco Locatelli and Fabio Schoen._Global Optimization: Theory, Algo-_<br>_rithms, and Applications_. 2013, p. 437.|
|[LS14]|Marco Locatelli and Fabio Schoen. “On convex envelopes for bivariate<br>functions over polytopes”. In:_Math. Program_144 (1-2), 2014, pp. 65–91.|
|[LW01]|Jon Lee and Dan Wilson. “Polyhedral methods for piecewise-linear<br>functions I: the lambda method”. In:_Discrete Applied Mathematics_108 (3),<br>2001, pp. 269–285.|
|[LW09]|Andreas Lundell and Tapio Westerlund. “Convex underestimation strate-<br>gies for signomial functions”. In:_Optimization Methods and Software_<br>24 (4-5), 2009, pp. 505–522.|
|[Map]|_Maple_. http : / / www . maplesoft . com. Waterloo, Ontario,<br>Canada: Waterloo Maple Inc.|
|[Mau77]|J. J. Maugis. _Étude de réseaux de transport et de distribution de fluide_.<br>1977.|
|[MF04]|Clifford A. Meyer and Christodoulos A. Floudas. “Trilinear Monomi-<br>als with Mixed Sign Domains: Facets of the Convex and Concave En-<br>velopes”. In:_J. Global Optimization_29 (2), 2004, pp. 125–155.|
|[MF05]|C. A. Meyer and C. A. Floudas. “Convex envelopes for edge-concave<br>functions”. In:_Mathematical Programming_103 (2), 2005, pp. 207–224.|
|[MG94]|M. F. Mahmood and T. L. Gill. “Analytical Approaches to Solving Cou-<br>pled Nonlinear Schrödinger Equations Using Maple V”. In: _Maple V:_<br>_mathematics and its application: proceedings of the Maple Summer Work-_<br>_shop and Symposium, Rensselaer Polytechnic Institute, Troy, New York,_<br>_August 9–13, 1994_. Ed. by R. J. Lopez. pub-BIRKHAUSER:adr: Birkhäuser,<br>1994, pp. 83–89.|
|[MMM06]|Alexander Martin, Markus Möller, and Susanne Moritz. “Mixed Integer<br>Models for the Stationary Case of Gas Network Optimization”. In:_Math-_<br>_ematical Programming, Ser. B_105, 2006. doi:10.1007/s10107-005-0665-5,<br>pp. 563–582.|



143

<!-- page 154 -->

##### _Bibliography_ 

|[Mor13]|Antonio Morsi. “Solving MINLPs on Loosely-Coupled Networks with<br>Applications in Water and Gas Network Optimization”. PhD thesis.<br>Universität Erlangen-Nürnberg, 2013.|
|---|---|
|[Oai]|_GAMS - The Solver Manuals_. GAMS Development Corp. Washington<br>DC, 2009.|
|[PJNN14]|Louise Brac de la Perrière, Antoine Jouglet, Alexandre Nace, and Dritan<br>Nace._Water planning and management: An Extended Model for the Real-_<br>_Time Pump Scheduling Problem_. HAL CCSD, 2014.|
|[RB09]|M. Roelofs and J. Bisschop._AIMMS 3.9 - The Language Reference_. Paragon<br>Decision Technology B.V. Haarlem, The Netherlands, 2009.|
|[RlRmL14]|Eugenio Roanes-lozano, Eugenio Roanes-macías, and Luis M. Laita.<br>_Some applications of Gröbner bases_. en. 2014.|
|[RMWSB02]|Roger Z. Ríos-Mercado, Suming Wu, L. Ridgway Scott, and E. Andrew<br>Boyd. “A Reduction Technique for Natural Gas Transmission Network<br>Optimization Problems”. In:_Annals OR_117 (1-4), 2002, pp. 217–234.|
|[Roc70]|R. T. Rockafellar._Convex analysis_. Princeton University Press, 1970.|
|[Sah96]|N. Sahinidis. “BARON: A general purpose global optimization software<br>package”. In:_Journal of Global Optimization_8, 1996, pp. 201–205.|
|[Sch03]|A. Schrijver._Combinatorial optimization : polyhedra and efficiency_. Springer,<br>2003.|
|[Sch86]|A. Schrijver._Theory of Linear and Integer Programming_. John Wiley &<br>Sons, 1986.|
|[Sci]|_SCIP. Solving Constraint Integer Programs_. http://scip.zib.<br>de/.|
|[She97]|Hanif Sherali. “Convex envelopes of multilinear functions over a unit<br>hypercube and over special discrete sets”. In:_Acta Mathematica Viet-_<br>_namica_. Vol. 22. Jan. 1997.|
|[Sko11]|A. Skopenkov._A simple proof of the Abel-Ruffini theorem_. ru. Comment:<br>10 pages, 3 figures, in Russian. references updated. 2011.|
|[SM00]|A. Burcu Altan Sakarya and Larry W. Mays. “Optimal Operation of<br>Water Distribution Pumps Considering Water Quality”. In:_Journal of_<br>_Water Resources Planning and Management_. Vol. 126. July 2000.|
|[Sop]|_SoPlex. Sequential object-oriented simPlex_.http://soplex.zib.<br>de/.|
|[SP99]|E. M. B. Smith and C. C. Pantelides. “A symbolic reformulation/spatial<br>branch-and-bound algorithm for the global optimisation of nonconvex<br>MINLPs”. In:_Computers & Chemical Engineering_23, 1999, pp. 457–478.|



144

<!-- page 155 -->

_Bibliography_ 

|[Tan08]|Till Tantau._The TikZ and PGF Packages. Manual for version 2.00_. Lübeck,<br>Feb. 2008.|
|---|---|
|[TRX13]|Mohit Tawarmalani, Jean-Philippe P. Richard, and Chuanhui Xiong. “Ex-<br>plicit convex and concave envelopes through polyhedral subdivisions”.<br>In:_Math. Program_138 (1-2), 2013, pp. 531–577.|
|[TS02a]|M. Tawarmalani and N. Sahinidis._Convexification and Global Optimiza-_<br>_tion in Continuous and Mixed-Integer Nonlinear Programming: Theory,_<br>_Algorithms, Software, and Applications_. Dordrecht, The Netherlands:<br>Kluwer, 2002.|
|[TS02b]|Mohit Tawarmalani and Nikolaos V. Sahinidis. “Convex extensions and<br>envelopes of lower semi-continuous functions”. In:_Math. Program_93 (2),<br>2002, pp. 247–263.|
|[TS04]|Mohit Tawarmalani and Nikolaos V. Sahinidis. “Global optimization of<br>mixed-integer nonlinear programs: A theoretical and computational<br>study”. In:_Mathematical Programming, Ser. A_99, 2004. doi:10.1007/s10107-<br>003-0467-6, pp. 563–591.|
|[TS05]|M. Tawarmalani and N. Sahinidis. “A polyhedral branch-and-cut ap-<br>proach to global optimization”. In:_Mathematical Programming_103 (2),<br>2005, pp. 225–249.|
|[VG18]|Stefan Vigerske and Ambros M. Gleixner. “SCIP: global optimization of<br>mixed-integer nonlinear programs in a branch-and-cut framework”. In:<br>_Optimization Methods and Software_33 (3), 2018, pp. 563–593.|
|[Vig12]|Stefan Vigerske. “Decomposition of Multistage Stochastic Programs<br>and a Constraint Integer Programming Approach to Mixed-Integer<br>Nonlinear Programming”. PhD thesis. Humboldt-Universität zu Berlin,<br>2012.|
|[Wal03]|T.M. Walski._Advanced water distribution modeling and management_. v.<br>1. Haestead Press, 2003.|
|[WB06]|Andreas Wächter and Lorenz T. Biegler. “On the Implementation of a<br>Primal-Dual Interior Point Filter Line Search Algorithm for Large-Scale<br>Nonlinear Programming”. In:_Mathematical Programming_106 (1), 2006,<br>pp. 25–57. doi:10.1007/s10107-004-0559-y.|
|[WK07]|Donald V. Chase-Dragan Savic Walter Grayman Stephanus Beckwith<br>Walski Thomas M and E Koelle._Advanced Water Distribution Modeling_<br>_and Management_. Bentley Institute Press, 2007.|
|[WP02]|T. Westerlund and R. Pörn. “Solving Pseudo-Convex Mixed Integer<br>Optimization Problems by Cutting Plane Techniques”. In:_Optimization_<br>_and Engineering_3 (3), 2002, pp. 253–280.|



145

<!-- page 156 -->

_Bibliography_ 

[WP95] T. Westerlund and F. Pettersson. “An Extended Cutting Plane Method for Solving Convex MINLP Problems”. In: _Computers & Chemical Engineering_ 19, 1995, S131–S136. [WS73] Wynn R. Walker and Gaylord V. Skogerboe. “Mathematical Modeling of Water Management Strategies in Urbanizing River Basins”. In: _Colorado Water Resources Research Institute_ , 1973. [Zac96] Joseph Zachary. _Introduction to scientific programming: computational problem solving using Maple and C_ . pub-SV:adr: Springer-Verlag, 1996, pp. xxiv + 380. doi: https://doi.org/10.1007/978-14612-2366-5. [Zim] _Zimpl. Zuse Institute Mathematical Programming Language_ . http : //zimpl.zib.de/. [ZS89] U Zessler and Uri Shamir. “Optimal Operation of Water Distribution Systems”. In: _Journal of Water Resources Planning and Management_ . Vol. 115. Nov. 1989. 

146

<!-- page 157 -->

_Bibliography_ 

##### Academic CV of Wei Huang 

2019 PhD in Mathematics Dec. 2017 - 2019 PhD Student at the Graduate School Computational Engineering of the Technische Universität Darmstadt 

- 2011 - Nov. 2017 PhD Student at the TUM Graduate School of the Technische Universität München 

- 2011 Diploma (MSc) in Mathematics and Diploma (MSc) in Computer Science, Freie Universität Berlin 

- 2006 - 2011 Studies of Mathematics und Computer Science at the Freie Universität Berlin 

147
