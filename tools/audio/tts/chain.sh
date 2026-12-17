cd /home/claude/tts
while pgrep -f "gen2.py jobs_f.json" >/dev/null; do sleep 5; done
NT=2 python3 gen2.py jobs_f2.json f v2/f >> v2/f2.log 2>&1 &
while pgrep -f "gen2.py jobs_m_bad.json" >/dev/null; do sleep 5; done
SLOW=0 NT=1 python3 gen2.py jobs_m2.json m v2/m >> v2/m2.log 2>&1
