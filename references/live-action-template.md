# 真人日系 I2VA 模板（user-approved style）

Source: a real-person dance-montage project (shots C–F were the approved reference style).

## 1. Skeleton: one Shot, nine blocks in a fixed order

```
For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.

integrated_multimodal_description: [Shot 1] {STYLE}; {COMP}. {ACTION} {PERFORMANCE} {BODY} {FACE} {CAMERA+LIGHT}

overall_soundscape: {SOUND}

non_diegetic_music: N/A
```

| Block | Fixed or per shot | What it does |
|---|---|---|
| STYLE | fixed | live-action texture, skin and grade |
| COMP | per shot | shot size + who + outfit + place + "keeping … exactly as in the first frame" |
| ACTION | per shot | timestamped physical choreography |
| PERFORMANCE | per shot | subtext, then expression in time order |
| BODY | fixed | identity lock, physics, expression rules, living background |
| FACE | fixed | focus + natural expression change |
| CAMERA+LIGHT | per shot | one camera move + where the light falls on her face |
| SOUND | per shot | 3–4 concrete physical sounds, no music |
| music | fixed | `N/A`; the BGM is added in the edit |

## 2. Fixed blocks (paste as-is)

**STYLE**
> Live-action, cinematic, shot on an ARRI Alexa cinema camera at 24 frames per second, a true real-world film with real people, natural youthful skin of a 21-year-old with fine real texture and a healthy soft glow, soft diffused light on her face, individual hair strands and flyaway hairs catching the light, real fabric texture, natural shallow depth of field, clean bright Japanese film look

**BODY**
> She stays exactly the same woman as in the first frame from start to end, the same face, hair and outfit. Every movement obeys real physics and anatomy: she shifts her weight before every step, her feet grip the floor and never slide, her head never turns more than about 60 degrees from her chest, her hair and fabric move a moment after her body, swing out with momentum, overshoot slightly when she stops and then settle under gravity. Her expression comes from what she feels, never a fixed posed smile: her smile rises and fades with her breath, her eyes narrow only when she really laughs, she blinks naturally. The background stays the same place for the whole shot and the people in it keep living their own moment at a natural pace.

**FACE**
> Her face stays in focus with clear eyes, and her expression changes naturally from moment to moment like a real person's.

## 3. Per-shot slots: how to write each one

### COMP
`a {medium-wide | medium | medium close-up} shot frames a young Japanese woman with {hair: color + length + bangs} in {each garment with color and material} {in/on place}, keeping her face, {3–4 concrete background objects from the keyframe} exactly as in the first frame`
- Do not describe her face; the image carries it. Spend the words on things that must not drift: the background objects and every person in frame.

### ACTION: the core of this style
- Write absolute time segments: `From 0 to 1 second … From 1 to 3.5 seconds … From 6.8 to 8.5 seconds …`. Use 3–5 segments covering the whole clip.
- Give each segment one main action with a count, e.g. `three light skipping steps` or `turns one full circle`.
- Write the physical cause and effect into every action:
  - Weight: `her weight shifting / rolling smoothly from foot to foot`, `knees bending to absorb the landing`.
  - Follow-through: `her hair bouncing a moment after each step`, `the sleeves fluttering out and falling back`, `flaring out and then settling`.
  - Costume limits: `the kimono keeping her steps short`, `the hoodie hem bunching on her thighs`.
- The first segment continues the pose in the keyframe, e.g. `lands from her playful kick`, `lowers her hand from her head`. The last segment ends in a calm held pose, e.g. `clasps her hands behind her back and points one toe forward`.
- For dance tempo, give one step about every 0.6 seconds and add `Every movement flows into the next without pauses or jerks.` (the B4 fix).
- Background people and animals get their own sentence with continuous behavior.
  - Example: `The pedestrian with the backpack keeps walking away…`
  - For animals, state that they are real, their size and their timing: `a real, normal-sized pigeon about 30 centimeters long and alive the whole time … at about 4.6 seconds it startles … flies up out of the frame to the left, and the rail is empty afterwards`.

### PERFORMANCE: subtext first, then expression in time order
1. **Open with one subtext sentence** that explains what she feels and why, not just "happy". Examples:
   - C: `She feels giddy like a kid again and a little embarrassed about it.`
   - D: `She is quietly absorbed in choosing a snack for herself.`
   - E: `She feels free and warm in the sunlight.`
   - F: `She is having fun with the friend photographing her.`
   - B: `She is playing along with the rhythm in her head, not performing for anyone.`
2. **Tie each expression to a moment in the ACTION**, such as "while skipping", "on the clap" or "after the turn". Let breathing and gaze carry most of it:
   - `lips slightly parted with quick light breaths`
   - `watches the ground`
   - `a little exhale through her nose`
3. **Order of a smile:** eyes soften or narrow first → cheeks lift → lips part, `a glimpse of her upper teeth` at most → it eases back. Always write the closing beat, e.g. `the smile softens as she straightens up`.
4. **Add one body response to the smile**, such as `ducks her head and her shoulders lift`, `her shoulders lifting once` or `her thumb rubbing the bag`.
5. **Quiet shots** (D convenience store): no teeth at all; use `a faint private smile that comes and goes`.

### CAMERA+LIGHT
- Use one camera move and say how fast it is:
  - `The camera holds a static shot at the same distance for the whole shot.`
  - `The camera dollies backward at slow speed as she comes closer, keeping the same distance.`
  - `The camera is handheld with very slight natural movement, follows her from the side at slow speed and lowers smoothly with her as she crouches, ending at her eye level.`
- Always state the light falling on her face, matching the keyframe:
  - `Soft overcast daylight falls evenly on her face.`
  - `Soft dappled daylight under the trees falls evenly on her face.`

### SOUND
Write 3–4 physical sounds tied to the materials in the scene, e.g. `wooden sandals on the stone path`, `the crinkle of a snack bag`, `the hum of refrigerators`. No music.

## 4. Lessons learned (what failed in testing)

**Smile wording**
- Lists like "never show teeth / no wrinkles" → a frozen mask smile. Words like laugh, bursts out or showing teeth → a big forced grin. Both were rejected.
- Stacking many expression cues reads as unnatural. If the user wants "just a natural smile", collapse PERFORMANCE into the AN5 sentence: `She enjoys dancing and simply smiles naturally the whole time, a gentle relaxed smile like in the first frame, her eyes warm and calm.`

**Neck strain**
- Raising the arms overhead and looking up at the hands, or tilting the face high toward the sun, causes neck strain.
- The E2 fix keeps the head level, gaze toward the ground ahead, chin up only about 15 degrees, neck long and relaxed.

**Motion**
- Too many simultaneous actions (finger snaps + six steps + hips) plus arms frozen in the keyframe pose → stiff, jerky motion.
- The B4 fix: first let the arms relax (0–0.6 s), then do one flowing action at a steady tempo.

**Spins**
- Write a single direction with checkpoints: right side faces the camera at about 1.0 s, back at 1.4 s, front again at 2.2 s.
- Add `never stops halfway, never reverses and never starts a second turn`.

**Post-production**
- No smartblur or skin smoothing in post.
- Do not run SeedVR2 on these clips. Grade only, using the J-drama grade in the edit script.

## 5. Full example (shot C, approved)

The assembled prompt is in `examples/03_dance_C_alley_skip/video_prompt.txt`. Its per-shot slots are:

- **COMP:** a medium-wide shot frames a young Japanese woman with long straight black hair and bangs in a loose white knit sweater, a white pleated mini skirt and white socks in an old Japanese back alley, keeping her face, the blue sign, the stacked cardboard boxes and the parked bicycles exactly as in the first frame
- **ACTION:**
  - From 0 to 1 second she lands from her playful kick onto both feet, her knees bending to absorb the landing and her hair falling back onto her shoulders, and turns to face the camera.
  - From 1 to 3.5 seconds she skips toward the camera down the alley, looking at the ground ahead of her, three light skipping steps, each a small hop on one foot while the other knee lifts, her arms swinging naturally and her hair bouncing.
  - From 3.5 to 5.5 seconds she does a grapevine step sideways to her right: step, cross the left foot behind, step, then brings her feet together and claps once in front of her chest.
  - From 5.5 to 6.8 seconds she rises onto the balls of her feet and turns one full circle on the spot with her arms opened low, her hair and skirt flaring out and then settling.
  - From 6.8 to 8.5 seconds she stops, clasps her hands behind her back and points one toe forward, glancing down the alley.
- **PERFORMANCE:** She feels giddy like a kid again and a little embarrassed about it. While skipping she watches the ground, her lips slightly parted with quick light breaths. On the clap her eyes narrow first, then her cheeks lift and a small smile opens with a glimpse of her upper teeth, she ducks her head and her shoulders lift, her hair falling forward; the smile softens as she straightens up. After the turn she catches her breath with a little exhale through her nose and a shy, soft smile.
- **CAMERA+LIGHT:** The camera dollies backward at slow speed as she comes closer, keeping the same distance. Soft overcast daylight falls evenly on her face.
- **SOUND:** Light steps and small hops on asphalt, one hand clap, a distant bicycle bell and birds chirping in the alley.

**Other exemplars** are in this skill's `examples/` folder.

## 6. Chinese idea → slot quick map

| User says | Goes into |
|---|---|
| 人設、服裝 | COMP |
| 場景 | COMP |
| 動作、舞步 | ACTION (segment it, count it, add weight and follow-through) |
| 情緒、笑容 | PERFORMANCE (subtext sentence first) |
| 運鏡 | CAMERA |
| 光 | LIGHT |
| 聲音 | SOUND |
| 「自然就好」 | the minimal AN5 sentence |

