/*
 * 快速排序（C 版本）：原地分区 + 递归
 * 编译：
 *   gcc -O2 -std=c11 -o quick_sort quick_sort.c
 */
#include <stdio.h>

static void swap(int *a, int *b) { int t = *a; *a = *b; *b = t; }

static int partition(int a[], int left, int right) {
    int pivot = a[right];
    int i = left - 1;
    for (int j = left; j < right; ++j) {
        if (a[j] <= pivot) {
            ++i; swap(&a[i], &a[j]);
        }
    }
    swap(&a[i + 1], &a[right]);
    return i + 1;
}

void quick_sort(int a[], int left, int right) {
    if (left >= right) return;
    int p = partition(a, left, right);
    quick_sort(a, left, p - 1);
    quick_sort(a, p + 1, right);
}

int main(void) {
    int a[] = {10, 7, 8, 9, 1, 5};
    int n = (int)(sizeof(a)/sizeof(a[0]));
    quick_sort(a, 0, n - 1);
    for (int i = 0; i < n; ++i) printf("%d ", a[i]);
    printf("\n");
    return 0;
}


