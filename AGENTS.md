# Working on SLOOP JW

This is the FM-1 fork. Push changes to origin (johnowhitaker/sloop-jw). Upstream is isod89/sloop3-fm1. JW2 is based on 3.4.4 beta. The editor field guide lives in web/src/guide.js and guide.css. Check button combos against fw/main.c when changing the UI.

## Live sessions

Work from this directory. Run one MIDI client at a time. Disconnect the web editor before using the CLI. Leave the device in normal SLOOP mode for music edits. No firmware build or flash is required.

- Start with `./jw info`, `./jw get 1` and `./jw sound 1`. All return JSON. Track numbers follow the panel, synths 1–4 and drums 5. Slots are 1–8. Without `--slot N`, get and put target the currently selected pattern on that track.
- To vary an existing loop, read it first. Write a JSON file with `steps` (1–128) and `notes` (up to 128 rows). A row is `[tick, duration, midiNote, velocity]` or that list followed by condition and ratchet bytes. Use zero-based ticks, 96 per sixteenth, minimum duration 12. Preserve the last two bytes when editing existing notes. See seq/seq.h for flags. Example in examples/pulse.json.
- `./jw put 1 examples/pulse.json --slot 8` **replaces** the notes and length in synth 1 slot 8, reads back and compares. Existing parameter locks stay. Target comes from the command, so metadata like bpm or slot in the file is ignored. To add notes, merge them into the previous list first. A write above 60 notes uses multiple messages and can be heard partway through. Use a spare slot for staging. There is no bar sync.
- Previous notes are saved to the printed build/history path before each write. Restore with `./jw put TRACK PATH --slot SLOT`. Keep important takes elsewhere because make clean deletes build/. If interrupted, inspect the slot before retrying. No automatic project save. Use the device's SAVE controls to keep edits.
- `./jw sound 1` lists named controls, ids, values and bounds. Example for ANALOG, `./jw set 1 CUT 60`. This edits the current sound and can mark the preset edited. Record the old value for undo. A timeout may mean the change landed, so read again.
- Protocol references are app/edproto.h, fw/main.c and web/src/core.js. Keep generated HTML in sync through the build.

## Firmware work on Apple Silicon

With Xcode command line tools, Node and uv on PATH, run `tools/setup-mac.sh` once. It installs the pinned compiler locally and python-rtmidi in .venv. Run `make test` and `.venv/bin/python tests/jw_test.py`. Bump VERSION in fw/main.c for each firmware iteration. Keep the version short enough for the display. Run `./jw build` for a local image, installer simulation and editor checks. Browser E2E is optional via INSTALLER_E2E=1 with Playwright and Chromium installed.

For an explicitly requested install, disconnect USB, switch off, power on holding PLAY, choose MIDI MODE with OCT−/+ and press PLAY. Reconnect USB. Run `./jw flash --install` once. Keep power and cable connected through both passes and the restart. This installs build/fw/fw.area directly without the browser's backup. Wait for normal USB enumeration, then verify `./jw info` against VERSION. A failed flash can require repeating the bootloader procedure. The web installer offers a backup and an alternative installation route.

Edit web/installer.tmpl.html and web/src/ for the website. Run `./jw site` to build and refresh index.html and editor.html together. Committing those files and pushing main deploys GitHub Pages. Check the served files against the local versions. Never commit device dumps or personal projects.
