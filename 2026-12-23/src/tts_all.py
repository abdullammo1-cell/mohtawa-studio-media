import subprocess,time,sys
ST="Native Gulf Arabic dialect (Saudi/Emirati colloquial, not Modern Standard). Young male content creator, energetic, confident and friendly, fast-paced Instagram reel delivery."
parts=[p.strip() for p in open("/home/claude/mohtawa-studio-media/2026-12-23/src/vo_all.txt").read().split('===')]
for i,t in enumerate(parts,1):
    for a in range(3):
        r=subprocess.run(['python3','/home/claude/mohtawa-studio-media/pipeline/tts/cloud_tts.py',f'/home/claude/mohtawa-studio-media/2026-12-23/src/v{i}_24.wav',ST,t],capture_output=True,text=True)
        print(i,a,r.stdout.strip()[:300],flush=True)
        if r.returncode==0: break
        time.sleep(60)
