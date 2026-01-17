import torch
import sys
import os

# Add build directory to Python path to find the compiled .so
# Assuming we run this from project root or tests/
build_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../build'))
sys.path.append(build_path)

try:
    import my_cuda_ops
except ImportError as e:
    print(f"Error: Could not import 'my_cuda_ops'. Exception: {e}")
    sys.exit(1)

def test_vector_add():
    print("Testing vector_add...")
    N = 1000
    
    # Ensure inputs are on CUDA
    if not torch.cuda.is_available():
        print("Skipping test: CUDA not available")
        return

    a = torch.randn(N, device='cuda', dtype=torch.float32)
    b = torch.randn(N, device='cuda', dtype=torch.float32)
    c = torch.empty(N, device='cuda', dtype=torch.float32)

    # Call custom op
    my_cuda_ops.vector_add(a, b, c)

    # Verify
    expected = a + b
    
    # Check correctness
    if torch.allclose(c, expected):
        print("Success! Custom op matches torch.add")
    else:
        print("Failure! Mismatch found.")
        print("Max diff:", (c - expected).abs().max().item())

if __name__ == "__main__":
    test_vector_add()
