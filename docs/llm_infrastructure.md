# LLM Infrastructure Evaluation

## Hardware Audit
- **CPU**: Intel i5 (6th Gen). Suitable for CPU-only inference on small models and quantized 7B models with reduced throughput.
- **RAM**: 8 GB. This is the primary constraint. Prefer 3B–7B models in 4-bit or 5-bit quantization. Keep background apps minimal.
- **GPU/VRAM**: Intel HD Graphics 530 (no dedicated GPU). Assume CPU inference only.
- **Storage**: NVMe SSD. Good for model downloads and swapping.

## Model Mapping (Local)
The following assumes CPU-only inference with quantization (GGUF) and typical context sizes (2K–4K):

- **3B–4B models** (fastest on this system):
  - Llama 3.2 3B (you already have it in Ollama).
  - Gemma 3 4B (you already have it in Ollama).
  - Phi-3 Mini (3.8B).
- **7B models** (usable but slower; keep context small):
  - Mistral 7B Instruct.
  - Llama 3 8B (borderline on 8 GB; use 4-bit and small context).
  - Qwen2.5 7B Instruct.
- **13B+ models**: Not recommended on 8 GB RAM without heavy swapping; expect poor performance.

## Free/Generous Cloud LLM Provider Options (API)
These are commonly used for development and often provide a free tier or credits. Check current limits before production use.

1. **Groq** – free tier for fast inference on Llama/Mixtral variants.
2. **Together AI** – periodic credits and free-tier options for popular open models.
3. **Fireworks AI** – offers trial credits and free usage caps for certain models.
4. **OpenRouter** – aggregates providers and often gives small free credits on signup.
5. **Google AI Studio (Gemini)** – free tier for development and generous quotas.

## Recommended Local Models for Your System
Given your existing setup (Ollama + Llama 3.2 3B + Gemma 3 4B), the best local choice is:
- **Llama 3.2 3B** for speed and responsiveness.
- **Gemma 3 4B** for slightly stronger reasoning but slower responses.

## Detailed Usage Instructions (Local)
1. **Keep RAM free**: close heavy apps and browsers while running the model.
2. **Use smaller context**: 2K–4K tokens to avoid memory pressure.
3. **Prefer quantized models**: 4-bit GGUF or smaller Ollama variants.
4. **Batch short prompts**: keep prompt sizes compact for better latency.
5. **Monitor system**: if swap usage spikes, reduce model size or context.

## Next-Step Ready Statement
You can proceed using either **Llama 3.2 3B** or **Gemma 3 4B** via Ollama for the next tasks.
