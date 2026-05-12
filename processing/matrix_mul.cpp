#include <iostream>
#include <vector>
#include <chrono>

int main() {
    int size = 1000;
    std::vector<std::vector<double>> A(size, std::vector<double>(size, 1.0));
    std::vector<std::vector<double>> B(size, std::vector<double>(size, 1.0));
    std::vector<std::vector<double>> C(size, std::vector<double>(size, 0.0));

    auto start = std::chrono::high_resolution_clock::now();

    for (int i = 0; i < size; ++i) {
        for (int j = 0; j < size; ++j) {
            for (int k = 0; k < size; ++k) {
                C[i][j] += A[i][k] * B[k][j];
            }
        }
    }

    auto end = std::chrono::high_resolution_clock::now();
    std::chrono::duration<double> diff = end - start;
    std::cout << "C++ Triple Loop Time: " << diff.count() << " seconds" << std::endl;
    return 0;
}
