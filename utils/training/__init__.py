"""Training module.

Provides trainer base classes, training loops, metric computation,
callbacks, and checkpoint management.
"""

from .base_trainer import BaseTrainer, StageResult
from .callbacks import (
    Callback,
    CallbackManager,
    CheckpointCallback,
    EarlyStoppingCallback,
    FunctionCallback,
    MemoryCleanupCallback,
    ProgressCallback,
    TestEvaluationCallback,
)
from .early_stopping import EarlyStopping
from .inference_ops import InferenceOpsMixin
from .metric_logger import (
    LocalMetricLogger,
    MetricLogger,
    SwanLabMetricLogger,
    WandbMetricLogger,
    build_default_metric_loggers,
    get_metric_logger,
)
from .metrics import MetricsAccumulator
from .runtime_components import RuntimeComponents

__all__ = [
    "BaseTrainer",
    "Callback",
    "CallbackManager",
    "CheckpointCallback",
    "EarlyStopping",
    "EarlyStoppingCallback",
    "FunctionCallback",
    "InferenceOpsMixin",
    "LocalMetricLogger",
    "MemoryCleanupCallback",
    "MetricLogger",
    "MetricsAccumulator",
    "ProgressCallback",
    "RuntimeComponents",
    "StageResult",
    "SwanLabMetricLogger",
    "TestEvaluationCallback",
    "WandbMetricLogger",
    "build_default_metric_loggers",
    "get_metric_logger",
]
