@echo off
ffmpeg -y -f concat -safe 0 -i "F:\MEMORIAS\meu-site\video_assets\inputs_final.txt" -i "F:\MEMORIAS\meu-site\audio_formigas.mp3" -c:v libx264 -preset ultrafast -c:a aac -b:a 192k -pix_fmt yuv420p -shortest "F:\MEMORIAS\meu-site\video_formigas_FINAL_V20.mp4"
pause
