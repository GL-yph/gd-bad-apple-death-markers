## Extracting frames

You have a copy of the Bad Apple!! video on hands and don't know what to do with it? It's your lucky day, my friend, as today I'm going to introduce you to a lovely tool called **ffmpeg**.

If you don't have it set up, first of all, what are you doing with your life? Second, install it. Then, open the terminal (cmd / powershell / whatever) in the same folder as the video (`Bad Apple!!.webm` in my case, the name and extension may differ, but it doesn't really matter, ffmpeg will eat it up, just input **your filename** there instead) and input this command:

```bash
ffmpeg -i "Bad Apple!!.webm" -vf "format=gray,scale=40:30" "Bad Apple_mask.mp4"
```

There my initial file was `Bad Apple!!.webm` and the resulting gray 40x30 video is `Bad Apple_mask.mp4` in the same folder. Now the FPS has to be changed:

```bash
ffmpeg -i "Bad Apple_mask.mp4" -r 5 "Bad Apple_5.mp4"
```

I chose 5 FPS just to have a little bit over 1k frames to work with. Create the **"frames" folder** for them in the same directory. Now the individual frames have to be collected into the new folder:

```bash
ffmpeg -i "Bad Apple_5.mp4" -fps_mode passthrough frames/%04d.jpg
```

There you have it! A "frames" folder ready to be used in `frame_to_gd.py`. The script has to be launched from the same folder that had the videos (they won't be needed anymore, can be deleted after the last ffmpeg command), then it'll work