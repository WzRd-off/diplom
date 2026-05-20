import os
from dataclasses import dataclass

import keras
import numpy as np
from keras import layers, models, optimizers, utils
from keras.datasets import fashion_mnist
from keras.utils import img_to_array, load_img, plot_model

CLASSES = [
    "футболка",
    "брюки",
    "свитер",
    "платье",
    "пальто",
    "туфли",
    "рубашка",
    "кроссовки",
    "сумка",
    "ботинки",
]

DEFAULT_MODEL_FILENAME = "model_new.keras"


@dataclass
class TrainParams:
    layers: int
    neirons: list[int]
    activations: list[str]
    smewh: list[str]
    inits: list[str]
    epochs: int
    batch_size: int
    optimizer: str
    loss: str
    shuffle: bool


def load_fashion_mnist():
    (x_train, y_train), (x_test, y_test) = fashion_mnist.load_data()
    x_train = x_train.reshape(60000, 784) / 255.0
    x_test = x_test.reshape(10000, 784) / 255.0
    y_train = utils.to_categorical(y_train, 10)
    y_test = utils.to_categorical(y_test, 10)
    return x_train, y_train, x_test, y_test


def _use_bias(smewh_value: str) -> bool:
    return len(smewh_value or "") > 1


def _get_optimizer(name: str):
    if name == "SGD":
        return optimizers.SGD(learning_rate=0.01)
    if name == "adagrad":
        return optimizers.Adagrad(learning_rate=0.01)
    return optimizers.Adam(learning_rate=0.001)


def build_model(params: TrainParams):
    model = models.Sequential()
    for i in range(params.layers):
        neurons = params.neirons[i]
        activation = params.activations[i]
        init = keras.initializers.get(params.inits[i])
        use_bias = _use_bias(params.smewh[i])
        kwargs = {
            "units": neurons,
            "activation": activation,
            "kernel_initializer": init,
            "use_bias": use_bias,
        }
        if i == 0:
            kwargs["input_shape"] = (784,)
        model.add(layers.Dense(**kwargs))
    model.add(layers.Dense(10, activation="softmax"))
    opt = _get_optimizer(params.optimizer)
    model.compile(loss=params.loss, optimizer=opt, metrics=["accuracy"])
    return model


def train_model(model, x_train, y_train, params: TrainParams):
    history = model.fit(
        x_train,
        y_train,
        batch_size=params.batch_size,
        epochs=params.epochs,
        validation_split=0.33,
        shuffle=params.shuffle,
        verbose=1,
    )
    return history


def format_history(history) -> dict:
    h = history.history
    acc = h.get("accuracy") or h.get("acc", [])
    val_acc = h.get("val_accuracy") or h.get("val_acc", [])
    return {
        "accuracy": [float(v) for v in acc],
        "val_accuracy": [float(v) for v in val_acc],
        "loss": [float(v) for v in h["loss"]],
        "val_loss": [float(v) for v in h["val_loss"]],
    }


def save_model(model, path: str):
    model.save(path)


def load_model_from_path(path: str):
    return keras.models.load_model(path)


def predict_image(model, img_path: str):
    img = load_img(img_path, target_size=(28, 28), color_mode="grayscale")
    x = img_to_array(img).reshape(1, 784)
    x = 255 - x
    x /= 255.0
    prediction = model.predict(x, verbose=0)
    class_idx = int(np.argmax(prediction))
    confidence = float(prediction.max()) * 100.0
    return class_idx, confidence, CLASSES[class_idx]


def plot_model_diagram(model, output_path: str):
    """Save model diagram PNG. Returns path on success, None if Graphviz is missing."""
    try:
        os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
        plot_model(
            model,
            to_file=output_path,
            show_shapes=True,
            show_layer_names=True,
        )
        return output_path
    except ImportError as e:
        print(f"plot_model skipped (install Graphviz): {e}")
        return None
    except Exception as e:
        print(f"plot_model skipped: {e}")
        return None


def parse_train_params_from_form(cleaned_data, raw_data):
    layers = cleaned_data["layers"]
    neirons = []
    activations = []
    smewh = []
    inits = []
    for i in range(1, 6):
        raw_neurons = raw_data.get(f"neirons{i}", "") or ""
        neirons.append(int(raw_neurons) if str(raw_neurons).strip() else 128)
        activations.append(raw_data.get(f"activation{i}", "relu") or "relu")
        smewh.append(raw_data.get(f"smewh{i}", "") or "")
        inits.append(raw_data.get(f"init{i}", "glorot_uniform") or "glorot_uniform")
    return TrainParams(
        layers=layers,
        neirons=neirons,
        activations=activations,
        smewh=smewh,
        inits=inits,
        epochs=cleaned_data["epochs"],
        batch_size=cleaned_data["mini_choise"],
        optimizer=raw_data.get("optimazer", "Adam") or "Adam",
        loss=raw_data.get("loss", "categorical_crossentropy") or "categorical_crossentropy",
        shuffle=raw_data.get("shufle", "") == "on",
    )
