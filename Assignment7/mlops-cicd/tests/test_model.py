import sys

sys.path.append(".")

from src.model import train_model


def test_model_accuracy():
    accuracy = train_model()

    assert accuracy >= 0.80
# Threshold restored to 0.80 after the failure test
