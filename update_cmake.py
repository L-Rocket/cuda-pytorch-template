import os
import sys
import torch

def generate_cmake():
    src_files = [os.path.join('src', f) for f in os.listdir('src') if f.endswith(('.cpp', '.cu'))]
    test_files = [os.path.join('tests', f) for f in os.listdir('tests') if f.endswith('.cpp')]
    
    src_files = [f.replace('\\', '/') for f in src_files]
    test_files = [f.replace('\\', '/') for f in test_files]

    # Separate sources
    impl_files = [f for f in src_files if 'main.cpp' not in f and 'binding.cpp' not in f]
    main_file = "src/main.cpp" if os.path.exists("src/main.cpp") else ""
    binding_file = "src/binding.cpp" if os.path.exists("src/binding.cpp") else ""
    
    python_exe = sys.executable.replace('\\', '/')
    torch_prefix = torch.utils.cmake_prefix_path.replace('\\', '/')
    
    # Locate libtorch_python.so manually to be absolutely sure
    torch_root = torch.__path__[0].replace('\\', '/')
    torch_python_lib = f"{torch_root}/lib/libtorch_python.so"

    cmake_content = f"""cmake_minimum_required(VERSION 3.18)

set(CMAKE_CUDA_COMPILER /usr/local/cuda/bin/nvcc)

project(cuda_project LANGUAGES CXX CUDA)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CUDA_STANDARD 17)
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)

set(TORCH_CUDA_ARCH_LIST "12.0") 

set(Python3_EXECUTABLE "{python_exe}")
find_package(Python3 COMPONENTS Interpreter Development REQUIRED)

# Set Torch search path
list(APPEND CMAKE_PREFIX_PATH "{torch_prefix}")
find_package(Torch REQUIRED)

include_directories(include)

# --- 1. Core CUDA Library ---
add_library(cuda_lib SHARED {" ".join(impl_files)})
set_target_properties(cuda_lib PROPERTIES CUDA_SEPARABLE_COMPILATION ON)
set_target_properties(cuda_lib PROPERTIES POSITION_INDEPENDENT_CODE ON)

# --- 2. C++ Standalone App ---
if(EXISTS "${{CMAKE_SOURCE_DIR}}/{main_file}")
    add_executable(main {main_file})
    target_link_libraries(main PRIVATE cuda_lib)
endif()

# --- 3. Python Extension (PyBind11) ---
if(EXISTS "${{CMAKE_SOURCE_DIR}}/{binding_file}")
    # Compile sources directly into the extension to avoid "named symbol not found" (symbol visibility)
    add_library(my_cuda_ops SHARED {binding_file} {" ".join(impl_files)})
    # Link against Torch, manual torch_python, and Python
    target_link_libraries(my_cuda_ops PRIVATE ${{TORCH_LIBRARIES}} "{torch_python_lib}" Python3::Python)
    set_target_properties(my_cuda_ops PROPERTIES PREFIX "")
    set_target_properties(my_cuda_ops PROPERTIES SUFFIX ".so")
endif()

# --- 4. Testing ---
enable_testing()

foreach(test_src {" ".join(test_files)})
    get_filename_component(test_name ${{test_src}} NAME_WE)
    add_executable(${{test_name}} ${{test_src}})
    target_link_libraries(${{test_name}} PRIVATE cuda_lib)
    add_test(NAME ${{test_name}} COMMAND ${{test_name}})
endforeach()
"""
    
    with open('CMakeLists.txt', 'w') as f:
        f.write(cmake_content)
    print("CMakeLists.txt has been updated.")

if __name__ == "__main__":
    generate_cmake()