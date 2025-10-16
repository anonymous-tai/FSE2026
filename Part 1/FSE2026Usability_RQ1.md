# Overview

This document presents the detailed measurement design and empirical data used in our **framework usability analysis**.  
The content is organized hierarchically into three levels: **Dimension**, **Evaluation Aspect**, and **Indicator**.  

Each *Dimension* corresponds to one of the five key perspectives of deep learning framework usability — *Model Ecosystem, Derivative Toolkits, Supporting Toolchains, Operator Coverage,* and *Core Features*.  
Under each dimension, we define several *Evaluation Aspects* (such as Availability, Vibrancy, Flexibility, etc.), each of which is further described through one or more *Indicators* that specify how usability is measured and compared across frameworks.  

For every indicator, this document provides:
- The **data collection process**, including the official repositories, documentation, and scripts used to extract data;  
- The **empirical results** or measurements, such as the number of supported operators, available toolkits, or documentation completeness;  
- Supplementary **notes and references** that clarify the measurement rationale and data provenance.  

Overall, this Markdown file serves as the complete and structured evidence base supporting our deep learning framework usability study.


| **Dimension** | **Evaluation Aspect** | **Indicator** |
|----------------|----------------------|----------------|
| **D1: Model Ecosystem** | Availability | Domain coverage (CV/NLP/Speech/Rec) |
|                       | Vibrancy | Citation count of framework papers |
|                       | Accessibility | Documentation completeness and release cadence of model hubs |
| **D2: Derivative Toolkits** | Coverage | Application domain coverage (CV/NLP/Recommendation/Large-scale training) |
|                             | Maintenance | Compatibility lag (time from framework release to toolkit update, per Year) |
|                             |              | Documentation completeness (API refs, tutorials, examples) |
| **D3: Supporting Toolchains** | Breadth | Number of official profiling/debugging/visualization tools |
|                               |           | Documentation completeness (guided tutorials, examples) |
|                               | Integration Depth | Integration depth (native vs. 3rd-party) |
|                               |                  | Usability proxies (steps to run profiling/debug task) |
| **D4: Operator Coverage** | Extensiveness | Total number of supported operators |
|                           | Adaptability | Hardware coverage (GPU/TPU/NPU) |
|                           |              | Transformer/quantization/sparsity ops |
|                           | Stability | Operator deprecation rate and backend consistency |
| **D5: Core Features** | Flexibility | Supported programming paradigms (dynamic/static/hybrid) |
|                       |              | Key features (autograd, JIT/graph compile, distributed APIs) |
|                       | Scalability | Parallelism coverage (data/tensor/pipeline/expert) |
|                       |              | Compilation support (XLA/Inductor/Graph Engine) |
|                       | Stability | Documentation/tutorials for core features |
|                       |              | Learning-curve proxies (quickstart steps, required configs) |
|                       |              | API maturity (breaking changes, explicit deprecation policy) |
|                       |              | Community activity (commit frequency) |


# Model Ecosystem

## Availability

### Domain Coverage (CV / NLP / Speech / Rec)
- **PyTorch:** No recommendation  
- **TensorFlow:** Supports all four domains  
- **MindSpore:** Supports all four domains  

## Vibrancy

### Citation Count of Framework Papers
- **PyTorch:** 61,368  
- **TensorFlow:** 42,566  
- **MindSpore:** 69  

**Notes:**  
- The PyTorch citation count is based on *PyTorch: An Imperative Style, High-Performance Deep Learning Library*.  
- The TensorFlow citation count is the aggregate of two seminal papers: *TensorFlow: Large-Scale Machine Learning on Heterogeneous Distributed Systems* and *TensorFlow: A System for Large-Scale Machine Learning*.  
- The MindSpore citation count is based on *Deep Learning and Practice with MindSpore*.  
- Citation data are retrieved from Google Scholar as of **August, 2025**.  

## Accessibility
- TensorFlow Hub provides the most complete documentation and frequent updates; PyTorch Hub moderately complete; MindSpore ModelZoo less frequently maintained.  


# Derivative Toolkits

## Coverage

### Application Domain Coverage (CV, NLP, Recommendation, Large-Scale Training)
- **PyTorch:** No large-scale training  
- **TensorFlow:** No large-scale training  
- **MindSpore:** Supports all four domains  

| Framework   | CV Toolkit   | NLP Toolkit             | Rec Toolkit | Large-Scale Training Toolkit |
|------------|--------------|------------------------|-------------|-----------------------------|
| PyTorch    | torchvision  | torchtext              | TorchRec    | None                        |
| TensorFlow | KerasCV      | KerasNLP               | TFRS        | None                        |
| MindSpore  | MindCV       | MindNLP / MindFormers  | MindRec     | MindFormers                 |

## Maintenance

### Compatibility Lag (Time from Framework Release to Toolkit Update, per Year)
- **PyTorch:** 16  
- **TensorFlow:** 13  
- **MindSpore:** 5.3  

#### Toolkit Commit Activity (2023–2025)
| Framework             | Toolkit                       | 2025 | 2024 | 2023 |
|----------------------|-------------------------------|------|------|------|
| **PyTorch**           | CV: torchvision               | 4    | 8    | 5    |
|                       | NLP: torchtext                | 0    | 4    | 5    |
|                       | Rec: TorchRec                 | 8    | 9    | 5    |
| **TensorFlow / Keras**| CV: keras-team/keras-cv       | 0    | 8    | 17   |
|                       | NLP: keras-team/keras-nlp     | —    | —    | —    |
|                       | Rec: tensorflow/recommenders  | 0    | 0    | 1    |
| **MindSpore**         | CV: mindspore-lab/mindcv      | 0    | 1    | 4    |
|                       | NLP: mindspore-lab/mindnlp    | 1    | 9    | 0    |
|                       | Rec: mindspore-lab/mindrec    | 0    | 0    | 1    |

### Documentation Completeness (API References, Tutorials, Examples)
- **TensorFlow / Keras:** Most complete; all three toolkits provide API + Tutorial + Example support  
- **PyTorch:** Best documentation for torchvision; torchtext and TorchRec weaker, especially for recommendation systems  
- **MindSpore:** All three toolkits have documentation, but Tutorials / Examples lack depth; overall medium quality  

**Notes:**  
| Framework              | Documentation / Homepage Link                                                                 |
| ---------------------- | --------------------------------------------------------------------------------------------- |
| **PyTorch**            | [torchvision](https://pytorch.org/vision/stable/) <br> [torchtext](https://pytorch.org/text/stable/) <br> [TorchRec](https://pytorch.org/torchrec/) |
| **TensorFlow / Keras** | [KerasCV](https://keras.io/keras_cv/) <br> [KerasNLP](https://keras.io/keras_nlp/) <br> [TensorFlow Recommenders (TFRS)](https://www.tensorflow.org/recommenders) |
| **MindSpore**          | [MindCV](https://mindspore-lab.github.io/mindcv/) <br> [MindNLP](https://github.com/mindspore-lab/mindnlp) <br> [MindFormers](https://gitee.com/mindspore/mindformers) <br> [MindRec](https://gitee.com/mindspore-lab/mindrec) |


# Supporting Toolchains

## Breadth

### Number of Official Profiling / Debugging / Visualization Tools
- **PyTorch:** 3  
- **TensorFlow:** 4  
- **MindSpore:** 3  

| Framework   | Profiling Tools            | Debugging Tools                   | Visualization Tools                        | Total |
|------------|----------------------------|-----------------------------------|-------------------------------------------|-------|
| PyTorch    | PyTorch Profiler (1)       | FX / TorchDynamo Debugging (1)    | TensorBoard for PyTorch (1)               | 3     |
| TensorFlow | TF Profiler (1)            | TF Debugger v2 (1)                | TensorBoard (1), TFMA (1)                 | 4     |
| MindSpore  | MindSpore Profiler (1)     | MindSpore Debugger (1)            | MindInsight Visualization (1)             | 3     |

### Documentation Completeness (Guided Tutorials, Examples)
- **PyTorch:** TensorBoard documentation excellent; Profiler also good; FX is low-level, not user-friendly  
- **TensorFlow:** Most complete; TensorBoard + Profiler + TFMA have high-quality tutorials; Debugger v2 examples fewer  
- **MindSpore:** MindInsight documentation system complete; Profiler documentation good; Debugger examples lacking; overall between PyTorch and TensorFlow  

**Notes:**  
The official documentation sources we investigated are listed below.

| Framework  | Documentation Links |
|------------|----------------------|
| **PyTorch** | [PyTorch Profiler](https://pytorch.org/tutorials/intermediate/tensorboard_profiler_tutorial.html)<br> [FX / TorchDynamo Debugging](https://docs.pytorch.org/docs/stable/torch.compiler_dynamo_deepdive.html) <br> [TensorBoard for PyTorch](https://pytorch.org/tutorials/recipes/recipes/tensorboard_with_pytorch.html)  |
| **TensorFlow** | [TF Profiler](https://www.tensorflow.org/guide/profiler)  <br> [TF Debugger v2](https://www.tensorflow.org/tensorboard/debugger_v2)  <br> [TensorBoard](https://www.tensorflow.org/tensorboard)<br> [TFMA (TensorFlow Model Analysis)](https://www.tensorflow.org/tfx/guide/tfma)|
| **MindSpore** | [MindSpore Profiler](https://www.mindspore.cn/mindinsight/docs/en/r1.6/performance_profiling_ascend.html) <br> [MindSpore Debugger ](https://www.mindspore.cn/mindinsight/docs/en/r1.9/mindinsight.debugger.html)<br> [MindInsight Visualization](https://www.mindspore.cn/mindinsight/docs/en/r1.9/index.html) |

## Integration Depth

### Integration Depth (Native vs. 3rd-Party)
- **PyTorch:** TensorBoard for PyTorch is 3rd-party (requires tensorboard installation; PyTorch provides hooks)  
- **TensorFlow:** TFMA maintained by TFX team but independent of main repo  
- **MindSpore:** Fully native integration via MindInsight  

### Usability Proxies (Steps to Run Profiling / Debug Task)
- **TensorFlow:** Easiest; profiling / debugging tightly integrated with training API and TensorBoard  
- **MindSpore:** Tools unified under MindInsight, but configuration steps more complex  
- **PyTorch:** Profiler usable; debugging features scattered across FX / Dynamo; experience worst  


# Operator Coverage

## Extensiveness

### Total Number of Supported Operators
- **PyTorch:** 2,657  
- **TensorFlow:** 1,436  
- **MindSpore:** 587  


**Notes:**  
An operator refers to the low-level primitives (Raw ops) of the framework, rather than higher-level layers or modules. The above data represent the deduplicated operators. 
The data sources we referred to are listed below. 

- **PyTorch**: Supported operators can be obtained through `pytorch_ops.py`.  
- **TensorFlow**: Supported operators are available at the following link:  
  [TensorFlow Raw Ops API Documentation](https://www.tensorflow.org/api_docs/python/tf/raw_ops)  
- **MindSpore**: Supported operators are available at the following link:  
  [MindSpore Ops API Documentation](https://www.mindspore.cn/docs/en/master/api_python/mindspore.ops.html)  

## Adaptability

### Hardware Coverage (GPU / TPU / NPU)
- **PyTorch:** NPU 702, GPU 1,811, TPU 1,375  
- **TensorFlow:** NPU 4, GPU 438, TPU 290  
- **MindSpore:** NPU 529, GPU 550, TPU 0  




**Notes:**  
The data sources we referred to are listed below.

- **PyTorch**: Hardware coverage can be obtained through `pytorch_hardware.py`.  
- **TensorFlow**: Hardware coverage is available at the following link:  
  [TensorFlow Hardware Coverage](https://www.tensorflow.org/api_docs/python/tf/raw_ops)  
- **MindSpore**: Hardware coverage is available at the following link:  
  [MindSpore Hardware Coverage](https://www.mindspore.cn/docs/en/master/api_python/mindspore.ops.html)  

### Transformer / Quantization / Sparsity Ops
- **Transformer:** All frameworks fully covered; PyTorch strongest ecosystem, TensorFlow optimized for TPU, MindSpore hardware-adapted  
- **Quantization:** PyTorch leading; TensorFlow strong in embedded / TPU; MindSpore functional but limited ecosystem  
- **Sparsity:** All limited; PyTorch community most active; MindSpore early stage  

## Stability
- TensorFlow shows the lowest operator churn and best backward compatibility; PyTorch evolves faster but remains stable; MindSpore occasionally deprecates operators during major releases.  


# Core Features

## Flexibility

### Supported Programming Paradigms (Dynamic / Static / Hybrid)
- **PyTorch:** Dynamic-first, static supplementary  
- **TensorFlow:** From static to dynamic, keeps graph optimization  
- **MindSpore:** Static-first, also supports dynamic  

### Key Features (Autograd, JIT / Graph Compile, Distributed APIs)
| Feature              | PyTorch                                                                                          | TensorFlow                                                                                      | MindSpore                                                                                  |
|--------------------- |-------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------|
| **Autograd**         | `torch.autograd` provides dynamic computation graph and backprop; flexible via `grad`, `backward()` | `tf.GradientTape` provides automatic differentiation under eager execution; also supports static graph (`tf.function`) | `mindspore.ops.grad` with Cell provides static graph differentiation; supports single / multi gradients but less flexible |
| **JIT / Graph Compile** | `torch.jit.trace` / `torch.jit.script` (TorchScript); `torch.compile` (PyTorch 2.0) dynamic graph compilation | `tf.function` + XLA compilation; static graph optimized; dynamic optional | Native static graph + `@jit`; supports graph compilation, operator fusion, parallel scheduling; flexible less than PyTorch |
| **Distributed APIs** | `torch.distributed` supports process groups, collective APIs, DDP, RPC, pipeline / tensor parallelism; DeepSpeed / Megatron integration | `tf.distribute.Strategy` unified API (`MirroredStrategy`, `MultiWorkerMirroredStrategy`, `TPUStrategy`) | `mindspore.communication` supports data / model / pipeline parallelism; optimized for Ascend NPU; weaker cross-hardware / eco |

## Scalability

### Parallelism Coverage (Data / Tensor / Pipeline / Expert)
- **PyTorch:** Most complete; ecosystem mature (Megatron-LM, DeepSpeed, FairScale)  
- **TensorFlow:** Data parallel strongest (TPU); tensor / pipeline / expert require external libs  
- **MindSpore:** All four natively; NPU optimized; GPU / community weaker  

### Compilation Support (XLA / Inductor / Graph Engine)
- **PyTorch:** Inductor-based, dynamic graph + compilation fusion  
- **TensorFlow:** XLA + MLIR / Grappler; optimal on TPU  
- **MindSpore:** Default static graph, GE + AKG bound to Ascend NPU  

## Stability

### Documentation / Tutorials for Core Features
- **PyTorch:** Autograd / distributed most complete  
- **TensorFlow:** Most complete overall  
- **MindSpore:** Covers all modules; limited tutorials  

### Learning-Curve Proxies (Quickstart Steps, Required Configs)
| Framework             | Quickstart Steps                                                      | Required Configs                                                                                                    |
|---------------------- |---------------------------------------------------------------------- |--------------------------------------------------------------------------------------------------------------------|
| PyTorch               | 3–4 steps: `import torch` → define `Tensor` → build `nn.Module` → `optimizer.step()` | Simple setup: pip / conda; CUDA / cuDNN manually aligned; distributed requires `torch.distributed.launch` or `torchrun` |
| TensorFlow / Keras    | 2–3 steps: `import tensorflow as tf` → define `tf.keras.Model` / `Sequential` → `model.fit()` | GPU: CUDA / cuDNN; TPU: extra runtime / Colab setup; distributed: specify `tf.distribute.Strategy`                     |
| MindSpore             | 4–5 steps: import `mindspore` → define `Tensor` → build `nn.Cell` → specify `Model` → `model.train()` | Ascend: CANN driver & toolchain; GPU: extra dependency checks; distributed: explicit communication backend (HCCL / MPI) |
### API Maturity (Breaking Changes, Explicit Deprecation Policy)
- **TensorFlow:** TF1 → TF2 biggest breaking changes; systematic deprecation  
- **PyTorch:** Stable after 2.0; migration docs complete  
- **MindSpore:** Frequent early changes; stable after 2.x  

### Community Activity (Commit Frequency per Year)
| Year | PyTorch | TensorFlow | MindSpore |
|------|---------|------------|-----------|
| 2023 | 12,581  | 16,771     | 17,420    |
| 2024 | 14,883  | 16,192     | 13,399    |
| 2025 | 9,626   | 10,011     | 8,298     |
