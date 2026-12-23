#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Hikaru Sawaya
# SPDX-License-Identifier: BSD-3-Clause

from ros2_temperature_monitor.temperature_monitor import judge_temperature


def test_normal():
    assert judge_temperature(25.0) == "正常"


def test_warning():
    assert judge_temperature(35.0) == "注意"


def test_danger():
    assert judge_temperature(45.0) == "危険"


def test_boundary_30():
    assert judge_temperature(30.0) == "注意"


def test_boundary_40():
    assert judge_temperature(40.0) == "危険"


def test_below_30():
    assert judge_temperature(29.9) == "正常"


def test_below_40():
    assert judge_temperature(39.9) == "注意"
