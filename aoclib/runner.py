"""Run and time the parts of a day."""

import copy
import time
from collections.abc import Callable


def run[T](*parts: Callable[[T], object], data: T) -> None:
    """Call each part with ``data`` and print its result and run time.

        run(q1, q2, data=lines(__file__))

    Parts return their answer instead of printing it. Each part gets its
    own copy of ``data``, so one part mutating a grid cannot affect the next.
    """
    for part in parts:
        arg = copy.deepcopy(data)
        start = time.perf_counter()
        answer = part(arg)
        elapsed = (time.perf_counter() - start) * 1000
        print(f"{part.__name__}: {answer}  ({elapsed:.1f} ms)")
