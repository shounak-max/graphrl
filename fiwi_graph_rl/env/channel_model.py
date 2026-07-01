from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class ChannelConfig:
    bandwidth_mhz: float
    snr_min_db: float
    snr_max_db: float
    path_loss_exponent: float
    reference_distance_m: float
    tx_power_dbm: float
    noise_floor_dbm: float
    packet_size_bits: int
    base_delay_ms: float

    @classmethod
    def from_mapping(cls, config: dict) -> "ChannelConfig":
        return cls(
            bandwidth_mhz=float(config["bandwidth_mhz"]),
            snr_min_db=float(config["snr_min_db"]),
            snr_max_db=float(config["snr_max_db"]),
            path_loss_exponent=float(config["path_loss_exponent"]),
            reference_distance_m=float(config["reference_distance_m"]),
            tx_power_dbm=float(config["tx_power_dbm"]),
            noise_floor_dbm=float(config["noise_floor_dbm"]),
            packet_size_bits=int(config["packet_size_bits"]),
            base_delay_ms=float(config["base_delay_ms"]),
        )


@dataclass(frozen=True)
class LinkMetrics:
    snr_db: np.ndarray
    achievable_rate_mbps: np.ndarray
    packet_error_rate: np.ndarray
    delay_ms: np.ndarray

    def as_features(self) -> np.ndarray:
        return np.stack(
            [
                self.snr_db,
                self.achievable_rate_mbps,
                self.packet_error_rate,
                self.delay_ms,
            ],
            axis=-1,
        )


class WirelessChannel:
    """Pure NumPy Rayleigh fading, path loss, and rate model."""

    def __init__(self, config: ChannelConfig, rng: np.random.Generator | None = None):
        self.config = config
        self.rng = rng or np.random.default_rng()

    def sample_snr_db(self, distances_m: np.ndarray, tx_power_scale: np.ndarray | float = 1.0) -> np.ndarray:
        distances = np.maximum(np.asarray(distances_m, dtype=np.float64), self.config.reference_distance_m)
        power_scale = np.maximum(np.asarray(tx_power_scale, dtype=np.float64), 1e-6)
        rayleigh_gain = np.maximum(self.rng.rayleigh(scale=1.0, size=distances.shape) ** 2, 1e-9)
        path_loss_db = 10.0 * self.config.path_loss_exponent * np.log10(
            distances / self.config.reference_distance_m
        )
        fading_db = 10.0 * np.log10(rayleigh_gain)
        scaled_tx_dbm = self.config.tx_power_dbm + 10.0 * np.log10(power_scale)
        snr_db = scaled_tx_dbm - self.config.noise_floor_dbm - path_loss_db + fading_db
        return np.clip(snr_db, self.config.snr_min_db, self.config.snr_max_db)

    def achievable_rate_mbps(self, snr_db: np.ndarray, bandwidth_fraction: np.ndarray | float = 1.0) -> np.ndarray:
        snr_linear = np.power(10.0, np.asarray(snr_db, dtype=np.float64) / 10.0)
        fraction = np.clip(np.asarray(bandwidth_fraction, dtype=np.float64), 1e-3, 1.0)
        return self.config.bandwidth_mhz * fraction * np.log2(1.0 + snr_linear)

    def packet_error_rate(self, snr_db: np.ndarray) -> np.ndarray:
        snr = np.asarray(snr_db, dtype=np.float64)
        midpoint = (self.config.snr_min_db + self.config.snr_max_db) / 2.0
        return np.clip(1.0 / (1.0 + np.exp((snr - midpoint) / 3.0)), 1e-4, 1.0)

    def delay_ms(self, rate_mbps: np.ndarray, packet_error_rate: np.ndarray) -> np.ndarray:
        rate_bps = np.maximum(np.asarray(rate_mbps, dtype=np.float64) * 1_000_000.0, 1.0)
        serialization_ms = self.config.packet_size_bits / rate_bps * 1000.0
        retransmission_factor = 1.0 / np.maximum(1.0 - packet_error_rate, 1e-3)
        jitter = self.rng.exponential(scale=0.05, size=np.asarray(rate_mbps).shape)
        return self.config.base_delay_ms + serialization_ms * retransmission_factor + jitter

    def sample_link_metrics(
        self,
        distances_m: np.ndarray,
        tx_power_scale: np.ndarray | float = 1.0,
        bandwidth_fraction: np.ndarray | float = 1.0,
    ) -> LinkMetrics:
        snr_db = self.sample_snr_db(distances_m, tx_power_scale)
        rate_mbps = self.achievable_rate_mbps(snr_db, bandwidth_fraction)
        per = self.packet_error_rate(snr_db)
        delay = self.delay_ms(rate_mbps, per)
        return LinkMetrics(snr_db=snr_db, achievable_rate_mbps=rate_mbps, packet_error_rate=per, delay_ms=delay)
