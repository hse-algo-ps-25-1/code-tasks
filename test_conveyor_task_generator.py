import unittest

from conveyor_schedule import ConveyorSchedule
from conveyor_task_generator import (
    ConveyorTaskGenerator,
    ImpossibleConditionError,
)
from staged_task import StagedTask


class TestConveyorTaskGenerator(unittest.TestCase):
    def setUp(self) -> None:
        self.generator = ConveyorTaskGenerator(seed=42)

    def _check_tasks(
        self,
        tasks: list[StagedTask],
        n: int,
        min_d: int,
        max_d: int,
        expected_downtimes: int,
    ) -> None:
        self.assertEqual(len(tasks), n)
        for task in tasks:
            self.assertIsInstance(task, StagedTask)
            self.assertEqual(task.stage_count, 2)
            for duration in task.stage_durations:
                self.assertGreaterEqual(duration, min_d)
                self.assertLessEqual(duration, max_d)

        schedule = ConveyorSchedule(tasks)
        actual = ConveyorTaskGenerator.count_downtimes(schedule)
        self.assertEqual(actual, expected_downtimes)

    def test_count_downtimes_ignores_initial(self) -> None:
        tasks = [
            StagedTask("T1", [2, 5]),
            StagedTask("T2", [6, 2]),
            StagedTask("T3", [3, 4]),
            StagedTask("T4", [5, 1]),
        ]
        schedule = ConveyorSchedule(tasks)
        self.assertEqual(ConveyorTaskGenerator.count_downtimes(schedule), 1)

    def test_generate_all_possible_downtime_counts(self) -> None:
        for k in range(6):
            with self.subTest(downtime_count=k):
                tasks = self.generator.generate(6, 1, 9, k)
                self._check_tasks(tasks, 6, 1, 9, k)

    def test_generate_narrow_range(self) -> None:
        for k in range(5):
            with self.subTest(downtime_count=k):
                tasks = self.generator.generate(5, 3, 4, k)
                self._check_tasks(tasks, 5, 3, 4, k)

    def test_edge_valid_cases(self) -> None:
        self._check_tasks(self.generator.generate(1, 2, 5, 0), 1, 2, 5, 0)
        self._check_tasks(self.generator.generate(4, 5, 5, 0), 4, 5, 5, 0)

    def test_impossible_conditions(self) -> None:
        with self.assertRaises(ImpossibleConditionError):
            self.generator.generate(4, 1, 10, 4)
        with self.assertRaises(ImpossibleConditionError):
            self.generator.generate(1, 1, 10, 1)
        with self.assertRaises(ImpossibleConditionError):
            self.generator.generate(5, 4, 4, 1)

    def test_invalid_arguments(self) -> None:
        bad_cases = [
            (0, 1, 5, 0),
            (3, 0, 5, 0),
            (3, 6, 5, 0),
            (3, 1, 5, -1),
            (3, 1.5, 5, 0),
        ]
        for args in bad_cases:
            with self.subTest(args=args):
                with self.assertRaises(ValueError):
                    self.generator.generate(*args)


if __name__ == "__main__":
    unittest.main()
