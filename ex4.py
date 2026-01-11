import asyncio
import datetime


async def display_time():
    """
    Простая асинхронная функция, которая в бесконечном цикле
    отображает текущее время с интервалом 1 секунда.
    """
    print("Асинхронная функция запущена")
    print("-" * 50)

    while True:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        print(f"Текущее время: {current_time}")

        # Ждем 1 секунду асинхронно
        await asyncio.sleep(1)


async def main():
    await display_time()

if __name__ == "__main__":
    asyncio.run(main())
