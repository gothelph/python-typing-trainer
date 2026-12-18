"""Измерить скорость и точность набора короткой фразы."""

from difflib import SequenceMatcher
import random
import time

PHRASES = (
    "Поезд медленно тронулся и скрылся за поворотом.",
    "В саду пахнет яблоками, а на крыше стучит дождь.",
    "На полке лежали блокнот, карандаш и старая карта.",
    "Утром мы взяли чай и пошли гулять вдоль реки.",
)


def main() -> None:
    phrase = random.choice(PHRASES)
    print("Перепечатайте фразу и нажмите Enter.\n")
    print(phrase)
    start = time.perf_counter()
    typed = input("\nВаш текст: ")
    elapsed = max(time.perf_counter() - start, 0.001)
    speed = len(typed) / 5 * 60 / elapsed
    accuracy = SequenceMatcher(None, phrase, typed, autojunk=False).ratio() * 100
    print(f"\nВремя: {elapsed:.1f} с")
    print(f"Скорость: {speed:.1f} слов/мин")
    print(f"Точность: {accuracy:.1f}%")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nТренировка завершена.")
