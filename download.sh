#!/usr/bin/env bash
# Download a model from the match into models/ and check its SHA-256:  ./download.sh ista|fable|stock|gptoss20|bonsai25|gemma12|qwen38|inkling2|qwen4full|r1d14|r1d7|r1d32|deepseek4|deepseek9orig|deepseek9|glimmer15|glimmer15bf16
set -euo pipefail
cd "$(dirname "$0")"; mkdir -p models
get() {   # repo, path in the repo, sha256, revision (default main)
  local f="models/$(basename "$2")"
  [ -f "$f" ] || { echo "downloading $(basename "$2")"; curl -fL --retry 5 -C - -o "$f.part" "https://huggingface.co/$1/resolve/${4:-main}/$2"; mv "$f.part" "$f"; }
  echo "checking $(basename "$2")"
  if command -v sha256sum >/dev/null; then echo "$3  $f" | sha256sum -c -; else echo "$3  $f" | shasum -a 256 -c -; fi \
    || { echo "The checksum differs from the file used in the match: the upload may have changed since December 2026."; exit 1; }
}
ngram() { get unsloth/Qwen4-35B-A3B-GGUF engram/Qwen4-35B-A3B-engram-IQ4_NL.gguf_file da740466adc6ca45106b7bb1612a6f47be3c0079364be382c299aa001287ba2b; }   # 11.5 GB
case "${1:-}" in
  ista)  get ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-00001-of-00002.gguf 6c9edd5ee7913f23bb57160408b0f9c7acf9d92354b84dcaba7bdbc0a0e5b033; ngram ;;            # 15.5 GB
  fable) get banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF-IQ4_XS.gguf 0b0380138afc7b992d0b6b1be3063d05e8f17a9a126689e6549c0f0d2a71816f; ngram ;;   # 19.7 GB
  stock) get lmstudio-community/Qwen4-35B-A3B-GGUF Qwen4-35B-A3B-Q4_K_M.gguf f471cd0986419792f35f7f8459f710490375c91eec7960a3a72bbde8fd50b88b ;;                                           # 36.1 GB
  gptoss20|gptoss20high) get lmstudio-community/gpt-oss-20b-GGUF gpt-oss-20b-MXFP4.gguf 65d06d31a3977d553cb3af137b5c26b5f1e9297a6aaa29ae7caa98788cde53ab ;;                                       # 12.1 GB
  bonsai25) get prism-ml/Ternary-Bonsai-2.5-27B-GGUF Ternary-Bonsai-2.5-27B-Q2_0.gguf 84496171ca79d4d33fb45612a2afd8303ec494baf916281023b7dc9cb3b3b9fa ;;                                  # 7.7 GB
  gemma12) get unsloth/gemma-4-12B-it-qat-GGUF gemma-4-12B-it-qat-UD-Q4_K_XL.gguf cc9ff072e0a8203429ed854e6662c17a6c2bc1e5dca5b475dd4736caaacbc165 f18012b8f690e563b7f872cb764b4cb3de90b14a ;;   # 6.7 GB, the June upload
  qwen38) get lmstudio-community/Qwen3.8-27B-GGUF Qwen3.8-27B-Q4_K_M.gguf e00082f779fa385cee8c68a3ec8833a75778cc87272240b942f74e0b8243e520 ;;                                               # 16.8 GB
  inkling2) get lmstudio-community/Inkling-2-Mini-GGUF Inkling-2-Mini-Q4_K_M.gguf dac3702abcb5684cbcb1fbd148d94b2d531283be974630ac61964d194db483de ;;                                                 # 17.5 GB
  qwen4full) for x in 1:395c2816afa6350a6ad980d892c562912962d59c3057bde68c186536ead23bf1 2:abb6e4ca93dbed61788cddb2d27e2c9d1f8b75997a86637c54a234b05d79bbb4 3:44bd68cdb9d018921156a0f8616163ca89876c37f61152f8ecb88f6496d11dc9; do
      get unsloth/Qwen4-35B-A3B-GGUF "BF16/Qwen4-35B-A3B-BF16-0000${x%%:*}-of-00003.gguf" "${x#*:}"; done ;;                                                            # 113 GB, needs 96 GB of memory
  r1d14) get lmstudio-community/DeepSeek-R1-Distill-Qwen-14B-GGUF DeepSeek-R1-Distill-Qwen-14B-Q4_K_M.gguf 4b90205bacb6938e72196dbb84cd2a79987b2f93efc270496832963e8d0f56af ;;   # 9.0 GB
  r1d7) get lmstudio-community/DeepSeek-R1-Distill-Qwen-7B-GGUF DeepSeek-R1-Distill-Qwen-7B-Q6_K.gguf b05e9a3c531cf0ff7ba3ab96c78bfdb68a664e50859ac1245d6322873ff21a7b ;;   # 6.3 GB
  r1d32) get lmstudio-community/DeepSeek-R1-Distill-Qwen-32B-GGUF DeepSeek-R1-Distill-Qwen-32B-Q4_K_M.gguf d0f0b016bb20e4e9f4978ef82123240a7f31750f675154e469664b8f292a0f1a ;;   # 19.9 GB, run on a Mac Studio
  deepseek4) get mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic.i1-Q4_K_S.gguf 91cabe9561127ba98dfed2125d9f5dd79af6882ded94e50e30e68b083cd823fc ;;   # 2.6 GB
  deepseek9orig) get Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B-MTP-GGUF DeepSeek-V4-Pro-Qwen3.5-9B-MTP-Q4_K_M.gguf afa0567da6353443c40b2560c20f52ed743a7a105dedf288fb26be00fb78e176 ;;   # 5.8 GB
  deepseek9) get mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic.Q6_K.gguf a0abb45272377b819c80dcf666e32f5249e7afda1f22cd1bed930baa35a785da ;;   # 7.6 GB
  glimmer15) get meta-models/Muse-Glimmer-1.5-30B-GGUF Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf ded20b3bb3e98b9872a53e6e4c59b4b2e4c77d793c9559ac5c534d415addeb91 ;;   # 15.7 GB
  glimmer15bf16) get ggml-org/Muse-Glimmer-1.5-30B-GGUF Muse-Glimmer-1.5-30B-BF16.gguf 651f3e7ef198452db679b9c8d45f77a04dc74d8a8d60df0a569a4440044deecb ;;   # 55.7 GB, run on a Mac Studio
  *) echo "usage: ./download.sh ista|fable|stock|gptoss20|bonsai25|gemma12|qwen38|inkling2|qwen4full|r1d14|r1d7|r1d32|deepseek4|deepseek9orig|deepseek9|glimmer15|glimmer15bf16"; exit 2 ;;
esac
