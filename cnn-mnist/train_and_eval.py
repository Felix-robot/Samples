import argparse
import os
import random
from dataclasses import dataclass
from typing import Tuple, Optional

import matplotlib.pyplot as plt
import numpy as np
from packaging import version

import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers


SEED = 42
random.seed(SEED)
np.random.seed(SEED)
tf.random.set_seed(SEED)


@dataclass
class TrainConfig:
    epochs: int = 5
    batch_size: int = 128
    model_path: str = "models/cnn_mnist.keras"
    artifacts_dir: str = "artifacts"


def ensure_dirs(config: TrainConfig) -> None:
    os.makedirs(os.path.dirname(config.model_path), exist_ok=True)
    os.makedirs(config.artifacts_dir, exist_ok=True)


def load_and_preprocess_data() -> Tuple[Tuple[np.ndarray, np.ndarray], Tuple[np.ndarray, np.ndarray]]:
    (x_train, y_train), (x_test, y_test) = keras.datasets.mnist.load_data()

    # 数据形状兼容：确保为 (N, 28, 28, 1)，像素归一化到 [0,1]
    x_train = x_train.astype("float32") / 255.0
    x_test = x_test.astype("float32") / 255.0

    if x_train.ndim == 3:
        x_train = np.expand_dims(x_train, axis=-1)
    if x_test.ndim == 3:
        x_test = np.expand_dims(x_test, axis=-1)

    num_classes = 10
    y_train = keras.utils.to_categorical(y_train, num_classes)
    y_test = keras.utils.to_categorical(y_test, num_classes)
    return (x_train, y_train), (x_test, y_test)


def build_cnn_model(input_shape=(28, 28, 1), num_classes: int = 10) -> keras.Model:
    # 典型且稳定的轻量 CNN 结构，适用于 MNIST
    inputs = keras.Input(shape=input_shape)
    x = layers.Conv2D(32, (3, 3), activation="relu", padding="same")(inputs)
    x = layers.MaxPooling2D((2, 2))(x)
    x = layers.Conv2D(64, (3, 3), activation="relu", padding="same")(x)
    x = layers.MaxPooling2D((2, 2))(x)
    x = layers.Dropout(0.25)(x)
    x = layers.Flatten()(x)
    x = layers.Dense(128, activation="relu")(x)
    x = layers.Dropout(0.5)(x)
    outputs = layers.Dense(num_classes, activation="softmax")(x)
    model = keras.Model(inputs, outputs, name="cnn_mnist")
    model.compile(
        optimizer=keras.optimizers.Adam(),
        loss="categorical_crossentropy",
        metrics=["accuracy"],
    )
    return model


def plot_predictions(images: np.ndarray, y_true: np.ndarray, y_pred: np.ndarray, save_path: Optional[str] = None, cols: int = 4) -> None:
    num_samples = images.shape[0]
    rows = int(np.ceil(num_samples / cols))
    plt.figure(figsize=(cols * 2.2, rows * 2.2))
    for idx in range(num_samples):
        plt.subplot(rows, cols, idx + 1)
        plt.imshow(images[idx].squeeze(), cmap="gray")
        pred_label = int(np.argmax(y_pred[idx]))
        true_label = int(np.argmax(y_true[idx]))
        color = "green" if pred_label == true_label else "red"
        plt.title(f"P:{pred_label} T:{true_label}", color=color)
        plt.axis("off")
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=150)
    else:
        plt.show()
    plt.close()


def train_and_evaluate(config: TrainConfig, evaluate_only: bool = False) -> Tuple[keras.Model, Tuple[np.ndarray, np.ndarray]]:
    ensure_dirs(config)
    (x_train, y_train), (x_test, y_test) = load_and_preprocess_data()

    callbacks = [
        keras.callbacks.EarlyStopping(monitor="val_accuracy", patience=3, restore_best_weights=True),
        keras.callbacks.ModelCheckpoint(config.model_path, monitor="val_accuracy", save_best_only=True),
    ]

    if evaluate_only and os.path.exists(config.model_path):
        model = keras.models.load_model(config.model_path)
    else:
        model = build_cnn_model(input_shape=x_train.shape[1:])
        model.fit(
            x_train,
            y_train,
            batch_size=config.batch_size,
            epochs=config.epochs,
            validation_split=0.1,
            callbacks=callbacks,
            verbose=2,
        )

    test_loss, test_acc = model.evaluate(x_test, y_test, verbose=0)
    print(f"Test accuracy: {test_acc:.4f}; loss: {test_loss:.4f}")
    return model, (x_test, y_test)


def predict_random_samples(model: keras.Model, x_test: np.ndarray, y_test: np.ndarray, num_samples: int, artifacts_dir: str) -> None:
    num_samples = max(1, min(num_samples, x_test.shape[0]))
    indices = np.random.choice(x_test.shape[0], size=num_samples, replace=False)
    images = x_test[indices]
    y_true = y_test[indices]
    y_pred = model.predict(images, verbose=0)
    save_path = os.path.join(artifacts_dir, "pred_samples.png")
    plot_predictions(images, y_true, y_pred, save_path=save_path)
    print(f"Saved prediction grid to: {save_path}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="CNN MNIST 训练/评估/预测")
    parser.add_argument("--epochs", type=int, default=5, help="训练轮数")
    parser.add_argument("--batch-size", type=int, default=128, help="批次大小")
    parser.add_argument("--model-path", type=str, default="models/cnn_mnist.keras", help="模型保存/加载路径")
    parser.add_argument("--evaluate", action="store_true", help="仅评估，不训练")
    parser.add_argument("--predict", action="store_true", help="进行随机预测可视化")
    parser.add_argument("--num-samples", type=int, default=16, help="预测可视化样本数")
    return parser.parse_args()


def check_tf_version() -> None:
    # 在部分 Windows/CPU 环境，需安装 "tensorflow-cpu" 或特定版本；这里做出提示。
    tf_ver = tf.__version__
    print(f"Using TensorFlow: {tf_ver}")
    if version.parse(tf_ver) >= version.parse("2.16"):
        print("注意：TF>=2.16 在某些平台上需要额外依赖，若安装失败可降级到 2.12-2.15。")


def main() -> None:
    check_tf_version()
    args = parse_args()
    config = TrainConfig(epochs=args.epochs, batch_size=args.batch_size, model_path=args.model_path)

    evaluate_only = args.evaluate and os.path.exists(config.model_path)
    model, (x_test, y_test) = train_and_evaluate(config, evaluate_only=evaluate_only)

    if args.predict:
        predict_random_samples(model, x_test, y_test, num_samples=args.num_samples, artifacts_dir=config.artifacts_dir)


if __name__ == "__main__":
    main()


