# Игры разума (Brain Games)

[![hexlet-check](https://github.com/NariChiiga/devops-engineer-from-scratch-project-49/actions/workflows/hexlet-check.yml/badge.svg)](https://github.com/NariChiiga/devops-engineer-from-scratch-project-49/actions)

Набор из пяти консольных мини-игр для тренировки устного счёта и логики. В каждой игре задаются вопросы, на которые нужно дать три правильных ответа подряд — одна ошибка завершает игру и предлагает начать заново.

## Список игр

- brain-even — определить, является ли число чётным ("yes" / "no").
- brain-calc — вычислить результат арифметического выражения ("+", "-", "*").
- brain-gcd — найти наибольший общий делитель двух чисел.
- brain-progression — определить пропущенное число в арифметической прогрессии.
- brain-prime — определить, является ли число простым ("yes" / "no").

## Минимальные требования

- Python 3.10 или выше
- uv
- make

## Установка

1. Клонируйте репозиторий и перейдите в директорию проекта:

git clone https://github.com/NariChiiga/devops-engineer-from-scratch-project-49.git
cd devops-engineer-from-scratch-project-49

2. Установите зависимости:

make install

3. Соберите пакет и установите его в систему:

make build
make package-install

## Использование

После установки в систему запускайте любую команду напрямую из терминала (или добавьте "uv run" перед командой для запуска из виртуального окружения проекта):

brain-games — приветствие
brain-even — проверка на чётность
brain-calc — калькулятор
brain-gcd — наибольший общий делитель
brain-progression — арифметическая прогрессия
brain-prime — проверка числа на простоту

## Демонстрация

## Игра "Проверка на чётность" (brain-even)
[![asciicast](https://asciinema.org/a/afzXqsQ1zfFDEbHo.svg)](https://asciinema.org/a/afzXqsQ1zfFDEbHo)

## Игра "Калькулятор"
[![asciicast](https://asciinema.org/a/vyZB2V4WwUjDpZSA.svg)](https://asciinema.org/a/vyZB2V4WwUjDpZSA)

## Игра "НОД"
[![asciicast](https://asciinema.org/a/scUzj4Z6OvpZ7MKm.svg)](https://asciinema.org/a/scUzj4Z6OvpZ7MKm)

## Игра "Прогрессия"
[![asciicast](https://asciinema.org/a/zKnTZ1Aad96lx9Ww.svg)](https://asciinema.org/a/zKnTZ1Aad96lx9Ww)

## Игра "Простые числа"
[![asciicast](https://asciinema.org/a/fa9o2ETI7hVQomQs.svg)](https://asciinema.org/a/fa9o2ETI7hVQomQs)