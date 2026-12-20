import subprocess,time
ST="Native Gulf Arabic dialect (Saudi/Emirati colloquial, not Modern Standard). Young male content creator, energetic and confident. Speak FAST like a TikTok/Instagram reel voiceover: quick tempo, very short pauses, no dragging words."
parts=[p.strip() for p in open("vo_all.txt").read().split('===')]
for i in [1,2,4,5,6]:
    r=subprocess.run(['python3','/home/claude/mohtawa-studio-media/pipeline/tts/cloud_tts.py',f'w{i}_24.wav',ST,parts[i-1]],capture_output=True,text=True)
    print(i,r.stdout.strip()[-200:],flush=True)
    if r.returncode: time.sleep(60)
