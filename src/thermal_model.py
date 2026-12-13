"""Modul pemodelan suhu modul PV (NOCT, Faiman, ODE dinamis), kalibrasi, dan rugi energi."""

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares


def model_noct(t_amb: np.ndarray, irradiance: np.ndarray, noct: float = 45.0) -> np.ndarray:
    """Menghitung suhu modul PV menggunakan model steady-state NOCT.

    Parameters
    ----------
    t_amb : np.ndarray
        Suhu udara ambien (derajat C).
    irradiance : np.ndarray
        Iradians matahari pada bidang modul (W/m2).
    noct : float, optional
        Nominal Operating Cell Temperature (derajat C), default 45.0.

    Returns
    -------
    np.ndarray
        Estimasi suhu modul PV (derajat C).
    """
    return t_amb + ((noct - 20.0) / 800.0) * irradiance


def model_faiman(
    t_amb: np.ndarray,
    irradiance: np.ndarray,
    wind_speed: np.ndarray,
    u0: float = 25.0,
    u1: float = 6.84,
) -> np.ndarray:
    """Menghitung suhu modul PV menggunakan model steady-state Faiman.

    Parameters
    ----------
    t_amb : np.ndarray
        Suhu udara ambien (derajat C).
    irradiance : np.ndarray
        Iradians matahari (W/m2).
    wind_speed : np.ndarray
        Kecepatan angin (m/s).
    u0 : float, optional
        Koefisien kehilangan panas konstan (W/(m2*K)), default 25.0.
    u1 : float, optional
        Koefisien kehilangan panas akibat angin (W*s/(m3*K)), default 6.84.

    Returns
    -------
    np.ndarray
        Estimasi suhu modul PV (derajat C).
    """
    return t_amb + irradiance / (u0 + u1 * wind_speed)


def model_ode_dinamis(
    time_sec: np.ndarray,
    t_amb: np.ndarray,
    irradiance: np.ndarray,
    wind_speed: np.ndarray,
    t_init: float,
    alpha: float = 0.8,
    u0: float = 25.0,
    u1: float = 6.84,
    cap: float = 15000.0,
) -> np.ndarray:
    """Menyelesaikan model ODE dinamis kapasitas termal modul PV dengan RK45.

    Parameters
    ----------
    time_sec : np.ndarray
        Vektor waktu dalam detik (berurutan).
    t_amb : np.ndarray
        Suhu udara ambien (derajat C).
    irradiance : np.ndarray
        Iradians matahari (W/m2).
    wind_speed : np.ndarray
        Kecepatan angin (m/s).
    t_init : float
        Suhu awal modul (derajat C).
    alpha : float, optional
        Absorptivitas efektif modul, default 0.8.
    u0 : float, optional
        Koefisien konveksi dasar (W/(m2*K)), default 25.0.
    u1 : float, optional
        Koefisien konveksi angin (W*s/(m3*K)), default 6.84.
    cap : float, optional
        Kapasitas panas modul per satuan luas (J/(m2*K)), default 15000.0.

    Returns
    -------
    np.ndarray
        Suhu modul PV hasil integrasi ODE pada setiap titik waktu (derajat C).
    """

    def rhs(t: float, y: list[float]) -> list[float]:
        ta = np.interp(t, time_sec, t_amb)
        g = np.interp(t, time_sec, irradiance)
        v = np.interp(t, time_sec, wind_speed)
        dt_dt = (alpha * g - (u0 + u1 * v) * (y[0] - ta)) / cap
        return [dt_dt]

    sol = solve_ivp(
        rhs,
        t_span=(float(time_sec[0]), float(time_sec[-1])),
        y0=[float(t_init)],
        t_eval=time_sec,
        method="RK45",
    )
    return sol.y[0]


def evaluate_error(y_true: np.ndarray, y_pred: np.ndarray) -> dict[str, float]:
    """Menghitung metrik galat RMSE dan MAE antara suhu terukur dan model.

    Parameters
    ----------
    y_true : np.ndarray
        Suhu modul terukur (derajat C).
    y_pred : np.ndarray
        Suhu modul prediksi (derajat C).

    Returns
    -------
    dict[str, float]
        Dictionary berisi nilai 'rmse' dan 'mae'.
    """
    diff = y_pred - y_true
    rmse = float(np.sqrt(np.mean(diff**2)))
    mae = float(np.mean(np.abs(diff)))
    return {"rmse": rmse, "mae": mae}


def calibrate_faiman(
    t_amb: np.ndarray,
    irradiance: np.ndarray,
    wind_speed: np.ndarray,
    t_mod_meas: np.ndarray,
) -> tuple[float, float]:
    """Mengkalibrasi parameter (u0, u1) model Faiman menggunakan least_squares.

    Parameters
    ----------
    t_amb : np.ndarray
        Suhu udara ambien (derajat C).
    irradiance : np.ndarray
        Iradians matahari (W/m2).
    wind_speed : np.ndarray
        Kecepatan angin (m/s).
    t_mod_meas : np.ndarray
        Suhu modul terukur (derajat C).

    Returns
    -------
    tuple[float, float]
        Nilai parameter terkalibrasi (u0, u1).
    """

    def residuals(params: np.ndarray) -> np.ndarray:
        u0, u1 = params
        pred = model_faiman(t_amb, irradiance, wind_speed, u0=u0, u1=u1)
        return pred - t_mod_meas

    res = least_squares(residuals, x0=[25.0, 6.84], bounds=([1.0, 0.0], [100.0, 50.0]))
    return float(res.x[0]), float(res.x[1])


def calculate_temperature_loss(
    t_mod: np.ndarray, irradiance: np.ndarray, gamma: float = -0.004
) -> float:
    """Menghitung persentase rugi energi akibat suhu modul terhadap kondisi STC (25 C).

    Parameters
    ----------
    t_mod : np.ndarray
        Suhu modul PV (derajat C).
    irradiance : np.ndarray
        Iradians matahari (W/m2) sebagai pembobot energi.
    gamma : float, optional
        Koefisien suhu daya modul (1/C), default -0.004 (-0.4%/C).

    Returns
    -------
    float
        Persentase rugi energi rata-rata terbobot iradians (%).
    """
    mask = irradiance > 0
    rel_factor = 1.0 + gamma * (t_mod[mask] - 25.0)
    weighted_eff = np.sum(rel_factor * irradiance[mask]) / np.sum(irradiance[mask])
    return float((1.0 - weighted_eff) * 100.0)
