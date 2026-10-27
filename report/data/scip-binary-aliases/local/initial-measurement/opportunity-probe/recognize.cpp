#include "producer-ada5977.cpp"
#include <cstdio>
#include <iostream>
#include <iomanip>
#include <stdexcept>
#include <string>

static void require(SCIP_RETCODE code)
{
   if( code != SCIP_OKAY ) throw std::runtime_error("SCIP return " + std::to_string(code));
}

struct Graph
{
   std::vector<SCIP_VAR*> binaries;
   std::vector<Interval> fields;
   std::vector<std::map<int, Interval>> edges;
   std::map<SCIP_VAR*, int> indices;
   std::vector<bool> active;
};

/* Descriptive reconstruction only. Decisions and their order come from the
 * unmodified producer. Zero entries are retained exactly as in that producer. */
static Graph initialGraph(SCIP* scip)
{
   Graph graph;
   SCIP_VAR* carrier = nullptr;
   for( int i = 0; i < SCIPgetNVars(scip); ++i )
   {
      SCIP_VAR* var = SCIPgetVars(scip)[i];
      if( fullbinary(var) ) graph.binaries.push_back(var);
      else carrier = var;
   }
   if( carrier == nullptr || SCIPgetNConss(scip) != 1 ) throw std::runtime_error("graph source");
   int n = static_cast<int>(graph.binaries.size());
   for( int i = 0; i < n; ++i ) graph.indices.emplace(graph.binaries[i], i);
   graph.indices.emplace(carrier, n);
   int work = 0;
   Polynomial polynomial = capture(SCIPgetExprNonlinear(SCIPgetConss(scip)[0]), graph.indices, n, work, 0);
   auto carrierterm = polynomial.find(Monomial{n});
   if( carrierterm == polynomial.end() || carrierterm->second.inf != carrierterm->second.sup
      || carrierterm->second.inf == 0.0 )
      throw std::runtime_error("carrier coefficient");
   Interval factor;
   SCIPintervalDiv(INTERVAL_INFINITY, &factor, point(-SCIPvarGetObj(carrier)), point(carrierterm->second.inf));
   factor = checked(factor);
   graph.fields.assign(n, point(0.0));
   graph.edges.resize(n);
   graph.active.assign(n, true);
   for( const auto& term : polynomial )
   {
      if( term.first.empty() || term.first == Monomial{n} ) continue;
      if( term.first.back() == n ) throw std::runtime_error("carrier interaction");
      Interval coefficient = mul(term.second, factor);
      if( term.first.size() == 1 )
         graph.fields[term.first[0]] = add(graph.fields[term.first[0]], scaled(coefficient, 2.0));
      else
      {
         int i = term.first[0], j = term.first[1];
         graph.edges[i].emplace(j, coefficient);
         graph.edges[j].emplace(i, coefficient);
         graph.fields[i] = add(graph.fields[i], coefficient);
         graph.fields[j] = add(graph.fields[j], coefficient);
      }
   }
   for( int i = 0; i < n; ++i )
      graph.fields[i] = add(graph.fields[i], point(2.0 * SCIPvarGetObj(graph.binaries[i])));
   return graph;
}

struct Stats
{
   int active=0, stored=0, nonzero=0, certain=0, positive=0, negative=0;
   int maxstoreddegree=0, maxnonzerodegree=0, nonzerofields=0;
};
static Stats stats(const Graph& graph)
{
   Stats s;
   for( int i = 0; i < static_cast<int>(graph.binaries.size()); ++i )
   {
      if( !graph.active[i] ) continue;
      ++s.active;
      if( absupper(graph.fields[i]) > 0.0 ) ++s.nonzerofields;
      int degree=0;
      for( const auto& edge : graph.edges[i] )
      {
         if( absupper(edge.second) > 0.0 ) ++degree;
         if( i >= edge.first ) continue;
         ++s.stored;
         s.nonzero += absupper(edge.second) > 0.0;
         s.certain += abslower(edge.second) > 0.0;
         s.positive += edge.second.inf > 0.0;
         s.negative += edge.second.sup < 0.0;
      }
      s.maxstoreddegree=std::max(s.maxstoreddegree, static_cast<int>(graph.edges[i].size()));
      s.maxnonzerodegree=std::max(s.maxnonzerodegree, degree);
   }
   return s;
}
static void printstats(const char* label, const Stats& s)
{
   std::cout << label << '\t' << s.active << '\t' << s.stored << '\t' << s.nonzero
      << '\t' << s.certain << '\t' << s.positive << '\t' << s.negative
      << '\t' << s.maxstoreddegree << '\t' << s.maxnonzerodegree << '\t' << s.nonzerofields << '\n';
}

static void replay(Graph& graph, const std::vector<Relation>& relations)
{
   printstats("GRAPH_INITIAL", stats(graph));
   int number=0;
   for( const Relation& relation : relations )
   {
      int selected=graph.indices.at(relation.first);
      int target=relation.second ? graph.indices.at(relation.second) : -1;
      if( !graph.active[selected] || (target >= 0 && !graph.active[target]) )
         throw std::runtime_error("nonactive relation");
      int beforeselected=static_cast<int>(graph.edges[selected].size());
      int beforetarget=target < 0 ? -1 : static_cast<int>(graph.edges[target].size());
      int created=0, exactcancellations=0, potentialcancellations=0;
      graph.active[selected]=false;
      if( target >= 0 )
      {
         graph.fields[target]=add(graph.fields[target],scaled(graph.fields[selected],relation.sign));
         graph.edges[target].erase(selected);
      }
      for( const auto& edge : graph.edges[selected] )
      {
         int k=edge.first;
         graph.edges[k].erase(selected);
         if( k == target ) continue;
         Interval contribution=scaled(edge.second,relation.sign);
         if( target < 0 ) graph.fields[k]=add(graph.fields[k],contribution);
         else
         {
            auto it=graph.edges[target].find(k);
            if( it == graph.edges[target].end() ) ++created;
            Interval value=it == graph.edges[target].end() ? contribution : add(it->second,contribution);
            if( value.inf == 0.0 && value.sup == 0.0 ) ++exactcancellations;
            else if( abslower(value) == 0.0 ) ++potentialcancellations;
            graph.edges[target][k]=value;
            graph.edges[k][target]=value;
         }
      }
      graph.edges[selected].clear();
      Stats after=stats(graph);
      std::cout << "STEP\t" << number++ << '\t' << std::quoted(SCIPvarGetName(relation.first))
         << '\t' << std::quoted(relation.second ? SCIPvarGetName(relation.second) : "FIX")
         << '\t' << relation.sign << '\t' << beforeselected << '\t' << beforetarget
         << '\t' << (target < 0 ? -1 : static_cast<int>(graph.edges[target].size()))
         << '\t' << created << '\t' << exactcancellations << '\t' << potentialcancellations
         << '\t' << after.stored << '\t' << after.nonzero << '\t' << after.maxstoreddegree << '\n';
   }
   printstats("GRAPH_FINAL",stats(graph));
}

static void candidateEndpointRows(SCIP* scip, const std::vector<Relation>& relations)
{
   for( int c=0; c<SCIPgetNConss(scip); ++c )
   {
      SCIP_CONS* cons=SCIPgetConss(scip)[c];
      if( std::strcmp(SCIPconshdlrGetName(SCIPconsGetHdlr(cons)),"linear") != 0
         || SCIPgetLhsLinear(scip,cons) != SCIPgetRhsLinear(scip,cons) ) continue;
      int n=SCIPgetNVarsLinear(scip,cons);
      SCIP_VAR** vars=SCIPgetVarsLinear(scip,cons);
      bool include=false;
      for( const Relation& relation : relations )
      {
         bool first=false,second=false;
         for( int i=0; i<n; ++i ) { first=first || vars[i]==relation.first; second=second || vars[i]==relation.second; }
         include=include || (first && second);
      }
      if( !include ) continue;
      std::cout << "ENDPOINT_CANDIDATE_ROW\t" << std::quoted(SCIPconsGetName(cons)) << '\t'
         << std::setprecision(17) << SCIPgetLhsLinear(scip,cons) << '\t' << SCIPgetRhsLinear(scip,cons)
         << '\t' << n;
      for( int i=0; i<n; ++i ) std::cout << '\t' << std::quoted(SCIPvarGetName(vars[i])) << '\t' << SCIPgetValsLinear(scip,cons)[i];
      std::cout << '\n';
   }
}

int main()
{
   const char* names[]={"chimera_k64maxcut-01","chimera_k64maxcut-02","ising2_5-300_5555",
      "chimera_mis-01","chimera_mis-02","crudeoil_pooling_ct2"};
   try
   {
      for( const char* name : names )
      {
         SCIP* scip=nullptr;
         require(SCIPcreate(&scip)); require(SCIPincludeDefaultPlugins(scip));
         require(SCIPsetIntParam(scip,"display/verblevel",0));
         std::string path=std::string("/home/sgusev/minlp-bench-data/minlplib/nl/")+name+".nl";
         require(SCIPreadProb(scip,path.c_str(),nullptr)); require(SCIPtransformProb(scip));
         std::cout << "MODEL\t" << name << '\t' << SCIPgetNOrigVars(scip) << '\t' << SCIPgetNOrigConss(scip)
            << '\t' << SCIPgetNVars(scip) << '\t' << SCIPgetNConss(scip) << '\t' << static_cast<int>(SCIPgetStage(scip)) << '\n';
         int work=0;
         try
         {
            std::vector<Relation> relations=endpointAliases(scip,work);
            if( !relations.empty() )
            {
               bool polynomial=polynomialModel(scip,work);
               std::cout << "ROUTE\tendpoint\t" << relations.size() << '\t' << work << '\t' << polynomial << '\n';
               for( const Relation& r : relations )
                  std::cout << "RELATION\t" << std::quoted(SCIPvarGetName(r.first)) << '\t'
                     << std::quoted(r.second ? SCIPvarGetName(r.second) : "FIX") << '\t' << r.sign << '\n';
               candidateEndpointRows(scip,relations);
            }
            else
            {
               relations=quadraticDominance(scip,work);
               std::cout << "ROUTE\tdominance\t" << relations.size() << '\t' << work << "\tentry_called\n";
               if( SCIPgetNConss(scip)==1 )
               {
                  Graph graph=initialGraph(scip);
                  replay(graph,relations);
               }
            }
         }
         catch( const Refusal& ) { std::cout << "REFUSAL\t" << work << '\n'; }
         require(SCIPfree(&scip));
         std::cout << "END_MODEL\n" << std::flush;
      }
   }
   catch( const std::exception& error ) { std::cerr << error.what() << '\n'; return 2; }
   return 0;
}
