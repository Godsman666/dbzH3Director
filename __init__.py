# Modified by dbzH3Director: independent ComfyUI integration (v1.1.0).
"""ComfyUI dbzH3Director — timeline plugin for MiniMax-H3 AV generation.

Based on ComfyUI official MiniMax H3 support (PR #15224 / #15228).
Licensed under the Apache License, Version 2.0. See LICENSE.
"""

from .nodes.conditioning import (
    MiniMaxH3DirectorConditioning,
    MiniMaxH3DirectorPlannerConditioning,
)
from .nodes.director import MiniMaxH3Director
from .nodes.director_refine import MiniMaxH3DirectorRefine
from .nodes.director_selflift import MiniMaxH3DirectorSelfLift
from .nodes.director_semantic_bridge import MiniMaxH3DirectorSemanticBridge
from .nodes.director_face_refine import MiniMaxH3DirectorFaceRefine
from .nodes.director_relay_vsr import MiniMaxH3DirectorRelayVSR
from .nodes.director_groups import (
    MiniMaxH3DirectorGroupImageToVideo,
    MiniMaxH3DirectorGroupReferenceToVideo,
    MiniMaxH3DirectorGroupsCombine,
)

NODE_CLASS_MAPPINGS = {
    "dbzH3Director": MiniMaxH3Director,
    "dbzH3DirectorRefine": MiniMaxH3DirectorRefine,
    "dbzH3DirectorSelfLift": MiniMaxH3DirectorSelfLift,
    "dbzH3DirectorSemanticBridge": MiniMaxH3DirectorSemanticBridge,
    "dbzH3DirectorFaceRefine": MiniMaxH3DirectorFaceRefine,
    "dbzH3DirectorRelayVSR": MiniMaxH3DirectorRelayVSR,
    "dbzH3DirectorConditioning": MiniMaxH3DirectorConditioning,
    "dbzH3DirectorPlannerConditioning": MiniMaxH3DirectorPlannerConditioning,
    "dbzH3DirectorGroupImageToVideo": MiniMaxH3DirectorGroupImageToVideo,
    "dbzH3DirectorGroupReferenceToVideo": MiniMaxH3DirectorGroupReferenceToVideo,
    # Must stay in NODE_CLASS_MAPPINGS: ComfyUI skips comfy_entrypoint when
    # NODE_CLASS_MAPPINGS is present (if/elif in load_custom_node).
    "dbzH3DirectorGroupsCombine": MiniMaxH3DirectorGroupsCombine,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "dbzH3Director": "dbzH3Director",
    "dbzH3DirectorRefine": "dbzH3Director Refine",
    "dbzH3DirectorSelfLift": "dbzH3Director SelfLift",
    "dbzH3DirectorSemanticBridge": "dbzH3Director Semantic Bridge",
    "dbzH3DirectorFaceRefine": "dbzH3Director FaceRefine",
    "dbzH3DirectorRelayVSR": "dbzH3Director RelayVSR",
    "dbzH3DirectorConditioning": "dbzH3Director Conditioning",
    "dbzH3DirectorPlannerConditioning": "dbzH3Director Planner Conditioning",
    "dbzH3DirectorGroupImageToVideo": "dbzH3Director Group (Image to Video)",
    "dbzH3DirectorGroupReferenceToVideo": "dbzH3Director Group (Reference to Video)",
    "dbzH3DirectorGroupsCombine": "dbzH3Director Groups Combine",
}

WEB_DIRECTORY = "./web/js"

import logging

_log = logging.getLogger("dbzH3Director")

try:
    from .director.http_routes import register_routes as _register_director_routes

    if not _register_director_routes():
        _log.warning(
            "dbzH3Director HTTP routes deferred (PromptServer not ready). "
            "Restart ComfyUI if /dbz/h3/director/* returns 404."
        )
except Exception as _director_routes_exc:
    _log.warning("dbzH3Director HTTP routes failed to load: %s", _director_routes_exc)

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "WEB_DIRECTORY"]
