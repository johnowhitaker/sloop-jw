// SPDX-License-Identifier: GPL-3.0-only
// Static reference only. The keyboard shares the editor's hardware map, never its MIDI handlers.
words({tab_guide: 'Field guide'}, {tab_guide: 'Guide (EN)'});

const fieldChapters = [
  ['First steps', 'Find your way around', 'live', [
    ['Get back to the main screen', 'Tap [HOME] until you see TRACKS. If a button blinks, the first tap frees its layer. On TRACKS another tap opens the visualiser. Tap again to return.',
     'Turn [ALGORITHM] to move through synths 1–4 and drums 5. Turn [PRESETS] for sounds. On a page, [SELECT] moves between related screens.',
     'On TRACKS, knobs 1–4 control swing, track level, pattern length and pan. Watch knob 3 while a loop is playing. It changes the length immediately.'],
    ['Play along without recording', 'Tap [PLAY] to start or stop. If REC is lit or armed, tap [REC] once to switch it off. Pick a synth with [ALGORITHM] and play from TRACKS.',
     'Try the Tide backing in D minor. Hold A for two bars, answer with G and F over C, then let the phrase settle on D. Leave a bar quiet for the kalimba.'],
    ['Read the lights and lock a layer', 'Hold [HOME] for 0.7 seconds, then release. Turn [SELECT] to LIGHTS. Knob 1 sets the button glow. JW2 defaults to HIGH and respects saved settings.',
     'Knob 2 adds C keys, white keys or all keys. Leave it OFF for button glow alone. Knob 3 lights sounding synth notes. Tap [HOME] to exit.',
     'Tap a page button to visit it. Hold [GLO] for the mixer, tap [HOME] while still holding GLO, then release both. The blinking GLO means the mixer stays open. Tap [HOME] to free it. This also works with FX, SEL, EDIT, ARP, SEQ and SAVE.'],
    ['Make a first loop by ear', 'On an empty project in FREE mode, tap [REC]. Wait for PLAY FREELY. The first note starts the take. Play one, two or four bars.',
     'Tap [REC] on the next downbeat. The FM-1 estimates your tempo. To add a second part, choose another track while playing, tap [REC], play, then tap [REC] again.',
     '!Keep REC taps short. Holding for two seconds clears the selected track. Hold [EDIT] and tap [OCT−] to undo a sequencer edit.'],
    ['Keep a take before switching patterns', 'Hold [SAVE] and hold a white key 1–8 for 1.5 seconds. Watch its tile fill. Wait for SAVED. An occupied slot asks for confirmation.',
     '!A quick tap of the key recalls the saved version, even on the current slot. Check the scope with [SAVE] + [15] before committing.']
  ]],
  ['Beat & notes', 'Build a beat, then edit the details', 'seq', [
    ['Program a 16-step groove', 'Turn [ALGORITHM] to track 5. Tap [EDIT] until DRUMS shows the grid. Knob 1 chooses the sound. The 16 white keys toggle hits for that sound.',
     'On a clear page, choose KICK and tap [1] and [11]. Choose RIM and tap [9]. Choose SHAKE and tap [3] [7] [11] [15]. Tap [PLAY] to hear it. Tap a lit step to remove it.',
     'Black keys select sounds. The first alternates KICK and KICK2, the second SNARE and SNR 2, the third selects RIM. [OCT−] and [OCT+] change the 16-step page.'],
    ['Add a roll or a one-bar fill', 'On the drum grid choose a sound and move knob 2 to a hit. Hold [OCT+] for its detail sheet. Knob 1 chooses the row and knob 2 changes it.',
     'Set RATCHET to 2 for a double hit. NUDGE shifts timing. Set FILL to hear that step only during a fill. Tap [OCT−] to close the sheet.',
     'Hold [GLO] and tap [12] for a fill next bar. A second tap cancels the request. Ordinary notes sound unchanged unless you have marked fill steps.'],
    ['Edit a synth note', 'Choose synth 1–4 and tap [SEQ] until NOTES. Knobs 1–4 select step, note, length and force. Turn [PRESETS] here to zoom from 8 to 64 steps.',
     'Play the desired note or chord at the selected step. Hold [OCT+] to reach slide, nudge, fill, move, copy and delete. For the whole loop, go to PATTERN for length, division, swing and gate.'],
    ['Record in time or keep your feel', 'While stopped tap [REC] to arm. On REC READY, turn knob 4 to switch QUANT off for loose timing or on for the grid.',
     'During playback, tap [REC] to overdub. Tap again to stop writing while the music continues. Repeating a note at the same time replaces that note.'],
    ['Undo, redo or remove one pitch', 'Hold [EDIT] and tap [OCT−] to undo up to three sequencer edits. Use [EDIT] + [OCT+] to redo.',
     '!Holding [EDIT] and playing a note erases that pitch from the pattern. On drums, check whether the display says ERASE or MUTE first.']
  ]],
  ['Sound & scale', 'Shape a part around your melody', 'sound', [
    ['Browse sounds and keep favourites', 'On TRACKS, turn [PRESETS] and play to audition. Tap [EDIT] while SOUNDS is visible to keep the browser open. Each white key now chooses its matching tile.',
     'Knob 1 chooses a category. Knob 2 changes page. Turn knob 4 right to favourite the sound or left to remove it. In FAVS, knob 3 moves it. Tap [HOME] to play normally.'],
    ['Set the root, scale and chords', 'Hold [SEL] and play D to set D as the root across the synth tracks. Tap [SEL] to find ROOT, SCL, QNT and CHORD. Pick a minor scale for Tide.',
     'For a spread chord, go to SEL 2 and raise STRUM. Negative values play from the highest note down. Try VLEAD to keep successive chord shapes close.'],
    ['Soften a lead or make a pad', 'Tap [ENV] to reach the envelope. Raise attack for a gentler entrance and release for a longer tail. Go to ENV DEST to check what the envelope controls.',
     'Tap [EDIT] to find engine controls. ANALOG also has FILTER. Lower cutoff to make room for a flute. Tap [LFO] and choose LFO DEST for repeating modulation.'],
    ['Repeat notes with ARP', 'Tap [ARP] and use [SELECT] to move between its two pages. Hold [ARP] for a temporary roll and turn knob 1 for its rate. Release to leave the roll.']
  ]],
  ['Mix & perform', 'Change the groove while it plays', 'mixer', [
    ['Mute, solo and bring parts back', 'Hold [GLO]. White keys 1–5 toggle mutes for tracks 1–5. Keys 6–10 solo the corresponding tracks. Tap again to reverse. For a breakdown, drop the drums with [5].',
     'Use [ALGORITHM] to select a strip. Knobs 1–4 adjust level, pan, delay and reverb. Raising a muted strip’s level also unmutes it.'],
    ['Set tempo and swing', 'Hold [GLO] and tap white key [16] on the beat several times. For exact BPM turn [SELECT] while holding GLO.',
     'Or tap [GLO] and find GLOBAL. Knobs 1–3 change BPM, swing and click. On TRACKS, knob 1 also changes swing.'],
    ['Throw an echo or punch in an effect', 'Hold [FX] and briefly hold [15] for echo. Release the key to end it. Try [8] for half speed or [6] for reverse. Punch-ins affect the whole mix.',
     'Hold [FX] + [OCT−] for a reverb throw or [FX] + [OCT+] for delay. For a steady track effect tap [FX] and find DST, CHO, DLY and REV.'],
    ['Mute one drum without erasing it', 'Choose track 5. Hold [EDIT] and press a black key until the title says MUTE. With EDIT held, white keys toggle individual sounds. Tap the same sound again to restore it.',
     '!The mode persists after you release EDIT. In ERASE mode those keys remove hits. Drum mutes are temporary and outside undo.']
  ]],
  ['Patterns & songs', 'Keep a loop and arrange a performance', 'song', [
    ['Save a variation to another slot', 'Hold [SAVE]. White key [15] switches between THIS TRACK ONLY and EVERY TRACK. Read the message. Press again if you need the other scope.',
     'Keep [SAVE] down and hold a destination key 1–8 for 1.5 seconds. If AGAIN appears, confirm only if you intend to replace that slot. Wait for the green SAVED message.',
     '!Autosave resumes your working take after power-off. Changing patterns can still bring back the saved version. Commit a variation before leaving it.'],
    ['Recall or chain patterns', 'Hold [SAVE] and tap a white key 1–8 briefly. Playback changes on the bar, or immediately if stopped. Yellow means a change is waiting.',
     'For a chain keep [SAVE] down while tapping several slots in order. Try [1] [2] [1] [3] with four saved sections.'],
    ['Record a song from pattern changes', 'Hold [SAVE] and tap [14] to toggle song recording. Play your pattern changes, then repeat the combo to finish. Use [SAVE] + [13] to switch between LOOP and SONG.',
     'Use [SAVE] + [16] to see song lines. Starting song playback here begins at the displayed line. Tap [HOME] to exit.'],
    ['Save, reload or start a project', 'Hold [HOME] and promptly tap white key [5] to save the project. Alternatively, from TRACKS tap [SAVE] twice to reach PROJECT and turn knob 1 right.',
     '!With HOME held, [1] reopens the saved project and [3] starts a new one. Read any confirmation before repeating. Back up in Projects before replacing a project.']
  ]],
  ['USB & help', 'Connect the editor and recover quickly', 'settings', [
    ['Connect from the Mac', 'Start normally with a USB data cable. In Chrome or Edge click Connect and allow MIDI access. Check the version and BPM in the header. The guide works offline too.',
     'For command-line edits, close the connected editor tab first so both clients do not compete for replies. Bootloader MIDI MODE is for installation only.'],
    ['Use the computer keyboard', 'On the connected LIVE page, [Space] toggles play and [Shift] + [R] toggles recording. Left and right select a track. Up and down change octave. Hold [F] for fill. [Esc] sends panic.',
     'On LIVE, [Shift] + [1–8] queues that pattern across all tracks. Save your edits first. These shortcuts are inactive while you read this guide.'],
    ['Check a silent track', 'Tap [HOME] to return to TRACKS. Check MASTER, then the track level on knob 2. Hold [GLO] and check for muted tracks or another track playing solo.',
     'If notes work but the sequence will not advance, check Settings → MIDI → SYNC. External sync waits for a clock source. For standalone playing use the internal clock.'],
    ['Route MIDI or USB audio', 'In Settings, choose TRACKS for MIDI input by channel. Synths use channels 1–4, drums 5 or 10. Drums transmit on 10. Choose SEL to play just the selected track.',
     'For USB audio, hold [HOME], release when the menu opens, then turn [SELECT] to AUDIO. Knob 2 chooses MASTER or FULL for separate tracks. Knob 3 sets the rate.'],
    ['Check the installed version', 'Hold [HOME] until the menu opens. Release it and turn [SELECT] to SYSTEM. Read VERSION above knob 4. Tap [HOME] to exit.']
  ]]
];

function fieldMap(root) {
  const controls = el('div', 'fg-row'), piano = el('div', 'fg-piano'), hint = el('div', 'fg-hint');
  hint.setAttribute('aria-live', 'polite');
  root.append(controls, piano, hint);
  const maps = {
    GLO: ['Mute 1','Mute 2','Mute 3','Mute 4','Mute drums','Solo 1','Solo 2','Solo 3','Solo 4','Solo drums','Fill while held','Fill next bar','','','','Tap tempo'],
    SAVE: [...Array.from({length:8}, (_,i) => 'Pattern ' + (i+1) + ' · tap to recall, hold 1.5 s to save'), '', '', '', '', 'Loop / song', 'Song record', 'This track / all', 'Song lines'],
    HOME: ['Open saved project','','New project','','Save project'],
    FX: PUNCH
  };
  const black = {GLO: ['MIDI learn'], SAVE: ['Song record','Loop / song','This track / all'], HOME: [], FX: PUNCH.slice(16)};
  function choose(mode) {
    for (const btn of controls.children) btn.setAttribute('aria-pressed', btn.textContent === mode);
    piano.replaceChildren();
    let w = 0, b = 0;
    KEYS.forEach(({white}, i) => {
      const number = white ? ++w : ++b;
      const action = (white ? maps[mode] : black[mode])[number-1];
      const key = el('button', white ? 'ivory' : 'ebony', white ? number : '');
      const desc = mode + ' + ' + (white ? 'white ' : 'black ') + number + '   ·   ' + action;
      key.disabled = !action;
      key.title = action ? desc : 'No shortcut';
      key.setAttribute('aria-label', key.title);
      if (!white) key.style.left = (w*100/16) + '%';
      key.onclick = key.onfocus = () => {
        for (const other of piano.children) other.classList.toggle('chosen', other === key);
        hint.textContent = desc;
      };
      piano.append(key);
    });
    piano.children[WHITE_KEY[{GLO:4, SAVE:0, HOME:4, FX:14}[mode]]].click();
  }
  for (const mode of Object.keys(maps)) {
    const b = el('button','btn sm',mode);
    b.onclick = () => choose(mode);
    controls.append(b);
  }
  choose('GLO');
}

function drawGuide() {
  const root = $('tab_guide');
  if (root.childElementCount) return;
  root.innerHTML = `
    <div class="fg-head"><div><small>FM-1 &nbsp; / &nbsp; SLOOP JW</small><h1>Field guide</h1></div>
    <input type="search" aria-label="Search all shortcuts" placeholder="Search all topics, e.g. undo"></div>
    <div class="fg-row fg-topics" aria-label="Guide topics"></div>
    <div class="fg-grid"><div><h2 id="fg-title"></h2><div id="fg-steps"></div></div>
    <aside><div class="fg-map"><h2>Find a shortcut</h2><p>Choose a button, then a key. This diagram never sends MIDI.</p></div>
    <div class="fg-help"><h2>At a glance</h2>
    <p>Count white keys from the left, starting at 1. For a combo, hold the first button while tapping the second.</p>
    <div><kbd>HOME</kbd> Return to tracks</div>
    <div><kbd>EDIT</kbd> + <kbd>OCT−</kbd> Undo</div>
    <div><kbd>EDIT</kbd> + <kbd>OCT+</kbd> Redo</div>
    <div><kbd>HOME</kbd> + <kbd>5</kbd> Save project</div>
    <p class="fg-warn">Tap REC briefly. Holding it for two seconds erases the track.</p></div></aside></div>`;
  fieldMap(root.querySelector('.fg-map'));
  const search = root.querySelector('input'), topics = root.querySelector('.fg-topics'), steps = $('fg-steps');
  let active = 0;
  const normalize = s => s.toLowerCase().replace(/−/g,'-').replace(/[+\[\]]/g,' ').trim();
  function render() {
    const q = normalize(search.value);
    steps.replaceChildren();
    [...topics.children].forEach((b,i) => b.setAttribute('aria-pressed', !q && i === active));
    let count = 0;
    fieldChapters.forEach(([group, heading, dest, items], i) => {
      if (!q && i !== active) return;
      for (const [title, ...lines] of items) {
        const haystack = normalize([group,title,...lines].join(' '));
        if (!q.split(/\s+/).every(word => haystack.includes(word))) continue;
        const detail = el('details'), summary = el('summary');
        summary.append(el('span','',q ? group : String(++count).padStart(2,'0')), document.createTextNode(title));
        if (q) count++;
        detail.append(summary);
        detail.open = !q && count === 1;
        const list = el('ol');
        for (const line of lines) {
          const item = el('li',line.startsWith('!') ? 'fg-warn' : '');
          line.replace(/^!/,'').split(/\[([^\]]+)\]/).forEach((chunk,j) =>
            item.append(j%2 ? el('kbd','',chunk) : document.createTextNode(chunk)));
          list.append(item);
        }
        detail.append(list);
        steps.append(detail);
      }
    });
    $('fg-title').textContent = q ? count + (count === 1 ? ' match' : ' matches') : fieldChapters[active][1];
    if (!count) steps.append(el('p','','Try a button name, “tempo” or “lights”.'));
    if (!q) {
      const dest = fieldChapters[active][2];
      const go = el('button','btn sm','Open ' + T.en['tab_' + dest] + ' →');
      go.onclick = () => showTab(dest);
      steps.append(go);
    }
  }
  fieldChapters.forEach(([name],i) => {
    const btn = el('button','btn',name);
    btn.onclick = () => { active = i; search.value = ''; render(); };
    topics.append(btn);
  });
  search.oninput = render;
  render();
}
