import random

from conveyor_schedule import ConveyorSchedule
from errors import ScheduleError
from staged_task import StagedTask


class ImpossibleConditionError(ScheduleError):
    """Выбрасывается, если условия с нужным числом простоев невозможны."""


class ConveyorTaskGenerator:
    """Генератор условий конвейерной задачи для алгоритма Джонсона."""

    def __init__(self, seed: int | None = None) -> None:
        self._rng = random.Random(seed)

    @staticmethod
    def count_downtimes(schedule: ConveyorSchedule) -> int:
        """Считает внутренние простои второго исполнителя (без начального)."""
        items = schedule.get_schedule_for_executor(1)
        started = False
        in_downtime = False
        count = 0

        for item in items:
            if not item.is_downtime:
                started = True
                in_downtime = False
            elif started and not in_downtime:
                count += 1
                in_downtime = True

        return count

    def generate(
        self,
        task_count: int,
        min_duration: int,
        max_duration: int,
        downtime_count: int,
    ) -> list[StagedTask]:
        """Генерирует список двухэтапных задач StagedTask под заданные параметры."""
        self._validate(task_count, min_duration, max_duration, downtime_count)

        for _ in range(300):
            tasks = [
                StagedTask(
                    f"T{i}",
                    [
                        self._rng.randint(min_duration, max_duration),
                        self._rng.randint(min_duration, max_duration),
                    ],
                )
                for i in range(1, task_count + 1)
            ]
            if self._matches(tasks, downtime_count):
                return tasks

        return self._build_guaranteed(
            task_count, min_duration, max_duration, downtime_count
        )

    def _build_guaranteed(
        self,
        task_count: int,
        min_duration: int,
        max_duration: int,
        downtime_count: int,
    ) -> list[StagedTask]:
        if downtime_count == 0:
            pairs = [(min_duration, max_duration)] * task_count
        elif downtime_count == task_count - 1:
            pairs = [(max_duration, min_duration)] * task_count
        else:
            pairs = [(max_duration, max_duration)] * (
                task_count - downtime_count - 1
            ) + [(max_duration, min_duration)] * (downtime_count + 1)

        tasks = [StagedTask(f"T{i}", [a, b]) for i, (a, b) in enumerate(pairs, start=1)]
        if not self._matches(tasks, downtime_count):
            raise ImpossibleConditionError(
                "Не удалось получить требуемое число простоев."
            )

        for _ in range(task_count * 15):
            idx = self._rng.randrange(task_count)
            old_task = tasks[idx]
            a, b = old_task.stage_durations
            if self._rng.random() < 0.5:
                a = self._rng.randint(min_duration, max_duration)
            else:
                b = self._rng.randint(min_duration, max_duration)

            tasks[idx] = StagedTask(old_task.name, [a, b])
            if not self._matches(tasks, downtime_count):
                tasks[idx] = old_task

        shuffled = list(tasks)
        self._rng.shuffle(shuffled)
        if self._matches(shuffled, downtime_count):
            return [
                StagedTask(f"T{i}", list(t.stage_durations))
                for i, t in enumerate(shuffled, start=1)
            ]
        return tasks

    def _matches(self, tasks: list[StagedTask], target: int) -> bool:
        return self.count_downtimes(ConveyorSchedule(tasks)) == target

    @staticmethod
    def _validate(
        task_count: int,
        min_duration: int,
        max_duration: int,
        downtime_count: int,
    ) -> None:
        values = (task_count, min_duration, max_duration, downtime_count)
        if any(not isinstance(v, int) or isinstance(v, bool) for v in values):
            raise ValueError("Все входные параметры должны быть целыми числами.")
        if task_count < 1:
            raise ValueError("Количество заданий должно быть не меньше 1.")
        if min_duration <= 0 or max_duration <= 0:
            raise ValueError("Длительности этапов должны быть больше 0.")
        if min_duration > max_duration:
            raise ValueError("Нижняя граница диапазона больше верхней.")
        if downtime_count < 0:
            raise ValueError("Количество простоев не может быть отрицательным.")

        if downtime_count > task_count - 1:
            raise ImpossibleConditionError(
                f"Для {task_count} заданий максимум {task_count - 1} простоев."
            )
        if min_duration == max_duration and downtime_count > 0:
            raise ImpossibleConditionError(
                "При одинаковых границах диапазона внутренние простои невозможны."
            )
