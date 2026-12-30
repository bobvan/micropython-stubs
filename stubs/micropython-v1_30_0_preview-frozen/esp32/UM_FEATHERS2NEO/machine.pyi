# Micropython v1.30.0-preview frozen stubs
"""
Functions related to the hardware.

MicroPython module: https://docs.micropython.org/en/v1.30.0/library/machine.html

The ``machine`` module contains specific functions related to the hardware
on a particular board. Most functions in this module allow to achieve direct
and unrestricted access to and control of hardware blocks on a system
(like CPU, timers, buses, etc.). Used incorrectly, this can lead to
malfunction, lockups, crashes of your board, and in extreme cases, hardware
damage.
"""

from __future__ import annotations

from _mpy_shed import _IRQ, AnyReadableBuf, AnyWritableBuf
from _typeshed import Incomplete
from machine import *
from micropython import const as const
from typing_extensions import Awaitable, TypeAlias, TypeVar

_path: Incomplete
_PCNT_RANGE: int
ATTN_0DB: int = ...
IDLE: Incomplete
"""IRQ wake values."""
SLEEP: Incomplete
"""IRQ wake values."""
DEEPSLEEP: Incomplete
"""IRQ wake values."""
PWRON_RESET: Incomplete
"""Reset causes."""
HARD_RESET: Incomplete
"""Reset causes."""
WDT_RESET: Incomplete
"""Reset causes."""
DEEPSLEEP_RESET: Incomplete
"""Reset causes."""
SOFT_RESET: Incomplete
"""Reset causes."""
WLAN_WAKE: Incomplete
"""Wake-up reasons."""
PIN_WAKE: Incomplete
"""Wake-up reasons."""
RTC_WAKE: Incomplete
"""Wake-up reasons."""

class _CounterBase:
    _PCNT: Incomplete
    _INSTANCES: Incomplete
    def __new__(cls, unit_id, *_args, **_kwargs): ...
    _unit_id: Incomplete
    _pcnt: Incomplete
    _overflows: int
    _offset: int
    def __init__(self, unit_id, *args, filter_ns: int = 0, **kwargs) -> None: ...
    def _overflow(self, pcnt) -> None: ...
    def init(self, *args, **kwargs) -> None: ...
    def deinit(self) -> None: ...
    def value(self, value=None): ...

class Counter(_CounterBase):
    """
    Returns the singleton Counter object for the the given *id*. Values of *id*
    depend on a particular port and its hardware. Values 0, 1, etc. are commonly
    used to select hardware block #0, #1, etc.

    Additional arguments are passed to the :meth:`init` method described below,
    and will cause the Counter instance to be re-initialised and reset.

    On ESP32, the *id* corresponds to a :ref:`PCNT unit <esp32.PCNT>`.
    """

    RISING: int
    """Select the pulse edge. *(Supported on ESP32)*"""
    FALLING: int
    """Select the pulse edge. *(Supported on ESP32)*"""
    UP: Incomplete
    """Select the counting direction."""
    DOWN: Incomplete
    """Select the counting direction."""
    IRQ_RESET: Incomplete
    IRQ_INDEX: Incomplete
    IRQ_MATCH: Incomplete
    IRQ_ROLL_OVER: Incomplete
    IRQ_ROLL_UNDER: Incomplete
    def _configure(self, src, edge=..., direction=...) -> None: ...

class Encoder(_CounterBase):
    """
    Returns the singleton Encoder object for the the given *id*. Values of *id*
    depend on a particular port and its hardware. Values 0, 1, etc. are commonly
    used to select hardware block #0, #1, etc.

    Additional arguments are passed to the :meth:`init` method described below,
    and will cause the Encoder instance to be re-initialised and reset.

    On ESP32, the *id* corresponds to a :ref:`PCNT unit <esp32.PCNT>`.
    """

    IRQ_RESET: Incomplete
    IRQ_INDEX: Incomplete
    IRQ_MATCH: Incomplete
    IRQ_ROLL_OVER: Incomplete
    IRQ_ROLL_UNDER: Incomplete
    _phases: Incomplete
    def _configure(self, phase_a, phase_b, phases: int = 1) -> None: ...
    def phases(self): ...
