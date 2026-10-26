# AxisKT

This repository contains the anonymous implementation of AxisKT for knowledge
tracing. The model combines per-knowledge-component states with a global causal
convolutional encoder to predict the next response at the question level.

## Project Structure

```text
AxisKT/
├── data_process.py      # data preparation entry point
├── train.py             # training entry point
├── evaluate.py          # evaluation entry point
├── model/AxisKT/        # model, data preparation, trainer, and kernels
├── utils/               # configuration, data processing, and training utilities
├── pixi.toml            # environment definition
└── pixi.lock            # locked package versions
```

## Environment

Use Pixi 0.79.x on Linux x86-64. Both environments use Python 3.12 and PyTorch 2.10.0.

```bash
# GPU, CUDA 12.8; requires a compatible NVIDIA driver and glibc >= 2.38
pixi install --locked
pixi shell

# CPU alternative
pixi install --locked -e cpu
pixi shell -e cpu
```

Run the following commands from the repository root inside the selected environment.

## Data Preparation

Supported datasets:

| Dataset | Command-line name |
| --- | --- |
| Algebra 2005–2006 (AL05) | `algebra2005` |
| Bridge to Algebra 2006–2007 (BR06) | `bridge2006` |
| EdNet-KT1 (EdNet) | `ednet_kt1` |
| ASSISTments 2009 (AS09) | `assistments09` |

Obtain raw data from the dataset provider and place it under `data/<dataset>/raw/`.
The processors in `utils/data_process/` specify the expected files. For example,
ASSISTments 2009 expects `data/assistments09/raw/skill_builder_data_corrected_collapsed.csv`.

```bash
# Preprocess raw data
python data_process.py process -d assistments09
```

Processed files and metadata are saved to `data/<dataset>/`. Keep the preprocessing
settings and random seed consistent across training runs.

## Training

```bash
# Train AxisKT
python train.py -m AxisKT -d assistments09 --general.cloud_tracking false

# Train a specific fold
python train.py -m AxisKT -d assistments09 --data.fold 0 --general.cloud_tracking false

# Train all five folds sequentially
for fold in 0 1 2 3 4; do
  python train.py -m AxisKT -d assistments09 \
    --data.fold "$fold" --general.cloud_tracking false || break
done
```

Training outputs are saved under `runs/normal/`. Use `python train.py -m AxisKT --help`
for model and training options. Default parameters are starting settings, not a
claim of optimal hyperparameters.

## Evaluation

```bash
python evaluate.py --evaluate.run_dir /path/to/training_run
```

Evaluation loads `run_config.yaml` and `best_model.pth` from the training run.
Add `--general.device cpu` for CPU evaluation. Keep the processed data and metadata
consistent with training. Evaluation outputs are saved to the run's `evaluate/` directory.

Datasets, trained weights, and experiment outputs are not included. License notices
are provided in [LICENSE](LICENSE).
