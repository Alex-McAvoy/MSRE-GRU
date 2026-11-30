# MSRE-GRU

本仓库为论文 **MSRE-GRU: Multi-Scale Rényi Entropy and GRU-Based Temporal Model for Malicious Traffic Detection** 的配套实验代码。代码实现了面向恶意流量检测的多尺度 Rényi 熵分布建模与条件 GRU 时序检测流程，并在 UNSW-NB15 与 USTC-TFC2016 两个公开数据集上提供主实验、消融实验与超参数搜索实验的完整脚本。方法细节与实验结果请参考论文正文。

## 仓库结构

```
MSRE-GRU/
├── main_our.py                     # 主实验入口：采样→预处理→特征/熵→划分→训练→评估
├── main_ablation.py                # 消融实验入口：OTF（仅流量特征）与 ORE（仅 Rényi 熵）
├── main_hyperparameterSelection.py # 超参数搜索入口：窗口大小/步长/分箱数网格搜索
├── const.py                        # 依据入口脚本名选择实验目录，汇总全局配置
├── config/
│   ├── config.py                   # 配置装载与输出目录创建
│   └── dev.py                      # 开发环境下的路径、采样、熵、模型与评估超参数
├── sample/
│   ├── sampling.py                 # 分组随机采样入口
│   └── method.py                   # 有效样本数估计与分组随机采样实现
├── processing/
│   ├── dataProcessing.py           # PCAP 匿名化与定长化
│   ├── splitDataset.py             # 序列构建与 6:2:2 数据集划分
│   ├── splitDatasetHyperparameter.py # 超参数搜索用的数据集划分
│   └── featureExtract/             # PCAP 解析与包级特征提取（39 维字段）
├── model/
│   ├── windowEntropy.py            # 滑动窗口与多尺度 Rényi 熵计算
│   ├── entropyState.py             # 熵状态向量 e(t) 与 Δe(t) 构建
│   ├── gru.py                      # MSRE-GRU 模型定义与训练
│   ├── gruOnlyXAblation.py         # OTF 消融模型
│   ├── gruOnlyEntropyAblation.py   # ORE 消融模型
│   └── *Hyperparameter.py          # 超参数搜索对应的窗口/熵状态/GRU 实现
├── evaluate/
│   ├── evaluate.py                 # 主实验评估、报告与混淆矩阵输出
│   ├── evaluateOnlyXAblation.py    # OTF 消融评估
│   ├── evaluateOnlyEntropyAblation.py # ORE 消融评估
│   ├── evaluateHyperparameter.py   # 超参数搜索评估（返回验证集 macro F1）
│   ├── hyperparameter.py           # 早期评估脚本，未被当前主流程调用
│   └── draw.py                     # 混淆矩阵绘制
├── ipynb/draw.ipynb                # 结果绘图 notebook
├── utils/                          # 日志（log.py）与计时装饰器（wrapper.py）
├── requirements.txt
└── LICENSE
```

## 环境与依赖

- Python 3.11（`requirements.txt` 指定 3.11.9），PyTorch 2.11.0。
- 主要依赖：numpy、pandas、scipy、scikit-learn、scapy、dpkt、plotly（含 kaleido）、dill 等；完整列表见 `requirements.txt`。

