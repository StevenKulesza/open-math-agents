// Enumerate every center-plus-polar-line deletion in ER_13, and check a Ramsey witness.
#include <array>
#include <bit>
#include <iostream>
#include <stdexcept>
#include <vector>
#include <algorithm>
using Point = std::array<int,3>;
int dot(Point x, Point y) {
    return (x[0]*y[0]+x[1]*y[1]+x[2]*y[2])%13;
}
int main() {
    std::vector<Point> points{{0,0,1}};
    for (int y=0;y<13;++y) points.push_back({0,1,y});
    for (int x=0;x<13;++x) for (int y=0;y<13;++y) points.push_back({1,x,y});
    const int n=points.size();
    std::vector<std::vector<int>> adj(n,std::vector<int>(n));
    std::vector<int> degree(n);
    for (int i=0;i<n;++i) for (int j=0;j<n;++j) {
        adj[i][j]=(i!=j && dot(points[i],points[j])==0);
        degree[i]+=adj[i][j];
    }
    std::array<bool,17> feasible{};
    for (int c=0;c<n;++c) {
        std::vector<int> line;
        for (int v=0;v<n;++v) if (adj[c][v]) line.push_back(v);
        std::vector<unsigned> neighbor_bits(n), point_bit(n);
        for (unsigned i=0;i<line.size();++i) {
            int u=line[i];point_bit[u]=1u<<i;
            for (int v=0;v<n;++v) if (adj[v][u]) neighbor_bits[v]|=1u<<i;
        }
        for (unsigned T=0;T<(1u<<line.size());++T) {
            unsigned number=1+std::popcount(T);
            if (feasible[number]) continue;
            bool ok=true;
            for (int v=0;v<n && ok;++v) if (v!=c && !(T&point_bit[v]))
                ok=degree[v]-adj[v][c]-std::popcount(T&neighbor_bits[v])>=13;
            if (ok) feasible[number]=true;
        }
    }
    std::cout<<"Feasible deletion sizes in the pencil family:";
    for (unsigned i=1;i<feasible.size();++i) if (feasible[i]) std::cout<<" "<<i;
    std::cout<<"\n";
    std::vector<int> deleted{13,26,28,29,33,37,38,41,45,61,62,70,81,93,98,112,114,121,134,138,145,158,168,170};
    std::vector<int> alive;
    for (int i=0;i<n;++i) if (!std::binary_search(deleted.begin(),deleted.end(),i)) alive.push_back(i);
    int delta=n, max_common=0;
    for (int v:alive) {
        int d=0;
        for (int w:alive) d+=adj[v][w];
        delta=std::min(delta,d);
        for (int w:alive) if (v<w) {
            int common=0;
            for (int u:alive) common+=adj[v][u]*adj[w][u];
            max_common=std::max(max_common,common);
        }
    }
    if (alive.size()!=159 || delta<12 || max_common>1) throw std::runtime_error("witness failed");
    std::cout<<alive.size()<<" vertices, minimum degree "<<delta<<", maximum codegree "<<max_common<<"\n";
}
