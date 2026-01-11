import threading
import math
import timeit


def integrate_threaded(f, a, b, n_iter=1000, n_threads=4):
    total = 0.0
    lock = threading.Lock()
    dx = (b - a) / n_iter
    iterations_per_thread = n_iter // n_threads

    def integrate_range(start_index, end_index):
        nonlocal total
        partial_sum = 0.0
        for i in range(start_index, end_index):
            x = a + i * dx
            partial_sum += f(x) * dx
        with lock:
            total += partial_sum

    threads = []
    for t in range(n_threads):
        start = t * iterations_per_thread
        end = n_iter if t == n_threads - 1 else (t + 1) * iterations_per_thread
        thread = threading.Thread(target=integrate_range, args=(start, end))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    return total


# Для сравнения — последовательная версия:
def integrate_sync(f, a, b, n_iter=1000):
    total = 0.0
    dx = (b - a) / n_iter
    for i in range(n_iter):
        x = a + i * dx
        total += f(x) * dx
    return total


# Тестирование
if __name__ == "__main__":
    f = math.sin
    a, b = 0, math.pi / 2

    for n in [10**4, 10**5, 10**6]:
        # Последовательная версия
        time_sync = timeit.timeit(
            lambda: integrate_sync(f, a, b, n_iter=n),
            number=5
        )

        # Многопоточная версия (4 потока)
        time_threaded = timeit.timeit(
            lambda: integrate_threaded(f, a, b, n_iter=n, n_threads=4),
            number=5
        )

        print('-'*128)
        print(f'Кол-во итераций: {n}')
        print(f"Последовательное вычисление: {time_sync:.4f} сек")
        print(f"Многопоточное вычисление (4 потока): {time_threaded:.4f} сек")
        print(f"Ускорение: {time_sync / time_threaded:.2f}x")
