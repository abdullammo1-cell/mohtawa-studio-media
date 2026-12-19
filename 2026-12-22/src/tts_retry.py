import subprocess,time
ST="Native Gulf Arabic dialect (Saudi/Emirati colloquial, not Modern Standard). Young male content creator, energetic, confident and friendly, fast-paced Instagram reel delivery."
parts=[p.strip() for p in open("vo_all.txt").read().split('===')]
for i in [1,2,5,6]:
    for a in range(3):
        r=subprocess.run(['python3','/home/claude/mohtawa-studio-media/pipeline/tts/cloud_tts.py',f'v{i}b_24.wav',ST,parts[i-1]],capture_output=True,text=True)
        print(i,a,r.stdout.strip()[:200],r.stderr.strip()[-200:],flush=True)
        if r.returncode==0: break
        time.sleep(60)
