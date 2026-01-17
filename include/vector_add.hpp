#pragma once

// High-level API (Host pointers)
void vector_add(const float* A, const float* B, float* C, int N);

// Low-level API (Device pointers)
void vector_add_cuda(const float* d_A, const float* d_B, float* d_C, int N);