# Modified by dbzH3Director: independent ComfyUI integration (v1.1.0).
"""First-pass SelfLift (progressive dual-resolution) for dbzH3Director."""

from .pack import (
    DBZ_H3_DIR_SELFLIFT,
    selflift_enabled,
    selflift_fingerprint,
    selflift_report_line,
    selflift_will_run,
)
from .sample import sample_selflift_stage

__all__ = [
    "DBZ_H3_DIR_SELFLIFT",
    "selflift_enabled",
    "selflift_fingerprint",
    "selflift_report_line",
    "selflift_will_run",
    "sample_selflift_stage",
]
