#!/usr/bin/env bash
# Download a model from the match into models/ and check its SHA-256:  ./download.sh ista|fable|stock|gptoss20
set -euo pipefail
cd "$(dirname "$0")"; mkdir -p models
get() {   # repo, path in the repo, sha256
  local f="models/$(basename "$2")"
  [ -f "$f" ] || { echo "downloading $(basename "$2")"; curl -fL --retry 5 -C - -o "$f.part" "https://huggingface.co/$1/resolve/main/$2"; mv "$f.part" "$f"; }
  echo "checking $(basename "$2")"
  if command -v sha256sum >/dev/null; then echo "$3  $f" | sha256sum -c -; else echo "$3  $f" | shasum -a 256 -c -; fi \
    || { echo "The checksum differs from the file used in the match: the upload may have changed since 15 Dec 2026."; exit 1; }
}
ngram() { get unsloth/Qwen4-35B-A3B-GGUF engram/Qwen4-35B-A3B-engram-IQ4_NL.gguf_file da740466adc6ca45106b7bb1612a6f47be3c0079364be382c299aa001287ba2b; }   # 11.5 GB
case "${1:-}" in
  ista)  get ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-00001-of-00002.gguf 6c9edd5ee7913f23bb57160408b0f9c7acf9d92354b84dcaba7bdbc0a0e5b033; ngram ;;            # 15.5 GB
  fable) get banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF-IQ4_XS.gguf 0b0380138afc7b992d0b6b1be3063d05e8f17a9a126689e6549c0f0d2a71816f; ngram ;;   # 19.7 GB
  stock) get lmstudio-community/Qwen4-35B-A3B-GGUF Qwen4-35B-A3B-Q4_K_M.gguf f471cd0986419792f35f7f8459f710490375c91eec7960a3a72bbde8fd50b88b ;;                                           # 36.1 GB
  gptoss20|gptoss20high) get lmstudio-community/gpt-oss-20b-GGUF gpt-oss-20b-MXFP4.gguf 65d06d31a3977d553cb3af137b5c26b5f1e9297a6aaa29ae7caa98788cde53ab ;;                                       # 12.1 GB
  *) echo "usage: ./download.sh ista|fable|stock|gptoss20"; exit 2 ;;
esac
