#!/usr/bin/env python
# -*- coding: utf-8 -*-
# License: BSD-3 (https://tldrlegal.com/license/bsd-3-clause-license-(revised))
# Copyright (c) 2016-2021, Cabral, Juan; Luczywo, Nadia
# Copyright (c) 2022-2025 QuatroPe
# All rights reserved.

# =============================================================================
# DOCS
# =============================================================================

"""test for skcriteria.utils.distance_metrics"""


# =============================================================================
# IMPORTS
# =============================================================================

import numpy as np

import pytest

from scipy.spatial import distance

from skcriteria.utils import check_distance_metric
from skcriteria.utils.distance_metrics import DISTANCE_METRICS


# =============================================================================
# TESTS
# =============================================================================


@pytest.mark.parametrize("metric", DISTANCE_METRICS)
def test_check_distance_metric_is_supported_by_scipy(metric):
    check_distance_metric(metric)
    matrix = np.random.default_rng(42).random((8, 3))
    assert distance.cdist(matrix, matrix[:2], metric=metric).shape == (8, 2)


def test_check_distance_metric_callable():
    check_distance_metric(distance.euclidean)


def test_check_distance_metric_invalid():
    with pytest.raises(ValueError, match="Invalid metric 'foo'"):
        check_distance_metric("foo")
