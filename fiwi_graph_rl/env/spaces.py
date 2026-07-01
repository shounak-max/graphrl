from __future__ import annotations

from typing import Any

import numpy as np

try:  # pragma: no cover - exercised when gymnasium is installed.
    import gymnasium as gym
    from gymnasium import spaces

    Env = gym.Env
    Box = spaces.Box
    DictSpace = spaces.Dict
    MultiDiscrete = spaces.MultiDiscrete
    HAS_GYMNASIUM = True
except ImportError:  # pragma: no cover - fallback is tested in this environment.
    HAS_GYMNASIUM = False

    class Env:
        metadata: dict[str, Any] = {}

        def reset(self, *, seed: int | None = None, options: dict[str, Any] | None = None):
            if seed is not None:
                np.random.seed(seed)
            return None

    class Box:
        def __init__(self, low: float, high: float, shape: tuple[int, ...], dtype: Any = np.float32):
            self.low = low
            self.high = high
            self.shape = shape
            self.dtype = dtype

        def sample(self):
            return np.random.default_rng().uniform(self.low, self.high, self.shape).astype(self.dtype)

        def contains(self, value: Any) -> bool:
            array = np.asarray(value)
            return array.shape == self.shape and np.all(array >= self.low) and np.all(array <= self.high)

    class MultiDiscrete:
        def __init__(self, nvec: list[int] | np.ndarray):
            self.nvec = np.asarray(nvec, dtype=np.int64)
            self.shape = self.nvec.shape

        def sample(self):
            rng = np.random.default_rng()
            return np.asarray([rng.integers(0, high) for high in self.nvec], dtype=np.int64)

        def contains(self, value: Any) -> bool:
            array = np.asarray(value, dtype=np.int64)
            return array.shape == self.nvec.shape and np.all(array >= 0) and np.all(array < self.nvec)

    class DictSpace(dict):
        def __init__(self, spaces_dict: dict[str, Any]):
            super().__init__(spaces_dict)
            self.spaces = spaces_dict

        def sample(self):
            return {key: space.sample() for key, space in self.spaces.items()}

        def contains(self, value: Any) -> bool:
            return isinstance(value, dict) and all(
                key in value and space.contains(value[key]) for key, space in self.spaces.items()
            )
