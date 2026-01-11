import threading
import time


def main():
    event = threading.Event()
    stop_flag = False

    # Поток, устанавливающий событие
    def thread_setter():
        nonlocal stop_flag
        print("Поток 1 (Setter): запущен")

        count = 0
        while not stop_flag:
            time.sleep(1)  # Ждем 1 секунду
            event.set()    # Устанавливаем событие
            count += 1
            print(f"Поток 1: событие установлено (раз #{count})")

        print("Поток 1: завершен")

    # Поток, ожидающий события
    def thread_waiter():
        nonlocal stop_flag
        print("Поток 2 (Waiter): запущен")

        while not stop_flag:
            event.wait()  # Ждем события (блокирующий вызов)
            print("Поток 2: Event occurred")
            event.clear()  # Сбрасываем событие

        print("Поток 2: завершен")

    # 3. Поток, проверяющий событие
    def thread_monitor():
        nonlocal stop_flag
        print("Поток 3 (Monitor): запущен")

        check_count = 0
        while not stop_flag:
            time.sleep(1)  # Ждем 1 секунду
            check_count += 1

            if event.is_set():
                print("Поток 3: событие произошло!")
                break
            else:
                print(f"Поток 3: Event did not occur .Проверка #{check_count}")

        print("Поток 3: завершен")

    # Запускаем потоки
    t1 = threading.Thread(target=thread_setter)
    t2 = threading.Thread(target=thread_waiter)
    t3 = threading.Thread(target=thread_monitor)

    t1.start()
    t2.start()
    t3.start()

    time.sleep(5)

    # Останавливаем потоки
    print("\nОстанавливаем все потоки")
    stop_flag = True
    event.set()

    t1.join(timeout=1)
    t2.join(timeout=1)
    t3.join(timeout=1)

    print("\nВсе потоки завершены")


if __name__ == "__main__":
    main()
