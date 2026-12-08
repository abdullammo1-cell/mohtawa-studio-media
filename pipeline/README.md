# Daily content for mohtawa_studio (ستوديو المحتوى)

> Abdullah's decision on 2026-11-28 (in chat): 10 posts a day (6 reels + 4 carousels) and voice from the Mac TTS worker (step 5).
> This replaces "5 reels + 3 carousels", "8 posts" and "AI Studio, 5 blocks" in the scheduled task's prompt until he updates that prompt.

## Cloud-only mode (no Mac needed), from 2026-11-28
- Tool: download it from Google Drive (connector), file id 1fvUtx0285M7nnWCSg-2fgrdFg04DgGel (content-tool.html, folder "mohtawa_studio pipeline" 17VISDIYJnx29DGOfY5hbXgE1x7HHeTlx), save as /home/claude/work/tool.html. If Abdullah updates the tool he replaces that Drive file.
- Voice: the Gemini API key is in the file gemini_key.txt (or gemini_key) in that same Drive folder (read it with the Drive connector, export GEMINI_API_KEY, never print it, never write it to the repo or anywhere else). Drive download_file_content (file id 1mSAG5WebGWEj7noZnBp3gpCso0pU_CaI) saves the key to a local file without showing it: export GEMINI_API_KEY="$(tr -d ' \n\r' < that_file)" and delete the file. Tested OK from the cloud on 2026-11-28. Then per reel: `python3 pipeline/tts/cloud_tts.py vN.wav "<style>" "<script>"`. Convert each to 48k stereo before assemble. If the call fails (blocked domain, bad key), fall back to the Mac worker (step 5) if the Mac is reachable, otherwise silent reels, and tell Abdullah the error.
- GHL: use the cloud GHL connector (mcp__GHL__execute_operation, operationId create-post, locationId iYGn4djhrRTKKK1clEHB), same accountIds / userId / media format as below. Describe the operation first.
- No copy to the Mac Desktop in cloud mode; the repo folder is the archive.

## Daily output
From 2026-12-02: 10 posts a day = 6 reels + 4 carousels, scheduled in the Cash Process (GHL) for the day after the last scheduled day.
Times (UTC): reels 07:00, 10:00, 13:30, 15:00, 17:00, 20:00 | carousels 08:30, 12:00, 16:00, 18:30
(Up to 2026-12-01 it was 5 reels + 3 carousels: reels 07:00, 11:00, 14:30, 17:00, 19:30 | carousels 09:00, 13:00, 18:00)
Reel mix for 6: tool demo (07:00), خطأ وصح, محادثة, a second tool demo or قائمة, قائمة تتكشّف (17:00, best slot), هوك ثابت.

## Fixed IDs
- GHL location: iYGn4djhrRTKKK1clEHB
- mohtawa_studio account: 6b01767b3e670191353a1f33_iYGn4djhrRTKKK1clEHB_17841438183385286
- userId: QUSqhiqyI5DVIiyWUdEF
- media URL: https://raw.githubusercontent.com/abdullammo1-cell/mohtawa-studio-media/main/<folder>/<file>
- Instagram takes 10 images max per carousel through GHL

## Steps
1. `bash pipeline/setup.sh`, then stage the tool from the Mac (device_stage_files) and copy it to /home/claude/work/tool.html
2. Carousels: `python3 makecar.py "<topic>" "<type>" "<template>" file.txt out_dir`
   Text format: each slide = title line (key word between *asterisks*) + body line, separated by a --- line.
   Types: نصائح أخطاء خطوات خرافات دروس "خطأ وصح" "أدوات ومصادر" قصتي "آراء جريئة"
   Templates: كلاسيك | "أسود ونص فقط" | "أبيض ونص فقط" | ملاحظات (avoid تغريدة, its text is small)
   Last slide always: "اكتب *ستوديو* في التعليقات\nوأرسل لك رابط الاشتراك في أداة ستوديو المحتوى"
3. Reels from the tool: `python3 makereel.py "<style>" text.txt out.mp4`
   خطأ وصح: first line title, then "wrong | right" (3 rows max)
   قائمة تتكشّف: title + 5 short items max
   محادثة: each line a message, + continues the same side (11 lines max)
   هوك ثابت: one line (keep ? and ! next to plain words, not after an *asterisk* word)
4. Demos: `python3 recdemo.py cal|hooks|ideas` (30-day plan / hooks library / 100-ideas library, ideas used 2026-11-27, hooks used 2026-11-29), rec5 demo used 2026-11-30 (edit TXT via sed into rec5d9.py, overlay hook + 3 pills with ffmpeg, then assemble kind chat), rec5.py = reel maker, `python3 reccar.py "<topic>" points.txt out` = carousel maker + "حوّله إلى ريل" (used 2026-11-26 and 2026-12-01, the 2026-12-01 version with hook + 3 pills, see 2026-12-01/src/pills.py)
5. Voiceover, PRIMARY (fully automatic, no browser, no download): the Mac worker in /Users/abdullahadeeb/Claude Downloads/mohtawa-tts (source in pipeline/tts/, installed once by Abdullah with install.sh, which stores his Gemini API key in gemini_key.txt; never read, copy or print that file).
   One request per reel: write /mnt/user-data/outputs/tts/<name>.json = {"name":"d11r1","voice":"Koda","style":"<style below>","text":"<script>"} and device_commit_files it to .../mohtawa-tts/requests/<name>.json.
   A launchd job runs every minute and writes .../mohtawa-tts/out/<name>.wav (24kHz mono), or out/<name>.err. Poll with device_list_dir on out/ (every ~30 s, up to ~6 min), then device_stage_files the wavs. No splitting needed.
   Installed and tested 2026-11-28 (test.wav, gemini-3.8-flash-tts, about 5 s per request).
   If nothing appears after 4 minutes, or out/ holds .err files, or gemini_key.txt is missing, use the browser fallback below, and tell Abdullah what the .err says.
   Voiceover, FALLBACK: Gemini TTS in Google AI Studio (built-in browser on the Mac), voice Koda, style:
   "Native Gulf Arabic dialect (Saudi/Emirati colloquial, not Modern Standard). Young male content creator, energetic, confident and friendly, fast-paced Instagram reel delivery."
   Put the 5 scripts in 5 blocks, generate, then Download -> the file lands in ~/Downloads as "Generated Audio <date> - <time>.wav"
   New AI Studio UI (Nov 2026): Create new dialog -> blocks alternate Speaker 1/2, so set BOTH speakers to Koda in Speaker settings, and set Style on each block (the Style button keeps the name "Style", use nth(i)).
   If the Download click leaves only a hidden temp file in ~/Downloads (.XXXX.com.anthropic.claudefordesktop.XXXX), it is the complete WAV: copy it out and use it.
   Warning: two downloads in the same minute overwrite each other. Wait for the minute to change between downloads.
   2026-11-29: with the Claude app not open on the Mac (unattended run), Download saved nothing to ~/Downloads, so day 8 went out silent (text reels + demo with caption pills, src/pills.py). Silent track: ffmpeg anullsrc as the vo wav.
   2026-11-30: AI Studio showed "Choose an account" with every Google account signed out, so day 9 went out silent too. Abdullah has to sign back in to AI Studio in the built-in browser (Claude can't enter passwords).
   2026-12-01: signed out at the scheduled run; Abdullah signed back in to the built-in browser the same day and the day-10 reels were re-made with voice (same filenames, so the GHL posts did not change). AI Studio now shows "No API key selected" but Run still works. Desktop/Content Tool and ~/Downloads were not connected at the start; device_request_folder_access granted them.
   2026-11-29 run (day 11 = 2026-12-02): first fully cloud run, cloud_tts.py voiced all 6 reels (one 429 quota error, OK after a 60 s pause). New demos: home topic box -> 5 openers -> opens in reel (2026-12-02/src/recd11.py r1), and same list reel recoloured with dPal / dFont (recd11.py r4). Overlays: 2026-12-02/src/pills.py.
   2026-11-30 run (day 12 = 2026-12-03): cloud_tts.py voiced all 6 (one 429, OK after 60 s). New demos: welcome screen pick niche -> home ideas for that niche -> idea opens in reel (2026-12-03/src/recd12.py r1), and ملفي -> type audience/result -> البايو ready bios -> copy (recd12.py r4). Avoid ideas with [النقطة] placeholders in demos (the قائمة idea from home opens with placeholders); the هوك ثابت idea opens complete.
   2026-12-01 run (day 13 = 2026-12-04): cloud_tts.py voiced all 6 (one 429, OK after 60 s). The key lives only in the shell of the one command that runs all 6 TTS calls (env vars do not persist between Bash calls). New demos: carousel maker, same points switched through 5 styles with carTpl dark/light/notes/tweet/classic (2026-12-04/src/recd13.py r1, state from makecar-style aiImport saved to state_r1.json), and ملفي -> هويتك البصرية dStyle/dPal/dFont -> nav car -> nav video list reel (recd13.py r4, sped 1.25x before assemble). Pills: 2026-12-04/src/pills.py, overlaid with ffmpeg on the raw before assemble. Unused so far: سلايد شو صور, library 'صنّاع محتوى' tab (real people, avoid), AI prompt modal (needs an outside assistant).
   2026-12-02 run (day 14 = 2026-12-05): cloud_tts.py voiced all 6 first try. New demos: carousel slide editor (pick slide 3 -> type new body -> elSel title -> size slider 1.5 + center -> elAll -> previewSize big + flip slides; 2026-12-05/src/recd14.py r1, state from src/prep.py), and مشاريعي (5 projects built by src/prep4.py via newCar/newReel -> filter chips -> dupProj -> openProj -> carTpl light; recd14.py r4). Raw sped 1.3x / 1.2x with pills overlaid (src/pills.py). Plan 'ابدأ به' opens templates with [placeholders] for both reels and carousels, avoid it in demos. GHL insights show 0 likes/comments for every post (not synced), so stats come from Abdullah only.
   2026-12-03 run (day 15 = 2026-12-06): cloud_tts.py voiced all 6 first try. New demos: hooks library 'موضوع محتواك' box fills all 100 hooks -> hookFav 3 -> محفوظاتي filter -> hookUse video -> playReel (2026-12-06/src/recd15.py r1, raw sped 1.3x), and 30-day plan genCal -> today/tomorrow cards -> doneIdea ✓ (recd15.py r4). Profile problem/result text gets pasted into hooks, so use short natural values (used 'قلة الطلبات' / 'طلبات أكثر من المحتوى'). قائمة تتكشّف: a 3-line title pushes item 5 onto 'الشرح في الكابشن', keep the title to 2 lines.
   2026-12-04 run (day 16 = 2026-12-07): cloud_tts.py voiced all 6 (one 429, OK after 60 s). NOT SCHEDULED: the GHL connector needed reconnecting (no mcp__GHL__ tools in the session). The folder 2026-12-07 is complete and src/posts.json holds the 10 posts (type, UTC time, files, caption) exactly as they should go to create-post. Next run: if GHL shows 2026-12-06 as the last scheduled day, schedule 2026-12-07 from that posts.json (do not rebuild it), then build the following day. New demos: carousel size switch 4:5 -> 1:1 -> 9:16 with previewSize big, slide flips via JS click on selSlide (thumbnails sit under the nav when the preview is big) (2026-12-07/src/recd16.py r1, state from src/prep.py with c1.txt), and reel maker chat style: type the chat line by line, then playReel (recd16.py r4, raw sped 1.3x). Home topic chips (pickTopic) open the same 5-openers list as the topic box, so they are not a new demo.
   2026-12-05 run: GHL connector back. Day 16 (2026-12-07) scheduled from its posts.json (10/10). Then day 17 (2026-12-08) built and scheduled. cloud_tts.py voiced all 6 (one 503 'high demand', OK after 60 s). New demos: carousel slide tools, select slide 4 -> قدّم x2 -> نسخ -> حذف -> + شريحة + type title -> undo (.undo button) x2 -> top shows new order (2026-12-08/src/recd17.py r1, state from src/prep.py with c1.txt), and reel maker خطأ وصح style typed line by line then playReel (recd17.py r4, first 22 s, sped 1.25x). Pills overlaid with ffmpeg before assemble (src/pills.py). The carousel type "خطأ وصح" adds الخطأ:/الصح: labels itself, so write title = wrong, body = right, no ❌/✅ and no extra rule slide. GHL insights still 0 for nearly all posts.
   2026-12-06 run (day 18 = 2026-12-09): cloud_tts.py voiced all 6 (one 429, OK after 60 s). Scheduled 10/10. New demo: reel maker قائمة تتكشّف typed line by line then playReel (2026-12-09/src/recd18.py r1, raw sped 1.25x). Repeated the carousel -> حوّله إلى ريل demo with pipeline/reccar.py (r4, idea-to-reel demos got comments before). The هوك ثابت style typed demo looks static (shows 'ارفع فيديو B-roll' placeholder), skip it unless a B-roll clip is uploaded. Pills: 2026-12-09/src/pills.py.
   2026-12-07 run (day 19 = 2026-12-10): cloud_tts.py voiced all 6 (one 429, OK after 60 s). NOT SCHEDULED: the GHL connector needs reconnecting again (no mcp__GHL__ tools in the session). The folder 2026-12-10 is complete and src/posts.json holds the 10 posts ready for create-post. Next run: schedule 2026-12-10 from that posts.json if GHL shows 2026-12-09 as the last scheduled day (do not rebuild it), then build the following day. New demos: library ideas tab -> filter بيع + ريل -> ideaUse list idea (index 6, opens with placeholders) -> select all, type own 4 lines -> playReel (2026-12-10/src/recd19.py r1, raw sped 1.6x), and home topic box 'محل قهوة' -> افتتاحيات جاهزة -> startUse video nth(1) 'لا تبدأ محل قهوة' (no ellipsis; nth(4) has '…') -> playReel (recd19.py r4 1, sped 1.3x, ends static on hook style). Carousel type خطوات adds 01/02 numbers itself, so do not write '1.' in the titles. A comma right after an *asterisk* word in a reel title wraps onto its own line, drop it.
   2026-12-08 run: GHL connector back. Day 19 (2026-12-10) scheduled from its posts.json (10/10). Then day 20 (2026-12-11) built and scheduled. cloud_tts.py voiced all 6 (one 429, OK after 60 s). New demo: carousel maker type topic + points -> ولّد الشرائح -> switch carStruct أخطاء / خرافات / خطأ وصح with genCar after each (the cover title and labels change, points stay) -> selSlide flips (2026-12-11/src/recd20.py, raw sped 1.3x, pills src/pills.py). r4 was a second قائمة (objection replies) instead of a demo. Plan 'ابدأ به' still opens [placeholders]. A *asterisk* word preceded by و with a space ('و*يبيع*') renders a split 'و يبيع'; put the و inside the asterisks.
   Stats so far: comments only on tool demos (30-day plan, idea to reel) and list reels at 17:00 (trust posts = 4 comments). Keep a demo at 07:00 and a list at 17:00. Up to 2026-11-29: chat reels and the هوك ثابت "لا تبيع للكل" also got comments (2-3).
   Split: the cuts between blocks are silences of ~0.5-0.8s; match them to each script's character count (rate ~14 chars/second)
6. Assembly: `python3 assemble.py <dir> '<specs json>'`
7. Push to the repo under a new dated folder, then create-post in GHL (type reel / post)

## Writing rules (Abdullah's voice, Gulf dialect)
هذي not هال | شيء with hamza | تريد not تبي | الآن not الحين | مش not مو | no "…" ellipsis | $50 written this way
Every post ends with: اكتب كلمة "ستوديو" في التعليقات وأرسل لك رابط الاشتراك 👇🏻
Offer: $50 for the first 100 people then $97, no monthly subscription, includes resell rights. No made-up claims or testimonials.
No women in the content.
