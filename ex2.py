import threading


def print_thread_name():
    thread_name = threading.current_thread().name
    thread_id = threading.get_ident()

    print(f"Привет, поток! Имя: '{thread_name}', ID: {thread_id}")


def main():
    print("Создание и запуск потоков\n")

    threads = []
    num_threads = 4

    for i in range(num_threads):
        # Создаем поток с именем
        thread = threading.Thread(
            target=print_thread_name,
            name=f"Thread-{i+1}"  # Задаем явное имя потоку
        )
        threads.append(thread)

    print("Запуск потоков")
    for thread in threads:
        thread.start()

    print("\nЗавершение всех потоков")
    for thread in threads:
        thread.join()

    print("\nВсе потоки завершили работу")


if __name__ == "__main__":
    main()
