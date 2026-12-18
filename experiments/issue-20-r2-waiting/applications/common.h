#pragma once
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <iomanip>
#include <fstream>
#include <sstream>
#include <random>
#include <string>
#include <vector>
#include <array>
using namespace std;
// Uniform on open interval, 52 random bits, positive even when used for inverse sampling.
struct RandomStream {
    mt19937_64 gen;
    explicit RandomStream(uint64_t seed):gen(seed){}
    double u(){return ((gen()>>12)+0.5)*0x1p-52;}
    double exp1(){return -log(u());}
};
