cmake_minimum_required(VERSION 3.18)

set(CMAKE_CUDA_COMPILER /usr/local/cuda/bin/nvcc)

project(cuda_project LANGUAGES CXX CUDA)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CUDA_STANDARD 17)
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)

set(TORCH_CUDA_ARCH_LIST "12.0") 

set(Python3_EXECUTABLE "/home/lea/miniconda3/envs/torch_blackwell/bin/python3")
find_package(Python3 COMPONENTS Interpreter Development REQUIRED)

# Set Torch search path
list(APPEND CMAKE_PREFIX_PATH "/home/lea/miniconda3/envs/torch_blackwell/lib/python3.11/site-packages/torch/share/cmake")
find_package(Torch REQUIRED)

include_directories(include)

# --- 1. Core CUDA Library ---
add_library(cuda_lib SHARED src/vector_add.cu)
set_target_properties(cuda_lib PROPERTIES CUDA_SEPARABLE_COMPILATION ON)
set_target_properties(cuda_lib PROPERTIES POSITION_INDEPENDENT_CODE ON)

# --- 2. C++ Standalone App ---
if(EXISTS "${CMAKE_SOURCE_DIR}/src/main.cpp")
    add_executable(main src/main.cpp)
    target_link_libraries(main PRIVATE cuda_lib)
endif()

# --- 3. Python Extension (PyBind11) ---
if(EXISTS "${CMAKE_SOURCE_DIR}/src/binding.cpp")
    # Compile sources directly into the extension to avoid "named symbol not found" (symbol visibility)
    add_library(my_cuda_ops SHARED src/binding.cpp src/vector_add.cu)
    # Link against Torch, manual torch_python, and Python
    target_link_libraries(my_cuda_ops PRIVATE ${TORCH_LIBRARIES} "/home/lea/miniconda3/envs/torch_blackwell/lib/python3.11/site-packages/torch/lib/libtorch_python.so" Python3::Python)
    set_target_properties(my_cuda_ops PROPERTIES PREFIX "")
    set_target_properties(my_cuda_ops PROPERTIES SUFFIX ".so")
endif()

# --- 4. Testing ---
enable_testing()

foreach(test_src tests/test_vector_add.cpp)
    get_filename_component(test_name ${test_src} NAME_WE)
    add_executable(${test_name} ${test_src})
    target_link_libraries(${test_name} PRIVATE cuda_lib)
    add_test(NAME ${test_name} COMMAND ${test_name})
endforeach()
