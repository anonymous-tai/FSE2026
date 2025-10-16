------

## 1. Inconsistent Module Placement of `Parameter`

**Description:**
 In PyTorch, the `Parameter` class belongs to the `torch.nn` module, while in MindSpore it is placed under `mindspore.common`. This structural difference causes inconsistency in interface organization and module navigation.

**Impact on Usability:**
 Developers familiar with PyTorch need to adapt to a different module layout in MindSpore, increasing the learning curve. Code migration between the two frameworks becomes harder because the module hierarchy differs, reducing code reusability and slowing down project transfer.

**Link:** https://gitee.com/mindspore/mindspore/issues/IC***UL

------

## 2. Device Management Mechanism Differences

**Description:**
 MindSpore manages devices through a context mechanism instead of embedding device attributes in Tensor objects. Consequently, the `x.device` property does not work, and developers must use `ms.context` to set and query device configurations.

**Impact on Usability:**
 Switching devices becomes cumbersome because developers must manually adjust context settings throughout the code. Retrieving device information is also less intuitive since it cannot be obtained directly from tensors, which reduces code readability and increases debugging effort.

**Link:** https://gitee.com/mindspore/mindspore/issues/IC***4C

------

## 3. Differences in Tensor Type Handling

**Description:**
 PyTorch supports multiple tensor types (e.g., `Tensor`, `LongTensor`, `FloatTensor`), while MindSpore unifies all tensors under a single `Tensor` class.

**Impact on Usability:**
 Developers need to perform explicit `dtype` conversions for type-specific operations, adding extra steps. Since all tensors share the same base type, users must manually check `dtype` to confirm the data type, which increases debugging and code comprehension complexity.

**Link:** https://gitee.com/mindspore/mindspore/issues/IC***EG

------

## 4. Duplicate `nn` Package Names

**Description:**
 MindSpore provides two similarly named but functionally distinct packages—`mindspore.nn` and `mindspore.mint.nn`.

**Impact on Usability:**
 The duplicated naming causes confusion when selecting APIs, leading to potential misuses and reduced development efficiency. Developers may accidentally import the wrong module or mix their usage during implementation.

**Link:** https://gitee.com/mindspore/mindspore/issues/IC***DY

------

## 5. Missing No-Gradient Annotation (`@with_no_grad`)

**Description:**
 MindSpore currently lacks an equivalent of PyTorch’s `@with_no_grad` decorator for disabling gradient computation conveniently.

**Impact on Usability:**
 Without a simple annotation, developers must manually manage gradient states, which complicates implementation and lowers both coding efficiency and runtime performance.

**Link:** https://gitee.com/mindspore/mindspore/issues/IC***E9

------

## 6. API Parameter Design Differences (`ms.ops.cat/concat`)

**Description:**
 MindSpore’s `ms.ops.cat()` and `ms.ops.concat()` use `axis` as a parameter instead of `dim` as in PyTorch. When users call these APIs with the PyTorch-style `dim` argument, error messages are unclear and provide little guidance.

**Impact on Usability:**
 Developers spend additional time searching documentation and debugging parameter mismatches, slowing problem resolution. Manual parameter conversion reduces code portability, and the lack of automated migration tools increases workload and maintenance cost.

**Link:** https://gitee.com/mindspore/mindspore/issues/IC***G0

------

## 7. Expression Differences in Tensor Operations

**Description:**
 Certain tensor operations differ in syntax across frameworks. PyTorch uses slicing (e.g., `None`) for dimension expansion, while MindSpore requires explicit calls such as `expand_dims()`. Similarly, PyTorch uses `.float()` for type casting, whereas MindSpore uses `.astype(dtype)`.

**Impact on Usability:**
 These syntax differences increase the cognitive burden when migrating code between frameworks. Developers must deeply understand PyTorch semantics before translating to MindSpore, which reduces intuitiveness and migration efficiency. A formal API conversion guide or tool would significantly improve usability.

**Link:** https://gitee.com/mindspore/mindspore/issues/IC***G6

------

## 8. Inconsistent Naming and Parameters in Common APIs

**Description:**
 Equivalent APIs differ in naming and parameter definitions across frameworks (e.g., `view().transpose()` in PyTorch versus `view().swapaxes()` in MindSpore, and `nn.Linear` versus `nn.Dense(has_bias)`).

**Impact on Usability:**
 Developers must repeatedly consult documentation or community posts to identify correct usage, which increases learning time and reduces productivity. The inconsistent semantics also decrease code readability and maintainability, raising the cost of migration and team collaboration.

**Link:** https://gitee.com/mindspore/mindspore/issues/IC***GC

------

## 9. Documentation Search Experience Issues

**Description:**
 The current MindSpore documentation search lacks precision and contextual understanding. Users suggest incorporating RAG-GPT or similar AI-based retrieval techniques to enhance documentation usability.

**Impact on Usability:**
 Developers struggle to locate relevant API references efficiently, wasting time and energy while troubleshooting. Poor search capabilities delay issue resolution and reduce overall development efficiency.

**Link:** https://gitee.com/mindspore/mindspore/issues/IC***I1

------

## 10. Unclear Documentation for `mindspore.numpy` and `mindspore.scipy`

**Description:**
 MindSpore does not clearly explain how `mindspore.numpy` and `mindspore.scipy` differ from their standard Python counterparts, nor how to convert between Tensors and NumPy arrays.

**Impact on Usability:**
 Developers face uncertainty in choosing which package to use for numerical computation. The lack of compatibility guidance forces users to experiment manually, increasing learning effort and reducing workflow efficiency.

**Link:** https://gitee.com/mindspore/mindspore/issues/IC***LB

------

## 11. Fragmented Model Repositories

**Description:**
 Multiple MindSpore-related repositories exist (e.g., MindFormers, MindNLP), and some official repositories contain empty model lists. This fragmentation makes it unclear which repository provides the authoritative model implementation.

**Impact on Usability:**
 Developers spend extra time locating proper tutorials and model references, often finding outdated or irrelevant materials. This inconsistency discourages adoption and increases onboarding difficulty for new users.

**Link:** https://gitee.com/mindspore/mindspore/issues/IC***LP

------

## 12. Lack of Concrete Examples for Performance Optimization Tools

**Description:**
 Tutorials for MindSpore’s performance analysis and optimization tools (e.g., `compare_tools`) rarely include executable code examples. Most documents only describe tool invocation rather than integration into real model scripts.

**Impact on Usability:**
 Without practical examples, developers struggle to integrate these tools into their workflows. Even though the tools are powerful, their usability suffers from insufficient documentation. Users waste additional time exploring how to use them correctly, increasing debugging and optimization costs.

**Link:** https://gitee.com/mindspore/mindspore/issues/IC***M2