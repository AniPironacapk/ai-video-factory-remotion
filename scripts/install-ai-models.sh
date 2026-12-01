#!/usr/bin/env bash
set -euo pipefail
root="${1:-/tmp/ComfyUI}"
download() {
  mkdir -p "$(dirname "$2")"
  curl --fail --location --retry 3 --continue-at - "$1" -o "$2.part"
  mv "$2.part" "$2"
  test -s "$2"
}
download https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5/resolve/main/v1-5-pruned-emaonly.safetensors "$root/models/checkpoints/v1-5-pruned-emaonly.safetensors"
download https://huggingface.co/h94/IP-Adapter/resolve/main/models/ip-adapter_sd15.safetensors "$root/models/ipadapter/ip-adapter_sd15.safetensors"
download https://huggingface.co/h94/IP-Adapter/resolve/main/models/image_encoder/model.safetensors "$root/models/clip_vision/CLIP-ViT-H-14-laion2B-s32B-b79K.safetensors"
download https://huggingface.co/lllyasviel/ControlNet-v1-1/resolve/main/control_v11p_sd15_openpose.pth "$root/models/controlnet/control_v11p_sd15_openpose.pth"
download https://huggingface.co/guoyww/animatediff/resolve/main/mm_sd_v15_v2.ckpt "$root/models/animatediff_models/mm_sd_v15_v2.ckpt"
