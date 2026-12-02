```mermaid
classDiagram
    class ScheduleError {
        <<exception>>
    }

    class ImpossibleConditionError {
        <<exception>>
    }

    class Task {
        +name: str
        +duration: float
    }

    class StagedTask {
        +stage_count: int
        +stage_durations: tuple~float~
        +stage_duration(stage_idx) float
    }

    class ScheduleItem {
        +task_name: str
        +is_downtime: bool
        +start: float
        +duration: float
        +end: float
    }

    class AbstractSchedule {
        <<abstract>>
        +tasks: tuple~Task~
        +task_count: int
        +executor_count: int
        +duration: float
        +get_schedule_for_executor(executor_idx) tuple~ScheduleItem~
    }

    class ConveyorSchedule {
        +duration: float
    }

    class ConveyorTaskGenerator {
        -_rng: Random
        +count_downtimes(schedule) int
        +generate(task_count, min_duration, max_duration, downtime_count) list~StagedTask~
        -_build_guaranteed(task_count, min_duration, max_duration, downtime_count) list~StagedTask~
        -_matches(tasks, target) bool
        -_validate(task_count, min_duration, max_duration, downtime_count) None
    }

    ScheduleError <|-- ImpossibleConditionError
    Task <|-- StagedTask
    AbstractSchedule <|-- ConveyorSchedule
    AbstractSchedule *-- ScheduleItem
    AbstractSchedule o-- Task
    ScheduleItem o-- Task
    ConveyorSchedule ..> StagedTask : schedules

    ConveyorTaskGenerator ..> ConveyorSchedule : uses
    ConveyorTaskGenerator ..> StagedTask : creates
    ConveyorTaskGenerator ..> ImpossibleConditionError : raises
```