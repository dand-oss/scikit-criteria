#!/usr/bin/env python
# -*- coding: utf-8 -*-
# License: BSD-3 (https://tldrlegal.com/license/bsd-3-clause-license-(revised))
# Copyright (c) 2016-2021, Cabral, Juan; Luczywo, Nadia
# Copyright (c) 2022-2025 QuatroPe
# All rights reserved.

# =============================================================================
# DOCS
# =============================================================================

"""Validation of the distance metrics accepted by the aggregators."""


# =============================================================================
# CONSTANTS
# =============================================================================

#: Metric names implemented by ``scipy.spatial.distance.cdist``.
#: Scipy has no public listing of them, and 2.0 dropped the private one.
DISTANCE_METRICS = (
    "braycurtis",
    "canberra",
    "chebyshev",
    "cityblock",
    "correlation",
    "cosine",
    "dice",
    "euclidean",
    "hamming",
    "jaccard",
    "jensenshannon",
    "mahalanobis",
    "minkowski",
    "rogerstanimoto",
    "russellrao",
    "seuclidean",
    "sokalsneath",
    "sqeuclidean",
    "yule",
)


# =============================================================================
# FUNCTIONS
# =============================================================================


def check_distance_metric(metric):
    """Raise a ValueError if metric is not a callable or a known name."""
    if not callable(metric) and metric not in DISTANCE_METRICS:
        metrics = ", ".join(f"'{m}'" for m in DISTANCE_METRICS)
        raise ValueError(
            f"Invalid metric '{metric}'. Plese choose from: {metrics}"
        )
