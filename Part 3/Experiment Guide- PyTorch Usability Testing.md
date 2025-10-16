# Experiment Guide: PyTorch Usability Testing

Please follow the instructions carefully and record your process.

------

## Study Design

We design three tasks that represent the most common usability challenges: **environment setup**, **model construction**, and **execution and debugging**.
 Environment setup tests *accessibility*, since installation failures usually form the first adoption barrier.
 Model construction evaluates *learnability*, because building a model like VGG16 requires users to explore APIs and documentation.
 Execution and debugging assess *efficiency*, as training errors directly affect productivity and error recovery.

Together, these stages capture usability across the entire lifecycle.
 In each stage, participants record the required time, encountered problems, and consulted external resources, which provide both objective measures and subjective insights.

------

## Phase 1: Environment Setup

Participants install the designated framework and verify the installation by running a basic command:

**PyTorch:**

```
import torch
print(torch.__version__)
print(torch.rand(2, 3))
```

They record installation time, encountered errors, and consulted resources, covering issues such as version conflicts and dependency management.

------

## Phase 2: Model Construction

Participants refer to online resources to construct a **VGG16** model and confirm its correctness using framework-specific inspection commands:

- **PyTorch:** `print(model)`

They record the time spent, difficulties in defining modules, and ease of locating documentation or examples.

------

## Phase 3: Execution and Debugging

Participants train the VGG16 model on a small **CPU-compatible** public dataset for **at least three iterations**.
 The dataset should contain no more than tens of thousands of samples and can be loaded via built-in libraries (e.g., `torchvision.datasets`) or downloaded from other public sources.

Each iteration includes the following steps:

- **Forward Propagation:** Input one batch of data into the model to obtain predictions.
- **Loss Computation:** Compute the loss using the predictions and ground truth labels.
- **Backward Propagation:** Calculate gradients based on the loss.
- **Parameter Update:** Update model parameters using the optimizer.
- **Result Reporting:** Print the loss or accuracy on the screen.

Completing these steps counts as one iteration.
 Participants record the total time, encountered errors, debugging steps, and used resources, and they also note whether the framework provides helpful error messages.