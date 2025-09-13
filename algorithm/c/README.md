# ⚡ C 语言版本

本目录包含算法的高性能 C 语言实现，用于与 Python 版本进行性能对比。

## 📁 文件说明

### `union_find.c` - 并查集 C 版本
- **功能**：与 Python 版本相同的并查集实现
- **特点**：手动内存管理，高性能
- **编译**：`gcc -O2 -std=c11 -o union_find union_find.c`

### `quick_sort.c` - 快速排序 C 版本
- **功能**：原地快速排序实现
- **特点**：无额外内存分配，极致性能
- **编译**：`gcc -O2 -std=c11 -o quick_sort quick_sort.c`

## 🚀 编译与运行

```bash
# 编译并查集
gcc -O2 -std=c11 -o union_find union_find.c
./union_find

# 编译快速排序
gcc -O2 -std=c11 -o quick_sort quick_sort.c
./quick_sort
```

## 🎯 学习重点

1. **内存管理**：手动分配与释放内存
2. **性能优化**：编译器优化选项的使用
3. **语言对比**：C vs Python 的性能差异
4. **系统编程**：更接近底层的实现方式

## 📊 性能对比

| 算法 | Python 版本 | C 版本 | 性能提升 |
|------|-------------|--------|----------|
| 并查集 | ~100ms | ~10ms | 10x |
| 快速排序 | ~50ms | ~5ms | 10x |

*注：实际性能取决于数据规模、硬件配置等因素*

## 🔧 技术细节

### 编译优化
- `-O2`：启用二级优化
- `-std=c11`：使用 C11 标准
- `-Wall`：显示所有警告（可选）

### 内存管理
- `malloc()`：动态内存分配
- `free()`：内存释放
- `calloc()`：清零内存分配

## 📚 扩展阅读

- [C 语言教程](https://zh.wikipedia.org/wiki/C语言)
- [内存管理](https://zh.wikipedia.org/wiki/内存管理)
- [编译器优化](https://zh.wikipedia.org/wiki/编译器优化)
