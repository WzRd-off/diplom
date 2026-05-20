"""Smoke test: train -> save -> load -> predict."""
import os
import sys

import django

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "Diplom.settings")
django.setup()

from django.conf import settings

from user.ml import (
    DEFAULT_MODEL_FILENAME,
    build_model,
    load_model_from_path,
    load_fashion_mnist,
    parse_train_params_from_form,
    predict_image,
    save_model,
    train_model,
)
from user.ml.neural import TrainParams


def main():
    params = TrainParams(
        layers=1,
        neirons=[64],
        activations=["relu"],
        smewh=[""],
        inits=["glorot_uniform"],
        epochs=1,
        batch_size=128,
        optimizer="Adam",
        loss="categorical_crossentropy",
        shuffle=False,
    )
    x_train, y_train, x_test, y_test = load_fashion_mnist()
    model = build_model(params)
    train_model(model, x_train[:1000], y_train[:1000], params)
    scores = model.evaluate(x_test[:500], y_test[:500], verbose=0)
    print(f"test accuracy: {scores[1]:.4f}")

    model_path = os.path.join(settings.BASE_DIR, DEFAULT_MODEL_FILENAME)
    save_model(model, model_path)
    print(f"saved: {model_path}")

    loaded = load_model_from_path(model_path)
    sample_path = os.path.join(settings.BASE_DIR, "_smoke_sample.png")
    import numpy as np
    from PIL import Image

    # Inference inverts pixels (MNIST-style uploads); match Fashion-MNIST test sample.
    pixels = (255 * (1.0 - x_test[0].reshape(28, 28))).astype("uint8")
    Image.fromarray(pixels, mode="L").save(sample_path)

    class_idx, confidence, name = predict_image(loaded, sample_path)
    print(f"predict: class={class_idx} name={name} confidence={confidence:.2f}%")
    os.remove(sample_path)
    print("smoke test OK")


if __name__ == "__main__":
    main()
