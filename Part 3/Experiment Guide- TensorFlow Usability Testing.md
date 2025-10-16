# Experiment Guide: TensorFlow Usability Testing

Please follow the instructions carefully and record your process.

------

## Phase 1: Environment Setup

1. Install the designated framework **TensorFlow**.
2. Test whether the installation works:

**TensorFlow:**

```
import tensorflow as tf
print(tf.__version__)
print(tf.random.normal([2, 3]))
```

If the above code runs successfully, the installation is complete.

Participants record installation time, encountered errors, and consulted resources, covering issues such as version conflicts and dependency management.

------

## Phase 2: Model Construction

1. Search online resources and construct a **VGG16** model.
2. Verify the correctness of the model structure:
   - **TensorFlow:** `model.summary()`

Participants record the time spent, difficulties in defining layers or modules, and the ease of locating documentation or examples.

------

## Phase 3: Execution and Debugging

1. Choose a small **public dataset** suitable for running the VGG16 model (search online if needed).

   **Requirements:**
    The dataset must be runnable on a **CPU** and contain **no more than tens of thousands of samples**.
    Participants may load it through built-in libraries (`tf.keras.datasets`) or download it from other online sources.

2. Train the model on this dataset for **at least three iterations**.
    Each iteration must include the following steps:

   - **Forward Propagation:** Input one batch of data into the model to obtain predictions.
   - **Loss Computation:** Compute the loss using the predictions and ground-truth labels.
   - **Backward Propagation:** Calculate gradients based on the loss.
   - **Parameter Update:** Update model parameters using the optimizer.
   - **Result Reporting:** Print the loss or accuracy on the screen.

Completing all the above steps counts as one iteration.
 Participants record total training time, encountered errors, debugging steps, and consulted resources, and note whether the framework provides helpful error messages.