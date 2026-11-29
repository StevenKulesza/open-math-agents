// Compile with c++ -O3 -std=c++20. Arguments are the first and last rotation order.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>

using Mask = std::uint64_t;

struct Search {
    int m;
    Mask all;
    Mask rotation = 0;
    std::vector<Mask> same, compatible;
    std::mt19937 rng{128};
    long long rotation_sets = 0, checked = 0;

    Mask shift(Mask x, int s) const {
        return s == 0 ? x : ((x << s) | (x >> (m-s))) & all;
    }
    bool sparse(Mask reflections) {
        // Layout: two cyclic layers of m vertices. Reflecting generators connect
        // upper x to lower x+b, for b in reflections. Rotations act within layers.
        Mask reversed = 0;
        for (int b=0; b<m; ++b)
            if ((reflections >> b)&1) reversed |= Mask(1) << ((m-b)%m);
        std::array<Mask,64> adj{};
        for (int x=0; x<m; ++x) {
            adj[x] = same[x] | (shift(reflections,x)<<m);
            adj[m+x] = (same[x]<<m) | shift(reversed,x);
        }
        std::vector<int> order(2*m);
        std::iota(order.begin(),order.end(),0);
        for (int trial=0; trial<80; ++trial) {
            if (trial) std::shuffle(order.begin(),order.end(),rng);
            Mask half=0;
            for (int i=0; i<m; ++i) half |= Mask(1)<<order[i];
            while (true) {
                int sum=0;
                std::array<int,64> degree{};
                for (int x=0; x<2*m; ++x) {
                    degree[x]=std::popcount(half & adj[x]);
                    if ((half>>x)&1) sum+=degree[x];
                }
                if (std::popcount(half)==m && 25*sum<=4*m*m) return true;
                int best=0;
                Mask swap=0;
                for (int x: order) if ((half>>x)&1)
                    for (int y: order) if (!((half>>y)&1)) {
                        int delta=degree[y]-degree[x]-int((adj[x]>>y)&1);
                        if (delta<best) {
                            best=delta;
                            swap=(Mask(1)<<x)|(Mask(1)<<y);
                        }
                    }
                if (!swap) break;
                half ^= swap;
            }
        }
        return false;
    }

    void maximal_reflections(Mask chosen, Mask possible, Mask excluded) {
        // Maximal cliques in the complement of the rotation graph. Fixing 0
        // in the clique loses nothing: translating the lower layer sends b to 0.
        if (!possible) {
            if (excluded) return;
            // Keep just the least bit representation among its cyclic translations.
            for (int s=1; s<m; ++s) if (shift(chosen,s)<chosen) return;
            ++checked;
            if (!sparse(chosen)) {
                std::cerr<<"unresolved "<<m<<" "<<rotation<<" "<<chosen<<std::endl;
                std::exit(1);
            }
            return;
        }
        const int pivot=std::countr_zero(possible|excluded);
        Mask branches=possible & ~compatible[pivot];
        while (branches) {
            Mask bit=branches & -branches;
            int v=std::countr_zero(bit);
            maximal_reflections(chosen|bit, possible & compatible[v], excluded & compatible[v]);
            possible ^= bit;
            excluded |= bit;
            branches ^= bit;
        }
    }
    void rotations(int distance, Mask current) {
        if (distance<=m/2) {
            rotations(distance+1,current);
            Mask next=current | (Mask(1)<<distance) | (Mask(1)<<(m-distance));
            for (Mask s=next; s; s&=s-1)
                if (shift(next,std::countr_zero(s)) & next) return;
            rotations(distance+1,next);
            return;
        }
        ++rotation_sets;
        // A whole cyclic layer already spans m*degree/2 edges.
        if (25*std::popcount(current)<=4*m) return;
        rotation=current;
        for (int x=0; x<m; ++x) {
            same[x]=shift(rotation,x);
            compatible[x]=all & ~(same[x] | (Mask(1)<<x));
        }
        maximal_reflections(1,compatible[0],0);
    }
    explicit Search(int n):m(n),all((Mask(1)<<n)-1),same(n),compatible(n) {}
};
int main(int argc, char** argv) {
    int first=argc>1?std::atoi(argv[1]):17, last=argc>2?std::atoi(argv[2]):32;
    if (first<3 || last>32 || first>last) return 2;
    for (int m=first; m<=last; ++m) {
        Search run(m);
        run.rotations(1,0);
        std::cout<<m<<" "<<run.rotation_sets<<" "<<run.checked<<std::endl;
    }
}
