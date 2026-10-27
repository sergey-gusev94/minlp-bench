#include "scip/presol_finiteenergycover.cpp"
#include <iostream>
#include <random>
int main()
{
   std::mt19937 rng(809271);
   int prefixcases = 0;
   int deltacases = 0;
   for( int sample = 0; sample < 5000; ++sample )
   {
      Model model(NULL);
      model.budget.remaining = 200000;
      model.budget.deadline = std::chrono::steady_clock::now() + std::chrono::seconds(5);
      std::vector<std::vector<PairColumn>> groups(1 + rng() % 4);
      for( auto& group : groups )
         for( int j = 0, size = 2 + rng() % 30; j < size; ++j )
            group.push_back({j,2*j,2*j+1,Fraction(1+rng()%20,1+rng()%4),
               Fraction(int(rng()%41)-20,1+rng()%4),Fraction(int(rng()%41)-20,1+rng()%4)});
      Fraction budget(rng()%40,1+rng()%4);
      Fraction base(int(rng()%41)-20,1+rng()%4);
      Fraction expected = base;
      for( const auto& group : groups )
         for( std::size_t i = 0; i < group.size(); ++i )
            for( std::size_t j = 0; j < group.size(); ++j )
               if( i != j && group[i].energy + group[j].energy <= budget )
               {
                  Fraction value = base + group[i].positive + group[j].negative;
                  if( value < expected ) expected = value;
               }
      if( implicitMinimum(model,groups,budget,base).first != expected ) return 1;
      ++prefixcases;
   }
   for( int sample = 0; sample < 5000; ++sample )
   {
      Budget budget;
      budget.deadline = std::chrono::steady_clock::now() + std::chrono::seconds(5);
      Polynomial objective;
      std::vector<Fraction> center(12);
      for( int i = 0; i < 12; ++i )
      {
         center[i] = Fraction(int(rng()%11)-5,1+rng()%4);
         insert(objective,Term(-1,i),Fraction(int(rng()%21)-10,1+rng()%4));
         for( int j = i; j < 12; ++j )
            insert(objective,Term(i,j),Fraction(int(rng()%21)-10,1+rng()%4));
      }
      Move move;
      std::vector<int> positions;
      for( int i = 0; i < 12; ++i ) positions.push_back(i);
      std::shuffle(positions.begin(),positions.end(),rng);
      for( int i = 0; i < 4; ++i ) move.emplace_back(positions[i],int(rng()%7)-3);
      Fraction base = evaluate(objective,center,budget);
      auto grad = gradient(objective,center,budget);
      Fraction actual = changedObjective(objective,grad,base,move,budget);
      Fraction expected = evaluate(objective,moved(center,move,budget),budget);
      if( actual != expected ) return 2;
      ++deltacases;
   }
   std::cout << prefixcases << " exact rational prefix cases and " << deltacases << " full-polynomial delta cases passed\n";
}
