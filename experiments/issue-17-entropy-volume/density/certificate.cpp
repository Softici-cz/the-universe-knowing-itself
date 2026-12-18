// Validate a proposed radius-12 rule on every binary window of length 28.
// The proposal has 42 fractional bits. All subsequent fixed-point values
// have 60 fractional bits. Values and gradient squares are summed exactly.
// See Research Note 27, "How to audit the arithmetic".
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <string>
#include <vector>

#ifdef NDEBUG
#error Enable assertions to run the certificate
#endif

using I = int64_t;
using Wide = __int128;
constexpr I U = I(1) << 60;
constexpr I component_error = 200000;
constexpr int h = 12;
constexpr int D = 1 << (2*h);
constexpr int m = 2*h + 4;
#include "coeffs.h"

constexpr I mul(I a, I b) { return (Wide(a) * b) >> 60; }
constexpr I divide(I a, I b) { return (Wide(a) * U) / b; }

constexpr I twice_atanh(I x) {
    I u = mul(x, x), t = 0;
    for (int k = 47; k > 0; k -= 2) t = U/k + mul(t, u);
    return 2*mul(x, t);
}

struct Evaluation { I volume, log_sine; };

Evaluation evaluate(I t) {
    I sign = 1;
    if (t > PI/2) {
        t = PI - t;
        sign = -1;
    }
    assert(t > U*2/5 && t <= U/5*8);
    constexpr I log_two = twice_atanh(U/3);
    const I log_2t = log_two + twice_atanh(divide(t-U, t+U));
    const I y = mul(t/2, t/2);
    I c = 0, b = 0;
    for (int j = 32; j >= 1; --j) {
        c = mul(y, c + C[j]);
        b = mul(y, b + B[j]);
    }
    return {sign*mul(t, U-log_2t+b), log_2t-c};
}

struct Layer { I volume, left, center, right; };

bool inside(I x, int lo, int hi) {
    return Wide(x)*1000 > Wide(lo)*U && Wide(x)*1000 < Wide(hi)*U;
}

Layer layer(I a, I b, I c, bool extra) {
    I x = extra ? a+c : a+b-c;
    I y = 2*b-x;
    I z = PI-2*b;
    // The true z is in [z, z+1] in scaled units.
    if (extra) {
        assert(inside(x,1460,1940) && inside(y,480,870));
        assert(inside(z,710,820) && inside(z+1,710,820));
    } else {
        assert(inside(x,640,1250) && inside(y,640,1250));
        assert(inside(z,890,1850) && inside(z+1,890,1850));
    }
    auto [vx, X] = evaluate(x);
    auto [vy, Y] = evaluate(y);
    auto [vz, Z] = evaluate(2*b);
    return {vx+vy-vz, Y-X, extra ? 2*(Z-Y) : 2*Z-X-Y, extra ? Y-X : X-Y};
}

std::string decimal(Wide v) {
    assert(v >= 0);
    std::string s;
    do {
        s += '0' + int(v%10);
        v /= 10;
    } while (v);
    std::reverse(s.begin(), s.end());
    return s;
}

// Least significant bit first. For an extra layer the center bit is known.
int code(int t) {
    constexpr int mask = (1<<h)-1;
    return (t & mask) + (((t>>(h+1)) & mask)<<h);
}
bool extra(int t) { return t & (1<<h); }

int main() {
    std::vector<I> w(2*D);
    for (auto &x : w) {
        long long t;
        assert(std::scanf("%lld", &t)==1 && t>0 && t<(1LL<<43));
        x = t<<18;
        assert(2*x < PI);
    }
    char junk;
    assert(std::scanf(" %c", &junk) == EOF);

    std::vector<Layer> H(4*D), N(D);
    #pragma omp parallel for
    for (int i=0; i<D; ++i) {
        const int u = (i & ((1<<h)-1)) + (1<<h) + ((i>>h)<<(h+1));
        assert(code(u)==i && extra(u));
        N[i] = layer(w[u%D], w[D+i], w[u>>1], true);
    }
    #pragma omp parallel for
    for (int i=0; i<4*D; ++i) {
        I left = extra(i) ? w[D+code(i)] : w[i%D];
        I right = extra(i>>1) ? w[D+code(i>>1)] : w[i>>2];
        H[i] = layer(left, w[(i>>1)%D], right, false);
    }

    Wide volume[m+1] = {}, energy[m+1] = {};
    int count[m+1] = {}, layers[m+1] = {};
    I maxg = 0;
    auto square = [&](I x) {
        I upper = std::abs(x)+component_error;
        assert(Wide(upper)*10000 < U);
        maxg = std::max(maxg, upper);
        return Wide(upper)*upper;
    };
    for (int t=0; t<(1<<m); ++t) {
        const Layer &a = H[t%(4*D)], &b = H[(t>>1)%(4*D)], &c = H[t>>2];
        const Layer &l = extra(t>>1) ? N[code(t>>1)] : a;
        const Layer &r = extra(t>>2) ? N[code(t>>2)] : c;
        int j = __builtin_popcount(t);
        ++count[j];
        ++layers[j];
        volume[j] += b.volume;
        energy[j] += square(l.right + b.center + r.left);
        if (extra(t>>2)) {
            ++layers[j];
            volume[j] += r.volume;
            energy[j] += square(b.right + r.center + c.left);
        }
    }
    std::fprintf(stderr,"residual numerator %lld / 2^60\n",(long long)maxg);
    for (int j=0; j<=m; ++j) {
        std::printf("%d %d %d %s %s\n", j, count[j], layers[j],
                    decimal(volume[j]).c_str(), decimal(energy[j]).c_str());
    }
}
