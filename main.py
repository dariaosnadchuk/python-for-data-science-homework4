import time
import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.exc import OperationalError

# Рядок підключення до MySQL
DATABASE_URL = "mysql+mysqlconnector://titanic_user:titanic_password@localhost:3306/my_database"


def get_titanic_data():
    engine = create_engine(DATABASE_URL)

    max_retries = 10
    retry_delay = 10

    print("Спроба підключення до бази даних...")

    for attempt in range(1, max_retries + 1):
        try:
            # Намагаємося виконати простий запит для перевірки зв'язку
            with engine.connect() as connection:
                print("Успішно підключено до MySQL! Зчитуємо дані...")

                # Завантажуємо дані прямо в Pandas DataFrame
                df = pd.read_sql("SELECT * FROM titanic", connection)
                return df

        except OperationalError as e:
            print(f"[Спроба {attempt}/{max_retries}] База даних ще не готова. Чекаємо {retry_delay} секунд...")
            if attempt < max_retries:
                time.sleep(retry_delay)
            else:
                print("Помилка: Не вдалося підключитися до бази даних після 10 спроб.")
                raise e


if __name__ == "__main__":
    try:
        # Отримуємо DataFrame
        titanic_df = get_titanic_data()

        # Виводимо інформацію про DataFrame (має бути 891 рядок і 12 колонок)
        print("\n" + "=" * 50)
        print(f"Успішно завантажено! Розмір таблиці: {titanic_df.shape[0]} рядків, {titanic_df.shape[1]} колонок.")
        print("=" * 50 + "\n")

        # Показуємо перші 10 рядків
        pd.set_option('display.max_columns', None)  # Щоб показувало всі колонки
        pd.set_option('display.width', 1000)
        print(titanic_df.head(10))

    except Exception as ex:
        print(f"Сталася помилка під час виконання скрипту: {ex}")

# done