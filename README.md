# 🚀 Custom CUDA Operators for PyTorch (Blackwell Optimized)

本项目是一个高性能 CUDA 算子开发模板，支持 C++/CUDA 混合编译，并通过 PyBind11 将算子直接暴露给 PyTorch 使用。项目已针对 NVIDIA Blackwell 架构（如 RTX 5070）进行了深度配置和优化。

## 📂 目录结构说明

- **src/**: 
  - `vector_add.cu`: CUDA 核函数实现及 Launch 逻辑。
  - `binding.cpp`: PyBind11 绑定代码，定义 Python 接口。
  - `main.cpp`: 独立于 Python 的 C++ 测试程序。
- **include/**: 存放头文件，定义 C++/CUDA 接口。
- **tests/**:
  - `test_op.py`: PyTorch 精度验证脚本（使用 `torch.allclose`）。
  - `test_vector_add.cpp`: C++ 原生单元测试。
- **build/**: 编译产物目录，包含 `.so` 扩展和二进制文件。
- **update_cmake.py**: **核心脚本**。自动扫描目录并同步生成 `CMakeLists.txt`，同时解决环境路径和编译器冲突。

## 🛠️ 环境要求

- **Python**: 已激活 `torch_blackwell` Conda 环境。
- **CUDA Toolkit**: 建议 12.4+（本项目锁定 `/usr/local/cuda/bin/nvcc`）。
- **GPU**: Blackwell 架构（默认配置为 `sm_120`）。

## ⚡ 快速开始

### 1. 同步配置
每当你新增 `.cpp` 或 `.cu` 文件时，请先运行此脚本：
```bash
python3 update_cmake.py
```

### 2. 编译项目
```bash
mkdir -p build && cd build
cmake ..
cmake --build . -j$(nproc)
```

### 3. 运行测试

#### Python 接口验证 (推荐)
```bash
# 在项目根目录下运行
python3 tests/test_op.py
```

#### C++ 独立程序验证
```bash
./build/main
```

## 🔧 VS Code 开发优化

项目已预设以下配置，以解决常见的编辑器报错：
- **代码补全**: Clangd 已配置过滤 NVCC 特有参数，消除 `Unknown argument` 报错。
- **类型提示**: 编译后会自动关联 `build/` 路径，并使用 `.pyi` 文件为 Python 扩展提供精确的类型检查。
- **调试**: 支持使用 `cuda-gdb` 对 C++ 侧代码进行断点调试。

## 📝 维护指南

- **添加新算子**: 
  1. 在 `src/` 下创建新的 `.cu` 文件。
  2. 在 `include/` 下声明接口。
  3. 在 `src/binding.cpp` 中添加 `m.def(...)` 绑定。
  4. 重新运行 `python3 update_cmake.py` 并编译。