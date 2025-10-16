
#gpu#gpu#gpu#gpu#gpu#gpu#gpu#gpu#gpu#gpu#gpu#gpu#gpu#gpu#gpu#gpu#gpu#gpu
#gpu#gpu#gpu#gpu#gpu#gpu#gpu#gpu#gpu#gpu#gpu#gpu#gpu#gpu#gpu#gpu#gpu#gpu
import io, yaml, torch

# ====== 0) 环境自检 ======
print("Torch version:", torch.__version__)
print("torch.version.cuda:", torch.version.cuda)
print("built_with_cuda:", torch.backends.cuda.is_built())
# 注：即使没有显卡，只要是 CUDA 版轮子，dispatcher 里也该能看到 CUDA 注册

# ====== 1) 读取你下载到本地的分母文件 ======
with open("native_functions.yaml", "r", encoding="utf-8") as f:
    txt = f.read()

docs = list(yaml.safe_load_all(io.StringIO(txt)))
entries = []
for d in docs:
    if isinstance(d, list):
        entries.extend([it for it in d if isinstance(it, dict) and "func" in it])

def op_base(func: str) -> str:
    # "add(Tensor self, ...)" -> "add"
    return func.split("(")[0].strip()

ops = sorted({op_base(it["func"]) for it in entries})

# ====== 2) 调度表查询（关键：加上 'aten::' 前缀） ======
CUDA_TOKENS = ("DispatchKey::CUDA", "DispatchKey::AutogradCUDA", "\nCUDA", " CUDA ")
COMP_TOKENS = ("CompositeImplicitAutograd", "CompositeExplicitAutograd")

has_cuda = set()
has_composite = set()
missing = set()

def has_any(s: str, tokens) -> bool:
    return any(t in s for t in tokens)

for name in ops:
    qual = f"aten::{name}"
    try:
        table = torch._C._dispatch_dump_table(qual)
    except Exception:
        # 有些 YAML 里的 schema 可能不在你这份二进制里（版本不一致）
        missing.add(name)
        continue

    if has_any(table, CUDA_TOKENS):
        has_cuda.add(name)
    elif has_any(table, COMP_TOKENS):
        # 没有显式 CUDA 内核，但有 Composite（通常可在 CUDA 上跑）
        has_composite.add(name)

total = len(ops)
cuda_native = len(has_cuda)
cuda_composite_only = len(has_composite - has_cuda)
cuda_any = len(has_cuda | has_composite)

print(f"分母（去重算子名）: {total}")
print(f"CUDA 原生内核     : {cuda_native}")
print(f"仅 Composite 可跑 : {cuda_composite_only}")
print(f"CUDA 可运行总数   : {cuda_any}")
print(f"未在当前二进制找到的 YAML 名（可能是版本不一致）: {len(missing)}")

# 如需导出明细：
# with open("ops_cuda_native.txt","w",encoding="utf-8") as f: f.write("\n".join(sorted(has_cuda)))
# with open("ops_cuda_composite_only.txt","w",encoding="utf-8") as f: f.write("\n".join(sorted(has_composite - has_cuda)))
# with open("ops_yaml_missing_in_dispatch.txt","w",encoding="utf-8") as f: f.write("\n".join(sorted(missing)))


#tpu#tpu#tpu#tpu#tpu#tpu#tpu#tpu#tpu#tpu#tpu#tpu#tpu#tpu#tpu#tpu#tpu
#tpu#tpu#tpu#tpu#tpu#tpu#tpu#tpu#tpu#tpu#tpu#tpu#tpu#tpu#tpu#tpu#tpu
import io, yaml, torch

# 1) 读取你本地保存的分母（建议固定到 v2.6.0 对应的 yaml）
with open("native_functions.yaml", "r", encoding="utf-8") as f:
    txt = f.read()
docs = list(yaml.safe_load_all(io.StringIO(txt)))

entries = []
for d in docs:
    if isinstance(d, list):
        entries.extend([it for it in d if isinstance(it, dict) and "func" in it])

def op_base(func: str) -> str:
    return func.split("(")[0].strip()

ops = sorted({op_base(it["func"]) for it in entries})

# 2) 在 Dispatcher 里查 XLA 内核（TPU 支持即 XLA 支持）
XLA_TOKENS = ("DispatchKey::XLA", "\nXLA", " XLA ")
COMP_TOKENS = ("CompositeImplicitAutograd", "CompositeExplicitAutograd")

has_xla = set()
has_composite = set()
missing = set()

def has_any(s, toks): return any(t in s for t in toks)

for name in ops:
    qual = f"aten::{name}"
    try:
        tbl = torch._C._dispatch_dump_table(qual)
    except Exception:
        missing.add(name)      # 版本不一致时可能缺
        continue
    if has_any(tbl, XLA_TOKENS):
        has_xla.add(name)
    elif has_any(tbl, COMP_TOKENS):
        # 只有 Composite（设备无关实现）；是否真能在 TPU 上跑需实机验证
        has_composite.add(name)

total = len(ops)
xla_native = len(has_xla)                              # TPU“声明式支持”
xla_composite_only = len(has_composite - has_xla)      # 仅 Composite
xla_any = len(has_xla | has_composite)                 # 广义可运行（需谨慎解读）

print("Torch version:", torch.__version__)
print(f"分母（去重算子名）: {total}")
print(f"TPU/ XLA 原生内核 : {xla_native}")
print(f"仅 Composite 可跑 : {xla_composite_only}")
print(f"XLA 可运行总数   : {xla_any}")
print(f"YAML 存在但本机缺: {len(missing)}")
