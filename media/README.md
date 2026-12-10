# Website media

The MP4s and JPEGs here are ready to serve with the static site. They use relative
URLs, so they work under the GitHub Pages repository path. All players are
click-to-play, with `preload="none"`; the page does not download eight videos
up front or autoplay them.

- `overview.mp4`: the edited overview, with its blank export tail removed.
- `guarding`, `silent-building`, `refusal`, `block-theft`: camera excerpts matched
  to the four examples used in the edited video. The first four camera excerpts
  retain the original field of view. Camera-left/right labels are explicit
  because the harness uses the opposite viewpoint.
- `theft-before.jpg` / `theft-after.jpg`: source frames at 4:00 and 4:54.
- `memory-round-{1,2,3}`: the previously prepared 70× excerpts for experiment 4,
  trial 2. These already have the editor's crop and include the recorded endings.
- `sources.json`: source filenames, source ranges, and playback speeds.

The raw camera clips have no audio. The overview retains its audio track. iPhone
HLG material is tone-mapped to SDR BT.709 for consistent browser playback. GPS
and other source metadata are stripped. The on-page transcripts are not timed
captions; the overview's chat reconstruction uses approximate timing.

To rebuild from local footage, install FFmpeg with the `zscale` filter, then run:

```sh
KLC_RECORDINGS=/path/to/klc-robot-recordings \
KLC_EDIT=/path/to/KLC-video-v1 \
python3 scripts/prepare_media.py
```

To preview the website from the repository root:

```sh
python3 -m http.server 8765
```

Open http://localhost:8765. No build step or external media host is required.


Original Discord recordings are included for the four main examples in expandable players. They retain original message order and normal-speed timing and are cropped to the message column (including its channel header), without the server/member sidebars or composer. Their timelines are independent of the camera excerpts. Source intervals and crop geometry are in `discord-sources.json`. Rebuild with `python3 scripts/prepare_discord.py`; override the source directory with `KLC_DISCORD` if needed.
