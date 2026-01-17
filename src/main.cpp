#include <iostream>
#include <vector>
#include "vector_add.hpp"

int main() {
    const int N = 1000;
    std::vector<float> A(N, 1.0f);
    std::vector<float> B(N, 2.0f);
    std::vector<float> C(N);

    vector_add(A.data(), B.data(), C.data(), N);

    // Verify
    for (int i = 0; i < N; ++i) {
        if (C[i] != 3.0f) {
            std::cerr << "Error at index " << i << ": " << C[i] << " != 3.0" << std::endl;
            return 1;
        }
    }

    std::cout << "Success! Vector addition correct." << std::endl;
    return 0;
}
