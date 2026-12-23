import subprocess,time
ST="Native Gulf Arabic dialect (Saudi/Emirati colloquial, not Modern Standard). Young male content creator, energetic and confident. Speak VERY FAST like a TikTok/Instagram reel voiceover: quick tempo, very short pauses, no dragging words. Read the whole text to the end."
parts=[p.strip() for p in open("vo_all.txt").read().split('===')]
for i in [2,4,6]:
    for a in range(3):
        r=subprocess.run(['python3','/home/claude/mohtawa-studio-media/pipeline/tts/cloud_tts.py',f'v{i}b.wav',ST,parts[i-1]],capture_output=True,text=True)
        print(i,a,r.returncode,(r.stdout+r.stderr).strip()[-300:],flush=True)
        if r.returncode==0: break
        time.sleep(60)
