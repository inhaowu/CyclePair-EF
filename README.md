# CyclePair-EF

**CyclePair-EF: Cardiac Cycle-Aware Prototype Reasoning over Ventricular Volume Changes for Left Ventricular Ejection Fraction Estimation**

Yinhao Wu<sup>1</sup>, Chu Chen<sup>2</sup>, Sheng Zhou<sup>3,&#42;</sup>, Haiqing Li<sup>1</sup>, Jian Xu<sup>1</sup>, Hehuan Ma<sup>1</sup>, Junzhou Huang<sup>1,&#42;</sup>

<sup>1</sup>The University of Texas at Arlington &nbsp;|&nbsp; <sup>2</sup>University of Cambridge &nbsp;|&nbsp; <sup>3</sup>King Abdullah University of Science and Technology  
<sup>&#42;</sup>Corresponding authors.

[![arXiv](https://img.shields.io/badge/arXiv-2612.11489-b31b1b.svg)](https://arxiv.org/abs/2612.11489)

---

## Overview

<p align="center">
  <img src="assets/framework.png" alt="CyclePair-EF Framework" width="96%">
</p>

**CyclePair-EF** estimates left ventricular ejection fraction (LVEF) from echocardiography videos by combining:
1. **Cardiac Cycle View Construction (CCVC)**: training-free cardiac period estimation and recurrent motion landmark anchoring from complementary appearance and motion cues, without segmentation or phase annotations.
2. **Ventricular Volume-Conditioned Prototype Pair Regression (VPPR)**: real-case prototype pairs organized with comparable end-diastolic volumes (EDVs) and distinct residual-volume ratios, combining bounded pairwise interpolation, EMA real-anchor synchronization, and EDV-conditioned soft routing.

---

## Release Status

- [x] Official test-set predictions (`EchoNet-Dynamic` $n=1,277$ and `EchoNet-Pediatric` $n=368$) and metric verification script (`evaluate.py`)
- [ ] Pretrained model weights & full training/inference source code (will be released upon publication)

---

## Main Results

| Dataset | Method | MAE ↓ | RMSE ↓ | MAPE (%) ↓ | R<sup>2</sup> ↑ |
|---|---|:---:|:---:|:---:|:---:|
| **EchoNet-Dynamic** ($n=1,277$) | **CyclePair-EF (Ours)** | **3.65** | **4.79** | **7.62** | **0.85** |
| **EchoNet-Pediatric** ($n=368$) | **CyclePair-EF (Ours)** | **3.86** | **5.34** | **8.11** | **0.79** |

---

## Quick Verification

Verify all overall and stratified LVEF metrics directly from the released test-set predictions:

```bash
pip install -r requirements.txt
python evaluate.py
```

### Repository Structure

```text
CyclePair-EF/
├── assets/
│   └── framework.png
├── predictions/
│   ├── echonet_dynamic_cyclepair_ef.csv
│   ├── echonet_dynamic_wo_vppr.csv
│   └── echonet_pediatric_cyclepair_ef.csv
├── evaluate.py
├── requirements.txt
├── LICENSE
└── README.md
```

> **Data Notice:** No raw echocardiographic videos or protected patient data are included in this repository. Please obtain the [EchoNet-Dynamic](https://echonet.github.io/dynamic/) and [EchoNet-Pediatric](https://echonet.github.io/pediatric/) datasets directly from Stanford EchoNet under their respective data use agreements.

---

## Citation

```bibtex
@article{wu2026cyclepairef,
  title   = {CyclePair-EF: Cardiac Cycle-Aware Prototype Reasoning over Ventricular Volume Changes for Left Ventricular Ejection Fraction Estimation},
  author  = {Wu, Yinhao and Chen, Chu and Zhou, Sheng and Li, Haiqing and Xu, Jian and Ma, Hehuan and Huang, Junzhou},
  journal = {arXiv preprint arXiv:2612.11489},
  year    = {2026},
  url     = {https://arxiv.org/abs/2612.11489}
}
```
