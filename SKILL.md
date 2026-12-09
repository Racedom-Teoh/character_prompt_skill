---
name: live-portrait-studio
description: 真人寫真工作室 — from one short scene description (usually Chinese), expand it into a detailed live-action Japanese-film-look person image, generate 3 candidates locally with Z-Image for the user to pick, then turn the chosen image into a detail-rich, smooth pi-H3 I2VA video. Ask back for missing essentials before generating. Use whenever the user describes a scene/person and wants a real-person (真人) photo, 寫真, 人物圖, 首幀, or "做成影片", e.g. "圖書館女孩戴眼鏡看書撥頭髮", "幫我做一個真人人物", "生三張給我挑", "選這張做影片". Not for 2.5D/anime, Ref2VA, or multi-shot storyboards (use ai-video / minimax / cinematic-director for those).
---

# live-portrait-studio：一個情景 → 3 張真人圖 → 挑一張 → 細節拉滿的影片

使用者寫一句情景，你負責四件事：
1. 補齊缺少的資訊。
2. 擴寫成固定結構的英文提示詞。
3. 在本機 ComfyUI 生成 3 張圖讓使用者挑。
4. 拿選中的那張做成影片。

每一步都要先看結果、驗收，再交給使用者。

**預設風格（每次都要遵守）**
- 質感是日系電影實拍：皮膚有毛孔、碎髮透光、布料紋路清楚、單一光源、淺景深。
- **不要明顯腮紅，不要油光。** 提示詞裡完全不出現 blush 這個字，一出現臉頰就會變紅。
- 表情要自然，不要假笑或面具笑。圖裡的表情一律寫平靜或專注，笑容交給影片做。
- 動作要流暢、細節要多，而且符合真實物理。

## 環境

| 項目 | 值 |
|---|---|
| ComfyUI | 環境變數 `COMFY_URL`（預設 `http://127.0.0.1:8188`）。若連不上，請使用者啟動 ComfyUI；不要自己結束任何程序。 |
| Python | 環境變數 `PY`，ComfyUI 用的那個 Python 或任何 Python 3.10+（用 bash 直接呼叫腳本，不要用 `python -`） |
| 腳本位置 | `~/.claude/skills/live-portrait-studio/scripts/` |
| 輸出 | 環境變數 `COMFY_OUTPUT` 指向 ComfyUI 的 output 資料夾；檔名是 `<prefix>_N_*.png` 或 `.mp4` |
| ffmpeg | 環境變數 `FFMPEG`（預設 `ffmpeg`），qc.sh 用 |
| 提示詞檔 | 寫在 session scratchpad |

## 步驟 0：檢查資訊夠不夠，不夠就反問

從使用者的情景中找出下面 8 項：

| # | 項目 | 範例 |
|---|---|---|
| 1 | 人物：性別、大約年齡、氣質 | 21 歲日本女生，文靜 |
| 2 | 髮型和髮色 | 黑長直、瀏海 |
| 3 | 服裝：顏色＋材質，加上配件 | 米白針織開衫＋白襯衫，圓框細金屬眼鏡 |
| 4 | 地點 | 安靜的圖書館 |
| 5 | 姿勢和正在做的事 | 坐著看書 |
| 6 | 景別和機位 | 側面中景 |
| 7 | 光線和時間 | 下午窗光 |
| 8 | 畫面比例 | 橫式 16:9（1280x704）或直式（704x1280） |

- **缺 1、4、5 任何一項就一定要問。** 這三項沒有合理的預設值。
- **其他缺的項目用預設值補上**，並寫在回覆裡讓使用者知道。預設值：
  - 年齡：21 歲日本女生
  - 景別：中景
  - 光線：自然窗光或日光
  - 比例：橫式
- 用 AskUserQuestion 一次問完（最多 4 題），每題的第一個選項放你推薦的預設值。
- 使用者說「你決定」時，就不要再問。
- 使用者已經說要做影片時，也要問清楚影片的動作和秒數。動作要分清楚是哪一側、哪一隻手，還有看不看鏡頭。

## 步驟 1：擴寫成圖片提示詞，生成 3 張

英文提示詞固定 5 段，照順序寫。先寫成中文人物檔案也可以，但送給模型的一定是英文。

1. **相機**
   - `A real film still shot on an ARRI Alexa cinema camera with a {35|50|85}mm lens, true live-action photography, not anime, not CG.`
   - 焦段：中景帶環境用 35mm，半身用 50mm，特寫用 85mm。
2. **人物固定段**（女性，照貼）
   > The woman is a cute Japanese woman about 21 years old, an adult with a youthful face, natural adult Japanese proportions, normal-sized eyes, a slim figure, very light natural Japanese makeup, her bare natural skin tone even and fair with only a faint natural warmth in her cheeks, a completely matte complexion with no shine on her nose, forehead or cheeks, soft natural lips.
   
   - 男性或其他年齡：只改年齡、性別、體型、妝容的字。保留 `faint natural warmth` 和 `completely matte … no shine` 這兩句。
3. **質感**
   > Real skin texture with fine pores, individual hair strands and flyaway hairs lit by the {光源}, real {布料} texture.
4. **單一光源**（光看起來真不真，關鍵在這段）
   > One consistent soft light source from {方向/窗/天空}, her face, hair rim light{, glasses reflections} and shadows all agree with it, soft shallow depth of field with blurred {背景物}, clean bright Japanese film look with subtle grain.
5. **畫面**
   > A {景別＋機位} in {地點}: a Japanese woman with {髮型髮色}{＋配件}, in {服裝顏色＋材質}, {姿勢與正在做的事}, {平靜/專注的表情}. {背景 2–3 個具體物件}, {時間與光}, {遠處 1 個路人在做什麼}.

**寫畫面段的規則**
- **替影片預埋道具。** 先想好影片要做的動作，把需要的東西放進圖裡，並寫明在哪一側。例如：
  - 要撥頭髮：`a long strand of hair on the side of her face nearest the camera falling forward across her cheek`
  - 要喝咖啡：杯子先放在手邊。
- **不要畫面裡的文字。** 寫 `Plain book covers with no lettering` 或 `signs with no readable text`，不然會出現亂碼字。
- **不要放和故事無關的人，也不要讓人物看鏡頭**，除非情景要求。

**執行方式**：把提示詞存成 `<scratchpad>/<name>_img.txt`，然後跑：
```bash
$PY ~/.claude/skills/live-portrait-studio/scripts/zt2i.py <scratchpad>/<name>_img.txt 人物/<name> 3 1280 704
```
直式把最後兩個數字改成 `704 1280`。每張約 10 秒，腳本會等全部做完並印出檔案路徑。

**驗收**：用 Read 逐張看，檢查：
- 有沒有腮紅或油光
- 手指數量對不對
- 眼鏡或配件有沒有變形
- 有沒有亂碼字
- 預埋的道具在不在、在不在對的那一側
- 光源方向是否一致

**交給使用者**
- 用 SendUserFile 一次送出 3 張（display 設 render）。
- 一句話點出每張的差異，並推薦最適合做影片的一張，說明原因，例如「只有第 1 張頭髮蓋住耳朵，比較好演撥頭髮」。
- 不滿意就只改一個變數再出 3 張，例如只改膚色寫法或光線。

**同一個人要出多張時**：挑定一張當定妝臉，其他張用 `scripts/qedit.py`（Qwen Edit 2511）鎖臉。圖 1 是新場景圖，圖 2 是定妝臉，提示詞寫：`Keep picture 1 exactly as it is … Only change the woman's face so it is exactly the same person as the woman in picture 2, at the head angle and with the expression of picture 1. Real photographic skin with fine pores and a completely matte finish, no shine. True live-action photo, not anime, not CG.`

## 步驟 2：選定的圖 → 細節拉滿的影片（pi-H3 I2VA）

提示詞的完整結構和範例在 `references/live-action-template.md`，**寫之前先讀一次**。結構摘要：

```
For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.

integrated_multimodal_description: [Shot 1] {STYLE}; {COMP}. {ACTION} {PERFORMANCE} {DETAILS} {BODY} {FACE} {CAMERA+LIGHT}

overall_soundscape: {3–4 physical sounds}

non_diegetic_music: N/A
```

**固定段（照貼）**

STYLE：
> Live-action, cinematic, shot on an ARRI Alexa cinema camera at 24 frames per second, a true real-world film with real people, natural youthful skin of a 21-year-old with fine real texture and a completely matte finish, soft diffused light on her face, individual hair strands and flyaway hairs catching the light, real fabric texture, natural shallow depth of field, clean bright Japanese film look

BODY：
> She stays exactly the same woman as in the first frame from start to end, the same face, hair{, glasses} and outfit. Every movement obeys real physics and anatomy: she shifts her weight before every step, her feet grip the floor and never slide, her head never turns more than about 60 degrees from her chest, her hands move smoothly with natural easing at the start and end, her hair and fabric move a moment after her body and then settle under gravity. Her expression comes from what she feels, never a fixed posed smile. The background stays the same place for the whole shot and the people in it keep living their own moment at a natural pace.

- 沒走路的鏡頭，刪掉 `shifts her weight before every step, her feet grip the floor and never slide`。

FACE：
> Her face stays in focus with clear eyes, and her expression changes naturally from moment to moment like a real person's.

**每鏡要寫的段落**

- **COMP**
  - 寫景別、人物、髮型、服裝、地點，最後加 `keeping her face, {配件}, {3–4 個背景物件} exactly as in the first frame`。
  - 不描寫臉，臉由首幀負責。
- **ACTION**
  - 按秒分段：3 秒分 3 段，5～9 秒分 3～5 段。每段只有一個主動作。
  - 寫明是哪一側、哪一隻手，例如 `her left hand, the hand nearest the camera`。
  - 寫清楚動作的路徑，例如 `in one slow continuous arc … glides back down along the same arc`。
  - 這段的最後一定加：`Every movement flows into the next without pauses or jerks, slow and unhurried like a real quiet moment.`
  - 收尾回到平靜的持續狀態，例如繼續看書，不要停在半空中。
- **PERFORMANCE**
  - 先寫一句她心裡在想什麼，例如 `She is absorbed in the book and the stray hair is only a small distraction.`
  - 再寫：
    - 嘴唇：安靜的鏡頭一定寫 `Her lips stay softly closed the whole time, her jaw relaxed`。沒寫的話，嘴巴會張開，看起來像在講話。
    - 視線停在哪裡、不看鏡頭。
    - 自然眨一次眼。
    - `her chest rises and falls with slow, quiet breaths`
  - 要笑的話，照 eyes soften → cheeks lift → corners of mouth curl → eases back 的順序寫。不寫 laugh 或 teeth 這類字。
- **DETAILS**（細節拉滿，從下面挑 4–6 項，每項都要具體寫出）
  - 布料受力，例如 `the knit cuff sliding a little down her wrist`
  - 髮絲跟隨與透光，例如 `a few fine hairs lifting and catching the window light before they settle`
  - 手上道具的反應，例如 `its pages flexing slightly`
  - 配件，例如 `the fingertips passing behind the arm of her glasses without moving them`、`the reflection in her glasses shifts slightly`
  - 環境粒子或光，例如 `fine dust drifts slowly in the window light`、樹影晃動、蒸氣
  - 背景的人做一個小動作，例如 `the student in the background turns a page`
  - 手放下時的形狀：`the palm relaxed and the fingers softly curved`。沒寫的話容易握成拳頭。
- **CAMERA+LIGHT**
  - 只用一種運鏡，安靜的鏡頭預設 `holds a static shot`。
  - 再加 `{光} falls evenly on her face with no shine on her skin`。
- **SOUND**：寫 3–4 個物理聲音，例如髮絲摩擦、翻頁、空調聲、遠處腳步。不放音樂。

**執行方式**：把提示詞存成 `<scratchpad>/<name>_vid.txt`，預設出 2 個種子：
```bash
$PY ~/.claude/skills/live-portrait-studio/scripts/i2va.py <scratchpad>/<name>_vid.txt <選定圖.png> <秒數> <name>_vid 2
bash ~/.claude/skills/live-portrait-studio/scripts/qc.sh <scratchpad> <輸出1.mp4> <輸出2.mp4>
```
- 解析度 1280x704，24 fps。3 秒約 1～2 分鐘。
- 長度 4–9 秒最穩，超過 9 秒要拆成多段。

**驗收**
- qc.sh 會為每支影片產生 8 格截圖並算出 jerk 值，數值越低越流暢。先用 Read 看 8 格截圖。
- 要看細節時，用 ffmpeg 擷取臉部和手的特寫來看。
- 檢查：
  - 臉是不是同一個人
  - 嘴巴有沒有張開
  - 手指、手形
  - 配件有沒有移位
  - 動作有沒有照分段完成
  - 有沒有看鏡頭
  - 是否有油光
- 兩條都送給使用者，推薦 jerk 較低、又沒有問題的那條。
- 誠實列出還存在的問題，以及下一步只改哪一處。

## 失敗對照表（實測得來）

| 現象 | 修法 |
|---|---|
| 臉頰很紅 | 拿掉 blush，改用 `faint natural warmth in her cheeks` |
| 臉上油亮 | 用 `completely matte … no shine on her nose, forehead or cheeks`，影片的 STYLE 和 LIGHT 也各加一次 |
| 嘴巴張開，像在講話 | 寫 `lips stay softly closed the whole time, jaw relaxed` |
| 手放下時握拳 | 寫 `palm relaxed and the fingers softly curved, comes to rest lightly` |
| 動作卡頓 | 減少動作、寫出弧線路徑和放慢收尾，加上 `flows into the next without pauses or jerks` |
| 假笑或用力笑 | 拿掉 laugh 和 teeth 這類字，只寫一句 `simply smiles naturally … gentle relaxed smile`，或照順序寫笑容 |
| 舉手過頭或仰臉，脖子很用力 | 不舉手過頭；抬下巴不超過 15 度 |
| 亂碼字 | 寫 `no lettering` 或 `no readable text` |
| 手伸向鏡頭時畫面自動放大推近 | 不要寫「袖子蓋滿整個畫面」，也不要用全畫面特寫當尾幀（FL2VA 一定會推近）。改成「鏡頭前有一片透明玻璃，她在擦玻璃」，再寫明鏡頭不動、頭、麥克風、架子大小位置不變、只有手臂在動。範例：`examples/streamer_glass_wipe_8s_prompt.txt` |
| 手指露出袖口 | 寫 `Her long sweater sleeve covers her hand like a mitten`，而且不要寫拉袖子的步驟；仍可能露出，跑 2 個種子挑一支 |
| 轉圈時倒轉或轉兩圈 | 寫單一方向，加上每個時間點轉到哪裡，再加 `never reverses, never starts a second turn` |

**後製**：不磨皮。2.5D 素材不要用 SeedVR2 放大，只調色。

## 範例（`examples/`）

- `01_library_girl/`：圖書館女孩（首幀圖、圖片提示詞、3 秒撥頭髮影片提示詞、成片）
- `02_streamer/`：直播主用衣袖擦鏡頭（首幀圖、圖片提示詞、5 秒影片提示詞、成片）
- `03_dance_A_wedding_spin/` ～ `08_dance_F_shrine_kimono/`：真人跳舞短片的 6 個鏡頭（首幀圖、影片提示詞、成片片段），C～F 是最推薦參考的風格
