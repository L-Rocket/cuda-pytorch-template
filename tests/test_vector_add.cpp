#include <cassert>
#include <vector>
#include <iostream>
#include "vector_add.hpp"

void test_vector_add() {
    const int N = 100;
    std::vector<float> A(N, 10.0f);
    std::vector<float> B(N, 20.0f);
    std::vector<float> C(N);

    vector_add(A.data(), B.data(), C.data(), N);

    for (int i = 0; i < N; ++i) {
        assert(C[i] == 30.0f);
    }
    std::cout << "Test passed!" << std::endl;
}

int main() {
    test_vector_add();
    return 0;
}
