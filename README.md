# live-portrait-studio：真人寫真工作室（Claude Code skill）

只要描述一個情景，例如「圖書館女孩戴眼鏡看書，把頭髮撥到耳後」，Claude 會：

1. **補齊資訊**：情景不夠詳細時（缺人物、地點或動作），先反問你。其他缺的項目用預設值補上，並告訴你補了什麼。
2. **出 3 張圖**：把情景擴寫成固定結構的英文提示詞，在你本機的 ComfyUI 用 Z-Image Turbo 生成 3 張日系電影感的真人圖，檢查過後給你挑。
3. **做成影片**：你選定一張後，用 MiniMax H3（pi-H3 I2VA）做成細節豐富、動作流暢的短片。每次出 2 個隨機種子，用逐格截圖和畫面跳動值驗收，再推薦比較好的一支。

**預設風格**
- 日系電影實拍質感：皮膚有毛孔、碎髮透光、布料紋路清楚、單一光源、淺景深。
- 沒有明顯腮紅，也沒有油光。
- 表情自然，不假笑。
- 動作慢而連貫，符合真實物理。

---

## 範例

### 範例一：圖書館女孩（3 秒）

> 情景：圖書館裡戴眼鏡的女孩坐著看書，把靠鏡頭那一側的頭髮撥到耳後，然後繼續看書。

| 首幀圖（Z-Image 生成） | 影片（pi-H3 I2VA） |
|---|---|
| ![首幀](examples/01_library_girl/first_frame.png) | ![影片預覽](examples/01_library_girl/preview.gif) |

- 圖片提示詞：[image_prompt.txt](examples/01_library_girl/image_prompt.txt)
- 影片提示詞：[video_prompt.txt](examples/01_library_girl/video_prompt.txt)
- 原始影片（有聲音）：[video.mp4](examples/01_library_girl/video.mp4)

### 範例二：直播主擦鏡頭（5 秒）

> 情景：在自家房間直播的女生，發現鏡頭有點髒，用毛衣袖子把鏡頭擦乾淨，有點不好意思。

| 首幀圖（Z-Image 生成） | 影片（pi-H3 I2VA） |
|---|---|
| ![首幀](examples/02_streamer/first_frame.png) | ![影片預覽](examples/02_streamer/preview.gif) |

- 圖片提示詞：[image_prompt.txt](examples/02_streamer/image_prompt.txt)
- 影片提示詞：[video_prompt.txt](examples/02_streamer/video_prompt.txt)
- 原始影片（有聲音）：[video.mp4](examples/02_streamer/video.mp4)

### 範例三～八：真人跳舞短片（6 個鏡頭）

一支 38 秒的真人跳舞成片，拆成 6 個鏡頭。每個鏡頭都是用首幀圖加上影片提示詞，以 pi-H3 I2VA 單獨生成，最後剪在一起。範例裡的影片是剪進成片的那一段，已經調過色、加了顆粒，沒有聲音。

這 6 段的寫法就是 `references/live-action-template.md` 的範本，其中 C～F 是最推薦參考的風格：動作分段清楚、笑容自然、身體會連動。

| # | 鏡頭 | 首幀圖 | 成片片段 | 提示詞 |
|---|---|---|---|---|
| 03 | A 婚宴轉圈 | ![](examples/03_dance_A_wedding_spin/first_frame.png) | ![](examples/03_dance_A_wedding_spin/preview.gif) | [video_prompt.txt](examples/03_dance_A_wedding_spin/video_prompt.txt) |
| 04 | B 街邊踩拍 | ![](examples/04_dance_B_sidewalk_pigeon/first_frame.png) | ![](examples/04_dance_B_sidewalk_pigeon/preview.gif) | [video_prompt.txt](examples/04_dance_B_sidewalk_pigeon/video_prompt.txt) |
| 05 | C 巷子跳跳步 | ![](examples/05_dance_C_alley_skip/first_frame.png) | ![](examples/05_dance_C_alley_skip/preview.gif) | [video_prompt.txt](examples/05_dance_C_alley_skip/video_prompt.txt) |
| 06 | D 便利店蹲下 | ![](examples/06_dance_D_store_crouch/first_frame.png) | ![](examples/06_dance_D_store_crouch/preview.gif) | [video_prompt.txt](examples/06_dance_D_store_crouch/video_prompt.txt) |
| 07 | E 街角開衫 | ![](examples/07_dance_E_corner_cardigan/first_frame.png) | ![](examples/07_dance_E_corner_cardigan/preview.gif) | [video_prompt.txt](examples/07_dance_E_corner_cardigan/video_prompt.txt) |
| 08 | F 鳥居和服 | ![](examples/08_dance_F_shrine_kimono/first_frame.png) | ![](examples/08_dance_F_shrine_kimono/preview.gif) | [video_prompt.txt](examples/08_dance_F_shrine_kimono/video_prompt.txt) |

---

## 需要的環境


| 項目 | 說明 |
|---|---|
| [Claude Code](https://claude.com/claude-code) | 這是 Claude Code 的 skill |
| [ComfyUI](https://github.com/comfyanonymous/ComfyUI) | 在本機跑，預設位址 `http://127.0.0.1:8188` |
| Python 3.10 以上 | 用 ComfyUI 內建的 Python 即可，腳本只用到標準函式庫 |
| ffmpeg | 驗收腳本 `qc.sh` 要用 |
| bash | Windows 可用 Git Bash |

### ComfyUI 模型

**生圖用 Z-Image Turbo（必要）**

| 類型 | 檔名 | 放在 |
|---|---|---|
| UNet | `z_image_turbo_bf16.safetensors` | `models/diffusion_models` |
| CLIP | `qwen_3_4b.safetensors` | `models/text_encoders` |
| VAE | `ae.safetensors` | `models/vae` |

**做影片用 MiniMax H3 / pi-H3（必要）**

工作流在 `scripts/pih3_api.json`，用到下面這些節點和模型。檔名和你本機的不同時，改 json 裡的檔名就好：
- 節點：`MiniMaxH3ImageToVideo`、`MiniMaxH3SigmaShift`、`MiniMaxH3MemoryEfficientSageAttentionPatch`、`Load LakonLab Adapter`、`pi-Flow Scheduler`
- 模型：
  - `minimax_h3_fl2va_pruned_int8_convrot.safetensors`
  - `qwen3vl_32b_minimax_h3_int8_convrot.safetensors`
  - `minimax_h3_video_vae_int8_convrot.safetensors`
  - `minimax_h3_audio_vae_fp32.safetensors`
  - `pi_h3_4step_adapter.safetensors`

實測在 RTX 4070（12GB）上，1280x704、3 秒的影片約 1～2 分鐘，8 秒約 3～4 分鐘。

**同一個人出多張時鎖臉用 Qwen-Image-Edit-2511（可選）**
- `qwen_image_edit_2511_fp8mixed.safetensors`
- `Qwen-Image-Edit-2511-Lightning-4steps-V1.0-bf16.safetensors`
- `qwen_2.5_vl_7b_fp8_scaled.safetensors`
- `qwen_image_vae.safetensors`

---

## 安裝

```bash
git clone https://github.com/Racedom-Teoh/character_prompt_skill.git ~/.claude/skills/live-portrait-studio
```

設定環境變數，可以寫進 `~/.bashrc`：

```bash
export PY="/path/to/python"                  # ComfyUI 用的 Python
export COMFY_OUTPUT="/path/to/ComfyUI/output" # ComfyUI 的 output 資料夾
export COMFY_URL="http://127.0.0.1:8188"      # 不是預設位址時才需要設
export FFMPEG="ffmpeg"                        # ffmpeg 不在 PATH 時改成完整路徑
```

重開 Claude Code 後，skill 會自動載入。

---

## 使用方式

在 Claude Code 裡直接描述情景即可：

> 咖啡廳窗邊的女生，捧著杯子看窗外

> 女主播看到鏡頭有點髒，用衣袖把鏡頭擦乾淨

Claude 會依序：反問缺少的資訊 → 生成 3 張圖給你挑 → 你說「用第 2 張做 5 秒影片」→ 生成 2 支影片 → 驗收後推薦一支。

也可以手動呼叫 `/live-portrait-studio`。

### 直接用腳本

```bash
# 文生圖：一次 3 張，1280x704（直式改成 704 1280）
$PY scripts/zt2i.py prompt.txt 人物/name 3 1280 704

# 圖生影片（I2VA）：5 秒，2 個隨機種子
$PY scripts/i2va.py video_prompt.txt first_frame.png 5 name_vid 2

# 首尾幀（FL2VA）：多加一個 LAST 環境變數
LAST=last_frame.png $PY scripts/i2va.py video_prompt.txt first_frame.png 5 name_vid 2

# 驗收：產生 8 格截圖，並算出動作流暢度（jerk 越低越順）
bash scripts/qc.sh ./qc out1.mp4 out2.mp4
```

---

## 檔案結構

```
SKILL.md                          # skill 本體：流程、提示詞固定段、驗收清單、失敗對照表
references/live-action-template.md# 影片提示詞的完整結構和寫法
examples/
  01_library_girl/                #   範例一：圖書館女孩撥頭髮
  02_streamer/                    #   範例二：直播主用衣袖擦鏡頭
  03～08_dance_*/                 #   範例三～八：真人跳舞短片的 6 個鏡頭
    （每個資料夾都有 first_frame.png、video_prompt.txt、video.mp4、preview.gif；01、02 另有 image_prompt.txt）
  streamer_glass_wipe_8s_prompt.txt#  擦鏡頭 8 秒「擦玻璃」寫法（畫面不放大）
scripts/
  comfy.py     # 呼叫 ComfyUI API：上傳、排隊、等待完成
  zt2i.py      # Z-Image 文生圖
  i2va.py      # pi-H3 I2VA / FL2VA
  qc.sh        # 截圖和流暢度驗收
  qedit.py     # Qwen Edit 鎖臉（可選）
  pih3_api.json# pi-H3 工作流
```

## 實測學到的重點

完整內容在 `SKILL.md` 的「失敗對照表」，這裡列幾個最常遇到的：

| 想要的效果 | 寫法 |
|---|---|
| 臉頰不要紅 | 提示詞裡不要出現 blush，改寫 `faint natural warmth in her cheeks` |
| 皮膚不要油亮 | 寫 `completely matte … no shine on her nose, forehead or cheeks` |
| 安靜的鏡頭嘴巴不要張開 | 寫 `lips stay softly closed the whole time` |
| 笑容不要用力 | 不寫 laugh 或 teeth，只寫一句自然的淡淡微笑 |
| 手伸向鏡頭時畫面不要自己放大 | 改寫成「鏡頭前有一片玻璃，她在擦玻璃」，並寫明背景大小位置不變 |
| 動作要順 | 每段只有一個動作，寫出弧線路徑，加上 `flows into the next without pauses or jerks` |

## 授權

MIT License，詳見 [LICENSE](LICENSE)。
