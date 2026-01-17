#include <torch/extension.h>
#include "vector_add.hpp"

// C++ interface wrapper for PyTorch
// This function expects CUDA tensors
void vector_add_wrapper(torch::Tensor a, torch::Tensor b, torch::Tensor c) {
    // Check constraints
    TORCH_CHECK(a.is_cuda(), "A must be a CUDA tensor");
    TORCH_CHECK(b.is_cuda(), "B must be a CUDA tensor");
    TORCH_CHECK(c.is_cuda(), "C must be a CUDA tensor");
    
    TORCH_CHECK(a.is_contiguous(), "A must be contiguous");
    TORCH_CHECK(b.is_contiguous(), "B must be contiguous");
    TORCH_CHECK(c.is_contiguous(), "C must be contiguous");

    int N = a.numel();
    TORCH_CHECK(b.numel() == N, "Size mismatch");
    TORCH_CHECK(c.numel() == N, "Size mismatch");

    // Get raw pointers
    const float* a_ptr = a.data_ptr<float>();
    const float* b_ptr = b.data_ptr<float>();
    float* c_ptr = c.data_ptr<float>();

    // Call the CUDA kernel launcher
    vector_add_cuda(a_ptr, b_ptr, c_ptr, N);
}

PYBIND11_MODULE(my_cuda_ops, m) {
    m.doc() = "PyBind11 bindings for Custom CUDA Operations"; // optional module docstring
    m.def("vector_add", &vector_add_wrapper, "Vector Add (CUDA)");
}
