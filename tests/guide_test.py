# SPDX-License-Identifier: GPL-3.0-only
# Run from the repo root with Python Playwright and Chrome installed. No MIDI access.
from playwright.sync_api import sync_playwright
from pathlib import Path
import sys
Path("build").mkdir(exist_ok=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel="chrome", headless=True)
 for w in (1366,390):
  p=b.new_page(viewport={'width':w,'height':860})
  errors=[]
  p.on('pageerror',lambda err:errors.append(str(err)))
  p.set_default_timeout(3000)
  p.goto((sys.argv[1] if len(sys.argv)>1 else Path("web/editor.html").resolve().as_uri())+'#guide')
  print(errors)
  p.wait_for_selector('#tab_guide.on')
  p.screenshot(path=f'build/guide{w}.png')
  print(w,p.locator('#main').evaluate('(e)=>[e.scrollWidth,e.clientWidth]'))
  for i in range(6):
   p.locator('.fg-topics button').nth(i).click()
   print(p.locator('#fg-title').inner_text(),p.locator('#fg-steps details').count())
   assert p.locator('#fg-steps details[open]').count()==1
  p.locator('.fg-head input').fill('undo')
  assert p.locator('#fg-steps details').count()>0
  p.locator('#fg-steps summary').first.click()
  p.locator('.fg-map .btn').last.click()
  assert 'ECHO' in p.locator('.fg-hint').inner_text()
  p.locator('.fg-piano .ivory').nth(7).click()
  assert 'HALF' in p.locator('.fg-hint').inner_text()
  p.locator('.fg-topics button').first.click()
  p.locator('#fg-steps>.btn').click()
  p.wait_for_selector('#tab_live.on')
  p.locator('#tabs [data-t=guide]').click()
  p.wait_for_selector('#tab_guide.on')
  assert not errors,errors
  print('passed')
 b.close()
