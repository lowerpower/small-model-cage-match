#!/usr/bin/env bash
# Download a model from the match into models/ and check its SHA-256:  ./download.sh ista|fable|stock|gptoss20|bonsai25|gemma12|qwen38|inkling2|qwen4full|r1d14|r1d7|r1d32|deepseek4|deepseek9orig|deepseek9|glimmer15|glimmer15bf16|qwen36|qwen36dense|gemma31|gemma31qat|gemma26|gemmae4b|bonsai1|glm47|opus27|qwen35s|muse30|glimmer15iq3|glimmer15iq2|cascade3|cascade3bf16|nemochonk|gemma12new|fableq8|laguna|sabinoema15|loyal6gb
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
  qwen36) get unsloth/Qwen3.6-35B-A3B-GGUF Qwen3.6-35B-A3B-UD-Q4_K_M.gguf ac0e2c1189e055faa36eff361580e79c5bd6f8e76bffb4ce547f167d53e31a61 ;;   # 22.1 GB
  qwen36dense) get lmstudio-community/Qwen3.6-27B-GGUF Qwen3.6-27B-Q4_K_M.gguf 33625d8dc3a5dd8d88c324d47db58561b11f7072816287078bfe58b4c55782f9 ;;   # 16.5 GB
  gemma31) get lmstudio-community/gemma-4-31B-it-GGUF gemma-4-31B-it-Q4_K_M.gguf 8f3479643461601703f717931e399cc440dbd5ada598c025d6296c8165d94be9 ;;   # 18.7 GB
  gemma31qat) get lmstudio-community/gemma-4-31B-it-QAT-GGUF gemma-4-31B-it-QAT-Q4_0.gguf 6f63619c9e33826a2a8ab195a344c79ecae7c82341d5567e28fd8863df056a7b ;;   # 17.7 GB
  gemma26) get lmstudio-community/gemma-4-26B-A4B-it-GGUF gemma-4-26B-A4B-it-Q4_K_M.gguf 84963bde792fe780d8ed421ef8d3dc803026192c79a08ff18d0296cad1c64e47 562a44d035896c21928aa001de303c19fec46136 ;;   # 16.8 GB, the April upload
  gemmae4b) get ggml-org/gemma-4-E4B-it-GGUF gemma-4-E4B-it-Q4_K_M.gguf 90ce98129eb3e8cc57e62433d500c97c624b1e3af1fcc85dd3b55ad7e0313e9f 1762c8e8713fa329fd1097249145f8a54e380703 ;;   # 5.3 GB, the July upload
  bonsai1) get lmstudio-community/Bonsai-27B-GGUF Bonsai-27B-Q1_0.gguf 71d6871836886267f39f1ac69b1b1dd8a783970708d7a189960112ed02978901 ;;   # 3.8 GB
  glm47) get lmstudio-community/GLM-4.7-Flash-GGUF GLM-4.7-Flash-Q4_K_M.gguf a53ccc46b2a48e4b29b97f1d5828902a9d8701e74c3f7c2f5331c136b66c728b ;;   # 18.1 GB
  opus27) get KittyCat9Lives/Qwen3.5-27B-Claude-4.6-Opus-Reasoning-Distilled-GGUF Qwen3.5-27B.Q4_K_S.gguf 1805c9e4ac813d390181fbd4dfb49cb7337ac524e85b3956b3f9df5c8d32104d ;;   # 15.6 GB, a byte-identical copy: Jackrong's repo no longer has this file
  qwen35s) get lmstudio-community/Qwen3.5-9B-GGUF Qwen3.5-9B-Q4_K_M.gguf cd76ec205963b3b33350093e6904d9de16c4e666fd104e1f632d25c7f15f2a13 ;;   # 5.6 GB
  muse30) get lmstudio-community/Muse-Glimmer-30B-GGUF muse-glimmer-30B-kquant-17gb.gguf 7e9b74b7c8875e9e265695df9613bf6290f2392e479ce740495a129019c488d8 528a2e75f558c828e7decb07fb4526d57ff7e9da ;;   # 16.8 GB, the August upload
  glimmer15iq3) get magnitudedev/Muse-Glimmer-1.5-30B-GGUF IQ3_XXS/Muse-Glimmer-1.5-30B-IQ3_XXS.gguf f2e16f3fdda411b990fb04526c3515382f00a2fe6e30a0e3bfeeebdb2afc8f98 ;;   # 11.3 GB
  glimmer15iq2) get magnitudedev/Muse-Glimmer-1.5-30B-GGUF IQ2_XXS/Muse-Glimmer-1.5-30B-IQ2_XXS.gguf 2d4db48ba22cf7182cb9933c182e950f9e4d90fc034c7b83c5ae41be34a92d49 ;;   # 8.6 GB
  cascade3) get mradermacher/Nemotron-Labs-Cascade-3-30B-A3B-GGUF Nemotron-Labs-Cascade-3-30B-A3B.Q4_K_S.gguf 80a08b4d3018154be419ca75b24042629108a0f4b9d7a548db1eeb039ce546a6 ;;   # 21.9 GB
  cascade3bf16) echo "There is no GGUF to download: convert Nvidia's weights yourself, as the Cascade 3 section of README.md says."; exit 2 ;;
  nemochonk) for x in 1:6ec65a7884ab65aa334d30bdfd8f918a779ee9d35745221f1950abf883701392 2:9186494fce5b6b12c1dd8a3dfc8ce05d28cc10bd8b6d5e82c95be21d1b286c26; do
      get unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF "UD-Q8_K_XL/NemoChonk-Nano-95B-A7B-Preview-UD-Q8_K_XL-0000${x%%:*}-of-00002.gguf" "${x#*:}"; done ;;   # 58.1 GB, run on a Mac Studio
  gemma12new) get unsloth/gemma-4-12B-it-qat-GGUF gemma-4-12B-it-qat-UD-Q4_K_XL.gguf 90fd44e29e0d7cffeb0fd00dc73cfdab9ed0b0e95306ecf7821ea634c940c370 980b060c40a8539ac159e0501a3e0f66a6365af3 ;;   # 6.7 GB, the July upload
  fableq8) get banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF-Q8_0.gguf ea0c8acee4956d221c2f203792110028f823dcc4d6adf0991fff36909cde6fb0; ngram ;;   # 39.6 GB, run on a Mac Studio
  laguna) for x in 1:49ab96cc27e2198a076085a9c4316fae2316e0f21879568f097e11a204f3a9a2 2:f6a0356469e49f5918408c9d1d68eb8afd261c2228bde6ac9d537d14fa54cebf; do
      get lmstudio-community/Laguna-S-2.1-GGUF "Laguna-S-2.1-Q4_K_M-0000${x%%:*}-of-00002.gguf" "${x#*:}"; done ;;   # 71.2 GB, run on a Mac Studio
  sabinoema15) get sabicap/sabi-noema-1.5-GGUF sabi-noema-1.5-Q4_K_M.gguf fb1e6e524689e2fce023fcd0b2d44c5158059afd8bba42efad564414035fdaa8
      get sabicap/sabi-noema-1.5-GGUF llama_cpp_loopres.patch c350f12bfeb8b63703f90889020d7f2204fdd1a04db68043cc306fcd729c3f69 ;;   # 16.6 GB, plus the patch its llama.cpp needs (README)
  loyal6gb) get LoyalAI/loyal-6gb loyal-6gb.gguf fd6c4ab8bad7bd626b70c14fe139818b2501c54ced96130672afc01aed8ec079
      get LoyalAI/loyal-6gb runtime/llama-cpp-explicit-post.patch ca5c760cb0879a83279f9d0675892b1b8b9e0f7b62a736bb960a87f8784c39b6 ;;   # 6.2 GB, plus the patch its llama.cpp needs (README)
  *) echo "usage: ./download.sh ista|fable|stock|gptoss20|bonsai25|gemma12|qwen38|inkling2|qwen4full|r1d14|r1d7|r1d32|deepseek4|deepseek9orig|deepseek9|glimmer15|glimmer15bf16|qwen36|qwen36dense|gemma31|gemma31qat|gemma26|gemmae4b|bonsai1|glm47|opus27|qwen35s|muse30|glimmer15iq3|glimmer15iq2|cascade3|cascade3bf16|nemochonk|gemma12new|fableq8|laguna|sabinoema15|loyal6gb"; exit 2 ;;
esac
