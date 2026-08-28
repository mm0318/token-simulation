# 生成器验证器

生成器验证器用于检查已生成的引擎配置或 CLI 参数是否被后端运行时版本所接受。它旨在运行生成器后进行快速健全性检查。

## 验证内容
- TRT-LLM：通过加载 `tensorrt_llm.llmapi.llm_args.TorchLlmArgs` 验证 `agg_config.yaml`、`prefill_config.yaml`、`decode_config.yaml`。
- vLLM：通过使用 `vllm.engine.arg_utils.EngineArgs` 解析 CLI 参数验证 `k8s_deploy.yaml`。
- SGLang：通过使用 `sglang.srt.server_args.ServerArgs` 解析 CLI 参数验证 `k8s_deploy.yaml`。

## 使用方法（在对应的运行时镜像内执行）
TRT-LLM 运行时镜像：
```
python -m aiconfigurator/tools/generator_validator/validator.py \
  --backend trtllm \
  --path /path/to/results
```

vLLM 运行时镜像：
```
python -m aiconfigurator/tools/generator_validator/validator.py \
  --backend vllm \
  --path /path/to/results
```

SGLang 运行时镜像：
```
python -m aiconfigurator/tools/generator_validator/validator.py \
  --backend sglang \
  --path /path/to/results
```

## `--path` 含义（文件或目录）
- 文件：直接指向单个引擎配置 YAML（TRT-LLM）或 `k8s_deploy.yaml`（vLLM/SGLang）。
- 目录：指向具有预期布局的生成器结果根目录：
  - TRT-LLM：`agg/top1/agg_config.yaml` 以及 `disagg/top1/prefill_config.yaml`、`disagg/top1/decode_config.yaml`
  - vLLM / SGLang：`agg/top1/k8s_deploy.yaml` 和 `disagg/top1/k8s_deploy.yaml`

## 预期结果布局
- TRT-LLM：`agg/top1/agg_config.yaml`、`disagg/top1/prefill_config.yaml`、`disagg/top1/decode_config.yaml`
- vLLM / SGLang：`agg/top1/k8s_deploy.yaml`、`disagg/top1/k8s_deploy.yaml`
