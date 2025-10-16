# Experiment Guide: MindSpore Usability Testing

Please strictly follow the instructions and record the entire process.

------

## Phase 1: Environment Setup

1. Install the specified framework **MindSpore**.
2. Verify the installation by running the following commands:

**MindSpore:**

```
import mindspore
from mindspore import Tensor
import numpy as np
print(mindspore.__version__)
print(Tensor(np.random.randn(2, 3)))
```

If the above code runs successfully, the installation is complete.

During this phase, record the installation time, the errors you encounter, and any external resources you consult (e.g., documentation, forums).
 Focus on problems such as version conflicts and dependency management.

------

## Phase 2: Model Construction

1. Search online resources to build a **VGG16** model in MindSpore.
2. Confirm that the model structure is correct using the following command:
   - **MindSpore:** `print(model)` or the corresponding API.

Record the time you spend, the difficulties you face when defining modules, and how easily you find the necessary documentation or examples.

------

## Phase 3: Execution and Debugging

1. Choose a small public dataset that works with a **VGG16** model.
    The dataset must be compatible with **CPU execution** and contain **no more than several tens of thousands of samples**.
    You can load it through `mindspore.dataset` or download it from other online sources.

2. Train the model on this dataset for **at least three iterations**.
    In each iteration, complete the following steps:

   - **Forward propagation**: Input one batch of data into the model to get predictions.
   - **Loss computation**: Compute the loss using predictions and true labels.
   - **Backward propagation**: Calculate gradients based on the loss.
   - **Parameter update**: Update model parameters using an optimizer.
   - **Result reporting**: Print the loss or accuracy on the screen.

   Completing all the above actions counts as one iteration.

During this phase, record the total time, the errors you encounter, the debugging steps you take, and the external resources you use.
 Also note whether MindSpore provides useful error messages or debugging hints.