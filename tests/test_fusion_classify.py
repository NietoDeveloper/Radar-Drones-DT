import numpy as np
import pytest

from sdt_radar.classification import MicroDopplerClassifier, load_default_classifier, md_features, synth_bird, synth_multirotor
from sdt_radar.classification.model import make_dataset
from sdt_radar.fusion import MeasurementFactory, RejectedDetection, ReorderBuffer, group_batches
from sdt_radar.models import ClassPosterior, Detection, Measurement, SensorKind, TargetClass, encode
from tests.helpers import F