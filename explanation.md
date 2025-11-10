You are seeing three tasks, with the second one being a duplicate of the first, because of the sequence of 'add' and 'delete' commands you executed.

Let's break down what happened:

1.  **Initial state (after your first set of commands):**
    ```
    1. 7pm-9pm → DSA — Arrays
    2. 4pm-7pm → DSA — array
    3. 8pm-9pm → AIML — Python
    ```

2.  **`python -m study_planner delete Monday 1`**: This removed '7pm-9pm → DSA — Arrays'.
    *   Monday's plan became:
        ```
        1. 4pm-7pm → DSA — array
        2. 8pm-9pm → AIML — Python
        ```

3.  **`python -m study_planner delete Monday 2`**: This removed the task at index 2 (which was '8pm-9pm → AIML — Python').
    *   Monday's plan became:
        ```
        1. 4pm-7pm → DSA — array
        ```

4.  **`python -m study_planner add Monday "4pm-7pm" "DSA" "array"`**: You added '4pm-7pm → DSA — array' again. Since the 'add' command simply appends tasks, this created a duplicate entry.
    *   Monday's plan became:
        ```
        1. 4pm-7pm → DSA — array
        2. 4pm-7pm → DSA — array
        ```

5.  **`python -m study_planner add Monday "8pm-9pm" "AIML" "Python"`**: You added '8pm-9pm → AIML — Python' again.
    *   Monday's plan became:
        ```
        1. 4pm-7pm → DSA — array
        2. 4pm-7pm → DSA — array
        3. 8pm-9pm → AIML — Python
        ```

The scheduler simply adds tasks to the end of the list and removes them by the specified index. It does not automatically prevent duplicate entries or sort tasks. If you add the same task multiple times, it will appear multiple times in your schedule.
