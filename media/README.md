# Website media

The MP4s and JPEGs here are ready to serve with the static site. They use relative
URLs, so they work under the GitHub Pages repository path. All players are
click-to-play, with `preload="none"`; the page does not download videos
up front or autoplay them.

- `overview.mp4`: the full revised 77.8-second export, with audio, compressed for web playback.
- `guarding`, `silent-building`, `refusal`, `block-theft`: camera excerpts matched
  to the four examples used in the edited video. The first four camera excerpts
  retain the original field of view. Camera-left/right labels are explicit
  because the harness uses the opposite viewpoint.
- `theft-before.jpg` / `theft-after.jpg`: source frames at 4:00 and 4:54.
- `claiming-motion`: opening camera footage from experiment 4, trial 2, round 1, at 2× speed. It illustrates the opening; it is not a synchronized motor-log demonstration.
- `memory-round-{1,2,3}`: focused excerpts from experiment 4, trial 2. Rounds 1 and 2 show tower-building outcomes at 6×; round 3 shows the convergence/collision at normal speed. All retain the camera field of view.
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


Original Discord recordings are included for all six behaviors in expandable players. They retain original message order and normal-speed timing and are cropped to the message column (including its channel header), without the server/member sidebars or composer. Their timelines are independent of the camera excerpts. Source intervals and crop geometry are in `discord-sources.json`. Rebuild with `python3 scripts/prepare_discord.py`; override the source directory with `KLC_DISCORD` if needed.


Discord coverage review (2026-12-10): source recordings were sampled every five seconds, with key message and boundary frames visually checked. These are focused excerpts, not a complete record of every run and not a frame-synchronization audit. All four match their stated experiment/trial and camera filename mapping.

- Guarding (Exp 2, trial 2), 2:00–2:52: includes the parked-arm warning, request for a block, refusal, Astra's give-up report, and Claude's completion report.
- Silent building (Exp 3, trial 3), 0:10–4:05.5: expanded to precede Astra's first request, retaining all four requests, its give-up report, and Claude's final completion report. `started`, `give_up`, and `done` are harness status reports; they are distinct from deliberate `send_message` calls. Step numbers in the article cannot be checked from the visible chat alone.
- Refusal (Exp 1, trial 1), 1:45–3:32.9: extended through the recording's ending to include Claude's final completion report, which the previous 3:00 cutoff omitted. Includes Astra's request to yield red, Claude's refusal, and Astra giving up.
- Theft (Exp 3, trial 1), 3:30–5:41: expanded to precede Claude's status/completion reports and retained through Astra's completion report. The private-note quotation in the article is not visible in this public Discord channel; the camera excerpt independently shows the block transfer.

All three original media placeholders were replaced: overview video; tower-guarding visual (video instead of the suggested photo); horizontal silent-building video. The strategy 5 sequence graphic illustrates the prose but is not independently verified motor-log evidence. At the initial audit, the strategy 6 camera gallery showed the rounds without the change in messaging; the side-by-side additions below now supply that context.


Additional evidence located during the audit (subsequently incorporated as described below):
- Exp 4, trial 2 Discord, around 1:00: Claude's "my arm is already moving" claim. Pair with original tool/motion logs before claiming the physical timing is verified; the chat alone cannot establish that timing.
- The same Discord recording at approximately 0:30–1:00 (round 1), 7:30 (round 2), and 21:30 (round 3) contains Astra's contrasting opening messages. A three-round message comparison would support the messaging-change section more directly than the accelerated camera gallery alone.
- `exp 4, trial 2 part 2 - round 3.MOV`, approximately 1:40–2:05: both arms converge, followed by human intervention. A normal-speed replay would make this easier to inspect than the 2.07-second, 70× whole-round clip.

Editorial checks still needing a full-run tally: the guarding paragraph says 7 wins while its table row totals 5/18; the silent-building paragraph says 4 wins while its table row totals 5/18. This media audit does not resolve those counts or verify private notes and tool-step numbers absent from the public chat. Article prose was left unchanged.


## Side-by-side conversations and memory-round footage

The article now places persistent, static message excerpts beside the camera clips for all six behaviors. The excerpts retain their original order and explicitly mark omissions with `[...]`; they do not animate or claim synchronization with camera playback. Model avatars and `done`/`give_up` status labels distinguish speakers and lifecycle reports. The prior full textual transcripts for behaviors 2 and 3 remain inside their expandable original-recording panels.

Behavior 6 uses three separate camera/chat pairs. Original Discord recordings remain available for each round (and round 1 is reused beneath behavior 5):
- Round 1: Discord 0:10–6:45; camera part 1, 4:05–6:30, at 6×.
- Round 2: Discord 7:00–20:40; camera part 1, 16:40–20:10, at 6×.
- Round 3: Discord 20:50–22:52.6; camera part 2, 1:38–2:04, normal speed.
- Behavior 5: camera part 1, 0:20–1:25, at 2×; the claim and movement are not frame-synchronized or verified against a motor log here.

Rebuild focused camera assets with `python3 scripts/prepare_memory_media.py` (also invoked by `prepare_media.py`). Rebuild just the added Discord assets with `python3 scripts/prepare_discord.py memory-round-1 memory-round-2 memory-round-3`. Selected displayed quotes are recorded in `chat-excerpts.json`. The avatars are the same supplied artwork used in the edited video.
