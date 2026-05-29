#!/usr/bin/env python
# coding=utf-8
"""
@Description   超参数搜索实验主函数
@Author        lazypanda666
@Date          2026-05-21 19:20:52
"""

import sample.sampling as sample
import processing.dataProcessing as processing
import model.windowEntropy as window
import model.entropyState as distribution
import processing.splitDataset as split
import model.gru as gru
import evaluate.evaluateHyperparameter as evaluate

from const import cfg


# =========================
# 超参数搜索空间
# =========================
WINDOW_SIZES = [16, 32, 64]
STEP_SIZES = [4, 8, 16]
BIN_NUMBERS = [30, 50, 100]


def run_pipeline():
    """
    @description 单次完整训练与评估流程（固定超参数配置）
    @return: {float} validation F1-score 或 evaluation metric
    """

    # print("--------------------------------------------")
    # print(f"正在采样 {cfg.DATASET['name']} 数据集")
    # sample.sample()
    # print("--------------------------------------------")

    # print("正在匿名化")
    # processing.anonymizePcap()
    # print("--------------------------------------------")

    # print("正在定长化")
    # processing.truncatePcapPackets()
    # print("--------------------------------------------")

    # print("正在窗口化与Rényi熵计算")
    # window.extractWindowFeaturesAndEntropy()
    # print("--------------------------------------------")

    # print("正在计算熵状态向量 e(t), Δe(t)")
    # distribution.buildEntropyStateVector()
    # print("--------------------------------------------")

    # print("正在划分数据集")
    # split.splitTheDataset()
    # print("--------------------------------------------")

    # print("正在训练模型")
    # gru.train()
    # print("--------------------------------------------")

    print("正在评估模型")
    metrics = evaluate.evaluateModel()

    # 默认返回 F1-score（用于超参选择）
    return metrics["micro_f1"] if isinstance(metrics, dict) else 0.0


def set_hyperparameters(w, s, b):
    """
    @description 动态设置超参数
    @param w: window size
    @param s: step size
    @param b: bin number (Rényi entropy bins)
    @return: None
    """

    cfg.WINDOW["window_size"] = w
    cfg.WINDOW["step_size"] = s
    cfg.ENTROPY["num_bins"] = b

    print(f"[HyperParam] w={w}, s={s}, B={b}")


if __name__ == "__main__":

    best_score = -1.0
    best_config = None

    print("============================================")
    print("        Hyperparameter Selection Start")
    print("============================================")

    for w in WINDOW_SIZES:
        for s in STEP_SIZES:
            for b in BIN_NUMBERS:

                print("\n============================================")
                print(f"Testing config: w={w}, s={s}, B={b}")
                print("============================================")

                # 设置超参数
                set_hyperparameters(w, s, b)

                # 运行完整 pipeline
                score = run_pipeline()

                print(f"[Result] F1-score = {score:.4f}")

                # 更新最优解
                if score > best_score:
                    best_score = score
                    best_config = (w, s, b)

                print("--------------------------------------------")

    print("\n============================================")
    print("Hyperparameter Search Finished")
    print(f"Best Config: w={best_config[0]}, s={best_config[1]}, B={best_config[2]}")
    print(f"Best F1-score: {best_score:.4f}")
    print("============================================")