# Children's Cartoon Muse Generation

> 2026-11-29: generation route changed by the user from Kaggle / MiniMax H3 Turbo to Muse's own video model. Do NOT use Kaggle, MiniMax, LTX, or any external video model as the primary route. The directory name `kids_cartoon_kaggle/` is legacy; this file now describes the Muse route.

## Plan the batch before you start it

- There is no Kaggle session, no GPU queue, no idle death after 30 minutes, no model download, and no 30-minute restart cost. Do not plan, quote, or wait for any of those.

- Gather every file, reference image and prompt before you start so a batch never waits on a missing input.

- Muse generates at most 6 videos per user message, so split an episode into batches of up to 6 and verify each batch before the next. Do the opening shot first (Gate 2), verify it, then continue with the remaining shots in batches. Multi-speaker shots use the shot/reverse-shot structure (about 5 short generations per shot: silent establishing, one close-up per line, silent closing), so a multi-speaker shot counts as several generations against the 6-per-message limit — plan batches accordingly.

- Quota is Muse's overall weekly usage, not a Kaggle account quota. Do not quote a Kaggle quota, account, or GPU hours.

- Never start a batch that waits on a user click.

## Write the episode script

- An episode is a sequence of shots. The first shot is the opening with no dialogue. The story shots each have 3 spoken lines. The final shot is the review lesson (see 'Ending with a review lesson' below), not a story shot — it teaches the episode's key words and sentences instead of carrying 3 story lines.
- Each episode follows five parts, in order, counted in shots rather than seconds (one shot = one model generation; see the duration rule below): opening hook (the crisis is already in progress, the first line is a reaction not a greeting), escalation (the problem gets worse or the first attempt fails, and by the end of this part the viewer knows the problem, the characters, and what to learn), question and answer (3 to 4 rounds, speaking while doing), reversal (an unexpected small turn), warm ending (the story closes, then the final shot is the review lesson in which one character re-teaches the episode's key words and sentences; see "Ending with a review lesson" below).
- Change the variant every 10 episodes to stay fresh: a new friend moves to town, a small misunderstanding, a small competition, or a small help.
- No core-word list: there is no 'core words' concept in this series. Do not invent, list, count, or require repetition of core words in the skill or in a script. Vocabulary comes from the dialogue itself.
- Core sentence patterns: 2 to 3 per episode, each 8 words or fewer, each repeated at least twice by different characters.
- Question and answer: at least 3 rounds per episode, and the questions are concrete (Where is...? What is this? Can you help me?), never abstract.
- Picture first, then dialogue: a new word is shown in the picture before the line names it.
- Quiz: each episode has one pinned-comment multiple-choice question testing an easy-to-confuse point of the episode's dialogue.
- Do not teach: no grammar rules, no phonetics, no sentences over 8 words, no negative vocabulary.
- Humor: use at least 2 of the 4 mechanisms in every episode: reversal, misunderstanding, exaggerated expressions, physical comedy (a small trip, water in the face, being tackled by a friend — a brief sting, then a laugh, no injury, nothing scary).
- Health red lines, checked on every episode: no violent ending (no one hit, hurt, or driven away), no scary pictures (no night, no monsters, no sudden loud sounds), no negative values (no mocking, no bullying, no lying that succeeds — a lie is always found out and apologized for), conflict comes from misunderstanding and character, never good versus evil, and the ending is always a review lesson in which one character re-teaches the episode's key words and sentences (see "Ending with a review lesson" below).
- Values are healthy and fun, never preachy. Each episode carries one small good quality (brave, friendly, sharing, honest, helpful) hidden inside the joke, never stated as a lesson.
- The series follows a full-day map. A kindergarten day runs from waking to bedtime in time order, then a day off follows. The same scene can produce many episodes with different small problems, words, and friends. Episode count has no cap.
- Day-off episodes follow the same pattern (one real-life scene each): park, supermarket, zoo, beach and swimming, grandma's house, birthday party, doctor, rainy day at home, picnic, library, bus, playground, crafts, snow day, New Year, and more.
- Mass production: each episode is 1 scene times 1 to 2 supporting characters times 1 sentence pattern times 1 story routine. Scene library (20): grass, orchard, river, wooden house, mushroom house, swing, stone bridge, hill, flower field, snow, beach, library, market, vegetable garden, pond, tree house, sports field, picnic spot, rainbow after rain, starry camp. Sentence-pattern library (30): Where is...? What is this? Can you help me? I can try! Don't worry! Let's go! Thank you! You are welcome! I'm sorry! It's OK! Look at this! I like it! Let's play! Be careful! Good job! See you! How are you? I'm fine! What's your name? My name is... Do you like...? Yes, I do! No, I don't! It's mine! Let's share! Wait for me! Come on! Hurry up! Great! Oh no! Story-routine library (12): new friend, small misunderstanding, small competition, small help, find something, birthday, rainy day, sick, share food, work together, lost, learn a new skill.
- A script document has: metadata (episode number, title, repeated sentence patterns, story line, announcement text, quiz question, shot duration rule), character set (the full appearance of every character in the episode, repeated in full in every shot's prompt), scene map (the fixed setting, layout, colors, light), and one entry per shot (each with animals, background, action and timeline, dialogue, prompt, and check points).
- The fixed setting for the morning episodes is Huihui's bedroom: a large light-wood bed on the LEFT with a blue blanket, a small light-wood table next to the bed with a round red alarm clock, a window on the RIGHT wall with white frame and light blue curtains mostly closed, a light-wood wardrobe beside the window, a light-wood door on the FAR RIGHT, a low light-wood bookshelf with colorful books near the door, three plush toys on the floor beside the bed, left to right: a beige plush bunny, a yellow plush duck, a blue plush starfish, always the same three in the same places, small framed children's drawings on the wall, a round soft warm-orange rug on the light-wood floor in the center. Wall warm cream, floor light wood, window shows a clear blue sky and a bright golden sun. Curtains closed means soft morning light through the gaps; curtains open means bright golden sunlight. The room layout and colors stay the same across the whole series so the characters never drift.
- Three gates, in order. Gate 1 (script): the script passes every rule in this section plus the political screen before any generation starts. Gate 2 (opening shot): the opening shot is generated and verified first (the opening crisis is visible from the first frames, no dialogue, and the opening action is correct) before the remaining shots are generated. Gate 3 (assembly): the assembled episode passes frame-by-frame check, ASR, and the political screen before delivery.

## Use Muse's own video model as the only model

- Use Muse's own video generation (`media.generate_video`) as the only model. Do not use Kaggle, MiniMax H3 Turbo, LTX-2.5, or any other external video model as the primary route.

- One shot = one Muse generation, EXCEPT for multi-speaker shots, which use the shot/reverse-shot structure (see "Multi-speaker shots" below): one shot = several short Muse generations (one per speaker per line, plus silent wide bookends), assembled with ffmpeg into one complete shot. A generation takes a prompt made of text plus image inputs (character reference images and, where needed, a first-frame still).

- Observed output, to verify on every clip: 1280x720, about 10 seconds per generation. There is no resolution choice in the tool (no 720p / 1080p / 4K option), so do not claim one and do not pad a 1280x704 file — that padding was for the old H3 route. There is also NO formal duration choice: every generation is about 10 seconds. Calculate each segment's intended duration from its line length and state it in the prompt (see "Duration" under "Multi-speaker shots"); the assembly trim enforces it.

- At most 6 videos per user message (successful calls only). A request needing more than 6 must be split across messages; never promise all 15 in one message.

- The speaking voice and lip movement are generated together by the model. Do not generate a silent picture and add separate dubbing as a finished shot.

## Write the prompt the Muse way

- One combined prompt per shot. Put the picture, the speaker order with voice anchors, the dialogue in quotes, the sound effects, and the ambient sound in the same prompt. There are no separate H3 structured fields (Scene/action, Spoken line, Language, Sound effects, Background music) in the Muse route.

- Dialogue is quoted exactly in the prompt, each line spoken once, and only the characters in the shot speak. Any introduction written before a quoted line can be spoken aloud by the model, so do not write introductions to the dialogue.

- Speaker order and voice anchors go in the prompt, for example "The goat speaks first, in a voice like young Nala... The tiger answers sleepily..., in a voice like young Simba..."

- The prompt carries the picture, the speaker order with voice anchors, the lighting sentences, and a fixed closing sentence such as "Fixed wide camera, no camera movement. No subtitles, no captions, no text on screen, no extra limbs, the goat stands on two legs." Adjust the closing sentence per shot. For the camera, use the stronger wording: "the camera is completely static and never moves, the framing NEVER changes: the wide shot stays wide from the first frame to the last frame, no zoom, no push-in, no pull-back, no cut to a close-up, the whole room stays in frame the entire time." The model still sometimes pushes in despite this, so verify the framing on every shot (see Verify).

- The lighting sentences must say warm, bright, even natural morning light: "Bright, even, warm natural morning light throughout the scene, no shadows, no dark corners, no vignette." plus "Pure saturated warm colors, clean bright high-definition look, sharp details." Do NOT write the word "flat" for lighting. (2026-11-29: the user chose warm natural light over flat; flat was the earlier rule.)

- Write sunlight as soft, diffused warm light spreading across the room, never as a hard directional sunbeam, strong directional light, or golden light beam as the main light. A soft patch of sunlight on the floor and a bright golden sun visible through the window are allowed. A hard beam conflicts with even lighting, and the model follows the more specific instruction. If the opening shot (Gate 2) comes out dark under warm light, report it and revert that shot to flat lighting with the user's approval; do not silently change the other shots.

- Sound effects follow the script. Do not ask the model for background music; music is added at assembly.

- Describe every animal in full in every shot's prompt, and keep only one of each animal in the whole episode.

- Write "exactly ONE rabbit" in the prompt, not just "one rabbit": the model produced a duplicate rabbit in Shot 3 v8 and v22. Write Ningning as "only slightly chubby, NOT very fat" and place that phrase AFTER the bipedal instruction, never before it. Never write "slim" before "bipedal": Shot 3 v7 and v25 both regressed her into a QUADRUPED real goat when "slim" came before the bipedal wording. **Every close-up prompt must name the setting (the bedroom, the wardrobe, the mostly-closed curtains, the bed) — Shot 4 v1's Ningning close-up named only her and the model put her outdoors on grass; Shot 4 v2 anchored the bedroom and she stayed in it.**

- Remove "standing" from the appearance block when the action is not standing, because appearance wording can override the action sentence.

- When a shot's scripted lines are short and the shot is long, the model tends to add improvised sounds before them. Guard with "each line spoken once" and "only these two characters speak" in the prompt. Whether to trim or keep any extra lead-in sound is the user's call.

- When a line names a concrete thing, the picture must show it. If the line says apple, an apple is visible in the picture. It does not have to be held in the hand. Do not let a line be spoken over an unrelated picture.

- In a sleepy scene, when a character is just woken up, the sleepiness must be visible in the action as well as the voice: slow heavy movements, eyelids barely open, a big yawn, rubbing the eyes, arms rising slowly overhead in a stretch. Never write energetic words such as "bright and energetic" in the same prompt as sleepiness, because they fight the performance. This applies only to sleepy scenes, not to other scenes.

## First frames and reference images

- Never use the previous shot's last frame directly as the next shot's first frame. For every shot from shot 2 onward, first regenerate an identical high-quality still from the previous shot's settled last frame with the image model, and use that regenerated still as the first-frame image input for the next shot.

- The regenerated still keeps the same characters, poses, positions, room and door, and only raises the quality to the reference-image standard: warm, bright, even natural light, clean saturated colors, sharp HD. Resize it to 1280x720 and show it to the user before the shot is dispatched. If the user does not answer within 1 minute, proceed on the assistant's own recommendation.
- Generate the still from the previous shot's settled LAST frame, never from an earlier still. Bridging from the previous shot's first-frame still was tried for Shot 4 and rejected by the user: it is not the last frame, and the characters come out wrong.
- **Curtains stay mostly closed until Shot 5:** still generations keep opening the curtains (Shot 4 still v1 came out with the curtains wide open and bright sunlight streaming in). Pin them with strong wording: "curtains stay mostly closed the whole time, they never open", "the curtains cover almost the whole window, only a narrow vertical gap in the middle", and "NO bright sunlight streaming through the window". Regenerate the still if the curtains open.
- Keep the last frame's composition and framing in the still. Do NOT widen a close-up last frame into a full wide room shot: the image model redraws the scene, moves the characters, and breaks continuity. If the last frame is a close-up, the next shot's first frame stays a close-up with the same composition.
- A character's size in the still must match how they look in the previous shot. Ningning drawn smaller than she appears in the previous shot was rejected by the user (Shot 4 still v1).
- Re-render the still as a sharp high-definition image (the image model outputs 2048x1152 natively). A frame taken from the video is soft; the still must be re-rendered crisply, with fine fur detail, clear eye highlights, and no blur or compression artifacts. (2026-11-29: the user asked for the Shot 4 first frame to be re-rendered in HD for this reason.) Method: generate a new HD still with the image tool, using the previous shot's settled last frame as the reference — NOT a direct upscale of the 1280x720 frame. The generated still matches the last frame's composition closely (verify it), but it is a new rendering, not the original pixels. (2026-11-29: the user asked whether the first frame is a direct HD render of the last frame; no decision yet on switching to direct upscaling.)

- The regenerated still gets closer to the reference look, but it cannot be pixel-identical to the last frame. Judge it by whether the characters, poses, and composition match and the quality is high, not by pixel equality.

- Put only characters present at the opening in the first frame.

- Check that the first frame expression matches the opening moment, with eyes closed when the character is asleep at the opening.

- Verify the first-frame image is actually passed as an image input before you generate, because a run without it generates text-only with the wrong opening.

- Pass reference images for every character who appears in the shot, together with the first frame. The first frame and the character images are both mandatory inputs for every shot. This replaces the earlier rule that reference images were only for characters who enter after the first frame.

- Use an end-frame still as an extra image input when a shot needs both ends anchored. The opening shot uses a first-frame still and an end-frame still of the same static wide shot (Huihui asleep, then sitting up with his paw on the alarm clock), per the user's approval. The opening push-in is done at assembly, not by the video model.

## Object permanence: nothing changes without a reason

- The scene must behave like the real world. Every object in the room is a fixed prop with a fixed place, and it stays there in every frame of every shot unless the script says a character moves it. No object moves, changes, disappears, or is replaced for no reason. Background drift is a failure, not a minor issue; a shot with prop drift is regenerated.
- Fixed props for Huihui's bedroom, identical in every shot of every episode: a large light-wood bed on the LEFT with a blue blanket; a small light-wood table next to the bed with ONE round red alarm clock on it; a window on the RIGHT wall with white frame and light blue curtains; a light-wood wardrobe beside the window; a light-wood door on the FAR RIGHT; a low light-wood bookshelf with colorful books near the door; a round soft warm-orange rug on the light-wood floor in the center; small framed children's drawings on the wall; and on the floor beside the bed, exactly three plush toys, left to right: a beige plush bunny, a yellow plush duck, a blue plush starfish. No other toys, no substitutes, no reordering.
- Every shot prompt names the fixed props in full, including the three plush toys by name, count, and position.
- The first-frame still and the end-frame still of a shot must show the identical room, the identical props in identical places, and the same camera framing. If the two stills disagree on any prop, regenerate the stills until they agree. Never dispatch a video from stills that disagree.
- Verify prop permanence on every checked frame: the alarm clock, the three plush toys, the furniture, and the drawings must be in the same places in the first, middle, and last frames.
- The beige plush bunny's eyes are two open round black dots in every frame: never closed, never curved lines. The bunny's eyes closed mid-shot in Shot 3 v1 and v2 despite the general "eyes open" wording; pin them as open dots in the prompt.

## Characters and picture style

- The style is 3D cute-pet animation, chubby round bodies, big round heads (head about 1/3 of body height), soft toy-like fur.

- Huihui is a white tiger: white fur with grey-black stripes, red vest with gold buttons open at the front, red shorts, big round deep-blue eyes. **His arms are SHORT and stubby, like a chubby cartoon child: his paws end at his waist, well above his shorts — his arms are only about 15% of his total height. Write "short stubby arms, his paws end at his waist" in every prompt.** He is about 7 years old, strong, boyish, brave, and friendly. His catchphrases are "I can try!", "Don't worry, I'm here!", and "We are friends!"

- Ningning is a white goat: white fur, pink dress and pink scarf, small horns, standing on two legs like a person. **Her arms are SHORT and stubby, like a chubby cartoon baby: her paws end at her waist (around her belly button), well above the hem of her dress — her arms are only about 15% of her total height, roughly HALF the length of a human child's arms. NEVER long arms hanging to her knees or thighs. Write "short stubby arms, her paws end at her waist, well above the hem of her dress" in every prompt — the model defaults to long human-length arms if this is not pinned (Shot 8 first-frame still v1–v3 all failed this to some degree: her arms hung to her knees/thighs instead of ending at her waist; the image model has a strong prior for long goat legs and resists the correction, so verify her arm length on every still and clip).** **She has NO beard, NO goatee, NO facial hair — her chin is CLEAN and SMOOTH white fur. She is a LITTLE GIRL goat. The video model adds a beard to a goat on its own (male-goat association) even when the character reference has no beard and the prompt says "NO beard" — see "Shot 5 lessons" below for the fix.** She is Huihui's younger sister, about 4 years old, gentle, curious, and she asks "why" — she is the one who asks the questions and Huihui answers. Her voice must be clearly a girl's voice, never a boy's.

- Tiaotiao is a white rabbit: white fur, long upright ears with pink inner ears, pink bow headband, red dress, standing on two legs. **Her arms are SHORT and stubby, like a chubby cartoon baby: her paws end at her waist, well above the hem of her dress. Write "short stubby arms, her paws end at her waist" in every prompt.** Only one white rabbit exists in the whole series.

- Zhuangzhuang is a grey-blue little elephant: plain grey-blue skin with subtle wrinkles (smooth skin, NOT furry), big floppy ears, long trunk in front, NO clothes and NO vest (deliberate), clearly bigger than the other animals, chubby round body, big round head, small round friendly eyes with highlights, friendly smile. Bipedal, standing on 2 legs, 2 arms.

- Pipi is a brown monkey: soft plush brown fur, red cap, long tail, no other clothes (deliberate), huge round eyes with highlights, chubby round body, big round head, small round ears. Bipedal, 2 arms 2 legs.

- Dudu is a brown bear: soft plush brown fur, round chubby body, yellow cap, no other clothes (deliberate), small round ears, huge round eyes with highlights, big round head, honey pot. Bipedal, 2 arms 2 legs.

- Qiuqiu is a brown hedgehog: soft rounded spines (cute 3D, NOT sharp), carrying a small red apple, no clothes (deliberate), huge round eyes with highlights, small round body, big round head, small round ears. Bipedal, 2 arms 2 legs.

- Huahua is a light brown deer: soft plush light brown fur, white spots, flower crown, no clothes (deliberate), huge round eyes with highlights, chubby round body, big round head, long legs but bipedal standing. Bipedal, 2 arms 2 legs.

- The adult characters (Mom, Teacher, Grandma, Doctor) have their voices anchored, but their appearance is NOT yet set. A new adult character's appearance must be shown to the user and confirmed before it is used.

- Every character's clothes are written out piece by piece in every shot's prompt, or the prompt states plainly that the character wears no clothes on purpose. Never leave clothing out.

- The character reference images are the gold standard for how each character looks. They sit in the same directory as this skill (huihui_char_ref.png, ningning_char_ref.png, tiaotiao_char_ref.png); download them with the skill. If a character has no reference image yet, regenerate it following the appearance descriptions in this section.

- Eyes are very large perfect circles, deep-blue irises, large black pupils, two white highlights. Eyebrows are thin, soft, slightly arched, never slanted.
- Huihui's irises are DEEP BLUE in every frame, never brown, never amber, never any other color. Shot 3 v2 failed this: his irises came out amber/brown in the close-ups. Write the deep-blue requirement in every shot's prompt.

- New characters are generated in the established set style. The user no longer needs to see each new character first.

- Follow the provided character reference image strictly. The reference is the gold standard for proportions: head about 1/3 of body height, the same face shape, the same body width. Do not make the head larger, the cheeks puffier, or the belly wider than the reference. 'Chubby' means exactly the reference's chubbiness, nothing more. Check head-to-body proportion against the reference image on every final shot, count limbs on every animal in every frame (never six legs), count each animal once, and check that a bipedal character stands on two legs like a person.

- The target look matches the character reference images: warm, bright, even natural light, clean colors, no shadows.

- Do NOT add anti-cinema prompt wording. Brightness, warm light, clean colors, and HD still stand.

## Dialogue and voice

- Dialogue is US Grade 3 level (8 to 9 year old native speakers). Every line is a complete natural sentence of 7 words or fewer, and its Chinese translation must be instantly clear to someone who does not read English. The rabbit's echo lines are the one exception: an echo is a single key word or a short repeated sentence asked back as a curious question ("Sunshine?", "I am up?").

- The vocabulary list must cover the dialogue's key words.

- Each story shot has 3 lines, except the opening shot, which has no dialogue, and the review-lesson shot, which teaches the episode's key words and sentences instead of carrying story lines.

- Voice anchors are all Lion King characters: Huihui is young Simba, Ningning is young Nala, Tiaotiao is Nala higher and more lively, Zhuangzhuang is young Pumbaa, Pipi is Timon, Dudu is young Mufasa, Qiuqiu is Zazu, Huahua is Nala gentler and more elegant. The adult characters are also anchored: Mom is Sarabi, Teacher is adult Nala, Grandma is older Sarabi, Doctor is Mufasa. The last three child characters are assigned by image inference and the user has the final say if they differ. Timbre and pitch come from the anchor alone, so put no pitch words in the anchors.

- Per-line delivery follows the script's emotion words (sleepily, excitedly, and so on), which take priority over the anchor's default mood.

- Tiaotiao's echo role (2026-11-29, user decision): from the moment she appears in the episode, the very small rabbit Tiaotiao always follows beside Ningning, clearly smaller than the goat, the smallest of the three. She is the teaching echo: she repeats what the others say, but only key words and complex sentences. A key word she asks back curiously as a one-word question ("Sunshine?", "Shoes?", "Pancakes?"); a complex sentence she repeats once in a wondering tone, as if thinking about what the other person said ("I am up?", "Thank you so much?"). The echo's delivery is always curious and wondering, never flat. Write the echo line in the prompt with her full voice anchor (young Nala, higher and more lively) plus "speaking curiously, wondering what she/he means".

- Voice requirements are mandatory in every dialogue shot's prompt, written out in full for each line in speaking order: who speaks, the voice anchor (Lion King character), and the emotion/delivery word from the script. Quote each line exactly once. Never leave the voice anchor or the delivery out of the prompt, and never write a dialogue prompt without them. The speaking voice and lip movement are generated together by the model; a line must be spoken in the anchor's voice with the scripted emotion, and in a sleepy scene the sleepiness must be in the voice itself, not only in the picture.
- Each character's lines must be in that character's own voice, clearly different from every other character's voice. Write "Each character speaks in their own clearly different voice, never the same voice for two characters" in the prompt, and name each voice as clearly a little girl's voice or clearly a little boy's voice with its anchor. Ningning and Tiaotiao are both young Nala, so separate them by pitch and energy: Ningning is young Nala sweet and clear, Tiaotiao is young Nala higher and more lively. Shot 3 v1 failed this: both lines sounded like the tiger's voice while the goat's mouth was moving. Shot 3 v3 fixed it (first line ~432 Hz, second line ~184 Hz).
- Only the speaking character's mouth moves for each line. Write it in the prompt: when the goat speaks, only the goat's mouth moves and the tiger's mouth stays still; when the tiger speaks, only the tiger's mouth moves and the goat's mouth stays CLOSED in a smile, her lips together, she does not move her mouth at all. Shot 3 v2 failed this: the goat's mouth moved during the tiger's line.
- A character's laughter must stay the SAME voice from the first giggle to the last, never changing halfway through. The general rule: laughter is pinned to the character's own voice, the same anchor as the speaking voice — Huihui laughs young Simba's laugh, Ningning laughs young Nala's laugh. Write it in the prompt: "he laughs all the way through in the SAME voice — young Simba's laugh, his own laugh, a high bright child's laugh from the first giggle to the last, never an adult voice, never a deep laugh, never any other voice." Shot 4 v2 failed this: the user heard Huihui's laugh change from a child's voice in the first half to an adult's voice in the second half, and measurement agreed — spectral centroid 2091 Hz in the early laugh, ~1243 Hz in the late laugh, while "Stop it" was bright again at 2113 Hz.
- Keep laughter SHORT: a brief giggle instead of sustained hard laughter (user decision 2026-11-29). Shot 4 v4's short giggle was consistent (centroid 1458 Hz early → 1410 Hz late), but the model added a second low-voiced laugh burst after the giggle — keep the words pinned and giggling sound effects out of the prompt, and verify the laugh timbre across the whole segment.

- Treat sleepiness as emotion in the performance, not as slower audio, and do not slow audio to 0.75x or 0.7x to fake a sleepy voice.

- In a sleepy scene, the voice itself must carry the sleepiness. A sleepy picture cannot substitute for a sleepy voice, so a clear wide-awake voice over sleepy pictures is not acceptable. This applies only to sleepy scenes, not to other scenes.

## Multi-speaker shots: shot/reverse-shot (分镜拍)

- **The problem (proven 2026-11-29, Shot 3):** when 3 characters talk in one frame, the model cannot keep only the speaker's mouth moving. Prompt wording alone does NOT fix it: 23 takes (v4–v26) were tried with "only the speaker's mouth moves", "closed-lip smile, lips pressed together", and per-line voice anchors, and every take introduced a new fault — the listener's mouth opened during the speaker's line, the goat turned into a quadruped, a duplicate rabbit appeared, or the camera pushed in. Each new take randomly introduced a new fault; the multi-take lottery does not converge. Deep research confirmed no text-to-video model reliably handles 3 cartoon animals talking in one frame (a binding problem, documented as officially unsolved for Seedance 2.0 and as open GitHub issue #395 for LTX).
- **The fix (user decision 2026-11-29, now the standing approach):** shot/reverse-shot. One complete shot is built as: (1) a silent wide establishing shot with all characters in frame; (2) one medium close-up per spoken line, showing ONLY the speaker (locked camera, no other character in frame, so only one mouth can ever move); (3) optional silent reaction shots of a non-speaker; (4) a silent wide closing shot with all characters in frame. The cuts happen inside the one complete shot. Never go back to 3-characters-in-one-frame for dialogue.
- **Do NOT generate the multi-cut shot as one generation:** the video tool declines a prompt describing internal cuts ("SHOT 1... CUT TO... SHOT 2...") — 3 attempts all declined (integrity_check_failed). Do NOT retry or reword around a declined generation. Generate each segment as a separate clip and assemble them with ffmpeg instead.
- **Assemble with ffmpeg:** (1) verify each clip first (frames + ASR + RMS speech timing); (2) trim each clip to its useful portion only — the line clip's speech burst, located from the RMS profile, NOT Whisper timestamps (unreliable); keep a short lead-in and tail around the burst; (3) normalize every clip to 1280x720 BEFORE concatenating, because the model sometimes returns portrait video (768x1120) from a portrait-derived first frame: use `scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720` on each video stream, then `trim`/`atrim`, then `concat=n=5:v=1:a=1`. Without the normalize step the concat fails with a resolution mismatch.
- **Never concatenate pre-encoded AAC audio segments directly.** Each segment's decoded AAC carries extra priming/padding samples that accumulate across segments and displace the audio (lines shift and spill into later segments). Decode each segment's audio to WAV, trim each to its exact duration, concatenate sample-accurately, then mux with the video.
- **Always pass `-y` and `-nostdin` to every ffmpeg call.** Without them a call that needs to overwrite a file waits on an interactive prompt and the build hangs.
- **When speeding up audio with atempo, put `-ss`/`-t` BEFORE `-i` (input-side seek).** Placing them after `-i` silently disables atempo, so the audio comes out at the original speed.
- **Check each settled shot's source video for pre-existing burned-in text before adding subtitle overlays.** If the source already has a burned-in caption, adding overlays on top duplicates the text and the lines overlap.
- **Duration (2026-11-29, user instruction):** the model has NO duration setting — every generation outputs about 10 seconds. So calculate each segment's intended duration from its line length and state it in the prompt: speaking time ≈ 0.45 seconds per word for a child speaking clearly (measured from Shot 3: 3 words ≈ 1.25s, 6 words ≈ 2.75s), plus 1 second for lead-in and tail (0.5s before the line, 0.5s after), rounded to the nearest 0.5s. Examples: "Tickling?" (1 word) → ~1.5s, round to 2s; "Wake up, brother" (3 words) → ~2.4s, round to 2.5s; "I need five more minutes, please" (6 words) → ~3.7s, round to 3.5s. Silent establishing and closing bookends are 1s each (user decision 2026-11-29). Write the duration into the prompt (e.g. "This is a 2.5-second clip"), and enforce it in assembly by trimming to exactly that length. The model may still output ~10s; the stated duration is the target, and the assembly trim is what makes the final video match it.
- **Speech rate (2026-11-29, user feedback "说话太慢了，不太正常"):** the model sometimes speaks far slower than the 0.45s/word the duration rule assumes — Shot 5 v1 Ningning and Huihui spoke at ~1.1s per word. Measure the speech rate on every line clip: take the RMS speech-burst duration and divide by the word count. Normal is ~0.45s/word; above ~0.7s/word is too slow and the user will hear it. Fix in this order: (1) regenerate the line with "speaking at a natural lively pace, not slow, the words come quickly one after another" added to the delivery (Shot 5 Ningning v2: 1.08 → 0.92s/word, and the stray laugh before the line disappeared); (2) if the regeneration is declined by the tool, speed the clip up in assembly with ffmpeg (`setpts=(PTS-STARTPTS)/1.3` on video + `atempo=1.3` on audio — pitch is preserved and ASR still hears the words correctly; Shot 5 Huihui "So bright!" went from 2.25s to 1.9s this way). Do not present a slow line as finished.
- **Echo repeats:** the model sometimes repeats an echo line ("Wake up?" then a second "Up?"). Fix it in assembly by trimming the segment to end before the repeat (e.g. trim to 2–4s to keep only the first "Wake up?"), rather than regenerating the clip.
- **Close-up stills must not distort the character:** cropping a non-16:9 region and resizing it to 1280x720 stretches the character horizontally (Huihui came out with a wide fat face in Shot 3). Use the full unstretched 1280x720 frame as the first frame, or crop a proper 16:9 region and scale it without changing the aspect ratio. Never resize a non-16:9 crop to 16:9.
- **Still frames cannot settle mouth discipline:** a frame can show a listener's mouth closed at that instant while it visibly moves during the line. Only the user watching the motion can judge it. Shot/reverse-shot removes the question entirely by putting only one mouth in frame per line.

## Opening, announcement, and music

- The opening shot has no dialogue: a crisis close-up, the announcement, at least 2 seconds of interval, then the protagonist's first silent physical reaction. The slow push-in on the opening shot is done at assembly, not by the video model.

- The shot after the opening is the hook: protagonist reaction plus the first three story lines. The first line is a reaction, not a greeting.

- Then comes the escalation: the problem gets worse or the first attempt fails. By the end of the escalation the viewer knows the problem, the characters, and what to learn.

- The announcement is a child's Chinese voice saying "跟着灰灰学英语：{episode title}", added at assembly with Chinese child TTS, never via the video model. Its duration is measured from that episode's title TTS, never fixed. The announcement text is overlaid CENTERED on the screen (gold with a dark outline), bilingual — the original language on top and English below it, shown at the same time — and both lines vanish exactly when the voice ends, never lingering into the next shot. At least 2 seconds of silent reaction follow before any story speech. The announcement sound is 80% of dialogue level. It is a brand sound, not lesson narration, and the no-narration rule still holds.

- Overlay text never overlaps dialogue: no title, announcement, or other overlay text may remain visible while a character speaks. Remove overlay text before the dialogue starts in that shot. The episode title is not overlaid on a dialogue shot.

- Background music is one continuous piece per episode, same style and speed, never changed between shots. Dialogue is 100%, music at normal volume is 25% (12dB below dialogue), and during dialogue it drops to about 3% (18dB below normal, 30dB below dialogue). Volume changes use 0.5-second fades, never hard cuts. The style is light, bright, gentle, piano-led, about 100 to 110 BPM. Music runs at normal volume for the opening and the ending review lesson, and is lowered during dialogue. When no suitable royalty-free track is available, the music may be an original piece composed and synthesized by the assistant — an original composition with no copyright issue.

## Assembly pacing

- Trim long silent stretches: the gaps between spoken lines should be short (target about 0.5 to 1 second). A silent stretch that is a visible story action (walking, jumping, picking something up) is shortened by speeding it up (for example 2x) so the action stays fully visible but the gap shortens — never delete the action, and never speed it up so much that it looks absurd.
- Reduce silent establishing and closing bookends (for example to about 0.5 seconds each) to tighten the pacing between shots.
- The 2-second interval after the announcement is a deliberate beat, not a gap to trim — keep it.

## Verify every shot yourself

- Never trust a report of resolution, pose, camera, transcription, or file size. Verify every shot yourself by extracting frames from the generated file.

- Extract frames and check for burned-in text on every frame, including the first frame of a no-dialogue shot, plus two legs, the action, and the characters.
- Check the camera framing on the first, middle, and last frames: the framing must not change. The model pushes in on its own even when the prompt says the camera never moves (Shot 3 v2 pushed in between t=2 and t=5, v3 between t=5 and t=6.5, and stayed close to the end). A shot whose framing drifts is regenerated.
- Check voice separation, not only the words: measure the pitch (F0 median) of each line's audio burst. The lines from different characters must sit clearly apart (Shot 3 v3: ~432 Hz for the girl's line, ~184 Hz for the boy's line). Two lines near the same fundamental mean one voice did both lines. Check the echo line too: it must be the rabbit's own high lively voice, not the voice of the character she is echoing. Check a laughing character's voice the same way across the whole laugh, not only at one moment, and against the character's own anchor voice: compare the early laugh with the late laugh (spectral centroid and high-frequency energy). Shot 4 v2 failed this: the laugh's centroid fell from 2091 Hz early to ~1243 Hz late, a child's laugh turning into an adult's laugh mid-shot.
- **CRITICAL CAVEAT (learned 2026-11-29 from the user's correction):** autocorrelation F0 suffers octave doubling on Huihui's boy voice — it read ~296–381 Hz on a line where the user confirms the voice is actually Huihui's correct boy voice (~150–200 Hz doubled). Do NOT conclude a voice is wrong from a high F0 reading alone; the user's hearing outranks the pitch number. Use F0 only to check that two lines are clearly separated, never as sole proof that a voice is wrong.
- Check the true last frame by extracting the frame at 9.9 seconds from the settled file. A screenshot taken mid-video is not the last frame: at 8 seconds Huihui is mid-line with his mouth moving and his eyes open, while the true last frame at 9.9 seconds has both characters' eyes closed. (2026-11-29: the user caught this with their own screenshot.)
- Check Huihui's eye color (deep blue) and the bunny's eyes (open dots) on every checked frame.

- Run ASR yourself on the generated clip. Whisper hallucinates on non-speech, so verify pauses with ffmpeg silencedetect (noise=-40dB, d=0.2, -v info).

- Confirm the generated file exists in the workspace media directory with a plausible byte count before you verify it.

- Acceptance: dialogue correctness is the ONLY hard standard. Eyes widening on waking is natural, not a defect. Close-ups and push-ins are not a hard requirement. Still hard: the mouth must genuinely move with the dialogue, there must be no burned-in text (never accept misspelled on-screen text and never hide it by cropping), and the characters and image must stay consistent. A prop slightly off is acceptable, so do not reshoot for a prop alone.

- Trim only the affected opening frames when the rest is clean, and trim only the minimum the user approved.

- If a clip comes out dark, report it and regenerate it; do not silently re-grade all shots.

- The assistant verifies each shot itself and regenerates automatically when a shot fails verification, within the 6-videos-per-message limit. Only the final whole episode is delivered to the user. Publication needs the user's explicit order.

- Check on a running generation and retry it yourself when it fails. Do not wait for the user to ask.

- The user is the final judge of the finished episode. A shot the assistant passes can still be rejected by the user, and that verdict stands.

- Keep generic rules in this skill and keep episode titles, script lines, shot counts and numbers in that episode's script.

## Do not retest what already failed

- Do not use Kaggle, MiniMax H3 Turbo, LTX-2.5, MultiTalk, or audio-driven video (A2V) as the primary route. The user chose Muse's own video model.

- Do not retest slowing audio to fake sleepiness, and do not retest feeding clean F5-TTS audio into CosyVoice to add sleepiness, because F5-TTS clones only the emotion already in its reference and CosyVoice instruction mode reads the instruction aloud or fails.

- Do not retest the multi-take lottery for multi-speaker mouth discipline: 23 takes of Shot 3 (v4–v26) with prompt wording alone never converged, each new take randomly introducing a new fault. Use shot/reverse-shot instead.

- Do not retest generating a multi-cut shot as one generation: the video tool declined it 3 times (integrity_check_failed) and must not be retried or reworded around. Generate the segments as separate clips and assemble with ffmpeg.

- Do not retest XTTS for child voice cloning. Five versions failed because it is trained on adult voices and clones a child's high pitch with a sandy, distorted sound.

- Prove any new mouth method on a single shot first and only then redo earlier shots with it.

- Never use a no-dialogue picture plus separate dubbing as a finished shot, because that route is retired.

## Delivery

- Settled files are the Muse outputs at 1280x720 (no padding). The next shot's first frame is a high-quality still regenerated from the settled file's last frame, never the last frame itself.

- Assembly splices the settled shots, burns bilingual subtitles, and mixes the announcement, dialogue, and music. Subtitles are burned in, centered lower, English on top in white bold with a black outline and a large size, Chinese below, each line 2 to 4 seconds and synced with the dialogue. An end card (such as a quiz card) is optional: if the user asks to remove it, remove it entirely and end the episode cleanly on the last shot, with the music fading out there — leave no trailing black or silence.

- Deliver the finished episode via Google Drive (the episode folder) and the home server video folder.

- A Word document goes with each episode (subtitle script first, then the vocabulary list), named by the episode title in simplified Chinese.

- Make two covers for each episode: a landscape cover (4:3) and a portrait cover (3:4). The background is generated from the episode's content (the scene and its key props) WITHOUT any text, and the episode title text is overlaid on top. The portrait cover is for the short-video platform's vertical feed (see 'Publishing to the short-video platform' below).

- Publish only on the user's explicit order, only on Monday, Wednesday, or Friday, in episode order.

- Every frame and every line passes the political screen: nothing unfavorable to Chinese politics and nothing Taiwan-related (country names are exempt, Taiwan is not). A hit stops the work and goes to the user.

## Publishing to the short-video platform

- Publish the finished episode to the short-video platform only on the user's explicit order, at the time they specify, following the publishing-day and episode-order rules in Delivery above.
- Upload through the platform's creator center in the browser. The user signs in when needed; the browser uses a saved login if one exists.
- Before anything is published or scheduled, show the user the exact post for approval: the video file, the cover, the exact caption text (including hashtags), and the publish time. Approval covers only what the user saw — a changed caption, cover, video, or time needs fresh approval.
- Select the series collection （合集） for the episode so it joins the series playlist. If no matching collection exists, do not create one — report it and leave the collection unset.
- Submit the portrait (3:4) cover for the short-video platform (its feed is vertical). If the platform allows separate covers for different displays, set the landscape (4:3) cover for the video page and the portrait (3:4) cover for the vertical feed; if it allows only one cover, use the portrait one.
- Select the most suitable tag with the most followers from the platform's suggested tags, and make sure it ends up in the selected state. The hashtags in the caption stay exactly as approved.
- Schedule the post for the time the user specified; do not publish immediately. Report back the scheduled time, the title, the cover, the collection, and the tag that was selected.
- Schedule at least 2 hours in advance — the platform rejects a scheduled time less than 2 hours away (Douyin: "supports scheduled publishing 2 hours from now and within 14 days"). If the user's requested time is less than 2 hours away, do not substitute another time on your own — save the post as a draft with everything set, and ask the user for a new time.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- No external video site is used for generation. Do not open Kaggle or a MiniMax notebook for this series.

## Alternatives for better results

- If a Muse clip fails verification, regenerate it with a corrected prompt or first frame, within the 6-videos-per-message limit. Do not switch to Kaggle as a fallback without the user's explicit order.

- Try a corrected prompt or first frame only when the picture is otherwise right; a prompt change does not cure a wrong character or a wrong action.


## EP2 rebuild (2026-11-29, user decision)
- Ningning's arms were drawn too long in every EP2 shot (hanging to her knees/thighs instead of ending at her waist, as in the reference image). Root cause: the skill's character text never specified arm length, so the model defaulted to long human-length arms. Fixed by writing the short-arm spec into every character description above and into every prompt. **Verify arm length on every still and clip: all three characters have short stubby arms with paws ending at the waist.** The user ordered a full EP2 rebuild from Shot 1 (2026-11-29 19:55), strictly following the skill's character descriptions.

## Shot 5 lessons (2026-11-29 to 2026-11-30, user rejections v1–v6, settled v7)
Shot 5 is the shot where the curtains OPEN — Ningning pulls them open while speaking "Good morning, sunshine!", then Huihui says "So bright!" shading his eyes. From Shot 5 on, the room is bright with golden sunlight. Every lesson below was learned from a user rejection and verified on frames before presenting.

- **The beard (the hardest lesson).** The video model adds a BEARD to Ningning on its own — a white goatee tuft under her chin — even when the starting still has no beard, the character reference has no beard, and the prompt says "NO beard, NO goatee, NO facial hair, her chin is CLEAN and SMOOTH white fur". Root cause: the word "goat" in the prompt triggers the model's male-goat association, and the "NO beard" instruction does not override it during animation. **The fix that worked (Shot 5 v8): do NOT write the word "goat" in a video prompt for Ningning. Describe her as "a white little animal" with "small curved horns and floppy ears" — the model then renders her with a clean smooth chin and no beard.** The image model DOES respect "NO beard" in stills, so stills can keep the word "goat"; but every VIDEO prompt for Ningning must avoid the word "goat". **Verify her chin on every still and every clip, at every second of a line segment — the beard appears during animation and is small enough to miss at a glance. Crop and enlarge the chin area when checking.** (Shot 4 verified beard-free, so this is not a problem in every shot — but it must be checked in every shot.)
- **Outfit drift (Shot 5 v2).** Passing the character reference image does NOT guarantee the model keeps the outfit: Ningning's line came back with a DARKER pink dress and NO scarf/bow, while the establishing showed the correct light pink dress + pink scarf. **Pin the outfit explicitly in every prompt: "LIGHT PINK dress with a PINK SCARF tied in a bow at her neck, the scarf is a prominent feature, it is tied around her neck and hangs down in a bow at her chest, the dress is LIGHT pink, NOT dark pink, NOT hot pink, NOT magenta, the scarf MUST stay on her neck throughout the whole clip, her clothes NEVER change".**
- **Size drift (Shot 5 v3–v4).** The video model enlarges a character ~15% during animation even when the starting still is correct (Ningning was ~300px tall in her line vs ~260px in the establishing). **The reliable fix: generate the line video from the previous segment's ACTUAL video frame (e.g. the establishing video's frame 0), not from a newly generated still. The model then preserves the character's exact size and clothes throughout the clip.** Measure heights against furniture (e.g. Ningning's head below the bed's side-rail top, ~60% of seated Huihui's height) on every segment.
- **Size jump from camera movement (Shot 5 v1).** A MEDIUM SHOT line lets the camera move closer during animation, making the character appear nearly twice as big as in the establishing. **The wide-shot guidance is SUPERSEDED — the current rule (see the framing rule after this section) is to prefer a MEDIUM SHOT with the characters large and the action still visible, not a far-back wide shot.**
- **Characters should occupy most of the frame — prefer medium shots over wide shots (Shot 8 v5, user instruction 2026-11-30).** The user said: "以后尽量跟第8镜一样人占更多的界面" — from now on, frame shots so the characters are LARGE in the picture, like Shot 8 v5, where Huihui, Ningning and Tiaotiao fill most of a medium shot. A wide shot where the characters are small in a big room is harder to read and more likely to have the model move all characters together. Use a MEDIUM SHOT (head and shoulders to waist, characters prominent, room visible but blurred behind them) for line segments, and a medium shot or medium-wide for establishing/closing, rather than a far-back wide shot. (Note: this reverses the Shot 5 v1 guidance that action lines must be wide shots — the Shot 8 experience shows a medium shot holds coherence better when the characters are the focus. For an action line where the action itself must be visible, e.g. tickling or opening curtains, use a medium shot that still shows the action, not a far wide shot.)
- **When someone speaks, make the SPEAKER large in the frame — and show multiple people together, large, when they can all fit (user instruction 2026-11-30 06:49).** The user said: "说话的时候尽量让说话的人[占更大面积]，多人可以是多个人同时展示到屏幕中更大的面积" — when a character speaks, the speaker should occupy a LARGE area of the screen; when several characters can be shown, show them ALL TOGETHER, each large, filling the screen. Do NOT isolate the speaker alone in a close-up when the others can be in frame too — a medium shot with all three characters large and together (like Shot 8 v5 and Shot 9) is better than a single-speaker close-up. The speaker is the one whose mouth moves; the others are in frame with CLOSED mouths, listening. This gives the viewer the speaker large AND the group together, which is both clearer and more natural. Cropping a character out of a line segment is only a fallback when that character renders broken and regeneration is declined (see the background-character lesson below) — it is not the default framing.

- **A declined line is a wording problem, not a still problem — reword it, don't retry it.** When one character's line is repeatedly declined while another character's line generates fine from the SAME still, the block is specific to that line's wording, not the still or the framing. Reword the line instead of retrying it unchanged. After two declines on one line, stop varying the same phrasing and offer short rewordings instead.
- **Three declines means change the line, not the variants.** If a line is declined three times in different wordings, stop trying variants of the same line and change to a different line entirely.
- **A scripted physical action gets its own silent segment AFTER the spoken lines.** The action clip carries no dialogue, so it is MUTED in assembly. The action's end frame becomes the closing still, so the next shot's first frame inherits the end state.
- **A user-made exception applies only where the user made it.** When the user explicitly makes an exception to a standing rule for one shot, that exception applies ONLY to that shot. Do not treat it as reopening the rule in general.
- **A decline is not always permanent — but only retry on the user's explicit request.** A line declined once can generate on a later retry; a single decline is not proof it can never generate. Do not retry a declined request on your own — only retry when the user explicitly asks for it.
- **Trim the breath before the line, not just the silence.** Raw line clips can carry a low sigh or breath before the line — a breathy onset that sounds sigh-like even when speech recognition hears the line correctly. Check line onsets at fine granularity and trim past the breathy onset. If the establishing still creates a pause-then-blip at the start, drop the establishing and start the video directly with clean speech. Verify by listening, not by speech recognition alone — recognition passes while the sigh is still audible to the user.
- **Ending with a review lesson (teaching ending).** One character stands alone before a blackboard listing the episode's key words and sentences with their meanings, and teaches each line with a pointer, pointing at the line being taught. The teaching pattern is two short phrases per item: first the item, then its meaning, with a brief pause between them.
- **The pointer must land on the line being taught — anchor it per line.** The model does not move the pointer to match the prompt; it keeps the pointer where the still has it. Generate a separate still for each line with the pointer at that line's height, and generate each teaching clip from its own still. The pointer still drifts downward across the shot and rarely lands exactly on the line — check the pointer position on every teaching clip.
- **If a connector word is mispronounced, drop it.** When the teaching sentence joins the two languages with a connector word and that word comes out wrong, change the pattern to two separate phrases (item, then meaning) instead of one joined sentence.
- **An English voice speaking another language mispronounces hard sounds — give a pronunciation hint.** Hard initials and tones get substituted by the nearest English sound. Add a plain-language pronunciation guide for the hard words (pinyin plus a familiar sound, e.g. a rising tone described as "like 'shweh'"), and verify the word with speech recognition on the single clip before assembling.
- **A non-English line can trigger a burned-in subtitle — check every frame.** The model sometimes captions the speech at the bottom of the frame, sometimes garbled or leaking prompt text. Add "ABSOLUTELY NO subtitles" to the prompt and frame-check every teaching clip for burned-in text; a clip with a subtitle is rejected even if the speech is right.
- **Close long pauses in assembly.** If the model leaves a long silent gap between the two phrases of one teaching item, split the clip at the gap and join the two utterances directly in assembly instead of keeping the dead air.
- **Line declines may be triggered by the "child" description (user hypothesis 2026-11-30).** Huihui's lines were DECLINED four times in Shot 8 ("Good morning, sunshine" twice, "What a nice morning!", "Good morning!") and once in Shot 9 ("I'm putting on my shoes"), while Ningning's lines generated on the first try from the SAME stills. The user suspects the video tool may be rejecting prompts that describe a child ("7-year-old boy tiger"). This is UNVERIFIED — the declines could also be about the line wording or the framing. When a line is declined, try (in order): (1) a medium-shot framing with characters prominent, (2) a different wording of the same line, (3) describing the character without an age ("a young tiger" instead of "7-year-old boy tiger"). Do NOT retry the same declined request unchanged.
- **Action must stay visible while speaking (Shot 5 v5–v6, from the Shot 4 action-visible rule).** Ningning opened the curtains at the start of her line, then WALKED AWAY from the window and stood in the middle of the room for the rest of her line — the action was finished before she finished speaking. **Pin the action for the whole clip: "STAYS AT THE WINDOW for the ENTIRE clip, she does NOT walk away from the window, she does NOT move to the middle of the room, she does NOT leave the window, her feet stay planted at the window, she keeps both paws on the light blue curtains and pulls them open SLOWLY throughout the whole clip".**
- **A background character can break in a line segment (Shot 5 v7).** Huihui's line video was generated from the old end-state still, and the model rendered Ningning in the background NAKED (no dress, just a scarf), BIG, and WITH a beard — at t=5 of the assembled shot. The regeneration was DECLINED by the video tool. **Fix: crop the line segment to a MEDIUM SHOT focusing on the speaker (a true 16:9 crop, e.g. 720x405 scaled to 1280x720), excluding the other character from the frame entirely. A medium-shot crop is also the correct framing for a line that is not about a visible action. This is a fallback only — the default framing shows all characters together, large (see the framing rule above); crop a character out only when that character renders broken and regeneration is declined.**
- **A silent establishing can be a static still, not an animated video (Shot 6 v2).** The establishing video (animated from a clean first-frame still) grew a beard on Ningning from t=0.5 onward — the video model adds a beard during animation even when the still is clean. **Fix: make the 1s silent establishing a STATIC video from the first-frame still itself (ffmpeg `-loop 1 -t 1` with a silent audio track at the same sample rate/channels as the other segments, e.g. 24000Hz mono AAC — mismatched audio parameters break the concat). A 1s silent establishing needs no motion, and the still is guaranteed beard-free because the image model respects "NO beard".** The same applies to any silent bookend where the animated video introduces a defect the still does not have.
- **An action must stay bipedal — the model defaults to a quadruped pounce (Shot 7 v2).** The jump v1 showed Huihui crouching on all fours on the bed and landing on all fours — the model rendered a tiger's pounce, not a human child's hop. The user rejected it: "小虎用四脚走路，不像人呀". **Fix: describe the action with explicit bipedal language — "STANDS UP on the bed ON TWO LEGS LIKE A HUMAN CHILD", "HOPS off the bed onto the rug ON TWO LEGS, landing on his FEET", "he NEVER goes on all fours, NEVER crawls, NEVER pounces, NEVER crouches on hands and knees, his hands NEVER touch the bed or the floor, he stays UPRIGHT ON TWO LEGS from start to finish".** Verify the character is upright on two legs at every second of the action segment, not just at the start and end. (The same beard risk applies to action videos: the jump v1 also added a beard to Ningning — describe her as "a LITTLE GIRL" with "NO beard at all" in action prompts, and verify her chin at every second.)
- **Curtains in stills (Shot 5 v1–v2).** The image model keeps opening the curtains on its own in first-frame stills. Pin them with the strongest wording: "CLOSED, the two panels meet in the middle and cover the whole window, you CANNOT see outside, NO blue sky, NO green trees, NO bright sunlight". They then stay mostly closed (narrow gap).
- **Verify every second (user instruction 2026-11-30: "你要自己验证呀").** Do not check only t=2.5 or the first and last frames — extract a frame at EVERY second of every segment and look at each one. The beard, the walking-away, and the naked background goat were each only visible at specific seconds and were missed by spot checks. The user is the final judge, but the assistant must catch these before presenting.
