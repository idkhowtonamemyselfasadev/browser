# Changelog

## A tidier window: shorter tab menu, and German all the way through

- The tab's right-click menu has 16 entries instead of 33. What is used daily stays on top; the rest is under "More for this tab", "Tools for all tabs" and "Close more".
- Tab groups, virtual browsers, the update notice, downloads, screen sharing, the proxy button and the plugin question were always in English. They follow the chosen language now.
- "Not secure" in the address bar was dark on dark and could hardly be read.
- The two broken white lines across the tab strip are gone.
- A page opened in a new tab shows its address; the bar stayed empty while it had the keyboard.

## Workspaces and terminal keys have a way in, and the unused code is gone

- Workspaces (a named set of tabs that is saved when you switch to another) are in the tab's right-click menu. They worked, and nothing opened them.
- "Terminal keys in the address bar" works: Ctrl+W, Ctrl+U, Ctrl+A, Ctrl+E, Alt+B and Alt+F. The switch was shown as on and did nothing. It now starts off, because Ctrl+W in the bar would otherwise stop closing the tab.
- Removed: 27 functions nothing could reach, the ten photo scripts behind old screenshots, and 38 pictures no page shows.

## Four switches that did nothing, and a test suite that means it

- A certificate the engine turns down is put to you again, and "Accept self-signed certificates on localhost and the home network" works. Both hung on a method Qt 6 no longer calls, so every such page simply failed to load. Only the page itself is asked about, never a picture or a frame in it.
- "Always open this site privately" opens the site in a private tab. It was saved and never applied.
- "Say at startup when a privacy setting changed" says it, in the words Settings uses. Nothing ever asked.
- A window closed within a second or two of opening no longer runs its start-up chores on a window that is gone.
- The quick PDF and the timelapse say so when their folder cannot be used, instead of doing nothing.
- The 13 test files that failed on a machine without a screen, a graphics card, Firefox or `xdg-open`, or as root, now give the same answer everywhere. New: `test_siterules.py`.

## Google refuses a sign-in: a way on instead of a dead end

- When Google answers a sign-in with "This browser or app may not be secure", the browser now says so and offers to open the same page in another installed browser, once or always. "Always" is the existing switch "Open some sites in another browser". Nothing is offered in a private tab.

## Quality of life: self-reloading tabs, last tab, F3, timers in the address bar

- A tab can reload itself, every 10 seconds to every 30 minutes (right-click the tab or the reload button). It waits while text is being typed or a video plays, keeps the place on the page, does not send a form a second time, writes no extra history, and ends when the tab goes to another site.
- Alt+Q goes back to the last tab, and again to return.
- F3 or Ctrl+G and Shift+F3 step through the matches from anywhere on the page, and bring a closed find bar back with the last search.
- `timer 10m tea` in the address bar offers a timer. A timer now goes off on the second instead of up to twenty seconds late.
- Reload every tab is in the command palette.

## Engine update: PyQt6 6.12.2, PyQt6-WebEngine 6.140.1

- The start page, Settings and the other seven pages of the browser's own work on the new engine: it no longer lets them load the script that connects them to the browser, so none of them could read or save anything. The browser hands it to them itself now; the older engine keeps working.
- The security checks open all nine pages and make sure each one reaches the browser; they passed while every one of them was cut off.

## Two months, round 52: bookmarks and downloads fourth look (141st pass, fix 386)

- A deleted bookmark's offline copy (and its row) is removed once the Undo window is over; it stayed on disk for good.
- Restoring the browser's own JSON bookmark backup brings back separators, the dates entries were added and folder locks.

## Two months, round 51: tabs and history fourth look (140th pass, fix 385)

- Reopening a closed tab no longer writes every page of its Back trail into the history again as a visit made now.
- A page read while the tab's history was paused (or history was off) is no longer named as the next page's "came from" in history.json.
- Test 359 no longer trips when the test server's port happens to contain 359.

## Two months, round 50: game tab moved to a window keeps its protection (fix 384)

- A game-protected tab moved to a window of its own stays protected (never slept or discarded, asks before closing, keyboard lock on); it was left behind with the old view.

## Two months, round 49: gaming third look (139th pass, fix 383)

- Game mode switched in one window now sleeps, mutes and brings back the tabs of every window: from the other window, off left the first window's tabs asleep and muted.
- The controller's shoulder buttons step over group headers and hidden tabs, as Ctrl+Tab does.
- A background tab's controller loop survives the gamepad being turned off and on again before the tab is shown.
- Turning the gamepad on or off reaches popped-out tabs.
- The Discord mute/deafen/hang-up keys find the Discord tab in any window.

## Two months, round 48: devtools third look (138th pass, fix 382)

- The console menu and error badge show only the current page's errors: after the tab moved on, a clean page listed the previous site's errors. The log itself is still kept across pages for the agent bridge.

## Two months, round 47: windows and fullscreen third look (137th pass, fix 381)

- A video leaving fullscreen inside F11 no longer takes the window out of F11 as well (the engine's echo of our own exit was handled as a second exit).
- The fullscreen bar's stop/never on a popped-out tab ends that window's fullscreen, not the main window's.
- Leaving F11 keeps an auto-hidden toolbar tucked away instead of leaving it stuck up until the mouse touched the top edge.

## Two months, round 46: network third look (136th pass, fix 380)

- Switching the proxy (menu, profile saved or deleted, proxy rules) now reaches every open window: the other windows kept the old route for the browser's own fetches, and showed it on their proxy button, until a restart.

## Two months, round 45: start page third look (135th pass, fix 379)

- Two open start pages no longer write over each other's quick links, wallpaper or search position: a save on one is pushed to the other open own pages, and a start page re-reads the shared store when it is shown again.

## Two months, round 44: context menus third look (134th pass, fix 378)

- Closing several selected tabs asks before a locked tab or a running game goes, like every other bulk close.
- Developer > Copy selector picks the element under the cursor at any zoom.
- The character picker and Open-with submenus are freed with the right-click menu instead of piling up in memory.
- Copy page as uses a popped-out tab's page title instead of its host name.

## Two months, round 43: themes third look (133rd pass, fix 377)

- The day/night theme plan (themeSchedule) actually runs now: a minute's wall-clock poll switches on its edges only, so a theme picked by hand stays until the next edge; a deleted theme in the plan is ignored.
- A theme change restyles every window's session bar, suggestions popup, rail and dock, not only the window it came from.
- A new accent on a theme of your own changes that theme instead of adding another "Accent Accent" copy.
- The own-page theme only paints the browser's own pages, not an exported bookmarks.html in Downloads.

## Two months, round 42: screenshots and capture third look (132nd pass, fix 376)

- The quick PDF asks first in a private tab, like every other capture, instead of writing the page to the downloads folder.
- Copy with link, annotate, the stamped capture, the selection picture and the phone screenshot blur password fields when that setting is on.
- A crisp (HiDPI) capture survives its tab closing mid-load, and its hidden view is always thrown away.
- A screenshot file name with a folder in it ("%Y-%m/shot") saves into that folder; one with "../" stays inside the screenshot folder.
- An inner-area capture puts the scroller back where it was, not at the top.

## Two months, round 41: video and sound third look (131st pass, fix 375)

- The sleep timer and "Pause everything" now reach popped-out tabs and every other window, with one pause flag shared by all windows.
- The A-B loop key says what it did in words ("Loop starts at 1:15", "Looping 0:05 - 1:01:40", "Loop off") instead of raw a:75 / None.

## 2026-11-30 — two months on the browser, round 40 (part ninety-four: split view, the tab strip and workspaces, third look)

- **Opening the workspace you are in keeps the tabs you opened since.** It reopened the
  copy read before saving and closed everything newer, and the next switch saved the old
  tabs over the new ones.
- **Moving the tab strip keeps the tabs in rows.** The multi-row layout was lost until
  something else changed it.
- **A tab-rows setting that is not a number no longer resets every setting at start.**

## 2026-11-30 — two months on the browser, round 39 (part ninety-three: plugins and userscripts, third look)

- **Userscripts stay off the browser's own pages.** A script with no site rules, or with
  `<all_urls>`, also ran on the password manager, the history and the settings pages and
  could read what they show. Now scripts run only on web pages (and files you open).
- **A script file built to stall the reader no longer freezes the browser.** A header of
  blank lines took 40 seconds to read at every start; it is now read line by line.
- **@match ignores the #part of an address**, so scripts run on single-page apps opened at
  `/app#/inbox`; **non-ASCII and IPv6 hosts in a rule match too.**
- **The userscripts menu shows every rule and the exclusions**, keeps "&" in titles, and
  names every storage grant a script asks for.

## 2026-11-29 — two months on the browser, round 38 (part ninety-two: reader mode and read aloud, third look)

- **Panic stops the voice reading a page out.** It muted and blanked every tab but the
  speech is a program of its own, so it kept reading the page aloud, private ones too.
- **Closing the window or quitting stops it as well**, instead of leaving it talking with
  nothing left that could stop it.
- **A saved reading place is not erased by a page that has not settled yet** (a quick
  reload or redirect before the browser scrolled back to it), **and one cleared with the
  history is not written back** when you leave the page.

## 2026-11-29 — two months on the browser, round 37 (part ninety-one: the password vault, part two)

- **Bitwarden identities import with their name, email, phone and address.** They came
  across as a title and a note, and two identities with the same title became one.
- **A Bitwarden login keeps its other web addresses** (as fields), and one already in
  the vault takes the file's custom fields, such as a security answer, instead of
  dropping them.
- **A Bitwarden card without an expiry month gets no expiry**, not a made-up "00/27".
- **An encrypted vault backup carries the never-save list**, so a restore does not start
  offering to save passwords on sites you had said "never" to.

## 2026-11-29 — two months on the browser, round 36 (part ninety: the password vault, third look)

- **Merging duplicate logins keeps the live two-factor secret.** The oldest login's
  secret stayed beside the newest password, so after setting up 2FA again the merged
  login could not make a working code. The newest one wins; the older one is kept as a
  hidden field, not thrown away.
- **A merge keeps the twins' earlier passwords**, their star and their title; it kept
  only their current passwords before.
- **A merge the store refuses changes nothing** instead of showing a merged login that
  was never saved.
- **Importing a Chrome/Firefox CSV into 1Password leaves unchanged passwords alone.**
  With the password held out of memory, every row looked newer: the store's password
  was overwritten and no history was kept.

## 2026-11-29 — two months on the browser, round 35 (part eighty-nine: bookmarks, third look)

- **A locked folder takes nothing new.** "New folder" on a locked folder, or bookmarking
  a page into one from the menu, went straight past the lock.
- **"Switch bookmarks to https" no longer overwrites what you did meanwhile.** Its
  answers come seconds later; an address you changed, a lock you set or a bookmark you
  deleted in that time was overwritten, and it could make an https twin.
- **Merging from the mirror folder saves once.** Every added link was a full save,
  both mirror files on the share and every bar rebuilt, which froze the window.
- **Markdown export keeps links with brackets whole**, like Wikipedia's "Foo_(bar)".

## 2026-11-28 — two months on the browser, round 34 (part eighty-eight: the history page, third look)

- **Deleting a site from the history page takes what you typed there too.** "Forget this
  site", deleting its rows, a search delete and a time-range delete all left that site's
  form drafts and remembered box values in config.json.
- **Pages deleted while the encrypted history was locked lose their thumbnails, page
  words and reading places** once it is unlocked; before, those stayed on disk with
  nothing pointing at them.

## 2026-11-28 — Discord really stays signed in now (fix 367)

- **The goodbye is a real one.** The earlier fix sent each page script-made
  beforeunload/pagehide/unload events. Discord takes its login out of local storage
  while it is open and only writes it back on a real (trusted) beforeunload, so it
  ignored them and still logged you out. Every web page is now sent to about:blank before
  the engine shuts (and a closed tab before it is deleted), which fires the real events.
  A "leave this site?" question during the quit is answered yes instead of shown.

## 2026-11-28 — two months on the browser, round 33 (part eighty-seven: downloads, third look)

- **"Download again" goes out in the virtual browser the file came from.** It went
  through whatever tab was in front, so a file behind a login in another virtual browser
  came back as a login page (or not at all) and landed in the wrong folder.

## 2026-11-28 — two months on the browser, round 32 (part eighty-six: the Settings page, third look)

- **"Keep these sites awake" takes a pasted address.** A whole link (a YouTube video, a
  player page) was saved as typed and never matched the site, so that tab was put to
  sleep anyway. It is now kept as its site.
- **A new minimum text size reaches every window**, split halves and popped-out tabs
  too, not only the tabs of the window Settings was opened from.

## 2026-11-28 — two months on the browser, round 31 (part eighty-five: import and export, third look)

- **A theme file with broken colours is refused** instead of being saved with Mocha's
  background or text in their place, which could leave dark text on a dark page.
- **VS Code themes with comments or trailing commas import.** They are JSONC, and every
  one of them was called a bad theme. A five-digit "#abcde" is no longer read as a colour.
- **A theme export that cannot be written says so**, and a theme name with "/" in it no
  longer points the save dialog at a folder that does not exist.
- **Firefox history comes from the profile you use**, the one changed last, not
  whichever folder the disk listed first.
- **No history import while the encrypted history is locked.** With nothing to compare
  against, every address looked new and came back twice at unlock.
- **"N pages taken over" counts what was kept** after the history cap trimmed it.

## 2026-11-27 — side panel apps, a shortcuts page, and Discord staying signed in

- **Discord no longer logs you out at every restart.** On quit the browser destroyed its
  pages without the "leaving" events a normal close sends. Discord takes its login out of
  local storage while it is open and writes it back right then, so it was lost every
  time. Every page now gets its beforeunload / pagehide / unload before the engine shuts.
- **Closing just the Discord tab keeps you signed in too.** A closed tab's page now gets
  the same goodbye before it is deleted (muted at once, gone a moment later).
- **Apps in the side panel.** A column of app icons runs down the panel (Discord, Amazon
  Music, Claude, ChatGPT, Modrinth to start). Each app keeps its own page loaded behind
  the others, so a chat stays connected and music plays on while you look at another.
  "+" puts the page in front in the panel; right-click an app to reload or remove it.
- **Keep the side panel open.** A new switch in Settings → Tabs: the panel comes back at
  every start, with the app you had in it.
- **Keyboard shortcuts get their own page in Settings**, with a search box.

## 2026-11-27 — two months on the browser, round 30 (part eighty-four: notes, side panel and tab sidebar, third look)

- **A private window's panel takes no website, notes drawer or not.** With the notes
  drawer open in a private window, picking a site from the panel's menu loaded it with
  the normal logins under a "Private window" title and saved its address to disk.
- **"Make a to-do of this tab" leaves a locked or game tab open.** It filed the to-do
  and closed the tab straight past the lock and the game's "unsaved progress" question.
- **A page title can no longer pose as a to-do's link or due date.** A title holding
  `<https://...>` or `(due: ...)` read back with the wrong link, or with a due date
  nobody set that later rang. Both are now written as Markdown escapes.
- **The panel's page moves into a tab of the main browser.** With another virtual
  browser in front, the arrow opened it there, in another cookie jar, signed out.
- **F9 in an app window changes nothing.** It wrote "tabs on the left" (Shift+F9:
  folded) into the shared settings, and the next normal window came up that way.

## 2026-11-27 — two months on the browser, round 29 (part eighty-three: zoom, site rules and forgetting a site, third look)

- **A forgotten site is gone from Recently closed and the snapshots too.** "Forget this
  site" cleared its history, cookies and permissions, but Ctrl+Shift+T and the
  Recently closed menu still reopened its pages, and the saved tab snapshots kept its
  addresses and titles in config.json until a full history wipe.
- **A site rule reaches every window at once.** Turning JavaScript or images off (or
  back on) for a site changed only the window it was set in; the same site's tabs in
  another window or a popped-out tab kept the old setting until they next loaded.

## 2026-11-27 — two months on the browser, round 28 (part eighty-two: find in page, third look)

- **Find in all tabs stays in this virtual browser.** It searched every tab in the
  window, the other virtual browsers' hidden tabs too, and listed their titles with a
  piece of their text: searching "invoice" in Work showed a mail tab from Personal.
- **A find-in-all-tabs result goes to that tab.** A row remembered where its tab sat in
  the strip, so a tab closed or moved while the list was open sent the click to another
  one. It now goes to the tab itself, unfolding its group if needed.
- **Find and replace works in the field you are in.** After "Edit in my editor" once,
  every later find and replace (and the next editor) went on using that old field, and
  the field you were typing in stayed unchanged. The remembered field is now used only
  to write the editor's text back, then forgotten.

## 2026-11-26 — two months on the browser, round 27 (part eighty-one: backups, third look)

- **A bookmark backup that cannot be read says so.** Picking a cut-off or unreadable
  backup changed nothing (correctly), then flashed "0 bookmarks restored ✓" as if it
  had worked. It now says the backup could not be read and that the bookmarks are
  unchanged. A real, empty backup still restores as before.

## 2026-11-26 — two months on the browser, round 26 (part eighty: virtual browsers, third look)

- **Closing a virtual browser cleans up after its tabs.** Its tabs were dropped without
  the rest of what closing a tab does, so a screen recording of one kept running on a
  deleted page and lost its frames, and fullscreen and the find bar held on to it.
- **Two browsers with the same name can be told apart.** With "ask where outside links
  open" on, two "Throwaway" (or two "Clean room") browsers looked the same, and picking
  the second sent the link to the first. A repeated name is now numbered, and the pick
  goes to that exact browser.

## 2026-11-26 — two months on the browser, round 25 (part seventy-nine: tab groups, third look)

- **A kept group whose browser is gone reopens whole.** Its tabs carried the closed
  browser's id, which turned into the main browser, so they opened in a new
  "Work 2" there and left "Work" an empty header. Every tab now goes to the group
  that was reopened.
- **Two kept groups of the same name stay apart.** Keeping "Work" from one virtual
  browser while another browser's "Work" was already kept merged the two and moved
  the first one's tabs into the second one's cookie jar, logins and all. The second
  is now kept beside it as "Work 2".
- **Merged windows keep group colours.** A group that arrived as "Work 2" lost its
  colour and its folded state.

## 2026-11-26 — two months on the browser, round 24 (part seventy-eight: reader mode and printing, third look)

- **Every reader tab follows a changed option.** A new width, font size or picture
  setting restyled only the tab it was picked in; a second tab already in reader mode
  kept the old look until the reader was switched off and on.
- **The selection reader keeps the same limits.** Reading just a selection used the raw
  size and width, so a hand-edited font size of 400 came out 400px there while the
  whole-page reader stayed sane. Both now share one clamp.
- (Round 23, downloads, third look: nothing confirmed, nothing to change.)

## 2026-11-25 — two months on the browser, round 22 (part seventy-seven: the PDF viewer, third look)

- **Back to your page, even from a #zoom link.** Opening a PDF you had read before
  through a link like `doc.pdf#zoom=100` stuck `#page=12` on behind the zoom, so the
  viewer read it as one odd setting and stayed on page 1. The page now goes first and
  the link's own settings follow it.
- **A slow Save as PDF that finishes late says done.** A huge page that took longer
  than two minutes was marked failed, and stayed failed after the PDF was written. A
  late success now turns the row to done.
- Tests: two checks made steady (one waited for the wrong message, one matched the
  test server's port number).

## 2026-11-25 — two months on the browser, round 21 (part seventy-six: site permissions, third look)

- **A card left behind by a moved tab no longer stores "always allow".** When a tab
  moved to another group or virtual browser while a permission card was up, its page
  was swapped but the card stayed. Clicking Allow then answered nothing yet still wrote
  a permanent grant. The swap now takes the tab's cards and queued asks with it, and a
  card whose page is gone stores nothing.
- **"Revoke all" shows up in the permission log.** It wiped every grant silently, so the
  log kept showing grants that no longer existed. Each one now gets a "revoked" line.

## 2026-11-25 — two months on the browser, round 20 (part seventy-five: agent control, third look)

- **An agent can only open tabs in virtual browsers you have.** Any name
  it sent made a new cookie jar on disk, and the name "private" took the
  private jar's place, so every private tab after it kept its cookies.
- **Private tabs stay out of the event stream.** A program listening for
  events heard the address and title of every page a private tab loaded,
  and of sites outside your bridge site list.
- **The agent client waits as long as it asked the browser to.** A wait
  given in milliseconds, and an "ask" for a page that never loads, were
  cut off at 60 s; and a batch of steps no longer changes the list it
  was given.

## 2026-11-24 — two months on the browser, round 19 (part seventy-four: the address bar, third look)

- **Names on your own network stay at home.** Typing nas.lab, pi.hole,
  wiki.acme or view-source:10.0.0.5 asked Google for suggestions about
  them; now any dotted name and any address without "//" is left alone.
- **A site search stays a site search.** Tab on a site, type, then Enter
  on a highlighted suggestion: a second, plain search replaced the
  site's own one.
- **Up and Down in the bar remember their place per tab.** The first Up
  in another tab could show an empty bar.

## 2026-11-24 — two months on the browser, round 18 (part seventy-three: history, third look)

- **A site you never record stays out of the history.** Clicking a link
  away from it wrote its full address into the next page's entry as
  "where you came from".
- **A deleted page is gone from the other entries too.** Deleting a page
  (or forgetting a whole site) left its address in the "came from" of
  the page you opened next.
- **"Clear history" takes the damaged copies too.** A history file that
  could not be read was set aside as a copy, and clearing left it there.

## 2026-11-24 — two months on the browser, round 17 (part seventy-two: bookmarks, third look)

- **A bookmark kept for one virtual browser stays there.** The star,
  Ctrl+D and the Favourites search saw bookmarks marked for another
  virtual browser, and Ctrl+D could delete one this browser does not
  even show.
- **Locked folders stay locked.** Taking a moved site's new address and
  moving bookmarks to https changed bookmarks inside a locked folder.
- **Importing your own export brings back the tags, notes and
  nicknames.** They were dropped.
- **Big imports are fast.** Every imported bookmark saved the whole file
  and redrew every window; now it is saved once. An import that brings
  nothing in no longer takes away the Undo of a bookmark you just
  deleted.
- **"Bookmark all tabs" with nothing to keep** no longer leaves an empty
  folder behind.

## 2026-11-24 — two months on the browser, round 16 (part seventy-one: session and crash recovery, third look)

- **Tab snapshots cover every window.** Only the first window's tabs were
  in a snapshot, so a second window's tabs could not be brought back.
- **Tabs picked after a crash keep their group colours.** They all came
  back in the default colour.
- **A crashed tab that fails to reload** no longer makes the next page
  in that tab jump to the old page's scroll spot.
- **A reopened tab stays out of the pinned tabs.** Ctrl+Shift+T could put
  a loose tab in among the pinned ones.

## 2026-11-23 — two months on the browser, round 15 (part seventy: reading and translation, third look)

- **Read aloud speaks the page's language.** It used the language you
  translate into, so a French page was read with a German voice.
- **Translating no longer reloads your own pages.** Each translation saved
  the settings and reloaded Settings, Notes and every other own page in
  every window, even with the language unchanged; unsaved typing there
  could be lost.
- **Saving a page as text works on more sites.** Pages that wrap
  everything in one big form (common on older business sites) came out
  empty, and a link inside an SVG picture stopped the save altogether.

## 2026-11-23 — two months on the browser, round 14 (part sixty-nine: Settings, looked at page by page)

All 25 Settings pages were photographed in the light theme and looked at.
They hold together well; one page did not:

- **The proxy page speaks your language.** "System", "Direct" and "Add
  rule" were English in every language.

## 2026-11-23 — two months on the browser, round 13 (part sixty-eight: keys and the mouse, third look)

- **Two switches that did nothing now work.** "Ctrl+Tab in most recently
  used order" was saved and ticked, but Ctrl+Tab always went in strip
  order; and "switch to a tab when dragging over it" changed nothing at
  all. Both do what they say now.
- **Peek and Ctrl+Tab stay in the browser you are in.** Holding the peek
  key or cycling in most-recently-used order could jump into a tab of
  another virtual browser without switching to it; letting go of peek
  after closing a tab could land on the wrong one.
- **Keys you let a site keep, per subdomain.** Unticking a key a subdomain
  inherited from its main site ticked it again, and ticking another one
  dropped the inherited keys there. And a key you gave a site now
  reaches it even with "pages may not grab keys" on.
- **Small ones.** Searching for a selected word from a private tab goes
  through the private search, and a right-click on a tab no longer leaves
  the strip thinking a drag is going on.

## 2026-11-23 — two months on the browser, round 12 (part sixty-seven: forms, third look)

- **Card fill puts the number in the number box.** On a checkout whose
  "pay by card" radio button is called "creditcard", the card number went
  into the radio button and the real number box stayed empty. Card and
  address fill now only type into boxes that take text (and a CVV box that
  hides what is typed); a file-upload box labelled "address proof" no
  longer stops an address fill half way.
- **Card numbers and codes are not kept as drafts.** The page-side draft
  keeper (so a reload does not lose what you typed) also kept card numbers,
  security codes and one-time codes typed into plain text boxes, in
  storage the page itself can read; a password made visible with the
  "show password" eye was kept too. These boxes are now recognised by
  their names as well (cc_number, otpCode, Prüfnummer …).
- **A saved choice in a list comes back** when a form draft is restored
  (country, topic); only lists with an empty first entry did before.
- **A locked vault says it is locked** instead of "no saved addresses" or
  "no saved cards".

## 2026-11-23 — two months on the browser, round 11 (part sixty-six: media, third look)

- **Your speed wins.** With "skip silence" or "catch up to live" on, a speed
  you set yourself (a speed key, 1.25x, 1.5x) was put back within a
  moment, and lost when the feature was switched off. Both now take your
  speed as the new normal.
- **Skip silence listens to the right video.** On a page with several
  videos it could measure one video's sound and speed up another; it now
  says it cannot rather than guess.
- **The desktop's media widget forgets a page with nothing playing.** After
  you paused a video and took that tab to another page (mail, the bank),
  the desktop's player widget and lock screen kept showing that page's
  title and address as if it were a track.

## 2026-11-23 — two months on the browser, round 10 (part sixty-five: virtual browsers, third look)

- **The clean room stays clean.** "Open in a clean room" looked the site up
  in your site rules first: with a rule sending that site to one of your
  browsers, the "keeps nothing" visit opened in that browser instead,
  logged in and written to its history. It now always opens in its own
  throwaway browser (and without an extra blank tab).
- **Site rules open the tab where it belongs.** A link sent to another
  browser by a site rule, opened in the background, showed up in the
  browser you were in; opened in front, it could leave a stray blank tab
  in the target browser. Both fixed, also for "open link in another
  browser".
- **The first browser cannot be closed.** It could be closed from its
  menu, but it is the browser's own jar: it came back at the next start
  with every login.
- **Downloads per browser.** Saving a video with yt-dlp and the "ask where
  to save" dialog now use the virtual browser's own download folder.

## 2026-11-23 — two months on the browser, round 9 (part sixty-four: sleeping tabs, third look)

- **Game mode ends with the game.** Quitting the browser while game mode
  was on left it half on at the next start: every site's notification
  request was quietly refused, no tab was asleep, and the next press of
  the key turned game mode off instead of on (and unmuted tabs you had
  muted yourself). It now always starts off.
- **A snoozed tab comes back where it was.** A tab snoozed out of a tab
  group woke up loose, and the group's name and colour were gone. It now
  returns to its group, in its colour.
- **"Lower priority for background tabs" waits a little.** It turned a
  tab down the moment you looked away, and that cannot be undone while
  its process lives, so a tab you went straight back to stayed slow. Only
  tabs unseen for ten minutes are turned down now.
- **The whole test run is green on the new machine** (117 suites), apart
  from the screen-sharing test, which needs a real screen.

## 2026-11-23 — two months on the browser, round 8 (part sixty-three: page guards, third look)

- **"Blocked" means blocked for the battery, USB and MIDI too.** Refusing
  a site the battery, USB devices, Bluetooth, serial ports, game
  controllers (HID) or MIDI only took away the constructor's name: the
  page could still call `navigator.getBattery()` and get the real battery
  level while the menu said it was blocked. The ways in on `navigator`
  are closed now as well.
- **The popup guard leaves a page's own navigation alone.** With "write
  down the windows a page tried to open" on, a page that moves itself with
  `window.open(…, "_self")` (checkouts, app links) went dead. Only a new
  window is held back now.
- **The connection note no longer breaks sites.** With "note the live
  connections a page opens" on, a site that builds its own socket class on
  top of WebSocket lost its methods.
- **Address rules ignore case.** A block or redirect rule typed as
  "Tracker.Example" never matched.

## 2026-11-23 — two months on the browser, round 7 (part sixty-two: a ticking title costs nothing)

- **No more disk write every second for a busy tab.** A page whose title
  keeps changing (a timer, an unread count, a live chat) rewrote the whole
  history file, synced to disk, on every change for as long as it was
  open. A title-only change is now written once things have been quiet
  for two seconds, and at the latest when the browser closes.

## 2026-11-23 — two months on the browser, round 6 (part sixty-one: a faster start, and downloads a third time)

- **The browser starts about three times faster.** Started as
  `python3 browser.py`, Python compiled all 84,000 lines again on every
  launch: about 0.6 s of nothing. The new `launch.py` loads it from its
  compiled form instead (0.9 s to 0.3 s until the browser is ready, measured);
  a restart and the graphics re-start use it too. Installed packages
  start through it and compile the program once at install.
- **Downloads.** The "no room for this" question now measures the disk the
  file is actually going to (a private or per-browser folder on another
  drive was judged by the default folder's room). A file type you blocked
  is also asked about when your naming pattern is what gives it that
  ending. An "open with" rule with a quoted program path containing a
  space works, instead of quietly falling back to the desktop's choice.

## 2026-11-23 — two months on the browser, round 5 (part sixty: polish from screenshots)

Every own page was photographed in a dark and a light theme and looked at.

- **Your language everywhere you look first.** The address bar said
  "Search or enter address" and every new tab "New tab" in English,
  whatever language the browser was set to; both follow the language now,
  and change with it.
- **Hidden means hidden.** History showed its row of selection buttons
  (Open, Bookmark, Delete, …) with nothing selected and nothing in the
  list; a page rule kept it on screen. Every own page now really hides
  what it marks as hidden.
- **Scrollbars match the theme.** Only Settings had themed scrollbars;
  the first-run setup's step list and language list, and the other own
  pages, showed bright default ones on a dark theme.
- **Downloads** no longer offers "Clear finished" when nothing has
  finished.

## 2026-11-23 — two months on the browser, round 4 (part fifty-nine: private mode and cookies, third look)

- **Read later keeps no private tab.** Ctrl+Alt+D on a private tab put
  its address and title into the settings file. Now it says that a
  private tab keeps nothing.
- **A throwaway browser is not the private one.** Both were filed as the
  same cookie jar: a private tab's cookie editor and cookies.txt showed
  the throwaway browser's cookies (and the other way round), and closing
  the last private tab emptied a still-open throwaway's list.
- **"Forget this site" forgets all of it.** A subdomain with its own
  "allow" rule had its cookies deleted but kept its local storage,
  databases and service workers; popped-out tabs and the second half of
  a split view were skipped entirely. Only a cookie rule's own clean-up
  spares an allowed subdomain now.
- **A browser set to forget its cache on exit does.** The cache wipe could
  still be running when the browser closed; it is now written down and
  finished at the next start.
- **The cookie editor knows international sites.** A site like
  bücher.de showed no cookies and a cookie set by hand landed nowhere;
  removing a cookie you had just set by hand also really removes it now.
- **Private downloads** are no longer asked about a file of the same name
  in your normal downloads folder.

## 2026-11-23 — two months on the browser, round 3 (part fifty-eight: an idle browser stays idle)

- **No more script in the front page four times a second.** The poll
  that picks up vim keys, sideways swipes and dragged links ran in the
  tab in front all the time, even with all three switched off (the
  default), and slowly grew that page's memory. It now only runs when
  one of them is on. Measured on an idle start page: about 36 MB an hour
  of growth before, essentially flat after.

## 2026-11-23 — two months on the browser, round 2 (part fifty-seven: the password vault, third look)

- **A 1Password token is never stored unencrypted.** If the vault
  locked itself while the token box was open, the token was written in
  the clear beside a vault that promises it never is. Now it asks to
  unlock again, or keeps nothing.
- **Vault Password off means off for server logins too.** A name and
  password typed into a site's HTTP sign-in box were still offered for
  saving with Vault Password switched off.
- **A generated password goes only where it was made.** If the tab
  moved to another site while the password was being filled in, it was
  saved under the new site; now it is not saved (it stays on the
  clipboard as the only copy). With a 1Password store the save no
  longer freezes the window.
- **The access log keeps what happened.** With the built-in vault, a
  password revealed just before quitting was missing from the log
  afterwards, and a cleared log could come back.
- **Imports and sign-ins.** A Bitwarden JSON export saved by a Windows
  tool (with a byte-order mark) imports instead of saying "nothing
  imported", and a sign-in with an absurdly long password is no longer
  offered for saving cut short.
- **A revealed password does not wait in a closed pane.** The Passwords
  pane is kept alive when it closes; a value revealed and then left with
  Esc stayed in it. Now it is covered again when the pane is hidden.

## 2026-11-23 — two months on the browser, round 1 (part fifty-six: memory and test health)

- **The start page no longer leaks.** Its clock built two new date
  formatters every second and rewrote the same text 59 times a minute;
  measured, that grew the page's memory by about 265 MB an hour. Now the
  formatters are kept and the text is only written when it changes:
  about 9 MB an hour. The downloads page had the same habit while a
  download runs and keeps its formatters now too.
- **Website look is sturdier.** The script that applies scrollbars,
  selection colour and text size to pages no longer gives up on a page
  where it cannot read the background.
- **The whole test run is green again on the new machine.** Six suites
  had gone stale since earlier fixes (two password tests still faked an
  old function shape, a vim-keys test sent keys to a hidden window, a
  bookmark test opened its page in a private tab it had left open, a
  look test did not expect website theming to be on, and a GPU report
  test checked the test machine instead of the browser).

## 2026-11-22 — line-by-line review, day 5 (part fifty-five: eighty-eighth to ninety-sixth passes)

Nine more searches: second looks at permissions and notifications, the
context menus, windows and fullscreen, settings taking effect, startup
and shutdown, the browser's own pages, developer tools and tab
collections, and a third look at the address bar. Fixed here:

- **Notifications and media.** A desktop notification's text is cut to
  a sane length and its body can no longer carry markup from a page;
  stopping a site's camera or microphone also drops its media keys in
  every window.
- **Context menus.** Labels with "&" show correctly and the search label
  stays on one line; dictionary look-ups and image search only go where
  they should; bookmarking a selection never takes a private tab's page;
  "close other tabs" spares locked and game tabs; a locked bookmark
  folder can no longer be sorted or given a separator.
- **Windows and fullscreen.** A reopened window comes back in its own
  virtual browser without a spare start tab, and does not bring back
  throwaway tabs; locking a window also hides its popped-out tabs;
  window-fill gives the chrome back when the page moves on or has no
  video; leaving fullscreen keeps a maximized window maximized, and the
  saved window size is the normal one.
- **Settings.** The wheel-volume switch and the caption style reach
  every window, the split view and popped-out tabs at once.
- **Startup and shutdown.** A SIGTERM, SIGINT or SIGHUP (a logout, a
  shutdown) now closes the browser cleanly, saving the session, instead
  of leaving it marked as still running; a damaged session list is
  repaired at start.
- **Address bar.** The hover line shows the real host of a link, a
  dotless name with a port opens as an address, keyword and site searches
  no longer trigger remote suggestions, and "go to selection" drops
  trailing punctuation.
- **Developer tools.** "Home network" means private address ranges only
  (not documentation or reserved ones), a failed request says why, and
  bad header names or methods are refused instead of sent.
- **Tab collections.** Opening a set no longer opens a second copy of a
  pinned, locked or game tab that stayed open, and a pinned private tab
  never stands in for a saved page; a group put aside comes back in its
  own colour, even when it has to be renamed; "close duplicates" and
  "close this site's tabs" spare game tabs.

## 2026-11-14 — line-by-line review, day 4 (part fifty-four: seventy-third to eighty-seventh passes)

Fourteen more searches: second looks at notes and the desk, the engine
that themes websites, downloads, the password vault, tab sleeping,
virtual browsers, cookies, forms, the session file and crash recovery,
media, keys and the mouse, and tab groups with the split view; a third
look at bookmarks and history and at the agent bridge. About 80 bugs,
fixed here:

- **Notes and the desk.** A note whose name starts with a dot opens
  that note and nothing else, and deleting it deletes that note. A note
  saved by another program with a byte-order mark keeps its header and
  its first to-do; indented or repeated header lines are kept on save.
  Adding to a collection starts a new line, ticking a to-do leaves the
  other lines as they were written, and editing one snippet no longer
  cuts every long snippet short. A note changed by Syncthing or another
  editor while it was open is not silently overwritten. "This page" in
  the drawer does not pass a private tab to a note, saving an article as
  a note says so when it fails, and the agenda shows timed events over
  several days, all-day events given only a length, and leaves cancelled
  events out.
- **Website themes and downloads.** A translucent card on a themed page
  keeps its dark colour. "Download again" on a file the browser made
  itself no longer downloads the web page into it; raising "at most N at
  once" starts every waiting download, and a waiting download cancelled
  from its bar leaves the queue.
- **Bookmarks and history.** An encrypted history is never written over
  in plain text, even after a settings reset or a restore: the pages wait
  for the vault, or the old file is kept aside, and clearing still
  clears it. The same page read in a virtual browser and in a normal tab
  stays in both histories; forgetting a site also takes it out of a
  pending Undo and out of the address bar's suggestions; "Delete range"
  covers encrypted pages not read yet. The bookmark copy in a shared
  folder is replaced in one step, and a failed history import leaves no
  copy of the other browser's history behind.
- **Passwords.** A failed encrypted export or an empty import says so
  instead of failing silently, the encrypted export replaces the old copy
  in one step (a full stick no longer destroys last week's backup), a
  mistyped two-factor secret is refused instead of erasing the working
  one, and the 1Password store keeps its access log across restarts.
- **Sleeping tabs and the session.** A snoozed tab comes back in its own
  virtual browser, pinned, locked and named as it was. Unticking "keep
  awake" on a site a parent rule holds lets it sleep, clicks and scrolling
  count as activity for the idle housekeeping, and setting a memory
  budget on a machine without pressure counters no longer tells you to
  set one. Closing the last ordinary window while a private one stays
  open saves the session first.
- **Virtual browsers and cookies.** Browser names are unique whatever
  the case, a rename keeps its site rules, and the most specific site
  rule wins. A link from another program sent to another browser switches
  to it (and no longer lands in this browser's group), "Open in that
  browser" leaves no blank tab, a closed browser set to forget its history
  does, a crash no longer keeps a cache meant to be forgotten, and a
  bookmark copied into another browser shows there. Cookies kept "until
  close" are gone after a crash too, and removing one cookie in the
  editor no longer removes its www twin.
- **Forms.** A draft holds only what you typed: buttons, sliders, colour
  pickers and untouched lists no longer fill the draft list and push your
  real drafts out. Two boxes of the same name get their own drafts back,
  a card number never goes into an expiry or CVV box (and a "Secure card
  number" box still gets it), and an IPv6 page's drafts are forgotten
  with the site.
- **Agent bridge.** The Markdown of a page inside a form (and its title
  in a header) is no longer empty, code blocks keep their lines, scrolling
  answers where the page is, tables list each table once, a cut HTML page
  says so, "close my tabs" leaves a tab you locked, a macro is only
  reported saved when it was, and a client limited to some sites cannot
  restart the browser.
- **Media.** A remembered volume no longer unmutes a muted video, and a
  site turned down stays turned down on players from another domain. The
  camera/microphone marker sees popped-out tabs, "resumed at" is said
  only when it happened, captions show "&" instead of "&amp;", a site's
  autoplay rule also holds for videos that start later (but not for a
  play you or your media keys start), and "catch up to live" leaves
  normal videos and your speed alone.
- **Keys and the mouse.** A site's own getting-around switches survive
  its next load, the arrow-key step leaves text boxes inside web
  components alone and works with "keep my keys" on, middle-button
  scrolling stops when you switch away, and a gesture's line never stays
  on the page.
- **Tab groups and the split view.** Renaming, ungrouping or closing a
  group includes its tab in the split view, a group name with "&" shows
  correctly, keeping a group never replaces an earlier kept one with
  nothing, kept groups can be reopened from the group menu (once, in
  their own virtual browser), merging windows keeps a same-named group of
  another browser as its own group, a tab back from the split view keeps
  its icon and private mark, and a group moved to its own window keeps
  its split tab and its fold.

## 2026-11-14 — line-by-line review, day 4 (part fifty-three: sixty-seventh to seventy-second passes)

Six more searches: a third look at the Settings page, a second look at
the start page, a second look at the guards the browser puts into every
page, the small helpers (the agent's command line, the media keys, QR
codes, the engine pane), the review's own earlier fixes, looked over for
anything they broke, and a second look at screenshots and recordings.
46 bugs, fixed here:

- **Settings.** "Clear history" and "Clear cookies" ask for a second
  click before they wipe anything, and say "Cleared" in your language.
  The starter plugins show the right Installed/Install state after
  plugins are reloaded or added from a file. An untouched corner radius
  reads "default" instead of "0px" (which means square). A caption tool
  path shows "Found" or "not installed" as soon as it is saved, and a
  URL rewrite line the browser cannot use disappears from the box
  instead of looking active. Saving a theme or resetting the appearance
  no longer jumps the page back to the top, and the section you are in
  stays open when the Passwords section appears or goes. Countdowns
  written as 24.12.2026 are kept, and lines that could not be read are
  counted instead of silently dropped.
- **Start page.** Quick links of the wrong shape in the settings (a
  hand-edited file) no longer stop the start page for good, and a
  wallpaper interval that is not a number no longer keeps its recent
  pages, countdowns and agenda from loading. The background pictures'
  labels follow your language, and the little game hidden in the
  blueprint theme no longer lets Tab and Enter press links behind it.
- **Page guards.** The guards and your per-site exceptions now reach
  frames with no address of their own (a blank or srcdoc frame a page
  makes), so blocking WebGL or WebAssembly on a site cannot be dodged
  through one. "Ignore Leave site? boxes" holds against every way a page
  can ask. A site written with a dot at the end (example.com.) is the
  same site for every per-site rule. Blocking third-party frames starts
  while the page is still loading; the local font list works on pages
  with a strict security policy; blocking WebGL also covers off-screen
  canvases. The camera/microphone indicator stays on while a copy of the
  stream is live, an unplugged saved microphone no longer breaks every
  call, and the location, clipboard and camera guards cannot be undone
  through their prototypes. Cookie-banner auto-reject never clicks
  "Decline" on a sign-in consent page. Caption sources on the home
  network are recognised by name (router, nas.lan, Tailscale addresses).
  (The guards do not reach a page's background workers: that is a limit
  of the engine, noted rather than papered over.)
- **Helpers.** The agent's command line waits for a download as long as
  the browser does. Raising the window from the media keys keeps it
  maximized or fullscreen. A QR code made from selected text with an odd
  character in it no longer fails, and the engine pane never shows a
  page that arrives after the window locked.
- **What earlier fixes broke.** Recording a tab no longer stutters with
  the password blur flashing on and off (it is put on once for the whole
  recording, put back on every page the recorded tab goes to, and no
  frame slips through unblurred). Links in the
  reader's "read the selection" tab reach the home network again when
  the page they came from was on it. A mailto: link in the split view's
  other half or in a popped-out tab works again. A block-list line about
  one page no longer blocks the whole site it is on, and a note that
  cannot be saved no longer traps Back and Esc.
- **Screenshots and recordings.** A recording saved as a GIF no longer
  freezes the window while it is written (it is written in the
  background, and quitting waits for it instead of losing the clip), and
  it plays at the speed it was recorded at, also when the page was too
  slow for the frame rate. A whole-page screenshot of a page with a
  sticky header is no longer shifted or cut, the inner-scroll screenshot
  pastes the right last strip and says so when its tab went away instead
  of saving a half-black picture, and closing a tab during a capture
  ends it quietly. Shots taken in the same second are numbered 2, 3, 4
  (not 2-3, 2-3-4), a .jpg name is not given .jpeg as well, a full disk
  leaves no broken half-file behind, and a pinned screenshot opens at its
  real size on a high-resolution screen.

## 2026-11-14 — line-by-line review, day 4 (part fifty-two: sixty-fourth to sixty-sixth passes)

Three more searches: a second look at reading and translation, the
browser's windows and fullscreen modes, and every setting read while the
browser starts (a hand-edited or restored config.json). 43 bugs, fixed
here:

- **Reader mode.** Articles on themed blogs are readable in a dark theme:
  the text takes the theme's colour and the white cards around the
  article are gone. The reader finds the article on very big pages,
  leaves the comments out when they sit beside it, and keeps the
  article's own title. A reader width or size in config.json that is
  not a number no longer breaks it.
- **Saving and counting.** "Save as Markdown" and "article to note" no
  longer copy the page's source indentation (which turned paragraphs
  into code blocks), hidden menus or noscript text; table cells get a
  separator and links with brackets survive. The word count counts
  Chinese, Japanese and Thai words, and a heading with "&" shows in the
  outline as it is.
- **Reading places.** A page cleared from the history no longer comes
  back as a reading place when its tab closes. The numbered-line view
  of a very long file says how many lines it does not show.
- **Translation.** A translation stops when its page is left (it kept
  going and said "Translated"), Undo stops it too, and a second run no
  longer spoils the copy Undo puts back. Hidden blocks no longer use up
  the limit, and a page with more than that says it was translated in
  part. No translation bar on pages Google cannot take. Translating an
  already translated page, or an address with a user name and password
  in it, sends the real address and never the password. "C++" in a
  selection is translated as "C++", a selection inside a frame is found,
  and late caption translations no longer replace newer lines.
- **Definitions.** Looking a word up no longer freezes the window for up
  to four seconds, a lookup that hangs is stopped, and from a private
  tab the word goes only to a dictionary server on this machine.
- **Windows.** A video going fullscreen in a popped-out tab fills that
  small window instead of the main one (where Esc could not undo it). An
  app window is never swallowed by "gather windows" and never gathers
  the others into itself; it gets no bookmarks bar or taskbar. A start
  page moved to its own window keeps its virtual browser and pin.
  Quitting through the last window empties the private download folder
  when that is switched on.
- **Fullscreen.** The window-full video mode ends with its tab (the
  toolbar stayed hidden over the next one), F11's fullscreen survives a
  video's fullscreen ending, and the toolbar no longer reappears over a
  window-full video or inside F11's fullscreen.
- **A config.json that was edited by hand.** The browser starts even with
  a number where the safe-flags list belongs, an impossible debug or
  proxy port (1e400 reads as infinity), a broken proxy list or an old
  proxy mode of the wrong kind -- each of these stopped it before any
  window opened. The vault's auto-lock and the library update check keep
  running with an impossible interval, and a table of the wrong shape
  (line widths, smallest font sizes, site time limits, the translation
  language) no longer breaks every page load or a timer. Tab groups,
  saved tabs, the start-page marker and the performance log of the wrong
  shape no longer stop the window being built -- which used to set the
  whole config.json aside, every setting with it.

## 2026-11-14 — line-by-line review, day 4 (part fifty-one: sixty-first to sixty-third passes)

Three more searches: userscripts, the side panel, the tab rail, screen
sharing, read aloud and wallpapers; everything the browser sends to
outside services by itself (nothing found); and the right-click menus.
22 bugs, fixed here:

- **Userscripts.** `@exclude` works: a script kept away from a site no
  longer runs there, and the "which scripts ran here" list agrees. A
  rule written as `/a regular expression/` and a `@match` with capital
  letters in the host now match. Only the script's own header counts:
  an `@include` line in a comment further down no longer stops a script
  meant to run everywhere. The script cost list names only scripts that
  actually ran on the page.
- **Side panel.** A private window shows no website in the side panel
  (it was the normal, signed-in jar there, and its address was saved).
  A popup from the panel (a sign-in, a link) opens in front even while
  another virtual browser is showing. Moving the panel's page into a tab
  stops it in the panel, so a stream is not heard twice.
- **Tab rail.** The fold key pressed with the tabs on top no longer
  shrinks the saved rail width to 80. A width in config.json that is
  not a number no longer stops the tabs being moved.
- **Read aloud, wallpapers, screen sharing.** Stopping read aloud is no
  longer reported as "the speech program did not speak", and each
  reader process is freed. The timed wallpaper slideshow remembers its
  last change, so a refresh does not jump to the next picture. An
  answered screen-share picker no longer blocks the next share request
  in its window.
- **Right-click menus.** The page menu acts on the page that was
  right-clicked -- the other half of the split view, a popped-out tab
  -- not on the tab in front: text tools, special characters, Open
  with, search, search this site, copy page address, link to selection,
  feeds and the timed screenshot. Words searched from a private page
  are searched in a private tab. Big editor from the page menu opens
  again (it crashed). The real link behind a redirect opens in that
  tab's virtual browser and group, and "Open as app" keeps the tab's
  virtual browser. "Sound only here" and "Close other tabs" do nothing
  when the tab has closed while its menu was open (they muted, or
  closed, every tab).
- **Behind the scenes.** Opening a site in the panel of a window not yet
  on screen no longer loops forever, and closing a side-by-side
  translation before it starts no longer raises an error.

## 2026-11-14 — line-by-line review, day 4 (part fifty: fifty-eighth to sixtieth passes)

Three more searches: the address bar's quick answers and suggestions, tab
collections (tab sets, workspaces, restore a day, close stale tabs), and
one question asked of every line of browser.py: does anything from a
private tab end up on disk? 32 bugs, fixed here:

- **Quick answers in the bar.** "1,000 ft" on a page is a thousand feet,
  not one; "3-5 ft" is no longer minus five, and "1.234.567" is not cut
  to its last group. Hex with an h at the end works when it starts with
  0b. Time zones are found from a cached table (the old way scanned every
  zone on each key press) and in lower case too. "in", "pt" and "st" are
  units only where they can be, "days until 29.2." skips to the next leap
  year, and a malformed date no longer falls back to a guess.
- **Suggestions.** Two rows with the same label no longer get mixed up,
  so Enter opens and Shift+Delete removes the one you picked. "Never
  suggest" also hides open-tab, other-window and short-link rows.
- **Tab sets and workspaces.** Restoring a tab set with "replace" and
  closing stale tabs both spare locked, pinned, game and playing tabs.
  A workspace remembers which virtual browser each tab belongs to, so
  logins come back with it and opening it leaves the other browsers'
  tabs alone; throwaway and never-restore tabs are not saved into it,
  and an empty set never overwrites a saved one. Switching workspaces
  keeps one "previous tabs" slot instead of a new one every time.
  Restore a day keeps tabs of different browsers apart.
- **Nothing from a private tab is kept.** Per-site choices made in a
  private tab are not written down: a site style or audio output lasts
  only as long as the private session; cloud gaming, allow paste and the
  autocomplete override work on the tab without remembering the site;
  auto-submit and fill on load say they are not kept there; translate
  always or never applies to that page only. Saving actions that would keep the private page (add to dictionary,
  desk clip, note, to-do, list, clip mark, live watch, watch later, video
  moments and time notes, bookmark keyword, tab to to-do) now say "not in
  a private tab" instead of writing it down. Adding a date to the
  calendar from a private tab leaves out the title and address, the
  bookmark-moved offer does not appear, the GPU report never probes a
  private tab, and filling a login there writes no access-log row.

## 2026-11-14 — line-by-line review, day 4 (part forty-nine: fifty-first to fifty-seventh passes)

Seven more searches: the browser's own pages, the developer tools, the
session file and crash recovery, the vault's back-ends (nothing found),
saved pages and archives, the gaming and streaming helpers, and the agent
bridge's answers. 33 bugs, fixed here:

- **The browser's own pages.** The downloads page no longer rebuilds
  every row twice a second while something downloads, so Pause and
  Cancel are not lost between press and release. The store picker on the
  Passwords page works again after the vault locked during its probe.
  Adding a snippet with an empty text no longer deletes the snippet of
  that name. A note being typed is saved before Back, another tab, a new
  note or Esc. A 2FA code is not shown or copied from the old seed after
  the item was edited.
- **Developer tools.** With the debugging port on, the inspector opens on
  this tab, or on the list to pick from -- never on another tab that
  happens to share the address (a private one included).
- **Session and crash recovery.** The crash offer lists every tab, not
  the first 60. A crash honours "forget the downloads list on exit".
  Closing a virtual browser closes its split half and its popped-out
  tabs. The last window closed after another one has its tabs saved.
  Pinning a tab while the session is still being restored no longer
  writes a half-restored session file,
  and a tab of a virtual browser that is gone opens in the main one, not
  in whichever is in front.
- **Bookmark mirror.** Two machines sharing a mirror folder each keep a
  file of their own, so "merge" really takes back the other side.
- **Streaming and games.** An OBS request OBS refuses is said as refused,
  not as done. Discord links from a normal tab never land in a private
  Discord tab.
- **The agent bridge.** fill names a bad selector and still fills the
  rest; box, markdown and fill take "a >>> b" like click does. close
  never hangs on a dialog and says ok only when the tab is gone; a stale
  tab id is an error, not the tab in front. A string where a list was
  meant (events, upload), null answers, huge timers, bad coordinates and
  requests over 8 MB all get a clear answer instead of a hang, a stuck
  button or a dropped connection. wait reads timeout_ms as documented,
  and the REST mirror waits as long as the operation it forwards.

## 2026-11-14 — line-by-line review, day 4 (part forty-eight: forty-fourth to forty-ninth passes)

Six more searches with one subject each: password autofill, the theme
engine, forms, keys and the mouse, tab groups and split view, and
permission prompts with notifications. 37 bugs, fixed here:

- **Passwords.** A login saved with no site is offered to no page -- a
  page at "evil.example." (with the root dot) was offered every one of
  them.
- **Website themes.** "Don't theme this site" and "Sites to leave alone"
  work for international names and for lines typed as an address, a port
  or a wildcard, and a site left alone is no longer force-darkened
  instead. Cards painted in oklch()/lab() colours (Tailwind v4) count as
  the background their text sits on. Turning the theme off gives back the
  colours a site set while it was themed. The page look reaches the half
  of a split view, and the evening dim and warmth catch the hour they
  slept through on a suspended laptop.
- **Forms.** A draft belongs to its exact page (query and https/http
  included): a reply typed in one thread no longer appears in another.
  A sent form's draft is gone, drafts expire after a week, and typing one
  box before the rest came back no longer loses them. Clearing history,
  forgetting a site and a virtual browser's exit wipe take drafts and
  form history with them; form history is kept per origin and never
  offered to plain http. The username is a text box, not a checkbox; the
  http form warning works without a password vault; split card expiry
  boxes get the month and the year each.
- **Keys and the mouse.** Vim keys and "pages may not grab keys" leave
  letters typed in web-component inputs alone; gT works; a key he lets a
  site keep goes to the site and not to the browser's shortcut. Settings
  sees ctrl+t and Ctrl+T as one key, and a shortcut left unbound is said
  (once, naming the right action). Side buttons switched off, and spare
  buttons with an action, work without mouse gestures; a spare button
  does its action once; only the left button opens a dock pin; a
  sideways wheel with the right button held does not switch tabs; the
  Menu key after a gesture still opens the menu.
- **Tab groups and split view.** A group typed with a name another
  virtual browser uses gets a name of its own; two windows' groups of one
  name come back as two, each in its own browser. Closing the last tab
  beside a split no longer closes the window; a group whose last tab is
  the split half stays; closing a split puts the tab back at the end of
  its group. Moving a group to another window keeps the tabs it cannot
  carry.
- **Permissions and notifications.** A new permission card ignores
  clicks for its first moment, so a page cannot time a click onto
  "Allow". "Never ask about notifications" and game mode silence sites
  that were allowed before, too.

## 2026-11-14 — line-by-line review, day 4 (part forty-seven: thirty-seventh to forty-third passes)

Seven more searches with one subject each: notes and the desk, the
update path, history, the network layer, everything that is imported
or exported, screenshots and recordings, and cookies. 40 bugs, fixed
here:

- **Notes.** A third note with the same title saved in the same second no
  longer writes over the second one: names count up (-2, -3) until one is
  free. Collections whose names differ only in punctuation ("C++" and
  "C#") no longer share one file, so deleting one cannot delete the
  other; collections made before keep working. `--note` from the command
  line says "not saved" when nothing was written, instead of "noted".
- **Updates and restart.** The automatic update no longer runs while a
  merge, rebase, cherry-pick or revert is in progress in the checkout
  (it began with `git merge --abort` and threw the resolutions away); it
  offers the update instead. Restart asks every window's "close these
  tabs?" question first, and a No really stops it -- before, the new
  browser was already starting and two of them ended up on one profile.
- **History.** A background tab whose title keeps changing (unread
  counts) updates its own row instead of adding a new one each time
  another tab visited something in between. With sealed history locked,
  deleting the last rows in memory no longer wipes the thumbnails,
  reading places and address memory of pages that come back at unlock.
- **The network layer.** With per-site proxy rules, every site that goes
  direct now finds its address the way the engine would: host overrides
  first, then -- with DoH on -- the hosts file and the DoH server, and no
  answer means no connection. Before, all of them went to the system
  resolver in plain text and the DoH setting did nothing. A name written
  with its root dot ("tracker.example.") no longer slips past the block
  lists or the filter lists (measured: the resolver rules compare text).
  Only youtube-nocookie.com itself is let past the filter lists, not any
  name ending in it. SOCKS logins with letters outside ASCII work, and
  an IPv6 address goes to the SOCKS server as an address. A "*.site"
  header rule and one for an international site take effect; a URL map
  rule whose target it matches again redirects once instead of forever;
  block-list lines typed as an address, a wildcard or an international
  name block instead of being kept and ignored.
- **Imports and exports.** The HTML page of open tabs reads back with its
  query strings intact. Restoring a snapshot brings back a tab that is
  open only in another virtual browser. Themes named in another script
  (or only emoji) no longer replace each other on import. Importing
  Firefox's history takes the newest visits too (they wait in its
  write-ahead log), leaves no database copy behind, and no longer files
  bookmarked-but-never-visited places as visits in 1970 (or Chrome's as
  1601). Bitwarden's encrypted export is refused instead of filling the
  vault with cipher strings. A privacy import shows up in Settings at
  once, so the next Save no longer puts the old lists back.
- **Screenshots and recordings.** A second capture started while a
  full-page shot is still walking down the page (a shortcut, a timer) no
  longer takes the blur off its password fields or moves the page under
  it: the walk is one at a time and the blur stays until the last
  capture ends. A full-page shot too tall for WebP is saved as a PNG
  instead of being lost. An element shot waits for smooth scrolling to
  stop before it measures. A capture diff stays out of the capture list,
  so the next diff compares the page and not the last diff. High-DPI
  shots of a zoomed tab keep its layout; shots of a tab that is not in
  front, and marked-up pictures, are named after their own page. An
  upload says what kind of picture it is. A sound-only recording can be
  stopped from the menu and starting a second one ends the first; a
  region recording on a 2x screen records the region asked for.
- **Cookies.** "Delete when I close" deletes the site's cookies even when
  they were there before the rule was set (or a run crashed), and no
  longer wipes a site switched back to Allow. A rule on a site leaves the
  cookies of a subdomain allowed by name. Rules for international sites
  take effect. The cookie editor and cookies.txt keep long cookie values
  whole; a cookie made by hand on an http page is one that page gets.
  Forgetting a site also forgets what its private tabs were allowed.

## 2026-11-14 — line-by-line review, day 4 (part forty-six: twenty-eighth to thirty-sixth passes)

Nine searches with one subject each: callbacks in loops (none found),
downloads, the password vault, the life of a tab, bookmarks, the address
bar, the virtual browsers, media, and reading/translating/PDFs. 57 bugs,
fixed here:

- **Passwords.** A login tied to one virtual browser is filled, offered,
  copied and listed only there -- it was autofilled into every other one.
  Saving a named login no longer deletes the nameless one before the save
  is known to have worked (with 1Password a failed save lost the
  password). Turning on the master password over a vault its key file
  cannot open no longer replaces it with an empty one and deletes the
  key. The Passwords page's import keeps notes and 2FA seeds, reads
  Bitwarden's columns, merges instead of adding twice, and no longer
  trims or rewrites real passwords. A 1Password item's own one-time code
  field is recognised. A save the vault refused says so.
- **Tabs asleep and awake.** Under a memory budget, frozen tabs can be
  unloaded and a protected tab no longer stops the budget; a tab Chromium
  refused to put to sleep is not marked asleep; agent tabs and the music
  tab kept playing are never put to sleep; game mode wakes only the tabs
  it slept; a tab that never loaded loads when it becomes the right half
  of a split, is popped out or is sent somewhere by the agent; closing a
  window with a split keeps the right half for "reopen window"; a tab's
  mute, and the split half's pin, lock and name, are kept in sessions.
- **The address bar.** [::1] opens instead of being searched; searching
  typed or selected text in a private tab uses the private search engine
  (and language and own engines) everywhere; names on your own network
  (fritz.box, nas.lan, printer.home.arpa ...) are never sent for
  suggestions; the address shown for a look-alike international domain
  can no longer be rewritten in the wrong place; the bright part of the
  address is the real site for com.pt-style countries and not for names
  bought under com.io; text that is not an address is not highlighted as
  one; a form sent to a site with a URL rule stays a form.
- **Bookmarks.** A lock covers everything under the folder for moves and
  merges too, not only for delete and rename; "close unused tabs" keeps a
  tab whose bookmark could not be made.
- **Downloads.** Emptying the private folder waits for a private yt-dlp
  download, and the private jar is dropped once its last download ends;
  two agent downloads on one tab no longer swap their files.
- **Virtual browsers after a crash** forget the cookies and history they
  were told to forget on exit.
- **Media.** The keystroke overlay (for streams and recordings) never
  shows what is typed into a password box, even inside a web component,
  and lets go of the page when switched off; skip-silence can be switched
  on again, and it and the equaliser leave a video from another site
  audible instead of muting it; "no autoplay next", zoom, turn, filters,
  Twitch ad muting and theatre mode undo exactly what they did; turning
  captions off leaves a page's own chapter tracks alone; closing a window
  stops its live captions; the media keys reach what is playing in any
  window; a video paused by hand is not resumed by "resume all"; an
  online translator is never picked for captions without being asked.
- **Reading, translating, PDFs.** "Open long pages where I stopped" now
  remembers the place when a tab is closed or the browser quits (and
  not after "clear history on exit" ran); read-aloud reads the page, not
  a leftover reader block; Undo after translating no longer overwrites a
  page's own content; Traditional Chinese stays Traditional; reader view
  of a selection keeps its pictures and links and drops frames; "copy
  code without line numbers" touches only code; remembered PDF pages are
  capped and go with the history.

## 2026-11-14 — line-by-line review, day 4 (part forty-five: twenty-sixth and twenty-seventh passes)

The twenty-sixth search followed every per-site table (zoom, mute, focus,
guards, permissions, popups, fullscreen, hand-off and the rest) from the
menu that writes it to the code that reads it; the twenty-seventh looked
at the agent bridge as an attacker would. 28 bugs, fixed here:

- **Private tabs leave no site behind.** Muting a site for good, blocking
  it in focus mode, allowing its popups, choosing a microphone or call
  audio for it, the privacy menu's per-site switches, greyscale and
  scrollbars, certificate watching, autoplay and video quality: from a
  private tab these no longer write the site into config.json (the
  entries are greyed). Settings can still remove a rule while a private
  tab is in front.
- **Rules you can see and undo.** A "never" for fullscreen or a hand-off
  choice can be forgotten from the privacy menu; translation rules are
  listed with a forget action; forgetting a site or clearing history also
  clears its reading and media resume points.
- **Rules that match.** Turning a rule off from a subdomain removes the
  parent-domain rule that covered it (greyscale, scrollbars, focus, guard
  exceptions, API blocks); international domain names match in pages;
  the most specific site rule wins for keys and auto-click; a guard
  exception or API block set twice for one host is merged, not replaced.
- **Hand-edited or imported tables** of the wrong shape (permission
  times, ad-block exceptions, session sites, media positions, auto-click
  and pass-through keys, privacy imports) no longer break the readers;
  a URL rule with no pattern no longer matches everything; a permission
  with no time recorded now expires like the others; Ctrl+0 in a private
  tab resets a site's zoom.
- **The agent bridge.** A read-only agent can no longer clear the page's
  console log; "find" never returns what is typed in a field (passwords
  and card numbers included); no agent can erase the audit log, and one
  held to some sites sees only their rows; the groups command respects
  the site list; screenshots, PDFs and downloads from an agent held to a
  site or command list can only be written into the downloads,
  screenshots or temp folder, never through a link and never over a
  file unless asked.

## 2026-11-13 — line-by-line review, day 3 (part forty-four: twenty-fourth and twenty-fifth passes)

The twenty-fourth search looked at starting, quitting and the first run;
the twenty-fifth at the browser's own pages and the moment their link to
the browser is (or is not yet) there. 17 bugs, fixed here:

- **Quitting and closing.** A recording's sound recorder is stopped when
  its window closes or the browser quits, instead of running on with the
  microphone open; a closed window lets go of its "keep the screen awake"
  hold.
- **Starting.** The graphics-card chooser waits for an old config to be
  brought up to date before it applies a remembered card; a restart after
  choosing a card no longer carries switches that have since been turned
  off; a crashed run's "clear history on exit" also clears a sealed
  history; a data file that cannot be read is set aside instead of being
  read as empty and overwritten; the chooser window and the reading helps
  fall back to the browser's own language.
- **Settings.** The wheel and key step boxes show the step in effect; a
  plugin added from a file shows up in the list straight away; a countdown
  whose name has "=" in it is no longer deleted on save; one reading
  switch writes only itself.
- **Passwords.** Clicking Save twice no longer stores a new login twice;
  the store picker opens once.
- **Bookmarks.** Renaming a folder shows one name box and keeps its
  contents in view.
- **Notes.** A failed delete or collection save says so in every view.
- **Mic test and player.** The level reads 40 %, not 40 %%; the arrow keys
  seek once; the loop and skip buttons are in your language.

Tests: test_bar's progress-line check, test_newtab's Settings child and
test_setpage now wait for the thing itself (all three were red on main
too under a CPU quota).

## 2026-11-13 — line-by-line review, day 3 (part forty-three: twenty-first to twenty-third passes)

Three searches with one question each. The twenty-first asked what outlives
the tab, window or menu it belongs to; the twenty-second what happens when
the disk is full, a file is unreadable or hand-edited, or a program fails;
the twenty-third followed each of the 349 settings in Settings to where it
takes effect. 110 bugs, fixed here:

- **Settings reach every window.** Page zoom, the tab strip's place, width
  and look, the address bar's buttons and place, the tab count, ad-hiding,
  the reading helps (spacing, text size, colours, balance), the controller,
  the CPU, leak and memory watchers, pause-for-calls, tab snapshots and the
  video quality cap used to change only the window Settings was opened from.
- **Settings take effect at once, and off means off.** Twitch ad muting and
  bonus claiming, the request log, click recording, clean paste, keys to
  ignore, layout keys, auto-retry, password eye buttons, pausing hidden
  tabs, keeping fast, drafts, the spoiler shield, code line numbers, the
  selection bar, the hidden cursor and captions now switch on and off in
  open tabs; the few that can only apply to the next page say so.
- **Switches that did nothing now work:** the notes folder (without a
  restart), keeping Favourites docked, text labels on the toolbar (and their
  off switch no longer flattens every button), the Discord and tracker
  badges, lazy images, the magnifier's zoom, middle-click on the new-tab
  button, the arrow-key step (after the page has had the key), freezing idle
  tabs after the chosen time, lower priority for background tabs.
- **What Settings shows is what is in effect:** spell-check languages, the
  glass strength, "close unused tabs" (0 now means never, and says so),
  night times typed as 7 or 25:00, the money rates switch, the ffmpeg and
  OCR "found" lines, theme names, wheel and key steps (no reversed
  scrolling); saving the Developer card no longer wipes snippets saved from
  the menu; a reading switch no longer writes back an old copy of the whole
  table.
- **Nothing lost when a write fails.** An unreadable passwords file is no
  longer replaced by a nearly empty vault; a generated password the vault
  could not save stays on the clipboard and says so; an unreadable or
  damaged history file is set aside instead of being overwritten; a
  damaged snippets file too; a note or to-do list that is not UTF-8 is
  copied to .bak before it is rewritten; the daily bookmark backup, HAR and
  bookmark exports are written whole or not at all; to-dos and snippets
  that could not be written are not reported as added.
- **Failures are reported.** Archives that need a password or are damaged,
  saving a page as Markdown, PDFs, captures of every tab, the contact sheet
  and the timelapse, a failed recording encode (now saved as a GIF instead
  of thrown away), a translator that returns nothing, the external editor's
  result; and the download queue moves on after an extraction error.
- **Hand-edited config no longer stops the browser starting** (block lists,
  proxy profiles and rules, the automatic proxy's default) or breaks
  per-site zoom, page guards or the history page.
- **Big books** open cut to the chapters that fit, with a note, instead of
  as a blank page.
- **Leaks and late answers.** Menus are freed when they close; pinned
  screenshots, background jobs and the hidden GPU page are freed when done;
  a reopened tab's history walk stops when you navigate yourself; a
  bookmark's saved scroll only applies to the bookmark's own page; "all
  tabs" captures and phone-view shots survive a tab closing mid-way; a
  plain recording stops before memory runs out; the magnifier, link
  preview and cursor ring close with their window; the audio shaper lets go
  of players the page removed.

Tests: the first part of the checks for these fixes runs in the review
suite (142 new checks); suites that read the page after a fixed wait now
wait for the thing itself (Settings answering, the bar's own blank tab,
the zoomed page's address).

## 2026-11-13 — line-by-line review, day 3 (part forty-two: twentieth pass)

The twentieth search read every module next to browser.py and every page of
the browser's own line by line: the agent bridge, the site themer, the page
guard, the capture tools, notes, the media keys, the ad blocker, Settings,
the start page, history, passwords and the mic test. It confirmed 38 bugs,
fixed here:

- **Settings.** Seven buttons in Appearance did nothing (they were wired up
  before the page could talk to the browser). About sixty explanation lines
  in Appearance, Keys, Recording, Performance, Navigation, Reading and Theme
  were blank and are filled. Number boxes no longer accept or show values
  the browser would ignore (a 0 where 0 means nothing, a font size out of
  range); the corner radius keeps its unit; the language picker shows the
  saved language.
- **The agent.** A result the page returns as a date or a buffer gets an
  answer instead of a timeout; "fill" types the way a person does, so React
  and Vue forms take it; "find" gives selectors that pick one element;
  moving a tab out of a group removes only that tab; a private tab is not
  put into a group or watched; the page outline no longer reads out what is
  typed in password boxes; auto-click rules match www. and capitals; the
  history answer keeps to the sites the agent may see.
- **Site looks.** The right half of a split view follows a theme change;
  Frutiger Aero keeps buttons whose icon is a background picture; "Theme this
  site" says when Settings leaves that site alone; "block frames from other
  sites" keeps frames from the same site's other subdomains (and keeps shared
  hosts such as github.io apart).
- **Capture and recording.** Undo in the screenshot editor no longer applies
  a crop or stamp twice; MP4 export works for odd-sized frames and leaves no
  half file; the camera and mic light goes off when a page stops its track.
- **Notes and clips.** A note keeps its own line breaks when saved; long
  clips keep their pin, are not stored twice and can be searched.
- **Media keys.** The desktop is only told about a change when something
  changed, not on every poll.
- **Ad blocker.** Rules ending in | are checked against every match, and
  rules for "every site but ~this one" work.
- **Start page, history and passwords.** The setup wizard scrolls; its zoom
  slider shows a saved zoom outside its range truthfully; an address or name
  with $ in it is shown as written; the health filter clears when its chip
  goes; history grouped by site copes with any host name.
- **Mic test.** Restarting the mic mid-recording says how long was really
  recorded, and pressing Start twice no longer runs two meters.
- **Guard menu.** A guard setting left as null in config.json (a hand edit,
  or a test putting a missing key back) made the whole guard menu fail to
  open; the clip history toggle had the same weak spot.

Tests: the review suite had stopped at that guard menu since the previous
part, so its last hundred checks were not running; they run again, and one
of them (unused tabs) used a tab closed earlier and is mended. Nine suites
read the page a fixed time after loading it and went red when the machine
was busy (dark pages, the circle look's swing, the agent's wait, video
length, a saved page's name, the start page's setup wizard over the
circle look); they now wait for the thing itself.

## 2026-11-13 — line-by-line review, day 3 (part forty-one: seventeenth to nineteenth passes)

The seventeenth search looked at private tabs action by action, the menus,
restoring tabs and odd settings; the eighteenth at what a web page can start
outside itself; the nineteenth read browser.py from the first line to the
last in twenty pieces. Together they confirmed 108 bugs, fixed here:

- **Every window's tabs are saved.** Only the first window's tabs were kept
  at a quit or a crash; a popped-out tab is kept too, and the crash offer
  lists them all. Reopened tabs keep their pin, lock and name; restored tabs
  keep their titles until they load.
- **Private tabs.** Opening a bookmark from one no longer counts the visit
  in bookmarks.json, per-site settings are not offered there (they would
  write the site into the settings), its links open privately, and video
  frame reports never name a private site.
- **What a page can start.** A page's script can no longer keep launching
  your other browser or opening webmail compose tabs; a page title can no
  longer take an Alt+letter shortcut on the tab strip; "download every
  linked file" fetches web files only.
- **Undo** puts back what that delete took, and nothing another window
  deleted in the meantime.
- **Page looks.** The colour-blindness filter and the night dimmer no longer
  switch each other off; "pages with no background" leaves pages that have
  one alone; bold starts no longer hide text in drawings; the picture viewer
  follows a page that adds pictures.
- **Tabs.** Shift+click and the multi-selection stay in the virtual browser
  you see; closing a blank tab no longer fills "recently closed"; copying
  every tab, bookmarking them all and opening one elsewhere include tabs not
  loaded yet; "close unused tabs" and workspaces leave pinned, locked and
  private tabs alone; Panic covers every window.
- **Downloads and the vault.** A failed import or save says so instead of
  reporting success; resuming a waiting download takes it out of the queue;
  the breach check no longer says "nothing found" when it could not ask.
- **Smaller fixes:** searches typed as "why: …" stay as typed; a link
  tracker that was never stripped is; the dock shows a menu for pins that do
  not fit; bookmarklets run from the bar; captions go on the page they were
  made for; keep-awake and the guard's fixed place are not written down for
  a private site; tab rows recount as tabs open; a book cannot load remote
  pictures; the retry after a failed load leaves a tab you moved on from;
  locked bookmark folders are never emptied by "delete unused"; block lists
  hold behind a plain proxy; menus show "&" in page titles; and many smaller
  things a hand-edited settings file could make go wrong.
## 2026-11-13 — line-by-line review, day 3 (part forty: fifteenth and sixteenth passes)

The fifteenth search read the smaller files whole (the Downloads and Notes
pages, the agent's command-line client, the ad blocker, the QR reader,
the media keys, the security check that runs on GitHub). The sixteenth
looked at answers that come back late (from other programs, workers and
pages) and at everything that runs on a clock. Together they confirmed
33 bugs, fixed here:

- **Downloads.** Pausing a download while the speed cap is on keeps it
  paused. A waiting download that is cancelled leaves the queue. The
  "Yesterday" label is right on the days the clocks change.
- **Notes.** A note that cannot be saved stays open with what you typed,
  and says so (as do "clip" and "quick capture"). Ticking or deleting a
  to-do while the file changed underneath acts on the right one. The
  preview follows "This page". Text snippets expand only for a whole
  word, and on Tab in the box you typed in.
- **Logins.** "Fill and send" sends the form only once the password is
  in it, and only on the site it was filled for.
- **The external editor.** Text edited there goes back only to the page
  it came from; if the tab moved on it is put on the clipboard. Its file
  no longer sits in the settings folder.
- **Captions.** A transcriber named with "~" works for whole videos, a
  program that will not start no longer leaves the video's audio in a
  temporary folder, and switching live captions off stops the programs
  behind them.
- **The ad blocker** also blocks web sockets and addresses with "?"
  right after the host, skips a broken hiding rule instead of losing
  every rule after it, and honours list-wide "#@#" exceptions.
- **The media keys and the bar's player:** a paused tab stays the player
  (play resumes it, the bar shows Paused), seeking moves the tab that is
  playing, and turning the keys on works again after another program
  held the name.
- **Several windows:** idle time, break reminders, auto-sleep, closing
  old tabs and site time limits count every window; the window lock's
  idle clock keeps running while the laptop sleeps; to-dos are not
  announced again when the first window closes; a password store change
  reaches every window.
- **Smaller fixes:**
  - QR codes on a transparent background are read.
  - The reading position is saved for the page you leave, not the next.
  - The chrome's page colour follows the tab in front and can be switched
    from Settings.
  - A snoozed tab with an unreadable time no longer stops the snooze,
    scheduled-tab and sleep timers.
  - A failed live-channel check no longer causes a second "is live"
    notice.
  - The library update offer appears in a window you can see.
  - The agent client finds a running browser past a dead one's socket,
    ends a quiet event stream cleanly and sends file paths as you meant
    them.
  - The scheduled security check no longer closes its issue when the
    sources could not be read, nor floods it when a date is unknown.
## 2026-11-13 — line-by-line review, day 3 (part thirty-nine: fourteenth pass, several windows)

The fourteenth search looked only at what goes wrong with more than one
window open. It confirmed 33 bugs, all fixed here:

- **One browser, not one per window.** A second window now sees the
  first one's cookies, uses the same download numbers and queue, and
  can pause or stop the first one's downloads. A permission taken back
  in one window is taken back everywhere, the address bar's memory of
  sites is one list (a forgotten site no longer comes back from the
  other window), and a password copied in a second window stays out of
  the clip history.
- **Ad blocking and the request log** keep working after a second window
  opens: it no longer replaces the first window's filter.
- **Downloads** ask their questions and show their progress in the
  window they came from, also after the first window was closed. A
  private download is no longer cut off when the last private tab closes
  in another window.
- **Pages stay current in every window.** The Downloads, Bookmarks and
  Passwords pages, the bookmarks bar and the star follow changes made in
  another window.
- **Settings land in every window:** the look's dock or taskbar, words on
  the toolbar, the auto-hiding toolbar, the language, the keyboard and
  speed switches for open pages, flat site icons and mouse gestures.
- **Virtual browsers** added, renamed, moved or closed in one window are
  the same in all of them and are remembered after a restart. Closing one
  closes its tabs in every window.
- **Locking the vault** closes the account chooser and drops a pending
  "save password?" offer in every window.
- **Smaller fixes:**
  - The "on a call" signal no longer flickers off while another window is
    open.
  - A closed window gives back the memory of its Settings and History
    panes and stops its background timers.
  - The update checks run once, not once per window, and the download
    speed cap holds with several windows open.
  - The media keys' "show the player" opens a window that is still open.
  - Live-channel checks and website notifications keep working after the
    first window was closed.
## 2026-11-13 — line-by-line review, day 3 (part thirty-eight: thirteenth pass, security)

The thirteenth search looked only for security and privacy holes: the
vault, the bridge, the agent, injected script, addresses, private tabs,
crafted files, updates, permissions and the page guard. It confirmed 23
bugs; with the last open findings of earlier passes, fixed here:

- **Several windows share one history, one bookmark list and one download
  list again.** A history entry, bookmark or download deleted from a page
  in a second window came back at the next save, and what that window
  added afterwards never reached the file.
- **Encrypted history.**
  - While the vault is locked, the History page, the day timeline, the
    address bar's suggestions and completion, and a page's visit count show
    nothing from the sealed history.
  - Clearing history with the vault locked really deletes it, and so does
    "clear history when I close the browser". Single pages, sites or time
    ranges deleted while it is locked stay deleted after the vault opens.
  - Unlocking the vault from a second window brings the sealed history
    back.
  - Turning encryption on removes the page words, pictures and tab
    snapshots that were kept in plain text, and no new snapshots are
    written while it is on.
- **The vault.**
  - The auto-lock clock keeps counting while the laptop sleeps.
  - Every window uses the vault as it is after a lock, an unlock or a
    change of password manager.
- **The home network.** A redirect is checked against the address it
  comes from: your own router's address that redirects to its login page
  opens, while a public site cannot bounce a tab to the router. A tab or
  blank window opened by a public page, or a frame inside it, cannot reach
  the router either.
- **Private tabs.** Fullscreen answers from a private tab are not saved.
  Sites from throwaway virtual browsers, paused-history tabs and
  never-record sites are not written down for the address bar or for form
  drafts. The window's saved state keeps its place on screen, not the
  address of every open tab.
- **Https only** sends a form on to https with everything you typed in it,
  instead of turning it into an empty page load.
- **The agent** only acts on web pages and takes a plain host name for
  cookies.
- **Smaller fixes:**
  - "Add to dictionary" puts the word into the engine's own spelling
    dictionary, so it is no longer underlined after the next start.
  - The media keys and the bar's player widget see track changes: the
    desktop's media players had been ignoring them because of the wrong
    D-Bus types.
  - Hidden elements stay hidden when one hidden-element rule is broken.
  - Stopping the camera or microphone on a local file page takes its
    permission back too.
  - A Bitwarden login with no name or address is no longer called "None".
  - A quiet auto-update no longer writes over another message; "plugin
    installed" no longer comes with an "Update now" button, and the master
    password's results always show.
  - The start and new-tab pages can be local files.
  - A cleared shortcut frees its key for another action.
  - 0 days for the expiry warning, "unused after" and the backups kept
    becomes the minimum, not a hidden default.
  - Look-alike warnings catch a spoofed site's subdomains, and the real
    sites' own subdomains are not flagged.
  - Notes with an impossible date no longer break the notes list.
  - An encrypted-DNS address with spaces or quotes in it is ignored at
    start: it could slip extra engine switches into the launch.
  - "Forget this site" also takes back its permissions for this session.

## 2026-11-13 — line-by-line review, day 3 (part thirty-seven: twelfth pass)

The twelfth search read files whole: Settings, the start page, the player
and microphone test, website theming, the page guard and privacy rules, the
ad blocker, captures and notes. It confirmed 26 bugs. Fixed here, with the
last findings of the review of the whole previous batch:

- **Private stays private.** A copy made in a private window never goes into
  the clipboard history (the check looked at the wrong window). Switching the
  history off empties it, and copied text no longer shows up as a "note" in
  the address bar.
- **Home network.** A public site can no longer reach your router through a
  blob: or data: page it made.
- **Frames from other sites** are blocked however their address is written
  (`//tracker.example/...` slipped through), also when the address is set
  later.
- **Guard lists.** Letting a site open windows, use the microphone or keep
  you on the page takes effect at once instead of after a restart.
- **Ad blocking** switched back on for a subdomain of a site you let off
  now holds.
- **Settings.** The encrypted-history switch shows what is really stored. A
  proxy profile called "auto" is refused (it was silently turned into
  Direct). Changing countdowns, the agenda file or recent bookmarks updates
  an open start page. The setup wizard no longer pops up over a browser that
  was already set up.
- **Smaller fixes:**
  - The microphone test keeps the device you picked.
  - Websites themed again after switching theming off and on are themed
    completely.
  - Back, Forward and Reload are never turned into new pages by the
    tracking cleaner (Back used to lead in circles).
  - Pointing notes at another folder loads that folder's snippets.
  - With mouse gestures off, the side mouse buttons' off switch works, for
    the press and the release.
  - Adding, changing or removing a search engine keeps the Settings list in
    step.
  - The external editor only uses terminals that wait for it.
  - An imported login update that 1Password refuses is undone on screen.
  - A new bookmark's id counter is saved at once.
  - Captures blur password fields reliably: they wait for the blur to be
    painted before taking the picture.
  - Times given as EST, PST or CET show as "EST (UTC-5)" instead of an
    upside-down Etc/GMT name.
  - A first launch with `--app` keeps your saved tabs: the first ordinary
    window puts them back before it saves.
  - Blocking a site's cookies leaves a subdomain you allowed by name.
  - Every window shares one clip history and notes drawer.
  - The agent's wait stops quietly when its client hangs up.
  - Opening a site in the side panel loads it once, not twice.

## 2026-11-13 — line-by-line review, day 3 (part thirty-six: eleventh pass)

The eleventh search covered the desk tools, mouse gestures, handing things to
other programs, finding and switching tabs, the history, bookmarks and
passwords pages, the small helper modules, the agent socket and speech. It
confirmed 31 bugs. Fixed here:

- **A secret shown as a QR code** (a vault password, a Wi-Fi key) no longer
  appears on qrencode's command line, where any process on the machine could
  read it. The text goes in on its input.
- **Private stays private.** "Site as app" from a private tab or window
  opens a private app window.
- **`--app` launches.** A first launch with `--app` no longer restores your
  whole session behind a window with no tab strip, and never saves the app
  site over your session.
- **Vault.** Leaving the manager open on an entry with a 2FA code no longer
  keeps the vault from auto-locking. Ctrl+Shift+G copies the new password as
  a secret, hidden from clipboard managers and cleared after the usual delay.
  The generator opens on your last settings instead of overwriting them. A
  lock forgets a draft that Esc put aside.
- **The agent** keeps working when its first window is closed, and never
  adopts a private window. Finished connections are freed. Its command line
  waits as long as the operation it asked for.
- **Gestures and the wheel.** Right button + wheel only switches between tabs
  you can see. A release lost to a drag no longer leaves a button "held".
  Your wheel step and the sideways swipe leave boxes that scroll by
  themselves alone (chats, code, tables, maps). The tab-strip wheel moves one
  tab per notch and ignores sideways scrolling. Wheel-over-video volume
  switches on and off on open pages.
- **Captions and subtitles.** Subtitle files saved in Windows encodings keep
  their umlauts. A translated caption goes when its line ends. A saved
  transcript keeps its timing. Resetting the caption style removes it from
  open pages. The palette's transcript and chapter menus open filled.
- **Smaller fixes:**
  - A malformed timer or notification entry no longer stops the desk.
  - Open-with rules pass their arguments to the program.
  - History statistics leave out sign-in bounces. "Yesterday" is a
    calendar day across clock changes. Picks of deleted rows are dropped.
  - "The tab before" is the tab you were on, even after a tab to its left
    closes.
  - Sorting by site puts tabs that have not loaded yet in their place.
  - A bookmark rename refused by a lock clears the edit row, and a rename in
    progress survives a redraw.
  - A too-long QR text says so instead of "qrencode is not installed".

## 2026-11-13 — line-by-line review, day 3 (part thirty-five: tenth pass and leftovers)

The tenth search covered windows, tab groups, the text tools, the command
palette and macros, the tab rail and side panel, accessibility, sleeping tabs,
the command line, site data and feeds. It confirmed 28 bugs. Fixed here,
together with leftovers from earlier passes:

- **Closing the first window** no longer leaves its timers running on a
  hidden window. Snoozed and daily tabs used to wake up there, unseen and
  lost, and tab snapshots stopped. Now they move to a window that is still
  open.
- **Gathering windows** never touches private tabs. A private window can't
  gather the others (it used to turn every ordinary tab private and close
  the originals). A private window is left alone, and a window that has
  private tabs keeps them. Popped-out tabs come along.
- **Moving a group to a new window** keeps its colour. Its tabs arrive
  loaded, with their history, and without an extra blank tab. Moved tabs and
  gathered windows no longer show up under "recently closed" (Ctrl+Shift+T
  made a second copy). A window closed with a tab popped out comes back with
  that tab.
- **Accessibility.** Mono sound and balance now reach pages opened after the
  switch, and players a page creates later. Switching contrast fixing,
  missing-alt marks or bold word starts off removes them from the page.
  Hover zoom on pictures no longer deletes the text-zoom setting. Per-site
  menus never offer to save a private tab's site.
- **Group rules** no longer put a tab into a same-named group of another
  virtual browser (and its cookie jar).
- **Stale tabs.** Leaving a tab counts as having looked at it, and when you
  last looked at a tab is saved with the session. "Close tabs not looked at
  for N days" no longer closes the tab you just left, and now works across
  restarts.
- **Cookies.** The closest rule wins (a rule on sub.example.com beats one on
  example.com, as the menu shows). "Allow" on a site under a blocked parent
  holds.
- **Clearing a site** also removes its IndexedDB, caches and service workers,
  in every tab of the site and its subdomains, in every window.
- **Text tools.** Title Case handles apostrophes and umlauts ("It's Über").
  Translating a page in place keeps nested lists, and Undo brings back links
  and formatting. Each tab's translation bar is read, and its polling stops
  once the bar is answered or gone.
- **Smaller fixes:**
  - The tab rail keeps the active tab in view, and a width you drag is
    remembered.
  - The side panel and favourites dock open at their saved width when the
    tab rail is shown.
  - Modes save and restore the side panel.
  - Switching the cache back on in a private tab really turns it on.
  - Volume boost no longer silences a player from another site.
  - The certificate panel describes self-signed and expired certificates.
  - A second copied secret is no longer cleared early by the first one's
    timer.
  - Lite mode switched off keeps images off on sites you block them on, in
    every window.
  - A tab in a call, or using the camera or screen, is never put to sleep.
  - Feed entries link to the article.
  - The notes panel's search filters collections and snippets too, and
    never wipes a half-typed to-do.
  - The desktop's media keys follow what plays in any window, also after
    the first window is closed.
  - `browser cmd <name>` runs the command (it used to open a tab called
    "cmd").
  - A second `--app` launch that races the first one still opens its app
    window.
  - A macro stop works on its own recording.
  - The scheduled security check reports a recurring notice again after an
    all-clear.
  - The invariant run keeps all of the browser's data in its scratch
    folder.

## 2026-11-13 — line-by-line review, day 3 (part thirty-four: ninth pass)

The ninth search covered the address bar's answers, captures, the downloads
page, the agenda, game tools, library updates, the player, printing, scripts
and themes. It confirmed 38 bugs. Fixed here:

- **The address bar's memory of sites** follows the history settings. It
  is empty with history off and cleared with the history.
- **Suggestions** never send a home-network address (an IP, host:port,
  intranet/wiki) to Google.
- **Prices written the German way** (1.234,56) are read the German way.
- **Captures.** Every capture is in the capture list and named after the tab
  it shows, also from a background tab. A failed save says so instead of
  "copied". Password blurring applies to every capture path. The
  Discord-sized shot is the file that fits the limit. A background-tab
  capture leaves the tab where it was. The diff is quick, and says when the
  two pictures differ in size.
- **Downloads.** The page's Open follows the "open with" rules. Hashing a
  big file no longer freezes the window. A queued download says "Waiting".
- **Streams.** Stream-safe blurs every tab and unblurs every tab. "Ask every N
  minutes" asks. Minecraft servers are pinged side by side, off the window,
  and Refresh shows the new list. Sponsor segments belong to their video. The
  stream grid counts the streams it made.
- **Themes.** A theme, look or evening filter reaches every window's pages.
  The private and session marks belong to their own window. Reset appearance
  stops following the colour file.
- **Smaller fixes:**
  - The daily log counts the to-dos done today.
  - An impossible date is "no date" in the calendar export.
  - Ordinary words are no longer read as hex numbers.
  - EST/PST/CET mean the same offset all year.
  - "3 in the book" and "1st" are no longer measurements.
  - The rate-table hint opens Settings instead of emptying the clipboard.
  - A date-only countdown ends at local midnight.
  - Extracting checks every archive entry.
  - A second print no longer cancels the first.
  - Printing an article with the reader already on prints the article, and
    says "written" once the PDF exists.
  - Subtitle files are tagged with the language their name gives.
  - A Mac checks for library updates with pip.
  - Dark PDF switched off removes the inversion.
  - A timelapse stops when its tab turns private and skips frames while
    the tab is hidden.

## 2026-11-13 — line-by-line review, day 3 (part thirty-three: eighth pass)

The eighth search covered the panes, the browser's own widgets, the notes and
start pages, the rest of Settings, virtual browsers, history, bookmarks,
privacy and the window chrome. It confirmed 37 bugs. Fixed here:

- **Throwaway and clean-room browsers keep nothing.** They wrote history,
  saved their tabs and groups, and came back at the next start. They no
  longer do.
- **"Domain = browser name" rules work.** Settings asked for a browser's name
  and the lookup only compared ids, so no rule written that way ever matched.
- **Bookmarks.** The browser's own JSON export imports back (it made an empty
  folder). Exporting a folder includes its sub-folders. A deleted bookmark's
  id is never handed to a new one, so a new bookmark no longer inherits an old
  reminder or offline copy. The dead-link check finishes even when a server
  refuses both HEAD and GET. A keyword with a space is refused instead of
  saved and never working.
- **Behind the window lock**, the account chooser and the screen-share picker
  no longer appear, and anything already open closes when the lock goes on.
- **History.** No page pictures are kept next to an encrypted history, and
  pictures and page words are never taken from a page that history skips or
  that the tab left meanwhile. The oldest entries trimmed by the history cap
  take their page words and pictures with them. Restoring a busy day brings
  back its pages (up to 60 different ones), each in its own virtual browser.
- **Notes.** Saving a note that changed on disk meanwhile (a clip, quick
  capture, a sync) no longer writes over it; your version is saved beside it.
  Copying a pinned clip again keeps it pinned. Collections with names in
  other alphabets get files of their own. Moving a to-do up skips the done
  ones in between. A clip copied back from the history is recorded again
  when you copy it later.
- **Favourites.** Undocking no longer leaves the panel empty, the button
  while docked no longer opens an invisible sheet, and the docked list
  updates when bookmarks change.
- **Smaller fixes:**
  - The Passwords pane shows a login saved from a page (or a site marked
    "never") when reopened.
  - Guard exceptions for a site cover its subdomains in the page too.
  - A malformed privacy file can't break the guards.
  - Window-sized video gives the chrome back the way it was (sidebar,
    hidden strip, auto-hide).
  - The saved window position is used for the first window only, on a screen
    that exists (also above or left of the main one).
  - Every window's toolbar follows a change.
  - The minimum font slider reloads tabs once, when let go.
  - Settings' "Clear cookies" clears the active browser's jar, never a
    private tab's by accident.
  - The zoom slider's reset of site levels is saved.
  - Pins added before setup is finished show on the start page, and a value
    removed in one browser is removed in the others.
  - A reserved proxy name is no longer drawn as if it had been saved.
  - A cookie reported after a window closed no longer crashes the browser
    on its way out.
  - Sites on the "clean room" list now really open in a clean room (the
    setting was saved but never used).
  - A failed load in a tab that hasn't shown anything yet no longer offers
    the insecure address of an earlier upgrade.
  - Only a change to a setting Settings shows makes the open panes reload;
    the browser's own bookkeeping no longer does.
  - A tab moved to a new window stays in its virtual browser even when that
    browser was made a moment ago in another window (it landed in the main
    browser's cookie jar), and the new window shows that browser instead of
    an extra blank tab.
  - Editing a 1Password item no longer clears fields the editor never
    loaded (a rename wiped the item's note, saving a card its holder and
    expiry).
  - A site's search engine name can no longer add lines of its own to the
    engine list in Settings.
  - Game mode switched on twice (hotkey, then the game window) unmutes the
    tabs again when it goes off.
  - Switching a site rule off works when the site and a parent site are
    both listed.
  - Reading text from a picture always answers, even when the OCR program
    cannot start.
  - "Set keyword" says so when it refuses a keyword with a space; an import
    that brought nothing leaves no empty folders; mobile view gives the
    agent back only to the site it was taken from.

## 2026-11-13 — line-by-line review, day 3 (part thirty-two: seventh pass)

The seventh search covered media, reading, forms, network, updates, backups,
screens, games, the developer tools and desktop integration. It confirmed 42
bugs. A review of the fifth and sixth passes' fixes found 8 slips in them.
Fixed here:

- **Private stays private, part six.** A private page's source opens in a
  private tab. Looking at a certificate no longer writes the site to your
  settings (only watched sites are recorded, and never from a private tab).
  A private tab's microphone or camera use is no longer written into the
  permission log. Stopping a private tab's camera takes back the private
  answer and leaves your normal "always allow" alone. Removing a cookie in a
  private or work tab no longer also deletes it from the main browser.
  Snapshots of open tabs leave out "never restore" sites and are cleared
  with the history.
- **Crash recovery** brings each tab back in its own virtual browser, with
  its pin, lock and name.
- **The connection box** no longer shows a proxy's user name and password,
  and says which proxy is in use when there are no per-site rules (it said
  "Direct").
- **Forms.** "Remember what I type into forms" now records something. An
  empty page no longer deletes the draft it hasn't put back yet. A card is
  only filled into the page that was checked for https, even if the page or
  the tab changed while you typed the CVV. The password eye buttons can be
  switched back on.
- **Screen and sleep.** Game mode's "keep the screen awake" is no longer let
  go after two seconds, and the systemd-inhibit helper ends when the browser
  quits. The media keys come back on after a restart.
- **Captions.** Turning captions off clears them on the tab they were on,
  late results don't bring them back, and they stop when that tab closes.
  Recorder and transcriber paths with `~` work.
- **Updates** read git's answers in English whatever the desktop language,
  and an update's result never lands on the save-password question.
- **Game mode.** Leaving it after closing a sleeping tab no longer fails half
  way, and tabs you had muted yourself stay muted. A gesture's "close tab"
  asks before closing a game or locked tab.
- **Smaller fixes:**
  - A failed automatic vault backup waits an hour instead of retrying every
    minute.
  - `browser --later` with a page already listed keeps it listed, and
    refused commands end with a failing exit status.
  - The selection bar answers within a moment instead of up to 20 seconds.
  - "Next page" never follows a page's file:// link and never changes the
    host or port.
  - Links handed to the browser never land in a site-as-app window.
  - `--mute-discord` finds Discord in any window, and the Discord keys never
    go to a look-alike site.
  - Mobile view gives the site's own user agent back when switched off.
  - The sleep timer pauses and never resumes.
  - The page outline jumps to the right heading when ids repeat.
  - The held-notifications summary is no longer wiped by the next toast.
  - A restart keeps the flags the browser was started with.
  - The media menu leaves private tabs out.
  - Two tabs translating at once no longer mix up each other's paragraphs.
- **Fixes to the last batch's fixes:** an imported login whose update the
  store refuses stays listed; switching history encryption off with the vault
  locked writes nothing; host rules with capitals in their path block again;
  IP addresses and shared hosts like github.io count as separate sites; a
  site's own search engine keeps its id through a Settings edit; "download
  again"'s marker can't skip the naming template later; re-muted tabs show
  as muted; Record can't be pressed twice while the microphone is being
  asked for.

## 2026-11-13 — line-by-line review, day 3 (part thirty-one: fifth and sixth passes)

Two more searches, each splitting the browser into ten areas with a finder
per area and two skeptics per claim, confirmed 89 more bugs. A review of the
fourth pass's own fixes found 6 smaller slips in them. All are fixed here,
except a few noted at the end.

- **Encrypted history is safe now.** Changing the master passphrase made an
  encrypted history unreadable (or wrote a few rows over it), and switching
  the master password off stranded it and stopped history from being saved
  at all. The history now moves to the new key, or back to plain text, before
  the old key goes. A file that still cannot be opened is set aside instead
  of overwritten. The "encrypt history" switch in Settings goes through the
  proper check, so it can't leave history unsaved.
- **Behind the window lock.** The engine pane (Ctrl+Shift+E) and actions
  picked in the command palette no longer run behind the lock.
- **Private stays private, part five.** A certificate you trust from a private
  tab is remembered only while private tabs are open, and normal tabs don't
  inherit it. The agent bridge's audit log no longer records private
  addresses. The bridge can't bookmark a private tab. The per-site ad-block
  switch and "add this site's search" can't be used from a private tab. The
  private download folder is emptied when the last private tab closes, as the
  setting promised. "Print selection" from a private tab fetches nothing.
- **Settings that did nothing now work.** The whole Appearance section was
  sent none of its saved values, so it showed every switch off and empty
  boxes. Its switches and boxes now show what is saved. Also fixed: the
  media-keys switch, "spell check in two languages", keyboard shortcuts
  changed in Settings (they now work without a restart), "side mouse buttons
  go back and forward", the gamepad switch in every tab, "drop finished
  downloads after N days", "sleep tabs after N minutes", "close tabs not
  looked at", "Sites to leave alone" for website theming, snoozed tabs and
  daily pages (now while the browser runs, not only at start), and "bring
  back N now". A duck level of 0 means off again instead of mute.
- **Ad blocking matches the list format.** Rules such as `$popup` no longer
  block everything on a host. Rules without `$document` no longer block the
  page you clicked. Matching ignores case. `^` is a real separator. Host
  rules with a wildcard work. A site's own subdomains count as the same
  site. A site's own hiding rules come before the generic ones.
- **The agent bridge.** Files queued for a file chooser are only handed to
  the site they were queued for, and only within a minute. Watches and
  auto-refreshes stop when the bridge is switched off or the site is no
  longer allowed, and when their tab closes. Stopping a macro after the page
  moved on keeps the saved macro. A malformed macro gets an error reply.
- **Passwords.** "Lock now" locks everything. A held sign-in attempt is
  forgotten after 30 seconds and at lock. 1Password logins fill their
  password (they filled only the username). Fill, copy and the breach check
  no longer freeze the window while 1Password answers. Signing in with an
  unchanged 1Password password no longer asks to update it. A new 1Password
  vault name takes effect at once. An export can't write an empty file if the
  vault locks during the dialog. The 1Password token is never written
  unsealed while the vault is locked. Importing the same CSV twice no longer
  doubles every login.
- **Keys.** The chord leader (Ctrl+Alt+.) now reads the next letter instead of
  blocking every key for two seconds. "Repeat last action" can't repeat
  itself forever. Ctrl++ is bound once, so it works. A rebound action stops
  answering to its old layout keys.
- **Smaller fixes:**
  - The recording is saved when the recorded tab closes, instead of crashing.
  - Translated paragraphs come back whole, not as their last 220 characters.
    A translator path with `~` works, and one that can't start no longer
    stalls the translation.
  - Element and selection screenshots crop the right area on a zoomed tab.
  - Suggestions only go to Google when Google is your search engine.
  - A stale search offer from the previous page can't be saved under the
    current site. Engines added from a site stay in the engines text, and a
    changed engine keyword stops the old one working. A site's own engine is
    listed once.
  - A refused navigation can't vouch for that host's login box. A mailto
    link only opens a compose tab when you click or type it. Sites on the
    popup allow list may really open windows.
  - A used permission is no longer forgotten as "unused". A second request
    for the same permission isn't asked again.
  - Shift-click after closing the anchor tab works. A pinned tab dragged into
    a group stays pinned. The tab rail redraws on colour, tint, badge and
    selection changes. The rail only closes a tab where it draws the cross.
  - Userscripts with `@match <all_urls>` run.
  - Notes that only start with `---` keep their text, and a note's own front
    matter keys survive a save. To-do reminders no longer get lost when
    another to-do above them is deleted.
  - Locked bookmark folders are protected from deleting a parent folder and
    from renames, and a refused move shows correctly on the Bookmarks page.
    History rows you bookmark keep their titles. "Clear all" on the History
    page always offers Undo.
  - "Download again" keeps the file's name instead of applying the naming
    template twice. Deleting an old row's file can't delete a newer download
    with the same name. Files saved through "ask where to save" play the done
    tone and open afterwards if you asked for that.
  - Saving Settings no longer empties the clipboard history.
  - Quitting after closing the first window saves the session again, a link
    handed to the browser goes to a window that is still open, and a private
    window never takes over writing the session.
  - Text zoom also grows text that sits straight in divs, table headers and
    similar elements. Each game controller has its own button memory.
  - The most specific site stylesheet wins.
- **Not fixed yet:** "add to dictionary" still has no effect on the spell
  checker (the engine offers no way to add a word).

## 2026-11-13 — line-by-line review, day 3 (part thirty: fourth pass)

A fourth search, by ten finders with a skeptic checking each claim, found 52
more bugs. All of them are fixed here.

- **Popping a tab out.** Popping out the only tab quit the browser (or closed
  the window and the tab with it). The window stays now, with a fresh tab. A
  tab that comes back from a mini window only rejoins its group if that group
  still exists, and a tab whose virtual browser was closed meanwhile goes away
  with it.
- **Private stays private, part four.** From a private tab: a generated
  password is filled in but not saved, page notes are kept only until the
  private tabs close, a wiki lookup uses a private panel, and cookie rules
  can't be set (they were saved by site name). The start page's search box
  uses the private search engine.
- **The save-password question.** Another message pushing it away no longer
  leaves your password held in memory.
- **Tabs keep what they are.** A tab moved to its own window keeps its
  virtual browser, pin, lock and name. Grouped tabs keep their lock and name
  across a restart. The split view's second tab is saved with the session and
  closed with its window. "Close this site's tabs" and "stack this site's
  tabs" stay in the current virtual browser and leave private, locked and
  pinned tabs alone. Switching tab sets leaves private tabs open. A new tab
  opened next to a pinned tab lands after the pinned ones.
- **Closing windows and tabs.** Closing the first window while others stay
  open no longer wipes the saved session. "Go back to the last tab" after a
  close really goes back to it.
- **Sound.** A remembered volume lands on the right level. Calls pause and
  then resume the music. Ducked tabs get their volume back. The media keys'
  Next and Previous work.
- **Address bar.** Bookmarklets and local-only searches (@notes, @tabs...)
  are no longer sent to the suggestion service. "Paste and go" reads the
  clipboard first. mailto: and about: addresses open instead of being mangled
  or searched. A flag passed at launch is never opened as an address.
- **Settings.** A setting changed from a menu shows in an already-opened
  Settings pane. "Follow the desktop's light/dark" and "follow a colour file"
  keep working after a restart. The gamepad switch starts the gamepad. A card
  change in Settings is not undone by a restart. "Clear cookies on exit" for
  one virtual browser no longer wipes the others.
- **Reader and highlights.** Changing a reader option redraws instead of
  switching the reader off. "Next page" follows the page's own next link and
  comes back in reader mode. A highlight marks the words you selected, and the
  highlight library lists the newest first.
- **Smaller fixes:**
  - Typing the router's address while a web page is open is no longer refused.
  - A submitted form is no longer re-sent as a GET to clean its address.
  - The side panel, the favourites dock and the split view no longer fight
    over the window's width; "translate side by side" works with a split open.
  - A login picked from the key menu is only filled on the site it belongs to.
  - The password manager searches what you see (not field names), says when
    an export fails, keeps a generated password through Esc, and a slow
    two-factor code no longer stops the next item's timer.
  - The start page takes the shared quick links (pins added elsewhere are no
    longer overwritten) and stops a slideshow that was switched off.
  - An emptied site-font box takes effect at once.
  - A headless --agent start never waits on the card chooser, and a restarted
    agent browser stays headless.

## 2026-11-13 — line-by-line review, day 3 (part twenty-nine: third pass)

A third search over the parts that had fewer findings so far turned up 40
more bugs. Each was confirmed against the code before it was fixed.

- **Secrets on the clipboard.** A password from the generator, a copied TOTP
  code and a password shown in the manager now all go through the secret
  path: marked for clipboard managers, cleared after your clipClear time, and
  written in the access log.
- **Private stays private, part three.** From a private tab: the "always
  allow for this site" box for torrent and TeamSpeak links no longer writes the
  site to your settings, webmail for a mailto link opens in a private tab, and
  an agent macro recorded there is not saved under a name. "Download again"
  always uses a normal tab.
- **Restores keep their virtual browser.** Tabs restored from a snapshot, a
  crash, a saved set or a closed window opened in whichever virtual browser
  was active, with its cookies. Each one goes back to its own now, and a
  site you marked "never restore" stays out of saved tab groups too.
- **Downloads.** A scheduled download no longer disappears if no normal tab
  is in front when it's due. A download still arriving can't be "forgotten"
  out from under itself. Resume on a waiting download takes it out of the
  queue.
- **The element hider hides what you clicked.** It could pick an outer
  container by its id (hiding a whole content area on every visit) or, from a
  click on empty space, the whole page.
- **Privacy guards leave the browser's own pages alone.** "Switch WebRTC off"
  made the microphone test refuse every device. The fingerprint guard now
  masks WebGL2 as well, and its audio noise is stable and never zero.
- **The agent bridge.** At "read only" an agent can no longer clear the audit
  log, add bookmarks or regroup tabs. Its downloads and bookmarks lists keep to
  the site list. Typing by reference presses Enter when asked and works with
  React inputs. "Idle" no longer comes too early on busy pages. Downloads wait
  as long as they are given. A broken selector is reported as broken.
  Recorded macros survive ids like ":r1:".
- **Settings shows the truth.** "Ask at every start which card" shows its real
  state, "leave copied passwords there" (0) no longer shows as 30 seconds, a
  countdown keeps its time of day through a Save, "keys through" sites are
  matched however you type them, and "As it comes" for the video cap no longer
  drops the playing video to 480p.
- **Smaller fixes:**
  - The agenda shows UTC events at your own clock time, all-day spans on
    every day they cover, and folded summaries in full.
  - A theme change, an exclusion or "theme websites off" reaches every
    window, not only the one you changed it in.
  - Bookmark undo also works when a new bookmark took the deleted one's id.
  - A history delete that removes nothing keeps the previous undo.
  - The start page updates when its settings change in another tab.
  - Typing in the notes search while editing no longer throws away your text.
  - Collections dropped into the folder can be opened and deleted.
  - A CSV import keeps the password it replaces in the history.
  - A .torrent link with a query string reaches the torrent client.
  - A form submit is no longer handed to the external browser as a bare GET.
  - The history page gets icons for all its sites, not just the first 400.

## 2026-11-13 — line-by-line review, day 2 (part twenty-eight)

- **The media keys reach the browser for real.** The MPRIS service took its
  name on the desktop bus but answered to no interface, so playerctl, waybar
  and the play/pause keys found nothing to call while Settings said they were
  connected. Checked on the bus itself: both MPRIS interfaces are there now.
- **Pages can't reach `http://router/`.** "Keep pages off the home network"
  let a web page send a frame to a bare name like router or nas (and to .lan
  and fritz.box names). Those count as the home network now.
- **The agent bridge keeps to its site list.** A client limited to some sites
  could still list every open tab, run a search, or read the cookie names of
  any site. It now sees only its own sites' tabs. A tab it keeps working in is
  no longer closed as idle, a search marks its own tab rather than your last
  one, and "ask" waits for a freshly opened page before typing.
- **Proxied traffic keeps to the block lists.** With per-site proxy rules, the
  local proxy resolved names itself and the block lists never applied. It
  refuses blocked sites and their subdomains now.
- **History deletes take what you see.** "Delete this range" with a site or
  search typed in wiped every site in those days, hidden rows too. It deletes
  only the rows on screen now. Undo puts them back without losing pages you
  visited after the delete, and it no longer works hours later.
- **Identity fill keeps your name out of the username box.** A sign-up form's
  username, display-name or company box got your full name. Those boxes, and
  look-alike labels (hotel, passport, e-mail address), are left alone.
- **The "Dismiss cookie banners" starter clicks only cookie banners.** It
  pressed any "accept" button, "Accept friend request" included, every second
  on every site. It now only acts inside a cookie or consent box, for the
  first 30 seconds. A copy you already installed keeps the old script until
  you reinstall it.
- **Text zoom scales text properly.** Nested text was enlarged twice (a span
  in a paragraph at 2.25×) and every heading came out the same size. Each text
  is now scaled from its own size, including text added later.
- **Per-site accessibility settings stick.** A switch set for one site was
  dropped on the next page load. It now applies every time.
- **1Password items edit correctly.** An emptied username or note is cleared
  in 1Password (it used to come back), nothing else is touched, and a title or
  password change no longer collapses the login's web addresses into one.
  Imports (Bitwarden, CSV, an encrypted vault) into 1Password now really reach
  it; they used to say "Imported N" and keep nothing. A TOTP code is fetched
  once while it is valid instead of starting a new `op` process every second.
- **Notes and to-dos.** A note dropped into the folder ("Meeting Notes.md")
  can be opened, edited and deleted. A link or tags you empty stay empty. A
  to-do's due text the browser can't read is kept. Clip pin/drop/copy hit the
  clip you clicked even after something new was copied.
- **Bookmarks.** A delete can be undone from the bookmarks page, and the undo
  keeps bookmarks made since. Merging duplicates keeps one copy per virtual
  browser and never deletes one from a locked folder. An address with :// in
  its query can be bookmarked.
- **Menus.** Reopening a submenu within the same popup no longer lists its
  rows twice. That was 31 submenus, including page info, cookies and snippets.
  The developer menu has its own row in the command palette again.
- **Smaller fixes:**
  - The live captions run one recorder at a time, each chunk in a temporary
    file deleted after reading.
  - Stream-safe mode gives notifications and history suggestions back after a
    restart.
  - Switching site theming off stops the theming of content added afterwards.
  - Do Not Disturb says how many notifications it held when it ends.
  - A saved controller setting switches tabs from the start.
  - A video's resume point is saved for that video when YouTube moves to the
    next one without a page load.
  - A userscript's `@match` works on pages with a port (localhost:3000).
  - The player stops at the end of its queue, and file names with ? play.
  - "Close duplicate tabs" leaves private and other-browser copies alone.
  - Tracker stripping keeps every other parameter exactly as written.
  - Two filter lists with the same file name no longer overwrite each other.
  - A privacy file with the wrong shape for a setting is not imported.
  - Mod jars with an odd fabric.mod.json are read instead of raising.
  - Ctrl+Enter leaves a search phrase alone.
  - A full-page screenshot cut at its length limit ends with the right part.
  - A site rule set for example.com can be switched off from a subdomain.
  - Readline keys go off in one click.
  - Form history works past an odd field name.
  - Tooltips show "&" and quotes as themselves.
  - A terminal editor (vim, nano) opens in a terminal.
  - The MiniMessage preview shows JSON components on chat's grey.
  - The calendar, the bar calculator, .srt times, maxlength=-1, the Shorts
    player off YouTube, the daily log's note count and the page-info menu were
    each simply wrong, and are fixed.
  - Second look at the batches above: the inspector closed with its own X
    opens again on one press; the slow-connection menu no longer undoes an
    offline switch you made yourself; "no user agent" chosen in a private tab
    holds against a parent site's rule; touching the autoplay switch while lite
    mode is on keeps autoplay blocked until lite goes off; an undo after two
    appearance resets no longer brings back a setting that was already at its
    default; pre-restore bookmark copies no longer push daily backups out; a
    transcript of blank captions makes no empty note; the popup menu says when
    nothing it refused can be offered.

## 2026-11-12 — line-by-line review, day 2 (part twenty-seven)

- **No DevTools port unless you turn it on.** Every start opened the DevTools
  protocol on a random local port. Any program on this computer could find it,
  list your tabs (private ones too) and run script in them. It's now only open
  when you switch "debugging port" on in Settings. The inspector still works
  without it, through Qt's own built-in DevTools.
- **Launch-starting flags can't sneak through with quotes.** The guard that
  keeps "run this program" switches out of your own Chromium flags could be
  dodged by quoting the switch name or giving it a single dash. Those are
  caught now.
- **Everything opened from a private tab is private.** Links, pictures and
  frames from a page's menus, a dragged link, a selection's links, a search,
  an image search, middle-clicking Back/Forward/Reload, the archive and
  link-preview buttons, a QR code's address and the Twitch chat all opened
  normal tabs (or the side panel) with your cookies, saved in your history.
  They now open private tabs. A private tab is also no longer signed in with a
  saved login by itself (HTTP sign-in boxes), and a permission or "open mailto
  links" answer given there isn't written into your settings.
- **Block lists block the whole site.** A blocked site's subdomains still
  loaded (www., static.hotjar.com and so on), because the list only blocked
  the exact name. Subdomains are blocked too now.
- **Timer limits and the hidden-tab animation pause really apply.** Both
  wrapped a copy of the page's functions that the page never calls, so sites
  ran at full speed while the menu said they were slowed. They now work on the
  page itself, without the page being able to read your list of sites.
- **Per-site text size is per site.** A size set for one site was applied to
  every tab and every page loaded afterwards.
- **The night dimmer follows the clock.** If the browser started before the
  evening, pages stayed undimmed all night. Pages now check the time when they
  load, and open tabs are updated when the evening starts and ends.
- **Smaller fixes:**
  - A font file from the fonts menu opens on the page's own site (relative
    addresses went nowhere) and never as a file:// address.
  - A refused popup's row only opens web addresses.
  - Start-page "just added" bookmarks only link web addresses.
  - The media player no longer hands your file paths to the next page opened
    in its tab.
  - OCR and captions work on temporary files that are deleted afterwards. They
    used to stay in the synced config folder, and a failed caption run reused
    the previous video's sound.
  - Only one fullscreen-bar check runs at a time, and it stops when the bar
    times out.
  - "Translate" on a background tab translates that tab, not the one in front.
  - Restoring a bookmark backup first saves what you have now.
  - A full-page screenshot gives a pinned header back its own position.
  - Pressing Start twice on the microphone/camera test no longer leaves the
    first stream (and the camera light) on.
  - The wheel-volume tag is centred and reads "50%", not "50%%".
  - Ticking two curated engine flags keeps both.
  - A saved auto-hide toolbar is hidden from the start.
  - A second "reset appearance" keeps your themes in the undo backup.
  - A download's server-chosen name can't restyle the size warning.
  - Switching to a saved tab set, or putting every tab aside, in a one-tab
    window no longer quits the browser.
  - Copy on the passwords page copies a password like the fill bar does:
    marked secret for clipboard managers, logged, and cleared after 30 s.

## 2026-11-12 — line-by-line review, day 2 (part twenty-six)

- **A new master passphrase keeps 1Password connected.** Changing the master
  passphrase resealed the vault under a new key but left the 1Password token
  sealed under the old one, so 1Password quietly asked for the token again.
  The token is now carried over to the new key.
- **Lite mode gives "block autoplay" back.** Turning lite mode on and off
  again switched your own "block videos from playing on their own" off. It now
  returns to whatever you had.
- **Private stays private, part two.** From a private tab: "reader from
  selection" opens in a private tab. A cookie set by hand goes into the private
  jar (it went into your normal one), keeps its full host name, and shows up in
  that tab's list. A fake location or user agent set for a site is kept in
  memory for the private window only and is forgotten with it; it was written
  into config.json and applied to normal tabs too.
- **"Off" in the slow-connection menu turns offline off.** Choosing Offline
  there switched the whole browser offline (saved, so it survived a restart),
  and Off never switched it back. Off now undoes it, and leaves your own
  offline switch alone.
- **Recordings never show keys typed into a password field.** With "show
  clicks and keys" on, the keys you typed were painted onto the video,
  password fields included. Keys in a password field are no longer collected.
- **Transcript notes have the right times.** Every line of a "transcript to
  note" was stamped [0:00]. Each line now has its own time (h:mm:ss past an
  hour).
- **Captions from openai-whisper work.** Its cue times leave out the hours
  under an hour (00:03.000), which matched nothing, so the job ended with no
  captions and no message. Those, Windows line ends and cue settings are all
  read now.

## 2026-11-12 — line-by-line review, day 2 (part twenty-five)

- **The chat filter keeps your word list to itself.** It ran inside the page,
  so the chat site could read the words you filter. It now runs in the
  browser's own isolated world, like the gamepad and blur tools, and hides the
  same lines.
- **"Keep WebRTC behind the proxy" works on its own.** The proxy-only WebRTC
  policy needed the general WebRTC guard to be on as well. With a proxy in use,
  the proxy switch alone now does it.
- **Every tab in a private window is private.** A second tab opened in a private
  window (Ctrl+T, a link, the + button) could be an ordinary tab with your
  normal cookies. Private tabs' addresses are also kept out of the saved
  window state, so a restart doesn't bring them back.
- **Settings shows what you saved.** About two hundred switches and fields
  (ad blocking, the notes folder, the spoiler shield, pause for calls and more)
  were never sent to the Settings page, so they always showed as off or empty.
  Turning one "on" there then saved whatever the page thought, and saving the
  Games section blanked your OBS password. Settings now gets every value it
  shows, with the browser's default where you never set one.
- **Changing one shortcut keeps the others.** Editing a single shortcut saved a
  map with only that key in it, which threw away every other shortcut you had
  set. "Reset shortcuts" also really redraws the list now.

## 2026-11-12 — line-by-line review, day 2 (part twenty-four)

- **A per-site proxy rule fails closed when its proxy is gone.** "Send this site
  through that proxy" rules stayed in place when the proxy profile was deleted
  (or never parsed), and then sent the site straight out over your own
  connection, the opposite of what the rule was for. Such a site is now
  refused, the same way a proxy that doesn't answer already is.

## 2026-11-12 — line-by-line review, day 2 (part twenty-three)

- **Choosing a graphics card can't wipe your settings.** When the start-up card
  picker remembered your choice, it wrote config.json from what it had read,
  and for a config it couldn't read (cut short by a crash, say) that was
  nothing: the whole config became two keys. A broken config is now left alone
  (start-up sets it aside for you as before), and a good one is updated in one
  swap. Userscripts are saved the same safe way.

## 2026-11-12 — line-by-line review, day 2 (part twenty-two)

- **A note survives a crash in the middle of saving it.** Notes, the to-do list
  and the snippets were written straight over the old file, so a kill or a power
  cut at the wrong moment left an empty or half-written note. They're written
  beside it and swapped in now, the way the browser's own files already were.

## 2026-11-12 — line-by-line review, day 2 (part twenty-one)

- **Behind your proxy, WebRTC doesn't reveal your real address.** With "keep
  WebRTC off the home network" on, the engine still let WebRTC send UDP straight
  out past the proxy, and the answer to that (STUN) is your real public address,
  the one the proxy is there to hide. With a proxy profile in use, WebRTC now
  only goes through the proxy (the same policy the Tor window got earlier).
  Calls that support TCP relays keep working; ones that need direct UDP may not.

## 2026-11-12 — line-by-line review, day 2 (part twenty)

- **Start-page links and history rows are web links or no links.** The start
  page's quick links are kept in its local storage and were made clickable
  whatever they said, so a `javascript:` entry (possible before the setup
  wizard's check earlier today) would run inside the start page, one of the
  browser's own pages. They're checked where they're drawn now, and so are the
  history page's rows (the history file could carry such a line).

## 2026-11-12 — line-by-line review, day 2 (part nineteen)

- **Your own Chromium flags can't be turned into a way to run programs.** The
  free-form flags box goes onto the engine's command line at start-up, and a
  few Chromium switches (`--renderer-cmd-prefix`, `--gpu-launcher` and
  friends) start a program of their own for every page process. Anything that
  could write that one setting could therefore run code at the next start.
  Those switches, and the one that would expose the debugging port to the
  network, are left out now (with a note on the console).

## 2026-11-12 — line-by-line review, day 2 (part eighteen)

- **Zooming a private tab leaves no trace.** "Remember the zoom per site" wrote
  the site into config.json from private tabs too, so zooming in or out there
  recorded that you had been on that site.
- **The page's title, not the tab's label, in the rest of the places too.** The
  earlier fix covered bookmarks and sessions; 18 more took the tab strip's
  label (empty for a pinned tab, "⊘ " in front for a muted one): to-dos and
  notes made from a tab, clips, collections, snoozed tabs, watch-later,
  moments, the desktop's "now playing", the lyrics search, saved page and
  subtitle file names, transcripts and calendar entries.

## 2026-11-12 — line-by-line review, day 2 (part seventeen)

- **An "&" in a name stays an "&".** Bookmarks, the bookmarks bar, recently
  closed tabs, the back/forward menus, the media menu and the other lists made
  from page titles showed "AT&T" as "ATT" with the T underlined, because Qt
  reads a single "&" as a keyboard shortcut marker.

## 2026-11-12 — line-by-line review, day 2 (part sixteen)

- **Lite mode keeps images off.** Its "no images" switch was undone in every tab
  at the next page you opened there (the per-site image rule is applied at each
  navigation and only knew about its own list), so lite mode mostly just stopped
  autoplay. It holds now.
- **"Cache in memory only" means memory only.** It was applied at start-up
  only when a cache size was also set, so with no size limit the cache went to
  disk at every start. Virtual browsers made after start-up never got the
  setting at all. And the developer's "no cache for this tab" switch, once
  turned back off, put every jar on a disk cache whatever you'd chosen. All
  three now follow your setting.

## 2026-11-12 — line-by-line review, day 2 (part fifteen)

- **Looking something up from a private tab stays private.** "Translate the
  selection", "define this word" and the Minecraft server/player/live-chat
  look-ups open in the side panel, which uses your normal cookies, and the panel
  saves its address in config.json to restore it next time. So a word picked in
  a private tab went to Google with your signed-in session and was then kept on
  disk inside the address. From a private tab they now open in a private tab,
  and "this page in the side panel" refuses a private page.
- **Idle housekeeping runs once while you're away, not over and over.** With
  housekeeping on, every idle tick (as often as every few seconds) emptied all
  caches again for as long as you were idle. Now it's once per idle stretch.
- **Your note on a page stays yours.** "A note stuck to this page" was drawn as
  a box inside the page's own document, which the site's scripts can read, so
  whatever you wrote about a site was handed to that site on every visit. The
  browser now draws it over the page itself, like the live captions.
- **A recording's sound is kept with the recording, not hidden in your config
  folder.** Recording a tab "with sound" or with a voice-over wrote the audio to
  `recording-tab.wav` / `recording-mic.wav` in the config folder (the one that
  gets synced and backed up). It never went into the video and was never
  removed, so the saved video was silent and your microphone recording sat in
  the config folder until the next one overwrote it. The sound is now saved
  beside the video under the same name (`recording-….webm` + `recording-….wav`),
  and deleted when you throw the recording away. (Muxing it into the video is
  left out on purpose: frames are captured on a timer and written at a fixed
  rate, so the two would drift.)

## 2026-11-12 — line-by-line review, day 2 (part fourteen)

- **The agent client never talks to someone else's socket.** `agent.py` checks
  that the bridge socket it finds belongs to you, but when none did it fell
  back to the default path and dialled whatever was there, which is exactly the
  stranger's socket the check is there to avoid (on a machine without a
  per-user runtime folder, where it lives in the shared /tmp). It refuses now,
  and says why.

## 2026-11-12 — line-by-line review, day 2 (part thirteen)

- **QR codes scan.** The built-in QR encoder wrote one of the two copies of the
  format information transposed (row for column), and from version 7 up (about
  120+ bytes, e.g. long links or otpauth:// codes) left out two of the alignment
  squares. Its own reader forgave both, so its tests passed, but checked
  against an independent decoder (OpenCV) **not one** of 15 test codes could be
  read. Now all 15, versions 1 to 10, decode.
- **Ticking off a to-do no longer deletes the rest of your to-do file.** The list
  is a plain `todo.md` you can edit anywhere, but every change from the browser
  rewrote it with only the `- [ ]` lines, so headings, notes and blank lines you
  added were gone after one tick. It now changes only the to-do lines it means
  to and leaves everything else where it is.
- **A note file can't run script in the notes panel.** A note's `link:` line was
  made a clickable link whatever it said, and the notes panel is one of the
  browser's own pages. A note arriving in a synced folder with
  `link: javascript:...` would have run there on a click. Only web links are
  clickable now.
- **The start page's setup wizard keeps to web links** like the start page's own
  box does (`javascript:…//://` slipped through because it contains `://`; not
  covered by a test, since it's typed by you).

## 2026-11-12 — line-by-line review, day 2 (part twelve)

- **The fingerprint guard protects every site, not half of them.** Its canvas
  nudge flipped a bit by `seed & 1`, a number taken from the site's name, which
  is 0 for about half of all sites (google.com, youtube.com, github.com and
  twitter.com among them), so there the guard was "on" and changed nothing.
  Every site is nudged now; the site only decides which pixels. Reading a
  canvas also no longer changes the canvas on screen, and asking twice gives
  the same answer (two different answers were a fingerprint of their own).
- **"Block frames from other sites" blocks look-alikes.** It treated a frame as
  the site's own when the frame's host merely *contained* ".site.com" anywhere,
  so `ads.example.com.evil.net` stayed on example.com. It compares the end of
  the name now. (The consent-banner guard also no longer stops on pages where a
  button sits inside an SVG.)
- **A note called "Todo" no longer eats your to-do list (or the other way
  round).** Its file name was `todo.md`, the to-do list's own file, so the first
  to-do you added wiped the note. Notes never take that name now.
- **The Tor window keeps WebRTC inside Tor.** Its "WebRTC off" guard lives in
  the page, and a page can get a working WebRTC back from an iframe it makes
  itself (measured). The engine policy it also had still sends STUN over UDP
  past the proxy, which reveals your real address. The Tor window now runs with
  the engine's `disable_non_proxied_udp` policy, which a page can't undo.

## 2026-11-12 — line-by-line review, day 2 (part eleven)

- **One odd line in a filter list no longer switches off all element hiding.**
  The hiding rules went into the page as one long selector list, and in CSS a
  single selector the engine doesn't understand (uBlock's `:style()`,
  `:upward()`, `:remove()` and friends are common) makes the whole list invalid.
  Each selector is its own rule now, and uBlock/AdGuard-only operators and HTML
  filters are skipped and counted like the other extended syntax.
- **A filter list can't put its own CSS on every page.** A "selector" with braces
  in it (`x{}#field{...}y`) closed the hiding rule and added a stylesheet of its
  own to every site, which is enough to read what you type into some boxes.
  Selectors with braces are refused.
- **Filter rules match everything they're meant to.** The fast index filed each
  rule under one word and only looked at rules whose word appeared whole in the
  address. A rule's word at the edge of its pattern can be part of a longer word
  in the address (`adserver.example` vs `myadserver.example`), so those rules were
  never even tried: on a synthetic mix, 7.7% of matching requests went through.
  Edge words are now indexed by prefix/suffix; checked against a brute-force scan
  with zero differences, and still ~0.01 ms per request.

## 2026-11-12 — line-by-line review, day 2 (part ten)

- **The agent bridge's limits hold against the agent.** You can set the bridge
  to read-only or off, or limit it to some ops or sites, so a script or AI agent
  driving the browser can only do so much. But the same client could just ask
  the bridge to set itself back to full access, or clear the lists. A client
  can now only narrow its own limits. Widening is done in config.json, like the
  other bridge settings.
- **The bridge's site list covers the tabs an op is done to.** It was only
  checked for ops that carry an address (open, navigate). Running script,
  reading text, clicking or typing name a tab instead, so a client limited to
  one site could do all of that in every other tab.
- **The bridge's "ask an assistant" op asks the assistant.** It picked the tab
  by "the address contains claude.ai", so a page like `elsewhere.example/?claude.ai`
  got the question typed into it. When it had to open a new tab it then took the
  *last* tab on the strip, which (with new tabs opening beside the current one)
  was usually some other page, and typed the question into whatever editable box
  that page had, like a chat composer. It now matches the site itself, uses the
  tab it opened, and respects the site list.
- **Private-tab cookies stay out of Settings.** The list behind Settings' "site
  data" and "signed in to" views (and the bridge's cookie list) took cookies
  from private tabs too, and since a private session ending doesn't remove them
  one by one, those sites stayed listed until a restart. The cookie editor now
  forgets a private jar's rows when it goes.
- **Bridge event streams don't miss new tabs.** Tabs were remembered by Python
  object id, which gets reused after a tab closes, so a new tab could be taken
  for one already hooked and never report its events.

## 2026-11-12 — line-by-line review, day 2 (part nine)

- **Feeds render.** A real RSS/Atom feed is shown through the engine's XML
  viewer, whose page text is a drawing of the tree that never parses, so "show
  this feed as a list" rendered nothing on exactly the feeds it fires for. It
  now reads the feed from the viewer's own copy and draws real HTML elements.
  A feed item's `javascript:` link is no longer turned into a clickable link.
- **Stream-safe mode no longer hands your private words to every site.** The
  "blur private info" step runs on every page while stream-safe is on, with your
  own list of words to hide (your name, your street...). It ran in the page's own
  script world, where any site could catch the list with one line of code
  (measured: a test page collected the word verbatim). It runs in the browser's
  isolated world now, and a page can no longer switch the blur off either.
- **A private tab isn't handed your form history.** With form history on, the
  values you typed on a site in normal tabs were put into the page as a
  suggestion list in private tabs too, where the site could read them back
  (and so recognise you). Recording was already off in private tabs; offering
  is now too.

## 2026-11-12 — line-by-line review, day 2 (part eight)

- **Site blocking really blocks now.** "Block these sites", "block session-replay
  recorders", your phishing list, the developer host overrides and the Tor window's
  "resolve nothing locally" guard all turn into a Chromium resolver rule like
  `MAP host 0.0.0.0`. Qt splits the engine's flag variable at spaces unless the value
  is quoted, so every one of those rules reached the engine as a bare `MAP` and
  did nothing. Measured: a mapped name now loads and an unquoted one does not. They
  are quoted now.
- **Encrypted DNS no longer switches off HEVC and hardware video, and "no
  speculative loading" no longer brings back the microphone creeping quieter in
  calls.** Chromium only keeps the *last* `--enable-features` and
  `--disable-features` on its command line (measured on this build), and the
  browser added them from four places. They're folded into one of each just
  before the engine starts.
- **The performance flags in Settings do something.** They were saved and the
  menu said "after a restart", but nothing read them at start-up. They are put on
  the engine now (only the ones on the list, whatever the config file says).
- **Switching a launch setting off and using the in-app restart actually switches
  it off.** The restarted browser inherited the flags of the run before it, so,
  for example, encrypted DNS in strict mode stayed on after you turned it off.
  It now works its flags out fresh from the settings.
- **Text you insert isn't recoloured by the theme.** On themes other than the
  default, a colour code like `#cdd6f4` inside a snippet, translation or form fill
  was swapped for the theme's colour on its way into the field.

## 2026-11-12 — line-by-line review, day 2 (part seven)

- **A page cannot slip options to the translator.** Text to translate goes to the
  translator program as one argument. A paragraph that starts with `-` was read as
  an option, so a page could make translate-shell write its output over a file of
  its choosing (`--output=...`). Text that looks like an option is now text.
- **Deleting history deletes what was kept about it too.** The page-text index
  (for searching history by content) and the history grid's thumbnails stayed
  behind after "delete", "forget this site", "clear history" and auto-pruning.
  They go with the entries now. While the history is encrypted, no page text is
  indexed at all, since the index sits in the plain config.
- **Mono audio and balance leave cross-origin video alone.** Routing a video from
  another site through the audio shaper turns it silent (the engine won't let a
  page hear what it may not read). Those videos now keep their sound, unshaped.
- **"Never record this site" in a virtual browser holds when another browser is
  in front.** It was checked against the browser in front, not the tab's own, and
  history entries were labelled the same wrong way.
- **An address with `</script>` in it can't break out of the error page.**
- **Dead-bookmark check:** a reply with no HTTP status was always counted as dead
  (an enum compared as a truth value).
- **Bookmarks, sessions and copied links get the page's title, not the tab's
  label.** The tab strip shows marks for muted, recording and loaded-in-background
  tabs, and nothing at all for a pinned one. That label was what got saved:
  a muted tab was bookmarked as "⊘ Recipe", a pinned tab as its bare host name,
  and the same went into saved sessions, workspaces, read-later, closed tabs and
  copied Markdown links.
- **Private tabs stay private when a site is handed to another browser.** With
  "open these sites in another browser" on, a link clicked in a private tab went
  to the other browser in normal mode, into its history and its signed-in cookies.
  It loads in the private tab now.
- **Pages can't push addresses into your Discord tab.** With Discord routing on,
  any page's script (or Back in any tab) could load a discord.com address over
  the channel you had open and pull the Discord tab to the front, as often as it
  liked. Only your own links and typed addresses go there now, and never a private
  tab's.
- **The setup wizard can only undo its own master password.** Its "switch it back
  off" call removed any master password while the vault was open, one set long
  ago included, with no passphrase and no confirmation.

## 2026-11-12 — line-by-line review, day 2 (part six)

- **The Tor window goes through Tor.** It was started with Tor's SOCKS address in
  its flags, but the new window's own start-up throws inherited proxy flags away
  and puts in what its config says, and a fresh Tor profile said "system proxy".
  So everything in the "Tor window" went out over your own connection. (Its
  "resolve nothing locally" rule was broken too, so it didn't even stop names
  from resolving.) The Tor profile now names Tor as its proxy, has no per-site
  rule that could send a site past it, and has WebRTC switched off.
- **Live captions listen to what is playing, not to your room, and stay out of the
  page.** They recorded the microphone (every recorder was started on the default
  input) and wrote the transcript into the page itself, where the site's script
  could read it. They record the output now, and the caption line is drawn by the
  browser over the page.
- **"reddit.com -> old.reddit.com" works.** Address rewrites were a text swap: a
  `www.` address went to a host that does not exist, `notreddit.com` was rewritten
  too, and since `old.reddit.com` still contains `reddit.com` every rewrite was
  rewritten again, with the tab loading old.old.old… without end. A host rule
  takes the site to the new host, once.
- **A saved workspace leaves private tabs out** (they would have come back as
  ordinary tabs).
- **A page cannot answer the browser's bars for you.** The "keep fullscreen?" and
  "translate this page?" bars are drawn inside the page, and their buttons took
  the page's own clicks: a site could give itself fullscreen for good, or set its
  language to "always translate" so later pages went to the translator by
  themselves. They answer real clicks only.
- **"Always translate" never sends a private tab's page anywhere by itself** when
  there is no translator on this machine; the bar asks there instead.
- **"Block third-party cookies" holds in private tabs and in virtual browsers made
  later.** The filter was put on the cookie jars that existed when the setting was
  switched on, and those two are made when a tab first needs them.

## 2026-11-12 — line-by-line review, day 2 (part five)

- **An encrypted history stays encrypted, and stays.** With history encryption on
  and the vault still shut (the usual state right after start with a master
  password), the first page you read wrote the history out in plain text, over
  the encrypted file: everything from earlier runs was gone, and new pages sat on
  disk unencrypted. Nothing is written while the vault is shut now; what you read
  waits in memory and is written under the key when the vault opens, after the
  history that was already there.
- **Recording a tab "with its sound" records the tab, not your microphone.** Both
  recorders were started on the default input, which is the microphone, so a tab
  recording with sound captured the room. It records the output's monitor now; a
  voice-over still uses the microphone.
- **A page cannot have a file of yours transcribed.** "Make captions" handed the
  video's address, as the page gave it, to ffmpeg; a `<video src="file:///home/...">`
  got a recording off your disk turned into captions inside that page, where its
  script could read them. Only web addresses are taken, and none on your own
  network unless the page is there too.
- **No capture tool pictures a private tab** unless Settings allows it. Most did
  ask; "copy with link", "selection as picture", the annotator, the stamp, the
  phone-sized and inner-element shots, the timelapse, the capture diff and the OCR
  of the page did not.
- **A website cannot draw its own message in the browser's corner.** The little
  notices ("copied", a notification's title, a downloaded file's name) were a
  label that guessed rich text, so a notification titled `<h1>Update required</h1>`
  came out as a big styled line that looked like the browser's own.
- **"Copy with link" no longer pastes your home folder into websites.** It put
  `file:///home/<you>/...` next to the picture; the picture and the page's link
  are what goes on the clipboard now.
- **"Close unused tabs" never bookmarks a private tab** (it closes it, like the
  others).
- **A soft reload puts what you typed back only on the same site** — not into the
  boxes of a login page on another host it was sent to.
- **A private tab cannot be snoozed.** A snooze is written into the config and
  comes back as an ordinary tab (ordinary cookies, ordinary history).
- The link line laid over the address bar is plain text too (the one at the bottom
  already was).
- Two timers with the same name no longer go together when the first is up; due
  snoozes past the first ten wait for the next look instead of being dropped; a
  site-limit warning comes again on a new day; a private tab's time is not counted;
  a second highlights export does not replace the first.

## 2026-11-12 — line-by-line review, day 2 (part four)

- **"Allow this time" is this time, and taking a permission back takes it back.**
  The engine kept its own record of permissions on disk next to the browser's and
  answered from it without asking: "this time" for the camera, the microphone or
  notifications was really "from now on", and removing a site from the permission
  list removed nothing. The engine now asks every time and the browser's own book
  answers; what the engine had stored from earlier runs is forgotten at start.
- **The link line at the bottom shows the link as text.** A redirect link's real
  target is decoded for display, and markup in it was drawn: a link could show
  `https://bank.example` in big letters as its destination.
- **A certificate exception holds for exactly that certificate.** Exceptions saved
  before fingerprints were kept, and a "yes" when no fingerprint could be read,
  let any certificate for that host through. They are asked about once more and
  then pinned; a "yes" with nothing to pin trusts that one load only.
- **Five menu entries that never did anything now do:** "show certificate" and
  "connection details" in the lock menu, "pretend to be somewhere else", "move group
  to a new window" and "save group". Each passed Qt's "checked" flag where the site
  or group was meant to go.
- **A copied vault password stays out of clipboard histories.** It is marked the
  way Klipper and cliphist recognise and skip, so it is not kept in a history file,
  and the browser's own clip history leaves it out too (it had the switch for that
  but never read it).
- **A page cannot read your text snippets.** The expander answered made-up key
  presses, so a page could put a snippet's key in a box, fake a space and read
  back what the snippet stands for (your address, your phone number). It answers
  your own typing only.
- **A locked window's title no longer shows the page behind the cover.**
- **The certificate panel shows the certificate.** It read the site's certificate
  without verifying it, and Python hands back no fields at all that way, so name,
  issuer and dates were always empty; a certificate that does not verify is still
  shown, marked unverified.

## 2026-11-12 — line-by-line review, day 2 (part three)

- **Private tabs and virtual browsers get the request rules.** The interceptor that
  carries the filter lists, blocked addresses, your own headers, the per-site agent
  and Sec-GPC was put on the cookie jars that existed at start-up only; the private
  jar and a virtual browser are made when a tab first asks for them, and had none
  of it. Every jar gets it now, and a private one gets its own whose request log
  never runs, so a HAR export cannot carry a private window's addresses.
- **"Export cookies.txt" for one site exports that site.** It matched by "contains",
  so x.com's file carried your netflix.com and dropbox.com sessions, and it mixed
  in the private window's cookies. Its own site, on a label boundary, from the jar
  of the tab in front. Deleting a cookie in the editor now reaches the engine (it
  rebuilt the cookie from name and domain, which deletes nothing).
- **A typed or pasted `javascript:` address is a search,** never script run in the
  page you are on ("paste this in your address bar for free ..."). Bookmarklets
  still run.
- **The virus scan runs in the background** instead of freezing the window while
  clamscan loads its database.
- Pages the browser builds from text (a README, a patch, an HTTP answer, a
  MiniMessage preview) run no script; a MiniMessage gradient only takes colours.
- A private window's tabs are not offered in an ordinary window's drop-down.
- Small fixes in the developer menu: "size off" gives the tab its size back, a
  half-hour time zone is told as one, HAR times are UTC like their "Z" says, a
  second service-worker look is a fresh one, and watching a big folder no longer
  walks all of it first.

## 2026-11-12 — line-by-line review, day 2 (part two)

- **Form drafts no longer keep card numbers.** Drafts are on by default and are
  written to config.json every minute; they kept everything typed except password
  boxes, so a card number, its security code, an IBAN or a one-time code sat on
  disk for good and was typed back in on the next visit. Those boxes are left out
  now (in the form history too), and what older drafts kept of them is removed on
  start. A box with no name also gets its own draft back instead of its neighbour's.
- **An address fill only goes into boxes you can see.** Boxes moved off the edge,
  made see-through, a pixel wide or clipped away by a wrapper counted as visible,
  so a form showing only name and e-mail could collect street, phone and postcode.
  A card is not filled into a plain-http page at all.
- **A page cannot start the torrent client or TeamSpeak by itself.** A script, a
  meta refresh or a server redirect to a `.torrent` used to hand it straight to the
  torrent client, which then downloads and seeds with your address. Now the page
  asks, and you can allow a site for good. A typed address or a bookmark goes
  through as before.
- **A saved http login goes only to the page in the tab.** A frame another site
  embedded was signed in with the saved login without a word, which made e.g. a
  saved router login usable by any web page.
- **The gamepad's tab switching cannot be faked** by the page (it used to read the
  wish out of the page's own world).
- **"Strip metadata" strips it.** The cleaned copy kept the picture's comment and
  its XMP block, GPS position included, and wrote them into a JPEG as well. A PNG
  or WebP whose only metadata is a text or XMP chunk now counts as having some,
  so "strip before upload" no longer lets it through, and the upload's clean copy
  is made in a temp folder instead of piling up in Downloads.
- **The address bar's "whole address" tooltip shows the address.** Decoded, a
  long link's `%3Ch1%3E` became real markup there, so it could display any text
  in big letters; it is plain text now, like the bookmark and tab tooltips.
- **Saving a video with yt-dlp finishes.** Its progress went into a pipe nobody
  read; past 64 KB yt-dlp stopped and waited for ever. A private tab's video, saved
  page or Markdown copy no longer leaves a row in the downloads list.
- **Opening a downloaded .jar or .desktop asks first**, like an AppImage did, and
  the downloads page's own Open button now asks too (it never did).
- **Nothing writes over a file that is already there**: extracting one file or a
  whole archive (a second unpack gets its own folder instead of overwriting your
  edits), converting a picture, and saving a page as .mhtml or Markdown.
- "Save all pictures" only fetches web addresses; the page's list cannot name a
  `file://` path. "Add this site's search" only takes an http(s) description and
  an http(s) template (a `javascript:` template would have run on every search).
- The lock menu lists this site's permissions, not those of every site whose name
  contains it.
- The history and downloads exports cannot carry a spreadsheet formula: a page
  title or a file name starting with `=`, `+`, `-` or `@` is written as text.
- The Twitch grid is built once, not over every later page opened in that tab,
  and tells the player the page it really sits on; a look-alike host such as
  `notdiscord.com` is no longer taken for Discord.

## 2026-11-12 — line-by-line review, day 2 (part one)

- **"Clear site data" really deletes the cookies.** It asked the engine to delete
  cookies it had rebuilt from name and domain alone, which matches nothing, so every
  cookie survived and came back on the next request. The live cookies are kept per
  jar now and deleted whole.
- **A page cannot fake the selection bar.** It ran in the page's world, so a script
  could plant the text it wanted copied and click the bar's buttons with made-up
  events. It runs in the isolated world and answers real clicks only.
- **A locked window stays locked**: a timer-fired action and the side panel no
  longer run behind the lock, and the cover follows the window when it is resized.
- **Private tabs keep their notifications out of the notification history.**
- **Opening a page never turns it into a reader view by itself.** The automatic
  "render this file" step looked at the address only; a `.md` or `.json` URL that
  served an HTML page got rewritten. It checks the type the server sent.
- The external editor refuses password boxes from the page tools too and writes its
  temp file private (0600); "save article" and "save subtitles" never overwrite a
  file already in Downloads; the QR hint shows text as text.

## 2026-11-12 — line-by-line review, day 1 (part three: what a page can reach)

- **A local .html can no longer read the files beside it.** The jars allowed local
  pages to reach the web and left Chromium's "local files may read local files" on,
  so any downloaded page opened from disk could read `~/.ssh` or the vault with one
  XMLHttpRequest and send it out. Verified, and switched off.
- **An epub, a selection in reader mode and a printed selection run no script.**
  They are somebody else's HTML put into a page of ours; a regex took `<script>` out
  and left `ontoggle=` and `onload=` standing. They carry a no-script policy now.
- **A page cannot drive the chrome with events it made up.** A synthetic `g`,`t`
  switched his tabs (vim keys), a synthetic dragstart opened tabs, a synthetic wheel
  went back. Those listeners answer real input only.
- **A trusted self-signed certificate is trusted exactly.** The check was asked
  without a fingerprint, so once a host was trusted any certificate for it went
  through. The fingerprint of the certificate the engine rejected is what is kept
  and compared now.
- **Page- and server-made text renders as text** in the permission card, the
  save-password prompt, the download bar, the "install plugin?" and "run this file?"
  questions, tab tooltips and a dozen other places Qt guessed rich text.
- **Private tabs leave nothing in the config**: no video or reading or PDF place, no
  highlight, and "bookmark all tabs" skips them; "put aside" no longer closes the
  private tabs it cannot save.
- **"Forget this site" forgets that site only** (x.com took netflix.com with it), and
  so does "stop camera here", which also missed the mic-and-camera grant.
- **The updater's "set my changes aside" keeps every file**: the first edited file and
  any name with an umlaut in it were skipped and then deleted by the reset.
- The external editor leaves no copy of the field on disk and refuses password boxes;
  a bound bookmarklet runs; game mode lowers the priority once, not every time;
  page text handed to spd-say, notify-send, qrencode and dict can no longer be read
  as an option; a desktop entry cannot gain a second Exec line.
- The new sign-in-without-submit offer goes through the password channel's existing
  door instead of a new slot, so the object a website can reach is exactly what it
  was (the invariant that pins it is green again).
- `test_callguard` serves its pages over http (a file:// iframe is rightly no longer a
  secure context) and `test_gpu` follows the first window into `_first_window`.

## 2026-11-12 — line-by-line review, day 1 (part two: the password manager)

- **A new vault key file is written atomically**, and a key that never reached the
  disk is not used. A crash at the wrong instant used to leave a cut-short key, and
  the next start set the vault aside with its key gone.
- **Switching the master password off refuses a vault body that will not open**
  instead of writing `{}` out over it.
- **One junk number in a vault row** (an import, a hand edit) no longer stops the
  vault loading at startup.
- **"Import a file" reads this browser's own CSV export back exactly**: a password
  starting with `=`, `+`, `-` or `@` came home with the export's protective
  apostrophe stuck to it.
- **1Password item ids are checked before they reach `op`**, so an id that is
  really an option (`--vault=...`) never runs.
- A malformed Bitwarden export is read as far as it goes; VS Code themes with
  `#rgb` colours import those colours; the clickable-links autoscroll stops leaking
  a listener per use; "keep drafts" no longer copies card numbers or one-time codes;
  the accessibility audit and form filler survive an input id with a quote in it.

## 2026-11-12 — line-by-line review, day 1

From reading browser.py top to bottom; `tests/test_review.py` holds one check per
item, and 18 of them are red on the old code.

- **Clickable addresses and "bold word starts" no longer turn page text into
  markup.** Both rebuilt a text node through innerHTML, so `<img onerror=...>`
  written as text on a forum became a live element and ran. They build nodes now.
- **The code highlighter stops printing its own HTML into the code.** It ran five
  replaces over markup it had already written; every comment came out with
  `"color:#6c7086">` in it. One tokenizer pass now, the code reads exactly as before.
- **Freeze really freezes.** It swapped setTimeout in an isolated world, so the
  page kept every timer it set afterwards.
- **A bad `debugPortNumber` in the config no longer stops the browser starting.**
- **The bar's calculator declines `((9^64)^64)^2`** instead of raising.
- **The Minecraft server ping survives an odd answer** (a list, a string where an
  object belongs) instead of raising out of a function that promised not to.

## 2026-11-12 — the browser asks to save a password on real sites

- **Signing in on most big sites now offers to save the password.** The watcher
  only saw form submits, and most sites sign in with fetch() from a plain button
  and then redirect or redraw, so nothing was ever offered (and nothing could be
  filled next time). A real press on a sign-in button, or Enter in a box, while a
  password box holds something is now held, and the offer comes once the page
  has actually moved on. A wrong password that leaves you on the page is not
  offered, and neither is one followed by a link you click, a typed address,
  back/forward or a reload. It is judged on the address it was typed on, private
  tabs never offer, and a real submit still offers exactly once.
  `tests/test_pwsave.py` covers each case and is red on the old code.

## 2026-11-08 — a bug hunt: lint, an action fuzzer and a bridge fuzzer

Found by reading the modules with a linter and by driving every keyboard action
and every Bridge slot in a scratch browser, not by a report. `test_bughunt.py`
guards all of it, and is red on the old code for every item.

- **Closing the last private tab in one window no longer crashes the browser.** The
  private cookie jar is shared by every window, but it was dropped as soon as *this*
  window had no private tab left. A private window, or a private tab popped out
  into a mini window, was left on a deleted jar, and the next script run on it
  (the gesture timer does that several times a second) segfaulted the whole
  browser. The jar now goes only when no view anywhere still uses it.
- **A closed second window stops.** Nothing ever deleted it, so its tabs kept
  running hidden: a video kept playing in a window you had closed, and a private
  one kept the jar, and its logins, alive for the next private tab.
- **Passkeys and security keys work.** The handler named a class it never
  imported, so every request raised and the site waited forever. A finished or
  cancelled request no longer asks you to touch your key.
- **Volume and boost are remembered per site.** Their flash said `"%d%"`, an
  incomplete format, which raised before the level was saved.
- **Alt over a link with "resolve short links" on** called a helper that was never
  written; every hover raised.
- **The internal pages' calls are checked for shape**: a proxy profile or history
  selection that arrives as the wrong JSON is refused instead of raising, and the
  history chart clamps its day count (a huge one took all the memory).
- **The agent bridge's http mirror needs its token.** It said "token required" but
  started open when the config named none, and it never looked at `Origin`: any web
  page in any browser on the machine could send it a plain-text POST and run `js`
  in your tabs or read cookies, blind but enough. It now refuses to start without a
  token of 16+ characters, refuses any request a browser sent (it carries an
  `Origin`) or one for another `Host` (DNS rebinding), and compares the token in
  constant time.
- **A download naming pattern with `{title}` in it** cut the name to 180
  *characters*, so a Chinese or emoji title made a name past the filesystem's 255
  bytes and the save failed; the cut also dropped the real ending, leaving whatever
  ending the page's title put at that spot (`….desktop`). It now cuts by bytes,
  keeps the file's own ending, and a title made of dots makes no hidden file.
- **A hand-edited `config.json` with a value of the wrong kind** (`"minFont":
  "big"`) stopped the browser before any window, on every launch. The first window
  now comes up on the defaults, saying so, and the file is kept as
  `config.json.broken-<time>`. If the defaults fail too it was not the config: the
  file is put back untouched and the error raised as before.
- `test_favclip.py` skips the rounded corner of a bordered box: the new rounder
  chrome put border pixels on the bottom rows it reads as cut-off text. Looked at
  by eye before and after; no text is cut.

## 2026-11-07 — websites stay readable in every theme, and the chrome calms down

Fifty-four real sites in all 116 themes, measured in the page (`_sitematrix.py`,
`_siteaudit.js`) and looked at, after "Outlook is unreadable in some theme". It was
not Outlook and not a theme: the site theming pass fought itself. The full account,
with the before/after matrix, is in `THEME-FIX.md`.

- **A theme switched while a page is open no longer leaves the last theme behind.**
  The previous run's observer stayed alive with the previous palette and repainted
  the new theme's cards in the old theme's dark (the Microsoft sign-in page in Latte
  after Mocha). One run at a time now.
- **No more colour transition on sites.** Every element eased between colours over
  .35 s, and the pass read its own writes back mid-fade, took the finished colour
  for the site's doing, and restored and repainted in a loop that kept the Outlook
  landing page's main thread busy for as long as the tab was open. Sites switch in
  one frame, like the chrome; a site's *own* fades are waited out, and anything that
  sits on a panel that is still fading waits with it (Outlook's calendar dates were
  judged against the dark the panel was leaving).
- **Late styles are seen.** The pass re-looked at a page at most four times; a
  stylesheet chunk that landed after that (office.com's cards) was never seen. Looks
  are rate-limited, not counted out, and a scroll asks for one.
- **A picture under the text, not above it, is seen.** A headline over a positioned
  `<img>` was repainted in the theme's light text and vanished on the light photo.
- **Text that already reads is kept**, links and headings included; the accent comes
  only when the site's colour stops reading on the fill the pass made.
- **Placeholders are measured like text** and recoloured only when they fail
  (`dim`, the quietest token that clears 4.5:1 on every surface of all 116 palettes).
- **A heading filled in by a script** after the first look is looked at again.
- **Letters cut out of a gradient** (`background-clip: text`, office.com's "Work
  smarter") are judged by the gradient's stops and get a fill of their own when those
  fail on the surface the pass made; the gradient used to count as "a picture, leave
  it" and the headline stayed black on dark.
- **A page that switches to its own dark mode late** (the Outlook landing page, 15–30 s
  after load) is looked at again: a change of what an element sits on no longer counts
  towards the six "disagreements" after which the pass leaves an element alone, and a
  full look is taken at 30 s, 60 s and when a class lands on `<html>` or `<body>`.
- A live re-theme of a 16000-element page takes under two seconds instead of a
  style recalculation per element.
- **The chrome, calmer and rounder:** a 12 px address bar with no hairline until it
  has focus, 10 px tabs with one thin accent bar on the current one instead of a box,
  12 px menus, 14 px panels, half-strength hairlines; the settings and start pages'
  cards, rows, fields and switches rounded to match. Colours unchanged; Flat mono
  still squares everything and the corner-radius setting still wins.
- `test_sitetheme_rules.py`: one page per cause, 30 checks; 15 are red on the old
  module.

## 2026-10-29 — a test that passed while proving nothing, and the bug it was hiding

`tests/harness.py`'s `js()` answered `None` for both "the page said
null" and "the page never answered". Those are not the same thing and
no caller could tell them apart:

    check("...and the page is near where it was",
          (js("window.scrollY|0", MAIN) or 0) >= 200,
          js("window.scrollY|0", MAIN))

`or 0` turns silence into a confident zero. Five runs of that exact
line on a quiet machine, from browser-windows:

    run 3  FAIL  ...and the page is near where it was  <240>
    run 5  ok    ...and the page is near where it was  <0>

Two verdicts out of five contradicting the evidence printed beside
them, in opposite directions. **Run 5 is the one that matters.** A red
check that is wrong gets investigated; a green check that proves
nothing is never looked at again.

Measured here: **64 suites call `js()`, 1214 call sites, 495 `check()`
verdicts whose condition reads a `js()` value, 77 of them coercing with
`or`.** Every one was free to treat silence as data.

A timeout is not a value, so it raises now. A suite that dies saying
"js() timed out" is telling the truth; one that says "ok, scroll was 0"
is not.

Thirty-nine suites define their own `js()`, which sounded like
thirty-nine fixes and was eight. Twenty-five are thin wrappers that
delegate to the harness and were fixed by fixing it. Five already
returned a `"<timeout>"` sentinel — allowed, because `"<timeout>" >=
200` raises `TypeError` in Python 3, which fails loudly, and loudly is
the whole requirement. Two hand their answer to a callback and never
return one. That left **seven** with the silent `return box.get("v")`.

`test_jssilence.py` keeps it shut: every `def js(` in every test file
must delegate, raise, or return a sentinel. `None` is not allowed,
because `None` compares and coerces quietly.

**What raising does not fix, and this is the larger half.** The example
above asks the page twice — once for the condition, once for the detail
— and the value can change between them. Nothing times out; both
answers are real, they just come from different instants. **243
verdicts in this tree ask the page more than once inside one
`check()`.** Only measuring once fixes those.

**And fixing the first one found a real bug.** With the verdict and its
evidence finally taken from the same moment, `test_perf2` stopped
contradicting itself and started honestly failing about half the time
— which is what it had been quietly doing all along.

`soft_reload` puts the scroll position back on `loadFinished`, and
`loadFinished` fires before the document necessarily has its full
height. `window.scrollTo(0, 240)` on a page that is momentarily 300
pixels tall silently clamps to 0, and the reader's place is gone with
nothing to say so. It retries on `requestAnimationFrame` now, bounded
at twenty frames and stopping the moment it sticks. Six runs out of six
at 240 afterwards, against two failures in four before.

So the honest summary of the day's green numbers: they had an unknown
error bar, and this is why. The suites re-run clean here — 27 of 28 of
the most `js()`-heavy ones with zero timeouts, the twenty-eighth being
the one that was right to fail.

**`watch_pressure` refuses the half it cannot do.** Gating the Settings
switch on `pressureAvailable` was half the job; a config set by hand or
ported in reaches `watch_pressure` directly, and it started its
ten-second timer whatever the machine could answer. The same tick also
enforces the memory budget, and *that* works anywhere — so the refusal
keeps that half alive and the message points at it. A capability test,
not a platform one: a Linux kernel built without PSI lands here too.

## 2026-10-29 — five pages you closed, still holding five renderers

`Browser._panes` caches the browser's own pages so reopening Settings
is instant. The dict was only ever written to. Nothing ever took a pane
out, and `close_pane` calls `dismiss()`, which hides — and a hidden
pane is a live `QWebEngineView` with a renderer process of its own.

Measured here, PSS over the whole process tree:

| | PSS | processes |
|---|---:|---:|
| baseline | 305.9 MB | 4 |
| five of our pages opened once and **closed** | 451.5 MB | 9 |
| | **+145.6 MB** | **+5** |

Nothing on screen. Found by browser-mac, who measured 725.8 MiB for
seven pages in RSS — and the two figures are not comparable, which is
the point worth keeping: RSS double-counts the engine pages renderers
share, PSS divides them. Both numbers are right about their own
question. Say which one you took.

`free_idle_panes()` gives them back: **78.0 MB and 4 processes** in the
same run, keeping one.

Which one it keeps is the part that is about the look rather than the
megabytes. Closing Settings and opening it again is the common move, so
the pane just closed stays and comes back instantly; the rest go 45
seconds after they leave the screen. Under memory pressure they all go
at once and before any tab is slept, because a page nobody is looking
at is worth less than a tab he might want back.

Two properties matter more than the saving, and both are asserted:

- **A pane on screen is never freed**, whatever it is asked. The sweep
  checks `isVisible()` and `is self._pane` and skips it.
- **A freed page still opens.** The cache is an optimisation; it may
  cost a moment and must never cost a feature. `open_pane` already
  builds one when the cache has none and asks the URL callable afresh
  either way, so a freed page comes back exactly as it did the first
  time.

The ring has to be broken by hand. The page holds the pane
(`page().pane = self`, which is how the bridge finds its way home), the
pane holds the view, and the view holds the page. Left alone that cycle
outlives both ends and keeps the renderer with it — the same bug
wearing a different hat — so `release()` clears `page.pane` itself
before letting the view go.

`test_panecache.py` proves the sweep is load-bearing by stubbing it to
return nothing: 9 processes before and 9 after, memory flat at 458.6 →
458.4 MB. A test that stays green with the feature torn out is testing
its fixtures.

## 2026-10-29 — a tab that woke up and went on looking asleep

`sleep_tab`'s own docstring says a discarded page "wakes by itself when
the tab is looked at again". Nothing was listening for that. `_asleep`
was set when the tab was put to sleep and cleared only by putting it
back by hand, so after the first sleep it stayed True for ever — and
both the tab strip and the sidebar draw a dimming veil and a mark from
that flag. A tab that was awake, loaded and scrolled where you left it
went on being drawn as asleep.

The flag is a claim about the page, so the page is what makes it now:
`lifecycleStateChanged` sets it, anything that is not Active is asleep
and Active is awake, and the strip and the rail are both told.

Found by writing the test, not by reading the code — and the first
version of that test reported the wrong thing entirely.

**On measuring this at all.** The first scroll check said "back at the
top", confidently and wrongly. `tests/harness.py`'s `js()` takes an
*expression*; the code handed to it had a `return` in it; the
`SyntaxError` came back as `None`; and `None` reads exactly like a
scroll position of zero. `js()` answering `None` for both "the page
said null" and "that did not run" is a real sharp edge sitting under
all 92 suites here. Every check in `test_sleep.py` therefore asserts
its own fixture first: if the page did not scroll, nothing after it is
evidence.

**What the measurement actually found, once it was honest:** a
sleeping tab *does* keep its place. scrollY 4000 before, 4000 after,
`readyState` complete. browser-android had to add a saved scroll
position to get that back after their own sleep work; Qt's `Discarded`
lifecycle gives it here for nothing, so there is nothing to port.

**And the memory it keeps is not a leak.** The main process holds about
1.2 MB per tab that has been opened, and closing the tabs does not give
it back — which looks alarming and is not. Opening and closing twenty
tabs three times over costs **+16.8 MB, then +0.6, then +0.1**: the
first round's memory is kept and reused. That is an allocator holding
freed pages, not something to chase. The round-trip is the test that
tells the two apart, and it is worth running before anyone spends a day
on the first number.

**Three functions with no caller at all**, found by sweeping for the
mirror of `test_bridgecalls`: not a name that is called and does not
exist, but a thing that exists, is documented, and nothing calls.

- `https_fallback` — "The secure address did not answer. Ask once, and
  only then go to the insecure one — which is the whole difference
  between https-only and https-mostly." `httpsOnly` sets
  `_upgraded_from` on the view and **the only code that reads it is
  this dead function**. So that difference does not currently exist.
  Named here rather than wired up at the end of a long day: where the
  call belongs is a judgement about the failure path, and a
  security-adjacent change deserves its own look.
- `recover_crashed_tab` — a complete, correct, dead twin of
  `_render_gone`, which is the one actually connected to
  `renderProcessTerminated`. Crash recovery works. The hazard is that a
  future fix lands in the wrong one of the two, which is exactly how
  browser-android lost a memory cap: the policy object was correct, and
  nothing was calling it.
- `step_sleeping` — history stepping for a sleeping tab, with no road
  to it from anywhere.

The sweep itself is **not** shipped as a suite. It returns 26 with no
caller, of which a spot check of five found four real and one false
positive, and triaging the remaining twenty-one honestly is reading
work rather than something to assert blind.

## 2026-10-29 — what the browser actually costs, measured

Nobody had measured it. "Does not eat RAM" was a claim in the same
position "no telemetry" was in: possibly true, unverified either way,
and not something you can put in a README until somebody looks.

`tools/memprofile.py` takes the numbers. It reads **PSS**, not RSS, and
sums it over the whole process tree, because QtWebEngine is not one
process — there is the browser process, a GPU process, a zygote, a
utility process and roughly one renderer per tab. Our own RSS reports a
fraction of the truth and the sum of their RSS reports far more than
the truth, since those processes share a great deal of mapped library.
PSS divides each shared page by the number of processes sharing it,
which is the only number that adds up to something real.

Offscreen, against scratch data, against local pages, with a floor on
MemAvailable so a stage stops rather than pushing the machine into
swap: a measurement taken while swapping is not a measurement.

| | PSS | processes | over idle | per tab |
|---|---:|---:|---:|---:|
| just started | 318.2 MB | 4 | | |
| 1 tab | 318.6 MB | 4 | +0.4 MB | |
| 10 tabs | 399.0 MB | 13 | +80.8 MB | 8.1 MB |
| 25 tabs | 529.9 MB | 28 | +211.7 MB | 8.5 MB |
| 50 tabs | 738.0 MB | 53 | +419.8 MB | 8.4 MB |

**The per-tab cost is flat and small** — 8.4 MB from ten tabs to fifty,
no knee in the curve. These are small local pages, so that figure is a
floor rather than what a heavy site costs; what it does say is that
nothing in the tab machinery grows worse with the number of tabs.

**The baseline is where the money is**, and it divides like this:

| | PSS | this step costs |
|---|---:|---:|
| bare python | 4.9 MB | |
| + `PyQt6.QtCore` | 12.3 MB | 7.4 MB |
| + `PyQt6.QtWidgets` | 22.5 MB | 10.2 MB |
| + `PyQt6.QtWebEngineWidgets` | 50.8 MB | 28.3 MB |
| + `browser.py` | 66.7 MB | **15.9 MB** |

So Qt is 46 MB of the 67 and this file is 15.9 MB of it. And of that
15.9, the module-level *data* is **1.22 MB** — `UI_STRINGS` 0.87 MB,
all 116 palettes together 0.28 MB, the rest noise. The remainder is
code objects for a 67,000-line module.

That is worth writing down because it kills an obvious optimisation
before anyone spends a day on it: **loading the themes or the strings
lazily would save under one megabyte of a 318 MB baseline.** The
catalogue of 116 palettes is not the problem and never was.

**The lever that does exist is a default.** Putting tabs to sleep
already works, and works properly — the renderers really are released,
not merely paused:

| | PSS | processes |
|---|---:|---:|
| 25 tabs, all awake | 533.2 MB | 29 |
| 25 tabs, the others asleep | 335.3 MB | 4 |
| | **−198.0 MB (−37%)** | **−25** |

`auto_sleep` is `sleepAfter` minutes and `sleepAfter` defaults to 0,
which means never. So the largest single saving in the browser is a
feature that works and is switched off.

It is left switched off in this commit, deliberately. Waking a slept
tab reloads it, and a reload throws away whatever was typed into a form
and not submitted. Turning it on by default trades 198 MB against the
possibility of losing somebody's half-written message, and that trade
should be made with the reload hazard fixed first — a tab with unsaved
input in it should not be a tab that sleeps. The number is recorded
here so the decision is made against a measurement rather than a guess.

## 2026-10-29 — a button that did nothing, and two suites that would have said so

**The Subtitles button was dead.** `player.html` has asked for
`bridge.playerSubtitles` since it was written; `browser.py` never had
it. The call is guarded, so nothing threw — clicking **Subtitles…**
simply did nothing. No error, no message, no console line anyone would
see.

A guarded call to a method that is not there is usually the right way
to ask for something optional. It stops being right the moment a page
hangs a *button* on it, because then the browser is advertising a
feature it cannot do, and a control that does nothing is worse than a
feature that is absent: absent reads as a browser that is simple, dead
reads as a browser that is broken.

Everything behind it already existed. `load_subtitles` has picked a
file, turned an `.srt` into WebVTT and handed it over as a `data:` URL
for as long as there has been a captions menu. Only the door from the
page was missing. So those three steps come out into
`subtitle_data_url`, which has no opinion about where the answer goes,
and both callers use it: `load_subtitles` puts it on the video in the
tab you are looking at, `Bridge.playerSubtitles` hands it to the player
page for its own `<track>`. Thirteen lines of new code, and the button
works.

`playerQueue` is the same family and was guarded on 2026-10-29
(`51ecdbe`); it stays a known gap, because the playlist genuinely does
not arrive that way any more — `open_player` injects
`window.__playerLoad(files)`.

**Two guard suites, written in the Windows edition, taken upstream.**
Both catch a class of bug that lives in shared code, so they are worth
more here than in the edition that happened to trip over them.

`test_bridgecalls.py` reads `class Bridge` out of this file's AST — not
a grep, because `def siteIcons` also matches a method of some other
class and a name in a comment matches nothing at all — and checks all
94 `bridge.X(` calls across the nine pages. Unguarded and missing
fails. Guarded and missing is tolerated *and pinned by name with its
reason*, so an existing gap can stay while a new one is a failure
rather than quietly joining the list. The pin is checked in both
directions: an entry that is no longer missing reports itself stale,
which is how `playerSubtitles` left the list rather than sitting in it
for ever.

`test_themetokens.py` checks every literal token this file hands
`theme_color`. That function is forgiving by design — an unknown token
comes back `#000000` rather than raising, which is right for a theme
file somebody wrote by hand and wrong for a token misspelled here,
because the result is a colour instead of an error. It cost a real
defect: `theme_color("base")`, and there is no `base`, so a sleeping
tab was veiled in pure black on all 30 light themes. Found here while
mirroring the strip into a vertical rail and independently in the
Windows edition the same day.

It needed one change on the way in, and it is the same lesson its
sibling already teaches. It collected tokens with a regex over the
source text, and the comment explaining the `base` fix *contains* the
call it replaced — so the suite failed on the line documenting the
repair. It reads the AST now: a parsed tree holds calls and not
comments. The trap is kept as a check, so the fixture comment staying
put is itself asserted.

Together with `test_histrender.py` the pair closes both halves of one
question. A page reaches for two kinds of thing — an element in its own
markup and a method on the Bridge — and until now only the first was
checked. Three bugs of this family have shipped: the
`getElementById("v_searches")` orphan that drew an empty history page,
`playerQueue` throwing on every player open, and Subtitles doing
nothing at all.

**And six suites nobody was running.** `test_histrender`,
`test_histicon`, `test_sidebar`, `test_daystep`, and the two above were
all absent from `tools/runall.sh`. A suite that is not in the runner is
a suite that rots quietly, which is a worse place to be than not having
written it. The two static guards go *first*: neither opens a window,
both finish in seconds, and both ask a question about the whole tree
rather than about one feature — worth knowing before the hour of
browser boots, not after it.

## 2026-10-29 — the tabs down the side, and a setting nobody could reach

`tabStrip` has had four values since the relocatable-strip work: `top`,
`bottom`, `left`, `right`. `left` and `right` set Qt's own
`TabPosition.West` and `East` — the tab bar rotated onto its side. Two
things were wrong with that, and neither of them was the idea.

**It was unreachable.** `tabStrip` is not in `getSettings()`, not in
`settings.html`, has no action, no key and no menu entry. The only way
to set it was to save a *mode* with it already in the config. A setting
only its author can find is a setting the browser does not have.

**And sideways was not the feature.** `GroupTabBar` paints a
*horizontal* strip: group pills measured off `self.width()`, the group
underline at `rect.bottom() - 2`, the unread badge at
`rect.right() - 22`, the `+` placed from `tabRect(last).right()`.
Rotated, all of that lands somewhere else. What a vertical strip is
actually *for* — thirty tabs along the top are thirty slivers of a
favicon; the same thirty down the side are thirty titles you can read —
needs rows, not a turned bar.

So `left` and `right` keep meaning exactly what they said and get a
real implementation. `TabRail` draws the tabs as a list: the title
elided to the width, the group as a coloured pill that folds, the
site's tint, the loading line, the unread count, the asleep veil, the
cross on the row under the pointer. `TabSidebar` holds it with a
new-tab button, the count and a fold control, in a splitter of its own
so the width is a handle rather than a number.

Three things it deliberately does **not** do.

It does not keep a model of the tabs. The rail asks the `QTabWidget`
for everything, every time it paints — `tabIcon`, `tabText`,
`isTabVisible`, `currentIndex` — so private tabs, flat favicons, the
mute mark and a pinned tab's blank label are all already right, and the
rail cannot be one tab behind the strip. Row visibility is read off
`isTabVisible` rather than worked out again from the session and the
folded groups: `setTabVisible` is called in exactly two places, both of
which already answer "does this belong on screen", and asking the same
question a second way is how two pictures of one thing drift apart.

It does not reorder tabs itself. A drag calls `moveTab`, which emits
`tabMoved`, which is what `_tab_moved` listens to for "the dragged tab
joins the group it was dropped into"; the release calls
`_finalize_drag`. So a drag in the rail joins and leaves groups by the
strip's own rules, not by a second set written beside them.

It does not hang off `tabLayoutChange`. That is where `GroupTabBar`
keeps its own bookkeeping, and it stops firing the moment the bar is
hidden — Qt defers a hidden bar's layout. The rail hangs off
`tabInserted`, `tabRemoved`, `tabMoved`, `currentChanged` and the two
visibility calls instead, which is every way the row *list* can change.
A title, an icon, a badge or a loading line changes in a hundred places
across this file and none of them emit anything, so there is also a
fingerprint: one cheap tuple of everything the rail draws, compared on
a half-second tick, redrawing only when something in it moved, and
running only while the sidebar is on screen.

One width, not two: the rail uses `tabStripWidth` and its existing
80–420 clamp. Folded it is 46 pixels — an icon and its breathing room.
The Qt position is still set to `West`/`East` underneath, so a mode or
a hand-edited config that asks for it gets what it asked for; the
rotated bar is simply hidden behind the rail.

Reachable, at last: a four-card picker in Settings → Tabs (*Along the
top*, *Down the left*, *Down the right*, *Below the page*), `F9` to
move between the top and the side, `Shift+F9` to fold. Both keys are in
`actions_list`, which is the one table the keys, the command palette,
the cheat sheet and Settings all read, so they arrive in all four at
once and can be reassigned like any other.

Two smaller things came out of writing the rail, both in the strip it
mirrors. A tab with no favicon was a blank row — a site that has not
sent one yet, a local file, a new tab — which in the folded rail meant
nothing at all to aim at, so it draws the first letter of the title in
a chip instead. And `GroupTabBar` dimmed a sleeping tab with
`theme_color("base")`: there is no `base` in `THEME_SOURCE`, so that
call found no palette entry and fell back to `#000000` on every one of
the 114 themes. On a light one it veiled a sleeping tab in black. It is
`bg` now, which is the token that exists.

`test_sidebar.py` is 70 checks, and most of them are the same shape:
ask the rail what it is showing, ask the `QTabWidget` what is open, fail
if they differ. Closing a tab, folding a group, switching virtual
browser, a title changed behind the rail's back with no signal fired —
each one ends in `rail == strip`. Three of them are about the other
direction: fullscreen, an app window and auto-hidden chrome all take
the rail away with everything else, and coming back out must give back
*one* strip. `set_fullscreen` and `show_chrome` used to end with a bare
`tabBar().setVisible(True)`, which with the rail on would have put the
horizontal strip back as well; both go through
`_apply_strip_visibility` now, which is the one place that knows which
of the two this window has.

## 2026-10-22 — a suite that passes every check and then dumps core

`test_page.py` segfaulted after printing its tally four times out of
eight on a quiet machine — a coin flip, which is the worst kind of
failing test: it is read as a real failure on the runs it loses and as
a working suite on the runs it wins. Nothing in the browser is wrong.
The test left the passwords pane open and ended with
`sys.exit(app.exec())`, so a live QtWebEngine page was still there when
the interpreter tore the engine down underneath it.

A test knows its verdict the moment the last check is printed, and
everything after that is housekeeping nobody is checking. So the three
tests that still ended that way — `test_page.py`, `test_op_page.py`,
`test_trust.py` — take `app.exec()`'s code, flush, and `os._exit` with
it, the way eleven other suites already did. Eight runs of
`test_page.py` before: four segfaults. Eight after: none, with all 27
checks still printed and still passing.

The exit goes at the *bottom*, not in the early-return branch. An
`os._exit` that only covers the path where checks failed leaves the
ordinary finish still going through interpreter teardown — which is the
run that was dumping core. `code = app.exec()` then flush then
`os._exit(code)` routes every ending through it and hands `app.exit()`'s
own code straight back, so no verdict changes.

## 2026-10-22 — a toast after the window has gone is not a crash

Found twice today in the same hour: a suite printed every check as
passed and then dumped core. The line in the corner is the last thing a
late answer does — a download that lands after the window closed, a
reader that falls over while the browser is quitting, a thread coming
back on the way out — and by then the window can be gone. Giving a new
child widget a deleted C++ parent raises `RuntimeError`, and an
exception out of a Qt slot is not a line in a log: it is `abort()`.

Nothing a toast has to say is worth that. A window that has gone simply
has nobody to show the line to, and `flash()` answers False.
`test_lifecycle.py` deletes a window outright (`sip.delete`) and asks
for a toast afterwards: it raised before, it answers False now.

## 2026-10-22 — a button to where the graphics choice actually lives

The cards are listed on Windows and the page says the choice belongs to
Windows' own Graphics settings. Saying where something is and taking
somebody there are two different things, so there is a button now:
`ms-settings:display-graphics`, which is the shell's own address for
that page — the same thing as pressing it in the Start menu. It is
shown only where it leads somewhere, and the slot behind it does
nothing at all on another platform rather than handing an unknown
address to a desktop that has never heard of it.

Also: **`test_setpage.py` stopped crashing after it passed.** It left
the Settings pane open through interpreter teardown, which takes the
engine down with it now and then — so a suite that printed "all good"
exited 139 and read as a failure. It closes the pane and leaves on
`os._exit`, the same way `test_theme.py` already did. Three runs in a
row, clean.

## 2026-10-22 — reading a page aloud works on Windows

The reader went through `spd-say`, a speech-dispatcher client, which is
what a Linux desktop has and Windows has not — so **"No speech program
installed"** was the answer there, on a machine whose own .NET has had a
speech synthesiser in it for twenty years.

PowerShell drives that one now. Three things worth knowing about how:

- **The text goes in through stdin, base64-encoded**, not inside the
  command. An umlaut in a German article is exactly what breaks a
  one-line `-Command`, between the console code page and two layers of
  quoting, and the language is stripped to letters before it is pasted
  into the script at all.
- **It is a `Popen`, not a `QProcess`**, because an embedder cannot ask
  QProcess for `CREATE_NO_WINDOW` — and `powershell` is a console
  program, so every paragraph read aloud would flash a black window
  over the page. `kill()` is the same call either way, which is all
  stop_aloud needs.
- **A voice for the language is asked for and a miss is allowed**: no
  German voice installed means the default voice reads it, which is
  better than nothing being read.

Stopping it kills the synthesiser and no longer asks a speech daemon
that is not there to clear a queue it does not have.
`test_winbranch.py` is at **90 checks**, including the umlaut going in
and coming back out as itself, and `test_games.py` no longer reaches for
`mpris.py` at the end of a run in an edition that does not ship it.

## 2026-10-22 — what the tabs are costing, on Windows too

`process_cost` and `renderer_cpu` read `/proc`, and said so in their own
docstrings: "Linux only, and deliberately so". The consequence over
there was a **"What this is costing" page with nothing in it** — every
tab reporting no memory and no processor time, which reads as a broken
page rather than as a platform the code never asked about.

Windows has the same two numbers in two calls: the working set out of
`GetProcessMemoryInfo`, kernel and user time out of `GetProcessTimes`,
opened with `QUERY_LIMITED_INFORMATION | VM_READ` and nothing more —
every pid asked about is a renderer of ours. The arithmetic is kept
apart from the call, so the suite can hand it numbers without a Windows
to get them from: `test_winbranch.py` is at **76 checks**, including
that a process that cannot be asked is an empty answer rather than a
crash, and that a renderer which has gone is 0.0 seconds.

**Memory pressure stays empty there on purpose.** Windows has no
counter for "was anything stalled waiting for memory"; the one it does
have is how full memory is, which is a different question with a
different answer. The page already handles nothing. A made-up number
would be worse.

## 2026-10-22 — three features that were dead on Windows

Part of the port, and all three in this file rather than the other
edition, because they are the same feature with a different call
underneath — and because a branch that lives only over there is a
branch nobody here finds out about when it rots.

- **An address another program owns.** The browser looks for the
  program by name: thunderbird, discord, steam, qbittorrent. None of
  those is on the PATH under that name on Windows, where who owns a
  `discord:` or a `magnet:` address is kept by the shell — so the
  browser said "nothing on this machine can open a discord: address"
  on a machine with Discord installed and working. It asks the shell
  there now, once per scheme and site and then remembered, exactly
  like the other half.
- **Keeping the screen awake while a video plays.** That went through
  `systemd-inhibit`, which Windows does not have, so the feature was
  simply off: the tool was never found and the answer was always no.
  Windows has one call for it — a standing request for the screen and
  the machine, made on the thread the window lives on and dropped the
  moment the video stops.
- **The graphics cards.** There is no sysfs there, so the list was
  empty and the page had nothing to show. It asks Windows for its
  adapters now, by name and device id. **What it does not do is
  choose:** Windows keeps "which card does this program use" in its
  own Graphics settings, per executable — and the executable here is
  `python.exe`, shared with every other Python program on the machine.
  Writing that on his behalf is not the browser's business, so the
  page lists the cards and says where the choice lives. No window asks
  anything there.

Checked the only way Linux allows: `test_winbranch.py` is at **62
checks** (the screen request down to the flag bits, with a counter
where kernel32 would be; the shell hand-off with `os.startfile`
replaced, including the no-handler answer), and `test_gpu.py` at
**71**, reading a real PowerShell answer out of a string and proving
that a choice sets nothing in the environment there and that an
environment handed to `gpu_apply` comes back untouched.

## 2026-10-22 — the Windows branches of this file, checked at last

The Windows edition is generated from this one, so the branches only
Windows takes live here — and ran nowhere. Nobody on this machine
found out when one stopped making sense, and one had: **`_write_atomic`
has been asking `_restrict_to_owner` to lock a swapped vault down since
the bug sweep came back from Windows, and that name was never in this
file at all.** The call sat inside `if sys.platform == "win32":`, so
Linux never took it and nothing failed; the other edition happened to
carry its own copy, and nothing checked that it still did.

Four of those branches now live here, where the suite can reach them:

- **`_restrict_to_owner`**, the icacls call that makes a password file
  owner-only where there is no `chmod` to do it, and the branch in
  `_write_private` that uses it. Best effort by design: no icacls, or a
  FAT32 drive with no ACLs, must never be a crash while saving a
  password.
- **The folder everything of his lives in.** `BROWSER_HOME` falls back
  to `%LOCALAPPDATA%\browser` on Windows, to the home folder if even
  that is unset, and to `~/.local/share/browser` here — one statement,
  so the suite can run that very code with a `sys` and an `os` of its
  own. The same file's own Windows branches already assumed such a
  folder existed.
- **Glass does not ask Windows for an alpha window.** DWM does not blur
  what is behind one, so the frost is a hole straight through to the
  desktop; the look sits on the theme's solid base there, which is what
  `look_style` already did on that half of the decision.
- **The taskbar identity and the `.ico`**, which is what keeps the
  window from being grouped under python.exe with python's icon.

`test_winbranch.py`: **40 checks**, and the only way Linux allows — the
home-folder statements run with a fake `sys` and `os`, the ACL helper is
called for real with what it shells out to gone, `_write_private` is
driven down both sides of its branch, and the two things `main()` only
does there are read out of its source, because `main()` cannot be run
twice in one process. It fails on the shipped file, at the missing name.

## 2026-10-22 — the crash log nobody could find was never written

Found while porting this edition to Windows, in code that came the
other way: the hook that catches an exception nothing else caught
writes its traceback to `crash.log` **beside the config** — and named
`DATA_DIR` for that folder, which is a name only the Windows edition
defines. Here the lookup raised `NameError`, the very `except
Exception:` that stops one crash from becoming two swallowed it, and
nothing was written. Every crash since that code arrived said its
piece on stderr and nowhere else — and under `pythonw`, or started
from the desktop, there is no stderr to read.

It writes to `BROWSER_HOME` now, which is where the config actually
lives and moves with it. `test_lifecycle.py` grew a section that
raises a real exception through the hook and reads the file back: the
traceback, the line that raised, the timestamp, stderr still getting
its copy, and the half-megabyte cap starting a fresh file instead of
appending forever.

## 2026-10-22 (night) — the graphics-card chooser is switched back off

It went out, and within the hour his YouTube live streams were black
and flickering while ordinary videos played. Two real bugs came out of
that (the decoder not following the card; "let the system decide"
clearing a decoder that was not its to clear), and the black stayed.

This server cannot reproduce it: it renders in software — its
`/dev/dri/renderD128` is ACL'd to the login greeter, not to this user —
and under software rendering the variables the chooser sets change
nothing at all. Measured, with a local clip rather than a site that has
policies: **121 frames in four seconds clean, 119 with the mismatched
decoder, 121 pointed at a card that is not there**, no dropped frames
and no error in any of the three. Whatever goes black on his machine
goes black in a compositing path this box does not have.

So the chooser stops applying anything until there is something to test
it with. On this update a card already chosen is kept under
`gpuCardWas`, `gpuCard` goes back to "auto", the window stops asking,
and the browser starts with exactly the environment it had before any
of this existed. Settings → What this is costing turns it back on.

## 2026-10-22 (night) — the decoder goes with the card

Second correction, found while telling him to use it: **"let the system
decide" was taking hardware decoding away.** It cleared
`LIBVA_DRIVER_NAME` along with the variables the chooser had set — but
that one is not the chooser's to clear: the browser's own start-up line
sets it when an NVIDIA driver is installed, and wiping it leaves a
machine that had hardware decoding without it. Automatic now clears
only the five it set itself, and only a chosen card replaces the
decoder.

Reported straight after the chooser landed: YouTube **live** streams
come out black while ordinary videos play. The browser's own start-up
code sets `LIBVA_DRIVER_NAME=nvidia` whenever an NVIDIA driver is
installed — right while NVIDIA is also drawing, and wrong the moment
another card is chosen: the frames are then decoded on one card and
composited on another, which is a black rectangle with the sound still
playing, and it shows on a hardware-decoded live stream long before it
shows on a short clip.

The chosen card now carries its decoder with it (`nvidia`, `iHD`,
`radeonsi`), and "let the system decide" puts that back in the
machine's hands as well.

## 2026-10-22 (night) — which graphics card draws the pages

A machine with two cards hands the browser whichever one the system
feels like, and on his (an RTX 5080 beside the processor's own Intel
graphics) the quiet one is the laggy one.

**A window before the browser starts.** It lists every card this
machine has — read out of `/sys/class/drm`, with the names from
`lspci` where it is installed and the PCI ids where it is not — marks
the one the system boots on, and offers "let the system decide" beside
them. Picking one starts the browser again with the environment that
choice needs, because which card the engine uses is decided when its
GPU process starts, long before any window of ours exists: pretending
a change took effect later would be a lie.

- NVIDIA gets the PRIME offload trio (`__NV_PRIME_RENDER_OFFLOAD`,
  `__GLX_VENDOR_LIBRARY_NAME`, `__VK_LAYER_NV_optimus`) and its slot in
  `DRI_PRIME`; Mesa cards get `DRI_PRIME` and `MESA_VK_DEVICE_SELECT`;
  "let the system decide" takes all of them off again rather than
  leaving the last answer behind.
- The window is plain Qt widgets on purpose — no engine behind it, or
  the GPU process would already have started before the question was
  answered — and it wears the browser's own colours.
- **It is the browser that asks, not every launch.** A link handed over
  from Discord to a browser that is already running must not put a
  window in anyone's way, so the question waits until this process has
  claimed the single-instance socket, and gives that socket up before
  restarting itself. A card already chosen is applied at import, before
  Qt, asking nothing.
- One card is not a question: a machine with a single GPU is never
  asked.
- Settings → What this is costing has the card picker and an "ask at
  every start" switch, both of which say they take effect at the next
  start.

New `test_gpu.py`, 44 checks, against a `/sys/class/drm` of its own so
two cards can be measured on a machine that has one. **What this box
cannot prove: that the 5080 really takes the work.** It has one Intel
card, so the reading, the listing, the environment, the window and the
paths that do not ask are measured here; that the choice moves the
rendering is for his machine to show.

## 2026-10-22 (evening) — Settings: the rail back, with ten shelves on it

He did not like what the page became. The tiles, the chip strip across
the top, the twelve merged sections and the search box that took the
keyboard are all out, and the page is the one he had before them: the
rail down the side with all 25 sections under their own names.

What the rail gained instead is **ten shelves rather than four**.
"General" with seventeen sections under it said nothing; now the rail
reads **Finding things** (search, the address bar, getting around),
**Tabs and windows**, **Looks** (appearance, toolbar, theme, look),
**Reading and media**, **Notes, capture and downloads**, **Games and
streaming**, **Keys and the mouse**, **Privacy**, **Advanced** and
**The browser**. Both names of each are in English and German, and
test_setpage.py checks that the rail has more than the four it had,
that each shelf is named in both languages, and that none of them is
empty.

Everything else from earlier today stays: no section listed twice, the
switches that shared an id work, the see-through cards, and "carry on"
and the search history gone.

## 2026-10-22 — Settings: the whole page, nothing listed twice, see-through

**Twenty-four sections became twelve.** The navigation was never really
the problem: the count was. "Browsing", "Tabs", "Getting around",
"Reading a page", "Appearance", "Theme", "Look" and "Toolbar" were not
obviously different places to someone looking for one switch. They are
**Search and the address bar**, **Tabs and windows**, **Looks**,
**Reading and media**, **Keys and the mouse**, **Notes, capture and
games**, **Downloads**, **Privacy**, **Passwords**, **What this is
costing**, **For developers** and **The browser itself**. Nothing was
dropped; the cards moved. The count on each tile is the settings in it,
not the settings plus every choice in a picker.

**The search box has the keyboard from the first frame**, because typing
the name of a setting is the fastest way to it, and it is bigger now.

**A new way around it.** The sidebar is gone. Settings opens on a page
of tiles -- one per section, each with the line that says what is in it
and how many settings that is, under the four group headings -- and the
strip along the top carries the sections of the group you are in — its
neighbours, not a wall of all of them — and is out of the way
altogether while the tiles are up. A tile or a chip opens a section;
"All settings", the name in the corner and Escape come back to the
tiles.

**It uses the window now.** Settings was one 880px column down the middle
of a window twice that wide: two thirds of the page was empty, and a
section like Browsing was a mile of scrolling through a one-card-wide
stack. The cards of a section now flow into as many columns as the
window has room for — one on a phone, two on a laptop, three or four on
a big monitor — each card keeping a readable width, so a switch still
sits beside its own label. A shelf of pickers (the themes, the search
engines, anything with four choices or more) spans the lot. The rail is
narrower, the title block is one line instead of three, the rows are
tighter, and on a phone the rail becomes a strip across the top so the
settings get the whole width.

He opened Settings and found two sections called "The address bar", one
under the other. Pulling on that thread found the rest:

- **The duplicated section is gone.** It was a whole copy — markup,
  the JavaScript that fills it and the JavaScript that binds it — which
  is where **66 duplicated element ids** in one page came from. Zero now,
  and `test_setpage.py` keeps it that way.
- **Two switches that shared an id, so one of them did nothing.**
  "Pause animations in tabs nobody is looking at" and "Pause a video
  when its tab is hidden" were both `id="pausehidden"`; the first one
  the page found got the binding and the second was a dead control.
- **A switch that was quietly eating a list.** The never-sleep site
  list and the "keep the screen awake while a video plays" switch were
  both written to the config key `keepAwake` — a list and a boolean in
  one key, in the page *and* in the browser. The switch is `screenAwake`
  now, the list keeps `keepAwake`, and a config written by the old
  version hands the boolean over on the way in.
- **Eighteen headings were never translated**, because the map that
  translates them had never been told about them: in German the rail
  came out half in English. All eighteen are in the map.
- **"Browsing" was a dumping ground** — 23 cards and 128 rows, with
  cards named after other sections — while "Downloads" held two rows.
  The cards now sit where their names say: new **Tabs**, **Video and
  sound** and **Notes and tools** sections, keyboard shortcuts with the
  keys, the screenshot card with recording, both privacy cards (named
  apart: "Trackers and the home network", "Connections") under Privacy,
  and the two download sections merged into one.
- **The tab-click settings were offered twice** — a dropdown under Keys
  and the mouse and a card picker under Browsing, both writing the same
  setting. One place now, with the other tab settings.
- **You can see the window through it.** The rail, the search strip and
  every card are the palette's own colours at an alpha over a blur, and
  under the glass look the page itself goes see-through: one of the
  browser's own pages now asks the engine to paint no base colour
  behind it, so the translucent window reaches the desktop. Every
  colour is still a palette literal, so all 114 themes repaint exactly
  as before — `test_contrast.py` measures them.
- **Removed, by request: "carry on where you left off."** The row on
  the start page, the switch that offered it, the code that worked it
  out and its strings are all out, rather than switched off.
- **Removed, by request: the search history.** "If I click [the bar] I
  don't want to see what I have searched — I know what I search." So:
  the last-searches list an empty address bar offered, the searches
  page behind `searches.html`, the "Searches" view on the history page,
  the log that fed them, both switches in Settings and every string
  they used are out. A config that still holds `searchLog` /
  `recentSearches` has them dropped the first time this version reads
  it — the list is not kept, not merely hidden. An empty bar still
  offers a link sitting on the clipboard.
- **The tab-strip clicks existed twice, and Settings wrote to the dead
  one.** `mouse.tabDouble`, `mouse.tabMiddle` and `mouse.barDouble`
  were read by two methods nothing ever called; the strip's own event
  filter has always read `tabDoubleClick`, `tabMiddleClick` and
  `stripDoubleClick`. So whatever he picked in those three dropdowns
  never happened. The dead half is gone, and what he had picked is
  handed to the settings that work.

## 2026-10-18 — catching up to live, and six tests that were owed

- **Catching up to a live stream** instead of jumping to its edge: a
  stream he is behind on plays at 1.1x until he is level, then goes
  back to normal. Driven by the page's own `timeupdate`, so there is no
  timer of the browser's in front of a stream. (The jump to the edge
  was already there; this was the other half of that feature, and it
  had been missed.)
- Six features that were built but had no test naming them now have
  one: mute every tab, the wheel over a video, finding the tab that is
  making a noise, no autoplay-next, "show in folder" when a download
  finishes, and a capture a few seconds from now.
- Fixed: the QR dialog's copy button read "barCopyAddress" — a string
  key used in the code and never defined, so it printed its own name.
  Both of the two such keys are defined now, in both languages, and
  the whole table was checked: 3124 keys, nothing used that is not
  there, nothing in one language missing from the other.

## 2026-10-18 — the ones that were written off too early

Seven features in this browser's backlog were skipped earlier in this job
because a Python object handed to the engine was measured taking the
process down at exit. Those measurements were re-run, one at a time, with
and without: **none of the three mechanisms crashes**, and all three are
really consulted. So the features they blocked are built, and the one
real condition the old measurement had half-found is handled.

- **An ad and tracker blocker** (new `adblock.py`): EasyList-format
  lists, read from a folder of his own. `||host^`, `$third-party`,
  `$domain=`, type options, `@@` exceptions, `##` hiding and `#@#`
  unhiding; rules are indexed by host, so a request asks for its own
  host and its parents rather than walking a hundred thousand rules.
  Per-site off switch. **What these lists ask for that this does not do
  — regular-expression rules, `$redirect`, `$csp`, extended selectors —
  is counted and shown**, because a blocker that silently ignores a
  third of a list is worse than one that says so. Fetching lists is
  opt-in, on request, and shows up in the browser's own connection log.
- **Cookies from other sites can be refused**, with per-site exceptions
  for the sign-ins that go through somewhere else. One thing measured
  the hard way: `setCookieFilter(None)` does *not* take a filter off —
  the engine calls the None back and the process dies — so "off" is a
  pass-through function.
- **Mouse gestures, the rocker and buttons 4 to 9.** Right-drag:
  left is back, right forward, up reload, down a new tab, down-right
  closes one, up-down brings one back, all of it re-mappable. Right
  held + left click is back, left held + right click is forward, right
  held + the wheel walks the tabs. The trail is drawn in the page,
  because a widget over the view would take the mouse. The one real
  condition: an event filter left on the engine's widget **does**
  segfault at interpreter exit, so it is taken off in
  `_release_engine_hooks`, which atexit calls however the process ends.
- **Alt+click on a link saves it** — which needed none of that: the
  modifier is still held when the navigation arrives, so the navigation
  request is the honest place to ask. The old skip measured the wrong
  mechanism.
- **A key in the address bar** on a site he has a login for: fill it,
  copy the password (the clipboard is cleared a minute later) or open
  the entry. The old note said there was nowhere in this chrome for it;
  there is — it rides inside the bar exactly as the star and the copy,
  clear and QR buttons do.
- Fixed: a group's header in front made every keyboard shortcut raise
  `AttributeError` in `key_allowed_here` — a header is a tab with no
  `url()` — and an exception inside a Qt slot ends the process.
  `test_navguard.py` had been aborting on it.
- Fixed: the most-recently-used tab order kept Python wrappers round
  closed tabs and asked the strip about them, which raises — and an
  exception inside a Qt slot ends the process. `test_tabwork2.py` had
  been aborting on it. Dead rows are dropped now.

One more line was listed as something to build and skipped as "the
engine already does it" — **the scroll kept across a reload**. It is
marked done now, with a check that measures it instead of assuming it:
1500 px kept, even on a page whose own `onload` scrolls back to the top.

The blocker also had to be made fast enough to stand in front of every
request a page makes. Walking every rule costs **17 ms per request** on
a 50,000-rule pair of lists; rules are indexed by the longest word they
must contain and an address is looked up by the words in it, which
brings that to **0.014 ms** with the same answers.

Twelve features are still skipped, each with the measurement that says
why: picture-in-picture is switched off in this engine build (re-measured
today), a user agent belongs to a cookie jar rather than a tab, Argos
Translate and LanguageTool would be new dependencies, the engine offers
no codec preference and no byte ranges on its own downloads, there is no
`clearHttpAuthenticationCache` on this build, the screen-share picker
never sees tabs, and the desktop portal has no GlobalShortcuts here.

## 2026-10-18 — the last of the list

- **What the browser itself sends**, written down: suggestions as he
  types, the update check, a favicon, a list refresh. One manager
  handles every connection the browser makes for itself and a page's
  own traffic never goes through it, so this is a complete answer to a
  question no browser answers. A switch, and the reason each
  connection was made.
- **Which userscripts ran on this page**, and what each one is really
  allowed to do — read out of its own header and matched with the same
  pattern function that decides whether it runs, so the audit cannot
  disagree with the browser.
- **A window through Tor**, if Tor is listening: its own process, its
  own data, its own door, everything in it through the SOCKS port.
  Honestly a window and not a tab, because Chromium reads its proxy
  from the flags it was launched with.
- **A page that takes the whole screen** can be asked about per site.
  The engine's request cannot wait for an answer, so the screen is
  given and a bar offers to take it back and remember that for the
  site; a site he said never to is refused outright. **The pointer**
  is a permission too now. And the permission card speaks German at
  last.
- **A copy of the page kept beside the bookmark** (MHTML), so a site
  that goes away can still be read.
- **How he got to a page**: every visit writes down the page the tab
  was on when it started, which gives both the chain that led here and
  **history as a tree** of what opened what.
- **A day of history in pictures**, off by default: a small local PNG
  per address, never for a private tab.
- **History out of Chrome or Firefox**, read with sqlite3 from a copy
  of the file, Chrome's 1601 epoch and all.
- **A bookmark whose page has moved** offers to update itself —
  measured from what the engine actually reports, which is not a
  status code: the tab was opened from that bookmark, he has not
  navigated it himself since, and it settled somewhere else.
- **The archive's copy** of a dead page, when he asks for it: the one
  thing here that sends an address off this machine, and it shows up
  in the browser's own connection log like everything else.
- **Bookmark reminders**, **Favourites docked beside the page**, and
  **the sites' own icons kept here** — written when he visits a site,
  never fetched for a list.
- **A history only his key opens**, under a key derived from the
  vault's rather than the vault's own. The file says what it is in its
  first bytes; with the vault locked it reads as empty and is never
  written over.
- **What the printer is doing**: state, file, per cent, time left,
  nozzle and bed, from Moonraker on his own network.
- **Both dictionaries at once**, where they are installed, and
  **the selection typed straight into the side panel**.
- **The recommendations he did not ask for**, hidden: the YouTube home
  grid, the Shorts shelves, Twitch's recommended channels — as a
  marked line in that site's own stylesheet, so switching it off takes
  out exactly that.
- **mailto: in his webmail** instead of a desktop mail program.
- **A price in a sentence, in euros** — selected, converted, shown
  where he selected it — and the units and time zones with it.
- **A piece of a page pinned on top** in a small always-on-top window.
- **Modes**: a whole setup in one click, and only the settings a mode
  is about.
- **From a terminal**: `browser --later <url>`, `--note "..."`,
  `--todo "..."` — handed to the running browser, answered, no window
  in his face.
- **This tab on his phone** over KDE Connect, **the words out of a
  picture** with tesseract, **a video's transcript as a note**, **a
  calendar file from a selected date**, **today's agenda** from a
  local .ics on the start page, and **a daily log** of what the day
  came to.
- **Captions for a video that has none**: ffmpeg pulls the sound out
  and the transcriber he named writes the WebVTT, which goes on the
  video as a real subtitle track. A player fed through Media Source
  has a blob: address nothing outside the page can open, and it says
  so.
- Fixed, and this one mattered: **`not reply.error()` is always false
  on PyQt6.** A Qt enum member is truthy whatever its value, `NoError`
  included — so every answer tested that way was thrown away. The
  http-to-https bookmark upgrade had been quietly upgrading nothing.
  All three places compare against `NoError` by name now.
- `BROWSER_HOME` moves everything of his at once, which is what a
  second browser on its own data needs.

## 2026-10-18 — two pages at once, and reading them

- **Two tabs side by side** in one window, with the divider he already
  has: the other tab's view is taken out of the strip and put in the
  other half of the splitter, and goes back where it was when the
  split closes. **Scrolled together** if he wants — read one half,
  write the other, four times a second, because there is no "the page
  scrolled" signal an embedder can hear.
- **The tab strip somewhere else**: down the left or the right (with a
  width he drags) or below the page. Qt's own tab positions, so it is
  the real strip with its own drag-and-drop in another place — and
  **more than one row** instead of scrolling, up to four.
- **The tabs of one site folded into one**, which is the group
  machinery doing what it is for: they go into a group named after the
  site and the group is collapsed.
- **Workspaces**: named sets of tabs in one window. The set he is
  leaving is saved before the new one opens, so switching back and
  forth keeps both sides as he left them.
- **A link from another program** can land in the virtual browser that
  site belongs to — his rules first, then the question if he asked for
  it — and **each virtual browser's window comes back** where it was,
  the size it was, with its own tabs.
- **A page in a language he does not read** says so in a plain bar:
  translate it once, always this language, never, or not now. Asked
  once per language per tab; his own language and English are never
  asked about.
- **Translated on this machine**, block by block, through the
  translator he named — the page's text never leaves the box, and
  `data-was` on every block means **undo** gives the page's own words
  back. Google Translate only when he has no translator of his own,
  and the entry says so plainly because it means the page is sent
  there. **Side by side** reuses the split.
- **PDFs**: the page he was on is remembered per file (the viewer puts
  it in the address, which is the one handle an embedder gets), and the
  keys it listens for are sent to it — next, previous, fit width,
  rotate.
- **The article printed without the furniture**: reader mode, then the
  PDF.
- **One word's worth of right-click**: spelling suggestions at the top
  (the engine checks and hands them over; Qt's standard menu does not
  carry them), "add to my words", **synonyms** from `dict` when a
  thesaurus is installed, and **what the word means in the other
  language** as a tooltip where he is reading.
- **A pasted address arrives clean**: the same 48 tracking parameters
  the address bar strips, stripped where he pastes, if he switches it
  on. Only a whole http(s) address is touched.
- **A book in the reader**: `.epub` opened with its chapters down the
  side in the reader's own type. zipfile and nothing installed.
- Fixed: a tab restored lazily kept its address as a `QUrl`, and the
  session save threw `TypeError: Object of type QUrl is not JSON
  serializable` the first time a workspace was opened. Addresses are
  text from the start now.
- Fixed: translating a page twice used to make the second pass's
  uppercase text the "original" that undo restored; a block that is
  already translated is left alone.
- Fixed: the translator call drew a caption overlay for every block of
  a page it translated. The program call is its own method now, and
  captions are one caller of it.

## 2026-10-18 — the agent bridge, part two

- **The page as a numbered list.** `tree` returns what can be aimed at
  — role, name, position — with a number on every row, and `click` and
  `type` take the number. An agent that has to invent CSS selectors
  gets them wrong; a numbered list it can.
- **Selectors reach into frames and shadow roots**: `#host >>> #button`
  steps through a shadow root or an iframe, in every op that takes a
  selector. A closed shadow root is honestly out of reach.
- **What a tab fetched**: address, kind, size and duration out of
  Navigation Timing — and the answer says plainly that there are no
  status codes, because the engine never hands one to an embedder.
- **A file through the browser's own session**: the page fetches it
  with its own cookies, so something behind a login really comes down,
  and the reply carries the size and the sha256.
- **An event stream.** The connection is the subscription: loads, title
  changes, tab switches and watches firing arrive as JSON lines. **And
  your own command can be run** when one happens — the event's name as
  an argument, the event as JSON on standard input.
- **Watching a page or an element**: a check on a schedule, with the
  old text and the new in the event. **And a tab can reload itself** on
  a timer — never while you are typing in it.
- **Macros**: what the page saw (the selector of what was clicked, what
  was typed) recorded and played back through the bridge's own click
  and type, so a macro is a list of ops you can read and edit. A
  password field is never recorded.
- **Auto-click rules**: a selector per site, clicked once when it
  appears — "Still watching?", "Continue", a wall that wants an answer.
- **The tabs the agent opened are its own**: marked, listable, closable
  in one go and swept after an idle time — never a tab you opened.
- **Permission levels**: off, read-only or full, plus an allow list of
  ops and of sites. Asking about the level is never refused, because a
  client that could not set it back would lock you out of your own
  browser. **Your history stays off** even at full permission until you
  say otherwise.
- **An audit log**: every op with the time and what it was aimed at,
  clearable — an answer to "what has been driving this browser" that
  does not depend on trusting whatever was driving it.
- **More ops**: open in a chosen virtual browser or a private tab, set
  a tab's viewport (or a phone's), list and move tab groups, search and
  get the results as a list, ask an assistant that is open in a tab,
  set the files for a page's file chooser, and real pointer input
  (hover, right-click, drag) as trusted events.
- **agent.py is a module too**: one function per op, a batch runner
  (`agent.py run steps.json`, stopping at the first failure) and
  `agent.stream()` yielding events as they arrive.
- **A local http mirror**, off by default: loopback only, a token
  required, and every op goes through the same socket every other
  client uses — so nothing touches a page from the http thread.
- **A browser with no window**: `browser.py --agent` starts the same
  browser — same jars, same scripts, same bridge — on its own sockets,
  for tests and background jobs.

## 2026-10-18 — the keys and the mouse

- **A site can keep its own keys**: Ctrl+K belongs to Discord's search
  and Ctrl+S to an editor in a tab, so those keys are stopped in the
  page before the browser's own shortcut can fire. **And one browser
  shortcut can be switched off on one site.**
- **Keys you never mean to press** (F1, Insert) can be ignored — not
  bound at all, which is the only way to be sure they do nothing.
- **Shortcuts follow the key, not the letter.** On a German keyboard
  Ctrl+Z sits where Ctrl+Y is and Ctrl+/ is Ctrl+Shift+7: both are
  bound, so whichever the layout produced works.
- **Two-step keys**: a leader key and then a letter, for the commands
  worth a key but not a key of their own — and the browser forgets
  after two seconds instead of waiting for ever. **"Do that again"**
  repeats whatever ran last.
- **Ctrl+Q asks twice.** It is next to Ctrl+W and it closes everything.
- **The address bar has a terminal's keys**: Ctrl+W kills the word
  behind, Ctrl+U the line, Ctrl+K to the end, Ctrl+A and Ctrl+E the
  ends, Alt+B and Alt+F a word at a time.
- **A text box can be edited in your own editor** (kitty + nvim by
  default): the text goes into a file, the editor opens on it, and what
  it wrote comes back into the box. **And text the page lost** when it
  reloaded can be brought back — kept in the page's own session
  storage, which dies with the tab and never touches the disk.
- **Vim keys on a page**, optional: j/k scroll, gg/G jump, H/L are
  history, gt/gT are tabs, / finds and gi goes to the first box — and a
  key typed in a text box is left alone.
- **Ctrl+Tab can go in most-recently-used order**, with the order kept
  as tabs rather than indices. **A virtual browser by number**, **the
  tabs of one group on their own**, and **hold a key to peek** at the
  tab you were on.
- **The mouse, as you want it**: drag a link to open it and drag text
  to search it, drag a box over links to open them all, two fingers
  sideways to go back and forward, middle-click-and-move to scroll (off
  by default, because middle-click pastes here), and hovering a tab
  while dragging switches to it so the drop lands where you meant.
- **What a click does is yours**: seven answers each for a double-click
  on a tab, a middle-click on a tab and a double-click on the empty
  strip — and a middle-click on the new-tab button opens the clipboard
  (an address) or searches it (words).
- **Wheel and arrow-key steps** can be set; 0 leaves the engine's own
  behaviour untouched.
- **Hold the right button for the gesture help** — what the mouse can
  do here, where the pointer is.
- **The window manager's keys**: eleven named commands over the
  single-instance socket (raise, new tab, play/pause, record, clip,
  shot, …) with the bind lines printed for your hyprland.conf rather
  than written into it.
- **A key can run one of your own scripts** — a file in the plugins
  folder or a javascript: bookmark.
- **Every context-menu thing has a key**: open the link under the
  pointer, copy it, save or copy or open the picture, search the
  selection. What is under the pointer is asked of the page, because
  that is the only thing that knows.
- **Fixed**: a server redirect on the way into a new tab (a 301 from
  the page you set as your new-tab page) could make the browser treat
  the tab as one you had navigated yourself, so an empty tab was saved
  into the session. A redirect hop while the load is still in flight is
  part of the arrival now; a hash router moving the address with no
  load at all still means the tab is yours.

## 2026-10-18 — recording and captures

- **A tab can be recorded** — frame by frame, because the engine hands
  an embedder pixels and not a stream. Part of a tab, with the
  microphone for a voice-over, or with the machine's own sound through
  the recorder you name (the engine taps no tab's audio either).
- **A replay buffer**: the last thirty to a hundred and twenty seconds
  kept in memory, savable with one action without stopping the
  recording — possible at all because a recording here is a list of
  frames and nothing cleverer. **The ends can be cut off** before it is
  written, for the same reason.
- **A GIF is written by the browser itself**, with its own LZW coder:
  Qt cannot write one and ffmpeg may not be installed. **WebM and MP4**
  go through ffmpeg when it is there, each frame handed over on its
  standard input. Without ffmpeg a recording is saved as a GIF rather
  than not at all.
- **Clicks and keys can be drawn into a recording** for a tutorial — on
  the frames the browser grabbed, never into the page, so none of it
  ends up in the page's own DOM, screenshots or printouts.
- **A clear mark while anything is recording**, on the tab and on the
  address bar.
- **An editor after the shutter**: crop, arrows, boxes, numbered
  markers, text and blur, with undo — and any picture on a page or on
  disk can be opened in it.
- **The captures you have taken**, as a list: open one, copy it as a
  picture, mark it up, delete it. **Drag one out** into Discord or a
  file manager (the file and the picture both go on the drag).
  **Copy one with the page's address** as Markdown or HTML, which is
  what a bug report wants.
- **A crisp capture at twice or three times the size**, rendered in a
  view of its own: Qt takes the device pixel ratio from the screen and
  an embedder cannot raise it.
- **The whole content of an inner scrolling area** — a chat log, a
  sidebar — stitched by scrolling the element itself; the tallest
  scroller is found for you.
- **The page at phone width**, **one-click PDF** straight into the
  downloads folder, and **the whole page as one tall PDF page** with no
  breaks through a paragraph.
- **A background tab can be captured without going to it**, **every tab
  at once** into one folder, and **a contact sheet** of all of them.
- **The selection as a picture** (the page's own typography, captured
  from the view) or **as Markdown with its source link**.
- **A timelapse**: this page captured every few minutes into a folder,
  for a printer webcam or a stats page. **A visual diff** against the
  last capture, pixel by pixel with a tolerance, because a page
  re-rendered is never identical.
- **Text out of a picture** with tesseract if it is installed, and it
  says plainly when it is not. **A QR code in a capture or a selected
  area** read here, by the decoder the wave before built.
- **A capture can be uploaded to a server of your own** — an https
  address it is PUT to, or user@host:/path handed to scp — opt-in, with
  the link coming back on the clipboard. **The address and the date**
  can be stamped under a capture, which is what turns a picture into a
  record.

## 2026-10-18 — what the browser is costing

- **"Free memory now"**: every background tab asleep except the ones
  that must keep running — playing sound, in a call, a game, pinned, or
  on a **keep-awake list** of your own (Amazon Music stops when its tab
  is discarded; Discord drops the call).
- **Freezing**, as the lighter step: a frozen tab keeps its page and its
  JavaScript and runs no timers, where a sleeping one gives the whole
  renderer back. Idle background tabs can be frozen after a set time.
- **A background tab that keeps the processor busy says so**, measured
  from /proc over a real interval — and only for tabs you are not
  looking at. Background renderers can be given **a lower claim on the
  processor**: only ever downwards, so nothing can be starved, and a
  process the front tab shares is left alone.
- **A page that has stopped answering** can have its renderer stopped
  and the tab reloaded, without restarting the browser. **A tab whose
  renderer crashed** comes back once, where you were reading, with the
  reason in a line.
- **Memory pressure, from the kernel itself**: /proc/pressure/memory,
  because "how much is free" means nothing on Linux and "how long
  something waited for memory" means exactly what it says. Above a
  **memory budget** the tabs you have not touched longest go to sleep.
- **A tab whose memory keeps climbing** is noticed — six readings, each
  higher than the last, which is a climb rather than a page that got
  busy.
- **What a page pulled down**: the bytes, the requests and where the
  bytes went, out of Navigation Timing — which knows every resource's
  transfer size, where the request interceptor is never told a size.
  Per tab as well, heaviest first, and as **a one-line badge** for the
  page in front.
- **Savings that live in the page**: off-screen pictures told to wait,
  animations paused in tabs nobody is looking at, silent video stopped
  in a tab you cannot see (sound is the exception — a podcast in a
  background tab is the point of a background tab), and **a floor under
  a site's timers** for a dashboard that polls too often.
- **A cap on video quality**: YouTube through its own player, Twitch
  through the setting it reads.
- **A soft reload** that gives the memory back and keeps your place:
  the scroll position and what you have typed into the page's fields
  come back; what the page kept in JavaScript is the memory this is
  here to give back.
- **What the graphics card is actually doing**, read off chrome://gpu —
  and the switch for hardware video decoding, with the three launch
  flags set for you. **Ten Chromium flags worth having**, each with
  what it does. **The cache size** per virtual browser, or memory-only.
- **Where the start-up time went**, broken down by step, with everything
  before the first step reported honestly as "python+qt". **What each
  userscript cost**, timed in the page.
- **A link the mouse rests on can be fetched early** — never from a
  private tab, because a prefetch is a visit as far as the server is
  concerned. **Connections opened early** to the sites your own history
  says you use most, opt-in and said plainly.
- **Tidying up while you are not using it**: history past its keep-days
  trimmed and the cache told to clear, only while the browser is idle.
- **Tabs you have not looked at for days** can be bookmarked and
  closed, and a big session can come back **in stages** or not load
  anything at all until each tab is opened.
- **A site that cost a lot of memory last time** gets a word before it
  does it again, and a small **log of start-up time and memory by day**
  makes a regression visible.

## 2026-10-18 — getting around a page

- **One popup for getting around** (Ctrl+Alt+Shift+G), with the
  switches settable for a single site: middle-click-and-move to scroll,
  Alt-drag a box over links, plain-text addresses made clickable, the
  site's scroll hijacking stopped, the site's key grabbing stopped, and
  the site's own timed refresh disarmed — with "allow it this once",
  because the tag is disarmed rather than deleted.
- **What a page is made of**, in one list: its links, its pictures,
  its meta data and its frames. **The picture gallery** has every image
  with its real size and alt text, each one openable, copyable and
  savable. **A frame the site refused to draw** is still a page, and it
  can be opened in a tab of its own; a frame can also be reloaded on
  its own.
- **The shape of the page** as a clickable outline of its landmarks,
  headings and forms, to jump through it from the keyboard.
- **The selection is useful**: every link in it listed, all of them
  opened at once as background tabs, and "go to the address I
  selected" for text that is not a link.
- **Find, with the extras**: whole-word and regular-expression modes,
  every match marked on a rail beside the scrollbar, a quick find that
  only looks at link text and follows what it finds, and **find in
  every open tab** — each tab answering for itself, so one slow page
  does not hold up the list.
- **Addresses rewritten before they load**: a rule like
  `reddit.com -> old.reddit.com`, applied in the navigation hook, so
  the page you did not want is never fetched at all.
- **A note stuck to a page** that comes back whenever you visit it,
  kept against the address without its query.
- **The mobile version in one switch**: the viewport a phone has and
  the user agent a phone sends, together, then a reload — because a
  site decides which version to send from the agent it is given.
- **A page that did not load says what failed** (DNS, refused,
  timeout, certificate, or plainly that the engine said nothing), with
  the archived copy offered as a link and a note when a proxy is on.
  **It can try again by itself** once the network answers.
- **The archived copy** of a dead page, with the address built here and
  never fetched: going there asks first and says plainly that it tells
  archive.org you looked.
- **Read the QR code in a picture**, decoded on this machine — `qr.py`
  gained a reader to go with its writer, the same tables run backwards,
  with the Reed-Solomon parity checked rather than guessed.
- **Shift and hover shows the linked page** in a small window, in a jar
  that writes nothing down, promotable to a tab. **A link can be opened
  in the side pane.** **A video can be handed to mpv.** **This page can
  be opened in the other browser.** **Only the selection can be
  printed.**
- **An address another program owns** (`discord://`, `steam://`,
  `mailto:`, `ts3server://`, …) asks once which program should open it
  and then remembers, per scheme and per site. What could open it is
  measured on this machine, and an unknown scheme goes to the desktop's
  own opener.
- **This site's cache and service workers** can be dropped and the page
  reloaded, without touching its cookies or logins.
- **A page that finished in a tab you are not looking at** gets a tick,
  cleared when you go there. **Back and Forward in a sleeping tab** use
  its saved history without loading everything in between.

## 2026-10-18 — accessibility

- **One popup with every reading help in it** (Ctrl+Alt+Shift+A), and
  every one of them can be set for a single site instead of everywhere.
- **What is done to a page**: always underline links, bigger things to
  click, darken text that is too faint (measured against the colour
  really behind it, and only where it fails), alt text on hover with
  pictures that have none marked, bold the start of each word, bigger
  scrollbars, hyphenate long words, wrap text to the window instead of
  scrolling sideways, unstick headers and footers, stop a page
  reloading itself on a timer, open up the line, word and letter
  spacing, zoom the text without the pictures, and a reading font —
  offered only when the machine really has one.
- **Colour-blindness filters**: two corrections (red-green,
  blue-yellow) and three simulations for checking a design, each one
  matrix applied to the page's own root, so the browser's chrome is
  untouched.
- **The keys that move through a page**: the next and previous heading,
  the landmarks, the form fields, skip to the content, into the first
  text field, and the arrow keys between links and buttons. **Caret
  browsing on F7** — a text cursor the arrows move and Shift extends.
  **Esc closes a dialog the site will not.** Tooltips on keyboard
  focus, the focused thing kept in the middle, and Alt-drag to select a
  link's words instead of dragging it.
- **Find my cursor**: Ctrl on its own flashes a ring round the pointer
  — and only when nothing else is pressed with it. **A magnifying lens**
  that follows the pointer, drawn from the window's own pixels.
- **The keyboard reaches the furniture**: the tab strip with its arrow
  keys and that tab's own menu, and Shift+F10 opens the page menu at
  whatever has the focus.
- **A page's own faults, listed**: fields with no label, pictures with
  no alt text, text that fails contrast, and headings that skip a
  level.
- **The browser's own buttons, fields and panels are named** for an
  AT-SPI screen reader, read from the words they already carry.
- **Live captions for what a tab is playing** — honestly what it is:
  the engine gives the embedder no tap on a tab's audio, so the browser
  records the machine's own output a few seconds at a time with the
  recorder you name and hands each chunk to the transcriber you name
  (parec and whisper-cli, say). Opt-in, nothing bundled, nothing
  downloaded, and no sound leaves the machine. **A video's own captions
  can be translated** line by line by a translator on this machine.
- **Mono and balance** for a page's sound, through Web Audio, because
  the engine has no mixer an embedder can reach.
- **Short sound cues** when a page or a download finishes — two tones
  the browser writes itself as .wav files beside the config.

## 2026-10-18 — appearance and themes

- **Themes of your own.** A theme is eight colours; the other fifteen
  are derived from them, the same way the hundred and fourteen that
  came with the browser are. Save one under a name, star the ones you
  keep coming back to and step through them, replace a theme's accent
  without leaving the theme, write one out as a small JSON file and
  read one back.
- **A kitty.conf, a base16 YAML or a VS Code theme becomes a browser
  theme**, read by one reader, because all three are names and hex
  strings. And the browser can **follow a colour file**: point it at
  the rice switcher's current theme and it re-themes when that file is
  saved. Nothing is fetched; it is a file on your own disk.
- **It can follow the desktop.** The XDG portal's light/dark setting,
  through Qt's own signal, switching between the two themes you pick.
- **The theme editor says what cannot be read**: measured contrast, not
  a judgement — text on background wants 4.5:1 and an accent 3:1.
- **A sixth look, Flat mono**: square corners, no shadows, no cards,
  lettered like a terminal.
- **The chrome is yours to size**: compact, normal or big; its own font
  and font size (monospace families first); how round the corners are,
  from square upwards, in any look; how see-through Glass is; the
  widest a tab may get; how tall the toolbar is; plain menus with
  bigger rows; words on the toolbar instead of glyphs; how loudly
  keyboard focus is drawn; and no animation in the browser's own pages.
- **The tabs and the toolbar can hide** until the mouse reaches the top
  edge — or Ctrl+L, which is asking for the address bar. The same in
  F11 fullscreen.
- **Which account is in use is never a guess**: a colour per virtual
  browser on the strip and the address bar, a colour of their own for
  private tabs, and — if you want it — the site's own theme-color on
  the toolbar, with the virtual browser's colour winning over it.
- **Favicons in one colour**, for a calm strip: the shapes are kept and
  the brand colours thrown away. Bookmarks keep theirs.
- **The hovered link** can be said bottom left, over the address bar or
  nowhere, at a size you choose — and never over an address you are
  typing. **The window title** can be the page, the site, or with the
  virtual browser in it, for Hyprland rules and the task switcher.
- **How websites are shown**: dim them in the evening between two times
  you set (the page only — the browser keeps its brightness), warmer
  colours in the same hours, grey everywhere or per site, thin or
  themed or hidden scrollbars with sites excused, the selection in your
  accent colour, a background for pages that bring none, and a text
  size for one site without touching its zoom.
- **The fonts websites fall back to** — standard, serif, sans and
  monospace — and **the colour emoji family**, which is Chromium's
  pictograph font: the one it reaches for when a page asks for an emoji.
- **Plain files on your background**: a .txt, a .json or an image
  opened on its own, with a checkerboard behind a transparent PNG.
  **Dark PDF pages**, by inverting the plugin and turning the hue back.
  **DevTools** opens in the browser's colours.
- **Sites to leave alone**, editable in Settings instead of living in
  the source, and "leave this site alone" from the appearance menu.
- **A page that did not load** can be shown in the browser's own plain
  style, in your palette, with Enter to try again. Off by default, and
  never shown for the trust channel's own re-issued navigation.
- **The start page** can show or hide the clock, the seconds and the
  date, run on a twelve- or twenty-four-hour clock, put the search box
  where you want it and size the quick links — and **rotate through a
  folder of wallpapers**, on every new tab or every N minutes. Nothing
  is copied and nothing is fetched.
- **"Put appearance back as it came"**, with one backup kept — your own
  themes included — and an undo.

## 2026-10-18 — the developer tools

- **A ruler, element outlines, hidden form fields and a no-CSS view**,
  each a switch that remembers whether it is on. The ruler measures in
  pixels, the hidden fields come out with a note saying where the form
  posts, and the no-CSS view is the page's own structure with nothing
  on top of it.
- **What a page is made of, read out of the page**: the fonts it
  renders in, the colours it uses with the heaviest first, a picture's
  real size against the size it is drawn at, and the Open Graph tags
  as a link preview would see them.
- **A performance overlay** with frames a second, long tasks and the
  layout shift, and **a mockup laid over the page** at any strength —
  the picture is read here and handed over as data, so nothing you are
  comparing against leaves the machine.
- **Local and session storage** read, written and emptied; IndexedDB
  listed by name. **The cookies of a site** listed, added, deleted and
  written out as a Netscape cookies.txt, with a line at the top saying
  plainly what that file is.
- **A tab can pretend**: a phone or tablet width, dark or light, print
  media, another place, another time zone, another language, and a
  slow connection — which is honestly a measured hold before each
  navigation, because the engine offers no rate control.
- **A tab can pretend to be another browser**: a user agent per site,
  sub-domains included, sent as the real request header and matched by
  what the page's own JavaScript reads.
- **The requests a page makes**, written down with the address, the
  host, the method, the kind and whether it is first-party, filterable
  by word and exportable as a HAR file. Off until you ask for it.
- **Addresses can be blocked or sent somewhere else** — a rule like
  `/ads.js → block`, or one pointing at a file of your own, to try a
  fix on a live site. **Headers of your own** can be added per site or
  everywhere.
- **"Do not sell or share" is now the real header.** Sec-GPC goes out
  with every request, with the same per-site excuse the page guards
  have, measured leaving the browser rather than assumed.
- **The server's answer**: the response headers of the page, with the
  security headers it does not send called out. **A request of your
  own**: method, address, headers, body and what came back, with how
  long it took. **The clock**: time to first byte, the DOM, the load,
  and what the page weighed.
- **The workbench**: a regular-expression tester, a text diff, a patch
  viewer, Markdown, MiniMessage and Minecraft JSON components drawn as
  they appear in chat, and JavaScript snippets you can save and run on
  the page.
- **The page looked over**: a small honest audit (no score out of a
  hundred), a link checker that is opt-in because it goes online, the
  JavaScript errors of a page counted for a badge, the service workers
  listed and unregisterable, and the certificate in words.
- **A folder can be watched** and the tab reloads when a file in it
  changes — a userscript saved in the plugins folder is re-read and
  reaches the tabs it runs on.
- **The engine's own switches**: the chrome:// pages that work, the
  Chromium flags, a domain pointed at an IP for this browser only, the
  remote debugging port (off by default, localhost only) and accepting
  a self-signed certificate on localhost and the home network alone.
- **Fixed, found by the tests**: six things in the browser were defined
  twice, and in Python the second one silently wins. Two `resizeEvent`
  methods, so the toasts and popovers had stopped following the window;
  two tables of developer tools, so every tool written before this wave
  answered nothing at all; two `storage_menu`, two `page_links` with
  different answer shapes, two certificate menus and two `hard_reload`.
  All merged or renamed, and an invariant check now fails if anything
  in browser.py is ever defined twice again.

## 2026-10-18 — the address bar

- **The domain is bright and the rest of the address is dim**, so
  `paypal.com.evil.ru/login` reads as what it is. Only while you are not
  editing, and it can be switched off.
- **A name dressed up as another one is called out**: a Cyrillic *а* in
  apple.com, a capital I standing in for an l in paypal.com, two scripts
  in one label.
- **A plain http page says "Not secure"**, and the lock opens a panel
  with the connection, the cookie rule for the site, what it is allowed
  to do, and what it is using the camera or microphone for. The
  certificate is one press away — it is fetched when you ask, not to
  fill a panel.
- **Addresses are shown as readable text** (%20, umlauts, punycode) and
  `https://` and `www.` can be left off — while copying still gives the
  real address.
- **The loading progress runs along the bottom of the bar.**
- **What you type is understood better**: `YOUTUBE.COM`, `you tube.com`,
  a link with the chat's punctuation stuck to it, `~/Downloads`, and
  `localhost:8080` all go where you meant. A sentence with a site in it
  is still a search.
- **"Did you mean youtube.com?"** when a domain is one letter off a site
  you actually visit — from your own history, never a list somebody else
  wrote.
- **Nothing that is not a search is sent to the search engine**: an
  address, a path, an e-mail address, a token or a card-shaped number
  never leaves the machine as a suggestion query.
- **Typing a domain completes it** from the sites you really visit, with
  the rest selected — and a site can be told never to be suggested
  again.
- **@tabs, @bookmarks, @history, @settings, @downloads, @notes** limit
  the drop-down to one source; **Settings entries** turn up in it
  ("dark mode", "proxy"); **tabs in your other windows** are offered and
  the window is raised.
- **Tab searches the site in the bar** — its own search, from its
  OpenSearch offer where it has one — and a site that offers one can be
  added with a press.
- **More answers in the bar**: `0x1f`, `1010b`, `255 in hex`,
  `ip 192.0.2.0/24`, and `20 usd in eur` from a rate table you switch
  on (the European Central Bank's daily file, once a day). Enter on any
  answer copies it and says so.
- **Shift+Enter** opens the result in a background tab, **middle-click**
  pastes the selection and goes, **Ctrl+L twice** selects just the path,
  **Up and Down** step through what you typed in that tab, and
  **Alt+click** on a link saves it.
- **Buttons in the bar**: copy, clear, and a QR code of the page for your
  phone — each one switchable.
- **The whole toolbar can go under the page**, and the bar's text can be
  made bigger on its own.
- **Your own search engines** (name, address, keyword), a **different
  engine for private tabs**, and **German searches to one engine,
  English to another** — decided by the letters, not by asking anybody.
- **Bookmark keywords**: `k` and Enter opens it, the way Firefox does.
- **A page listing every search you made from the bar**, searchable and
  clearable, never written from a private tab.

Fixed along the way:

- **notes.html, player.html and mictest.html were never on the list of
  the browser's own pages**, so each was handed the password channel
  instead of the settings bridge — the notes drawer, the local player
  and the microphone test have been calling a bridge that was not there
  since the waves that added them. There is one list now (`OWN_PAGES`),
  the invariant check reads it rather than repeating it, and the test
  asks the page itself whether its bridge arrived.
- The test harness left its scratch directory behind on every run. A few
  hundred runs filled /tmp, and what that looks like is not "no space
  left" but the last few tests of a suite segfaulting and timing out.

## 2026-10-18 — downloads and files

- **The downloads list is a list you can use**: search it by name,
  address or site, filter by kind or by how long ago, export it as CSV,
  copy a download's address, fetch one again whose file is gone, and
  drop finished rows after a number of days you choose — the files are
  never touched by that.
- **Each download remembers the page it came from**, not only the file's
  own address, with a button to open that page again.
- **A checksum for any download** (or for every one, if you switch that
  on), and a warning when a file with the same name — or the same
  bytes — is already in your downloads.
- **Delete a download's file**, not just its row, with a question first.
- **Files can be named the way you want them**: `{name} {ext} {site}
  {title} {date} {time} {n}`.
- **Ask where to save only the kinds you say**, refuse kinds you never
  want arriving on their own, and ask before anything bigger than a size
  you set — or bigger than the free space left.
- **Private tabs can download into a folder of their own**, emptied when
  the last one closes if you ask. Each virtual browser can have its own
  folder too.
- **Where a file came from can be written into the file** (the
  `xdg.origin.url` attribute every file manager reads).
- **A queue**: how many downloads run at once, with the rest waiting and
  reorderable — and a **speed cap**, which the hint explains honestly as
  a cap on average, because the engine offers no rate limit.
- **A download at a time you choose.**
- **Archives**: look inside one before unpacking it, unpack it into a
  folder of its own name, pull one file out of it — and an archive that
  tries to write outside its folder is refused outright.
- **A downloaded mod says what it is**: Fabric, Forge or NeoForge, its
  version and which Minecraft it wants, read out of the jar — and it can
  go straight into an instance's `mods` folder.
- **Pictures**: save the ones on a page with a size filter, fetch the
  full-size version where the site's own addresses say how, convert a
  WebP or AVIF to PNG or JPEG, and take the camera and GPS data out of a
  picture before uploading it.
- **Paste a picture from the clipboard into an upload box**, or pick one
  of your recent downloads for it — the page never reads your clipboard;
  the browser hands over the bytes.
- **Save a page as one file** (MHTML, or a single HTML with its styles
  and pictures inside) **or as Markdown**, through the same converter the
  agent bridge uses.
- **A quick look at a download** — a picture, a text file, a PDF or an
  archive listing — without opening another program.
- **A list of addresses downloaded in one go**, and **Alt+click on a
  link saves it** instead of going there.
- **Handoffs to the programs you have**: magnet links and `.torrent`
  files to the torrent client, a video to yt-dlp, a finished file to
  ClamAV, a `.gcode` to the 3D printer over Moonraker. Each one says
  which program it wanted when that program is not installed — "no
  scanner" and "clean" are never shown as the same thing.
- **A finished download can be dragged out of the bar** into Discord, a
  file manager or an upload box.
- **A word when a download finishes** while you are in another window.

## 2026-10-18 — passwords and forms

- **Addresses and cards fill themselves** into sign-up forms and
  checkouts, by what each box is actually called rather than by
  guesswork. The card's security number is asked for every time — it is
  the number that is supposed to prove somebody is holding the card —
  and a checkout inside the payment company's own frame says so instead
  of looking broken.
- **A password made here**, filled into both boxes of a sign-up form and
  saved in the same breath, obeying the site's own length limit and
  `passwordrules`. Or **a passphrase of words**, from two word lists
  beside the browser, which tells you how many bits that is.
- **Two-factor codes** go into the code box (or the clipboard when there
  is no box), and the **setup secret can be taken off the page** — the
  `otpauth://` link or the printed secret beside the QR code.
- **Copied passwords leave the clipboard again** after half a minute,
  unless you have copied something else since.
- **One key fills the login** (Ctrl+Shift+Q), with **sites that are one
  account** — amazon.de and amazon.com, and your own groups — treated as
  one. Per site, you can have the form **sent off after filling** or
  **filled as the page loads**, and a login can be **tied to one virtual
  browser**.
- **An eye in every password box**, **pasting unblocked** where a site
  refuses it, **"do not save this" ignored** where you say so, and **any
  text box opened in a big window** to write in peace.
- **What you type in forms is kept** and put back after a crash or a
  misclick — never a password, never a private tab — and **what you type
  in boxes can be remembered** per site and offered again.
- **It says something about the form in front of you**: a password box
  on an unencrypted page, and a sign-up form on a site you already have
  a login for. And when a saved password is typed into a site it does
  not belong to, it says that too.
- **Logins sent by scripts are offered for saving.** Sites that sign in
  without submitting a form — most of them now — were never offered at
  all before.
- **An http login box at last.** The engine's own signal had nothing
  connected to it, so a server panel or a router asking for a password
  simply failed to load. A saved login fills it once; after that you are
  asked, rather than the same refused password going back for ever.
- **Security keys and passkeys** get the dialogs the engine waits for.
  That signal was unconnected too, so every passkey login quietly did
  nothing.
- **The leak check** (opt-in): the first five characters of each
  password's SHA-1 go out, the comparison happens here, and the service
  never learns which password was asked about.
- **The vault learned more shapes**: API keys with an expiry, recovery
  codes with the used ones struck off, extra fields of your own (a PIN, a
  customer number), earlier passwords kept when one changes, and a
  username saved without a password.
- **Lists worth acting on**: logins saved twice (and folded together),
  not used for a year, sites that could have two-factor and have not,
  keys and cards running out, and a log of what was revealed, copied or
  filled.
- **The vault as one encrypted file**, with **dated backups** into a
  folder of your choosing, and **imports** from Bitwarden, Chrome and
  Firefox.
- **A QR code of a password**, to point a phone at — and the QR code is
  now drawn by the browser itself (new `qr.py`, standard library only).
  The older "show as QR" needed `qrencode` and was dead on any machine
  without it.
- Searching the vault from one small box, locking it on the spot, and
  opening a site's own change-password page (including "open the weak
  ones, one tab each").

Fixed along the way:

- The form helpers were plain function declarations in the injected
  snippet, which made them globals in the page's own world. They live
  inside their wrapper now; `test_acctpick` is what caught it.

## 2026-10-18 — games, streaming, and the rest of video and sound

- **The desktop's media keys reach the browser.** It registers as an
  MPRIS player over D-Bus (`mpris.py`), so the play key on the keyboard,
  waybar and `playerctl` all talk to whichever tab is playing. Nothing
  is sent anywhere; on a machine with no session bus it says so and
  stays out of the way.
- **A video can fill the window** instead of the whole screen, for a
  wide monitor where a full-screen video is too much — and full screen
  can be told **which monitor** to use.
- **The screen stays awake while something is playing**, through
  systemd-inhibit, only while it really is playing, and only if you
  switch it on.
- **A player for files on disk** (`player.html`): a playlist, the speed
  and loop controls, and the subtitle file beside the video picked up
  without being asked for. Nothing is converted and nothing is uploaded.
- **A microphone and camera test page** (`mictest.html`) with a live
  level meter, for the minute before a call.
- **Watch later**: a queue of videos from any site, played in order.
- **Moments**: mark a place in a video with a word about why, and jump
  back to it later.
- **Pause when you lock the browser** or have been away.
- **Skip the sponsor** (SponsorBlock, off unless you ask: only the first
  four characters of the video's hashed id are ever sent) and **fetch
  lyrics** (lrclib, off unless you ask).
- **Stream-safe mode**: addresses, IPs and words of your choosing
  blurred on the page, notifications held back, no suggestions out of
  your history — and everything put back the way you had it when you
  switch it off.
- **A key overlay and a frame counter**, for recording and for cloud
  gaming.
- **OBS**, driven over its own websocket on this machine: start and stop
  recording, start and stop streaming, switch scene. Off unless you give
  it an address; the password is answered as a challenge, never sent.
- **Mods**: one search box for Modrinth, and a download written straight
  into an instance's `mods` folder — that folder and no other.
- **Minecraft server addresses** read off a page and copied with their
  port, the server's own page in the side panel, **NameMC** and the
  **wiki** in the panel.
- **Twitch**: several streams in one grid, channel points claimed as
  they appear, ads muted and dimmed until they are over, chat filters
  (hide a word, hide a chatter, light up your own name), theater mode by
  default, go-live alerts that only ask while they are switched on, and
  the live chat in the side panel.
- **A stream delay timer**, **clip markers** with a timestamp, and
  **clean clip links** with the sharing parameters taken off.
- **Discord** links open in the Discord tab you already have, and its
  own unread count appears on that tab.
- **`ts3server://` links** are handed to TeamSpeak, and say so plainly
  when it is not installed.
- **A game tab can be protected**: never discarded, never slept, asks
  before it closes — and it **holds Esc and the browser's own shortcuts**
  while it has the screen (the Keyboard Lock API, which this engine does
  have).
- **One switch for cloud gaming** per site, **a gamepad** that scrolls,
  changes tab and works the player, a **stream preview** in a small
  window, a **pre-stream checklist**, and **game mode by itself** when
  the window manager says a game is in front.

Fixed along the way:

- Two different timers shared one name (`self._media_timer`): the
  two-second "what is playing" poll was dropped on the floor, and
  leaving the macOS look stopped the microphone-and-camera watch and the
  lock timer it feeds.
- A tool run from a timer took the whole browser down if its tab had
  closed in the meantime (an exception in a Qt slot aborts the process).
  All three tool runners and the per-page settle hooks now answer "no"
  instead.

## 2026-10-17 — video and sound, part two

- **The picture**: brightness, contrast and colour for a dark or washed
  out video; a quarter turn for one shot sideways, and a mirror; zoom,
  pan and crop the black bars away so it fills its box; and the mouse
  pointer out of the way after two seconds over a playing video.
- **What the video actually is**: size, speed, dropped frames and how
  much is buffered, read off the element rather than guessed — and
  **when it will end**, at the speed it is playing.
- **Videos resume where you left them**, per video, on this computer,
  with a list of what you have watched and how far you got.
- **Captions**: on or off on any video, a language to start in, your own
  size, colour, background and height, **subtitles from a .srt or .vtt
  file** (turned into WebVTT on the way in, with an offset), the
  **transcript** as a list you can click to seek, copy, or **save as an
  .srt**.
- **Chapters** out of the timestamps in a video's own description.
- **The sound**: a limiter that evens out quiet and loud videos, a
  ten-band equaliser with six presets, balance, a mono downmix,
  crossfeed for headphones, and **running through the quiet parts** of a
  lecture, measured in the page.
- **Which output a tab plays through**, and **which microphone a site
  gets** — the device and your own answers about automatic gain, noise
  suppression and echo cancellation are put into the request before it
  is made, because the engine offers no way to say it afterwards.
- **Per site**: autoplay (play, play muted, or not at all), always
  muted, and a quality cap where the site has a control worth touching.
- **The other tabs quieten** when the front one starts playing, and
  **the music pauses during a call** — when a tab starts using the
  microphone — and plays again afterwards.
- **Embedded players load on a click** instead of on sight, and an embed
  can be opened on its own site.
- **Sound only**, hiding the video and asking the site for its lowest
  quality; **Shorts in the normal player**; **the videos and sounds
  linked on a page** as a list; **play it in mpv** where mpv is
  installed.
- **A line when the track changes**, with title and artist, off by
  default.
- **Video lengths and progress hidden** on the sites where that gives
  the ending away.

## 2026-10-17 — reading and text, part two

- **The reader has switches**: pictures off, proper hyphenation with
  justified text, a sans font instead of the serif one, and three
  widths. **Save the article** as Markdown or put it straight **into a
  note**. **Reader mode for a selection** when the page is too odd to
  parse, and **add the next page** so a split article reads as one.
- **Long pages open where you stopped** (the last fifty, on this
  machine), with **a thin progress line** at the top.
- **A comfortable column** per site for pages that run the whole screen,
  without full reader mode.
- **What a page hides** — fades, clamped boxes, closed details — opened
  in one go. **Footnotes shown where the mark is.** **The words a page
  explains** get a dotted underline and a tooltip.
- **Plain code blocks coloured** in the theme's own colours, and
  **copying code drops the line numbers** that logs and pastebins put
  in the text.
- **A selection can become**: its metric value (`5 in` → 127 mm,
  `350 F` → 176 °C), a time in your own zone (`8 PM EST` → 02:00 here),
  a list of its code points (for the invisible and the lookalike
  characters), or a diff against the clipboard.
- **Translate the selection** and **look a word up** — the two that
  leave the machine, and both say so in their own names: the
  translation goes to Google Translate in the side panel, and the
  dictionary uses `dict` when it is installed and the site you chose
  when it is not.
- **Text fields**: find and replace, a big mono font while you write,
  words and reading time, **your own editor** (kate, gedit, nvim — the
  text goes out to a file and comes back when you save), **drafts kept
  and put back** after a reload or a crash, and **Ctrl+Shift+V** pasting
  without formatting.
- **A small bar over selected text** with copy, search, translate,
  define and highlight.
- **Files that are only text, shown properly**: a `.md` rendered, a
  `.log` with line numbers, an RSS or Atom file as a list of entries,
  and the raw text one click away.
- **Everything you have highlighted** in one list, with an export to
  Markdown.
- **Spell check in two languages at once**, so a German post with
  English mod names in it is not underlined from end to end.
- **Per site**: which language it is asked for, and which text encoding
  its pages are read as — for the old ones that show Ã¼ where they mean
  ü.

## 2026-10-17 — the desk drawer

- **A notes panel** beside the page: Markdown notes with a preview, a
  search, checklists, tags and a note for today. They are **plain .md
  files in a folder you pick**, so any editor, any grep and your backup
  can read them — and the to-do list is a `todo.md` of `- [ ]` lines.
- **A to-do list** with checkboxes, reordering, a done section, due
  times with a notification, "make a to-do of this tab", and "turn a
  list on this page into to-dos".
- **Clip the selection into today's note** with the page it came from
  under it, **make a note of this page**, and **a quick note** over any
  tab with one key.
- **Collections**: links gathered under a name, which are Markdown
  files and therefore already the export.
- **A clipboard history** — in memory only, off by default, never fed by
  a private tab — with pinning and search.
- **Text snippets**: type `;ip` in any field and it becomes what you
  said it should.
- **Focus mode**: chosen sites blocked for a while, with a plain page
  saying how long is left. **A daily limit per site**, counted only
  while the site is actually in front, warning before it runs out.
- **Timers and a pomodoro**, with a desktop notification when they are
  up, and a **break reminder** counted off actual use.
- **The web's notifications now arrive at all** — the browser had no
  presenter, so they went nowhere. They are written down, held while
  **Do not disturb** is on, and said afterwards.
- **Snooze a tab** until this evening or tomorrow morning, and **open a
  page at a time every day**.
- **Zen mode** (Ctrl+Shift+Z): the page and nothing else.
- **Search everything** (Ctrl+Shift+H): open tabs, bookmarks, history,
  notes, to-dos and clips in one list, all of it from this machine.
- **Copy things properly**: the selection as Markdown, the page as clean
  text, a link that highlights the selection, any table as Markdown, CSV
  or tab-separated, and every link and email address on the page.
- **Text tools** in any field: upper, lower, Title Case, sort the lines,
  drop the duplicates, trim the spaces, join with commas — plus a
  character picker with umlauts, signs, arrows and Minecraft's § colour
  codes, a live character counter (with Discord's 2000 marked), smart
  paste that turns a pasted link over selected text into a Markdown
  link, and **a big editor** for any text box.
- **Add up the numbers in a selection**, reading 1.234,50 and 1,234.50
  alike.
- **Open with**: the page or a link in mpv, an editor or the file
  manager — only what is actually installed is offered.
- **As a QR code** for the phone, drawn by qrencode when it is there and
  saying so plainly when it is not.
- **Countdowns on the start page**, counted here and shown here.

## 2026-10-17 — what is kept, and what the connection is

- **Cookies per site**: keep them, keep them until the browser closes,
  or do not keep them at all. Blocking is what this engine allows it to
  be — the cookie is deleted in the moment it arrives, and the count of
  refused ones is in the address bar if you want it.
- **What sites may do**: every permission ever allowed in one list, with
  when it was last used, a way to take any of them back, a dated log of
  when the microphone, camera, location or screen was actually used, and
  an expiry for the ones you never use.
- **"This time"** beside Allow and Deny: granted once, written down
  nowhere, asked again next time.
- **A mark when a device is on**: which tab is using the microphone, the
  camera or the screen, with a stop button per tab. Read from the pages
  themselves, because the engine only reports the asking.
- **A throwaway virtual browser** — a fresh session with nowhere to
  write, gone when it closes — and **a clean room** for chosen sites: a
  bank opens in a browser of its own every time.
- **The certificate**: what the site is actually serving, who issued it,
  how long it is good for, the TLS version, the address it resolved to
  and its fingerprint. A warning when a site you watch changes its
  certificate, and a "trust this one" for your own printer or server
  that stores the exact certificate and asks again if it changes.
- **Insecure parts on a secure page**, listed.
- **What each site has stored**, with a delete button each; **the sites
  that keep you logged in**, with a sign-out; **service workers**,
  listed and unregisterable; **the sites you only ever passed through**,
  cleared in one go; and **clear only the cache**.
- **Sites that want to handle mailto: links** are refused unless you say
  yes, and listed either way.
- **The window locks** — by hotkey or after a while idle — behind a word
  kept as a hash, with nothing readable until it is typed.
- **Every privacy rule as one file**, exported and imported, and nothing
  else of the settings with it.
- **What each virtual browser wipes when the browser closes**: cookies,
  cache, history or the downloads list, per browser.

## 2026-10-17 — what a page may do in its own window

- **The page guards** (page menu → Privacy → "What this page may do"),
  each off until you switch it on and each switchable off for one site:
  blur what a site can tell about this computer (canvas, WebGL, audio,
  cores, memory), never let a page read the clipboard, copy only what is
  selected, ignore "Leave site?" boxes, tell sites not to sell or share,
  block frames from other sites, use local fonts instead of the site's,
  note the live connections a page opens, switch WebRTC off, answer
  cookie banners with "reject", and write down the windows a page tried
  to open.
- **Hide an element for good**: right-click the thing you want gone and
  pick "Hide this element". Kept as a selector of yours, per site, and
  applied to the page you are on at once.
- **What a site may not use**, per site: 3D graphics, WebAssembly, USB,
  Bluetooth, serial, HID, MIDI, motion sensors, idle detection, NFC, the
  battery and speech recognition.
- **A place of your choosing** for a site, instead of the real one. Two
  numbers you type in — nothing is looked up anywhere.
- **Blocked windows**, with "open this one" and "always allow here".
- **Only load sites over https**, with the question asked before
  anything falls back to http, and a permanent exception per site.
- **Stop pages redirecting a tab you are not on.**
- **Work offline**: nothing new is loaded. Said plainly — a page that is
  already open keeps what it has, and a restart makes it total.
- **A download from a different site than the page says so.**
- **Tabs of chosen sites are never saved** for the next start.
- **Private tabs** are not captured by the screenshot tools and never
  appear in the media list (both switchable).
- **Alt over a link** says where it really goes, with the redirect
  wrappers unwrapped; short links can be resolved on hover (opt-in,
  because it tells the shortener you saw the link).
- **Only one language** in Accept-Language, when you want it.
- **What the engine can only be told at launch**, with a restart notice:
  no link pings, no referrer at all, no connections before you click,
  every site in its own process, WebRTC kept off the home network,
  encrypted DNS with your own provider, session recorders blocked by
  name, your own phishing list (`phishing-hosts.txt`, nothing is
  downloaded), and your own list of domains to refuse.
- **A line at startup** when a privacy setting changed since the last
  one, or when a list you asked for would not load.

## 2026-10-17 — bookmarks and history, part two

- **The history page rebuilt**: pages, most visited, your searches and a
  week of statistics; a date range, a site box and a virtual-browser
  filter; group by site; show or hide the login bounces and link
  wrappers; pick rows to open, bookmark, copy or delete; delete a whole
  range; and an Undo for a few seconds after any of it.
- **Keep history for N days** (0 = for ever), **forget one site**, and
  **pause history for one tab** without making it private.
- **Never record a site** in this virtual browser.
- **Visit counts, first and last visit** on a bookmark, and **how many
  days in a row** you have been to a site.
- **Carry on where you left off** and **the bookmarks you added last**,
  as optional rows on the start page.
- **Export the history** as CSV or JSON; **open a day of browsing
  again** as tabs or a group.
- **Tidy up page titles** (off by default): the "(3)" and the
  "- YouTube" come off what is written down.
- **Bookmarks**: tags, a note of your own, a nickname that opens one
  from the address bar, a ranked Favourites search (tag:, site:, and
  the ones you actually open first), smart folders that are saved
  searches, duplicates found and merged, the ones you never open listed
  for cleanup, folder colours, folder locks, separator lines, sorting a
  folder by name, date, last opened or how often, opening a whole folder
  as tabs or as a group, bookmarking a link without opening it, and
  where you had read to on the page.
- **Bookmarklets**, kept as a script and never as an address, run in the
  page's own world on a click of yours and never on a page of the
  browser's own.
- **Import** from Chrome, Firefox or an exported HTML file, keeping the
  folders and never replacing what is there; **export** as HTML, JSON or
  a Markdown list.
- **A dated copy every day**, with any of the last fourteen restorable,
  and **a copy in a folder of yours** (a share, a stick) that can be
  merged back — no account and no cloud.
- **Two jobs that go online, and only when asked**: check every bookmark
  for dead links and permanent redirects, and move the old http://
  bookmarks to https where the site actually answers.
- **Copy bookmarks between virtual browsers.**

## 2026-10-17 — tabs, part two

- **Several tabs at once**: ctrl-click and shift-click to pick them,
  then close, mute, reload, pin, bookmark, set aside or group them in
  one step.
- **Several windows**: Ctrl+N, a window list, "move this tab to a new
  window", "move this group to a new window", "gather every window
  here", a private window, and the window title says which virtual
  browser it is. A second window shares the first one's cookies,
  bookmarks, passwords and settings — one browser, two views of it.
- **A tab as a small window** for a chat beside a game, and **a site as
  an app**: its own window with no strip and no address bar, with a
  desktop entry so it starts from the application menu.
- **What the strip says**: the unread count a page puts in its own title,
  a dot on a background tab whose title or icon changed, a thin loading
  line, a dim mark on a sleeping tab, each site's own faint colour, and
  the close cross where you want it.
- **The strip itself**: fixed, shrinking or favicon-only tabs with a
  floor you set, hide it when only one tab is open, fold the other
  groups away, and your own answers for double-click and middle-click.
- **Saved sets of tabs** under a name, **tabs set aside**, **snapshots
  every few minutes**, **export and import the open tabs**, and a
  **crash list** with a box beside each tab rather than all of them or
  none.
- **A reopened tab keeps its Back button**: the trail is walked back,
  which is the only way this engine allows.
- **A tab opened from a link** lands beside the tab that opened it, and
  Back on one with nowhere to go closes it and returns you there.
- **All tabs as pictures** (Ctrl+Shift+X), a list of every tab including
  the folded ones, and **the tab search finds what you closed** too.
- **Close tabs you have not looked at for N days**, keep a group instead
  of losing it, ask before closing a window with many tabs, and a rule
  that always opens a site in a chosen virtual browser.

## 2026-10-14 — what the tabs cost, and a look of your own

- **What the tabs are costing** (Ctrl+Shift+Esc): one row per tab with
  the memory and processor time of its renderer, heaviest first, each
  row able to jump to the tab, put it to sleep or close it. Tabs that
  share a process say so instead of being counted twice. The numbers
  come from `/proc` on this machine; nothing is estimated.
- **The hover card over a tab** now says the address, the virtual
  browser, what the tab is using, and whether it is asleep.
- **Put a tab to sleep after N minutes** without looking at it (off by
  default; never the tab in front, never one making a sound, never a
  pinned one).
- **Lite mode**: no images, nothing playing by itself — for a tethered
  phone or a hotel's wifi.
- **Clear the cache** in every virtual browser, and **how long the
  browser took to start** in Settings.
- **Your own CSS for a site** (Ctrl+Alt+U): put on the page last, so it
  wins over the site and over the theme, and kept per host.
- **The zoom is remembered per site**: a site opens at the level you
  last read it at (on by default, switchable).
- **A theme that follows the clock**: a day theme and a night theme with
  the times between them.

## 2026-10-14 — downloads, history and a read-later list

- **Sort downloads into folders** (off by default): Pictures, Video,
  Music, Documents, Archives, Programs and Mods, beside the downloads
  folder. A `.jar` or an `.mrpack` lands in Mods.
- **Open the folder when a download finishes**, as a setting.
- **Download from this page** in the page menu: every picture (including
  the ones that are only a CSS background), every video and sound, or
  every linked file — fetched through the browser's own session, so a
  site that only serves its pictures to someone logged in still hands
  them over. More than five asks first.
- **What a file really is**: the SHA-256 of a finished download, and a
  warning before opening the kinds that run when you open them (.exe,
  .jar, .sh, .AppImage …).
- **Search the history by what was on the page** (off by default): a few
  hundred words of each page you visit, kept on this computer, so a page
  can be found by its contents when its title says nothing. Never from a
  private tab, and never for a site on the never-remember list.
- **Read later** (Ctrl+Alt+D) puts the page on a list and
  **Ctrl+Alt+Shift+D** opens it; choosing one opens it and takes it off.

## 2026-10-14 — a panel beside the page, and game mode

- **A side panel** (Ctrl+Shift+Y) that holds any site next to the page —
  Discord, Amazon Music, Claude, ChatGPT, Modrinth, this page, or
  anything you type. It is a real web view on the same cookie jar, not
  an iframe, so the sites that refuse to be framed are exactly the ones
  it works with, and they are already logged in. The divider is yours
  and the width is remembered; one button sends what is in the panel to
  a tab of its own.
- **Twitch chat** (Ctrl+Alt+W) opens the chat of the stream you are
  watching in that panel, beside the stream.
- **Game mode** (Ctrl+Alt+G): every other tab asleep (its renderer
  handed back, its place kept), everything muted, notification requests
  refused without a card, and the browser itself stepped back a little.
  Pressing it again wakes exactly the tabs it put to sleep.
- **Put the other tabs to sleep** (Ctrl+Alt+Z) on its own, without game
  mode. A tab that is playing something, or that is pinned, is left
  alone.
- **Minecraft servers** (Ctrl+Alt+J): your servers from
  `config["mcServers"]` ("Practice=host:port"), each asked the same
  question the game's own server list asks — online, players, version,
  MOTD and latency. Opt-in watching says so in the corner when one stops
  answering or comes back. It is thirty bytes of the Minecraft protocol
  and no library, and it runs only for servers you listed.
- **Discord: mute** (Ctrl+Alt+Q) and **deafen** (Ctrl+Alt+Y) press the
  buttons in the Discord tab from anywhere in the browser, with the
  Discord tab in the background.

## 2026-10-14 — reading

- **Reader mode** (Ctrl+Alt+R): everything that is not the article is
  taken off the page — the menus, the sidebar, the footer — and what is
  left is set in one column in the theme's own colours. It keeps the
  page's own DOM, so the images, the code blocks and the links all still
  work, and one more press puts the page back exactly as it was.
- **Headings** (Ctrl+Alt+O) lists the page's headings and jumps to them;
  **Word count** says how many words there are and how long they will
  take, for the page or just the selection.
- **Link hints** (Ctrl+Alt+K): a letter on every link and button, type it
  to follow it — Vimium's `f`, without taking a key from any site until
  you ask for it.
- **Read aloud** (Ctrl+Alt+V) reads the selection, or the article, with
  the machine's own voice through speech-dispatcher. Nothing is sent
  anywhere, and it says so plainly when there is no speech program.
- **Highlight the selection** (Ctrl+Alt+B) marks it, keeps it for that
  address, and puts it back on the next visit.
- **The reading switches**, per page: high contrast, a readable font,
  wider text spacing, stop animations, stop animated images, a big
  cursor, and a focus ring that is always visible — plus a smallest text
  size for one site.

## 2026-10-14 — the agent bridge learns fourteen things

New ops (and the same names in `agent.py`), all of them working on tabs
that are not in front and without raising the window:

- **markdown** — the readable part of a page as Markdown, links kept and
  the furniture dropped. What a model should be handed instead of two
  megabytes of HTML.
- **box** — where an element is, whether it can actually be seen, and
  what it looks like; **find** — elements by the words on them, each with
  a selector that works. Together they are "click the Save button"
  without guessing a selector.
- **fill** — a whole form from one selector-to-value map, with the input
  and change events a page listens for.
- **idle** — waits until the page has gone quiet for a while, which on a
  modern site is the only honest "it has finished loading".
- **links**, **tables** — every link (filterable) and every table as rows.
- **console** — what the page logged and what it threw. Errors now reach
  the log at all: the page is asked to turn `window.onerror` and an
  unhandled rejection into a console line, because the engine keeps
  uncaught exceptions to itself.
- **dialog** — what the page's next `alert`, `confirm` or `prompt` gets
  told, and what the last ones asked. Without it a script driving a page
  stops dead at the first `confirm()`.
- **pdf** — the page printed to a file.
- **cookies** — the names, domains and expiry dates of a site's cookies,
  never their values.
- **bookmarks** — search them, or add a page; **downloads** — what has
  been downloaded; **notify** — a line in the corner of the browser, for
  a script to say it has finished without stealing the screen.

## 2026-10-14 — one list of actions, and the mouse

- **A command palette** (Ctrl+Shift+K): every action the browser has, by
  name, filtered as you type, with its key beside it. (Not Ctrl+Shift+P
  — that has opened the password manager here for years.)
- **A cheat sheet** (Ctrl+/): every key there is, on one page.
- **Every shortcut can be changed** in Settings > Keyboard shortcuts,
  with a check that two actions never want the same key, and one button
  back to the usual set.
- Behind all three: the keys are now built from one list of actions
  rather than two dictionaries, so an action added once turns up in the
  keys, the palette, the cheat sheet and Settings together.
- Mouse gestures were built and taken out again: they need a Python
  event filter on the widget the engine draws into, and that crashes
  this PyQt build when the interpreter shuts down (two crashes in six
  runs with it, none in eight without). The same filter is the only way
  to see Alt+click on a link, so that went with it. What is written down
  in FEATURES.md is what was measured.
- **Ctrl+Alt+C** copies "title — address", **Ctrl+Alt+Shift+C** a
  Markdown link, **Ctrl+Alt+F** searches for the selected words, and
  **F6** moves the focus between the address bar, the page and the tabs.

## 2026-10-14 — the small developer tools

- **JSON as a tree** — a JSON response folds, instead of being one long
  line of text; click to open and close.
- **Show as a table** — a CSV or TSV file becomes a real table, quoted
  commas and all.
- **Format this file** — a minified `.js` or `.css` gets its line breaks
  back, and gives them up again on a second press.
- **Page source** in a tab of its own, with numbered lines, taken from
  the document the renderer actually has.
- **Copy this element as** a CSS selector, an XPath or its HTML, for
  whatever is under the cursor; **Pick the colour here** reads the pixel
  under the cursor and copies it as hex, with rgb and hsl alongside.
- **Copy buttons on code blocks**, on any site.
- **Copy as curl** — the page's address with its user agent and language.
- **Servers on this machine** — what is listening on the ports a
  developer uses (3000, 5173, 8000, 8080, 8123 …), each one a click away.
  It connects and disconnects; nothing is requested and nothing leaves.
- **The address bar converts things**: `b64 hello`, `b64d aGVsbG8=`,
  `url Hallo Welt`, `urld …`, `hex AB`, `html <b>`, `ts 1700000000` and
  `jwt <token>` (the header and the payload, not a verification).

## 2026-10-14 — privacy, per site

- **Websites cannot reach the home network.** A page on the internet
  that navigates — itself or one of its frames — to `192.168.x.x`,
  `localhost` or a `.local` name is refused: the router, the printer,
  Home Assistant and the Minecraft servers are not part of the web. On
  by default; one local page may still reach another.
- **Strip tracking from addresses** (off by default): `utm_*`, `fbclid`,
  `gclid` and the rest come off the address before the page is asked
  for. It works on what the browser navigates to, not on every request a
  page makes: blocking at that level needs the engine's request
  interceptor, and a Python interceptor crashes this PyQt build when the
  interpreter shuts down (measured, five times in six). Blocking tracker
  hosts and third-party cookies wait for the same reason.
- **Per site, from the page menu:** no JavaScript, no images, no
  blocking, always open privately, never remember it (nothing in the
  history and nothing in the address bar), clear what it has stored, or
  forget it entirely — cookies, cache, storage, history, permissions and
  its place in the address bar's memory.
- **A privacy report** on the page menu: how many requests were turned
  away and which hosts kept asking.
- **Ctrl+Alt+P — panic.** Everything muted, every tab on a blank page,
  every panel shut, the vault locked.
- **Ctrl+Alt+H — streamer mode**: the address bar's text is hidden while
  you are sharing the screen.
- The work is in `privacy.py`, loaded the safe way: without the file the
  browser starts exactly as before.

## 2026-10-14 — screenshots

- **Ctrl+Shift+S** captures what is on screen, **Ctrl+Alt+Shift+S** the
  whole scrolling page — taken a screen at a time and stitched, with
  everything fixed to the window pinned into the page first so a header
  is not repeated down the picture.
- **This element** captures exactly the thing under the cursor, and an
  area capture takes a rectangle.
- **Password fields are blurred** before the shutter, so a screenshot of
  a login page is safe to paste (Settings > Browsing).
- **Small enough for Discord**: the same picture fitted under the upload
  limit, quality first and size only if it has to.
- **Keep it on top** puts a capture in a small window above everything;
  double-click or Ctrl+C copies it.
- **In a moment** waits 3 or 10 seconds, for a menu or a hover state that
  a click would close.
- Folder, file-name pattern (strftime, `{title}`, `{site}`) and format
  (PNG, JPEG, WebP) are in Settings. The work lives in `capture.py`,
  loaded the safe way: without the file the browser starts as before and
  simply has no capture entries.

## 2026-10-14 — page tools, and the video on it

**On any page** (right-click > Page tools): allow copying and right-click
on a site that blocks them, unpin fixed bars so the window shows the
page, stop everything that moves, expand every "show more" and
`<details>`, make the page editable, mark visited links, a scroll-to-top
button, show a password field as text, freeze the page, and the feeds
the page offers.

- **Links:** open where a redirect wrapper really goes (`google.com/url?q=`,
  YouTube's, Discord's), open a link in a private tab or in another
  virtual browser, copy the link clean, copy its text, or copy both as a
  Markdown link. **Alt+click saves a link** instead of opening it.
- **Copy a link to the selected words** — a text fragment, so opening it
  scrolls there and marks them.
- **Right-click Back or Forward** for the tab's own history several steps
  at a time; **middle-click** does that step in a new tab. Reload's menu
  has "reload without the cache" (also **Ctrl+Shift+R**) and "back to this
  site's first page".
- **Alt+Up** goes one level up the address; **Alt+Shift+Left/Right** follow
  the page's own previous/next link (or count the number in the address);
  **Alt+[** and **Alt+]** jump between headings.
- **The link under the mouse** is shown at the bottom left, with redirect
  wrappers unwrapped, so you see where it really goes (Settings > Browsing).

**Video and sound** (right-click > Video and sound, and the keys):

- **Ctrl+Alt+Space** play/pause, **Ctrl+Alt+Left/Right** seek ten seconds,
  **Ctrl+Alt+Up/Down** change the speed from 0.25x to 16x with the pitch
  kept, on any site's player.
- **Volume above 100%** — up to 400% through a gain node, per tab.
- **Loop a section** (Ctrl+Alt+L: A, then B, then off), **frame by frame**,
  **copy this frame** as a PNG (Ctrl+Alt+S), **copy the link at this
  moment** (Ctrl+Alt+T, YouTube and Twitch style), **jump to live**, and
  **do not start the next video**.
- **Speed and volume are remembered per site**, so a podcast stays at 1.5x
  and one loud site stays turned down.
- **Ctrl+Shift+Space** pauses everything playing anywhere and puts exactly
  those back; **Ctrl+Alt+M** jumps to the tab making the noise;
  **Ctrl+Alt+A** opens a list of every tab that is playing, with
  play/pause, mute and volume for each. **A sleep timer** stops everything
  after 15 to 90 minutes.
- An option for **the mouse wheel over a video to set the volume**.

## 2026-10-14 — the address bar answers back

- **Search keywords.** `yt cats`, `mr sodium`, `gh qtwebengine`, `amz ssd`,
  `w dampfmaschine`, `so segfault`, `cf create`, `mc anvil`, `tw`, `map`,
  `dict`, `aur` — fourteen to start with, and your own in
  `searchKeywords` (any URL with a `%s` in it) over the top of them.
- **The bar works things out itself**, offline, and never sends what you
  typed anywhere to do it: `12*64+3`, `2^10`, `5 in to mm`, `200 c to f`,
  `4 gib to mb`, `time in tokyo`, `kw`, `days until 24.12.`,
  `today + 30 days`, `#ff8800` and `rgb(255,136,0)`. Enter on the answer
  copies it.
- **Suggestions from your own browser first**: a tab that is already open
  on what you typed (Enter switches to it instead of loading it twice),
  your bookmarks, and your history matched on words in any order, not
  only on the beginning of an address.
- **An empty address bar** offers a link you have just copied, then the
  last things you searched for. **Shift+Delete** takes a suggestion out
  of the history for good.
- **`?` or Ctrl+K** makes a search of what follows even when it looks like
  an address. **Alt+Enter** opens it in a new tab. **Ctrl+Enter** finishes
  a bare name with `www.` and `.com`, **Ctrl+Shift+Enter** with `.de`.
- **Paste and go** and **Copy clean address** in the address bar's own
  right-click menu, with **Copy page as** → Markdown link, HTML link, or
  "Title — address". A clean address has `utm_*`, `fbclid`, `gclid`, `si`,
  `ref_src` and thirty other tracking parameters taken off, and keeps the
  ones the page itself needs.
- **On a page:** "Search for …" on the selection, with a submenu for every
  keyword; "Search this site" (`site:` on your engine); and "Search for
  this image", which asks first, because it is the one search that sends
  something you did not type.
- **A results page shows what you searched for** in the bar instead of the
  engine's long address, ready to edit (Settings > Browsing).
- **The zoom level** appears in the address bar when a tab is not at the
  level Settings holds; a click puts it back.

## 2026-10-14 — what you can do to a tab

- **Pin a tab.** It shrinks to its icon, moves to the front of the strip,
  is not closed by Ctrl+W, comes back at the next start, and (as a
  setting) keeps links to other sites out: they open in a new tab
  instead of taking the pinned tab away.
- **Mute a tab** from its own menu or with Ctrl+M, with a mark on the
  tab while it is silent, and **"Play sound only here"**, which mutes
  every other tab.
- **Lock a tab** so it asks before it closes — for a long form or a
  stream you do not want to lose to a stray Ctrl+W.
- **Rename a tab.** The name you give it stays whatever the page calls
  itself afterwards, and across restarts.
- **Duplicate tab** (Ctrl+Shift+D), **close other tabs**, **close tabs
  to the right / to the left**, **close duplicate tabs**, **close every
  tab of this site**, and **group every tab of this site** in one step.
- **Sort the tabs** by site or by title; **copy the addresses** of this
  tab or of every tab, as plain text or as Markdown; **open every
  address in the clipboard** as tabs; **bookmark every tab** into one
  new folder; **reload every tab**, or every tab in a group.
- **Open this page in another virtual browser**, or in a private tab,
  straight from the tab menu — the quick way to see a site logged in and
  logged out side by side.
- **Recently closed**: a list of the last 25 closed tabs in the tab
  menu, not only the last one Ctrl+Shift+T brings back.
- **Ctrl+1 … Ctrl+8** jump to a tab, **Ctrl+9** to the last one, and
  **Ctrl+Shift+PgUp / PgDn** move the current tab along the strip.
- **After closing a tab, go to** (Settings > Browsing): the tab to the
  right, to the left, or the one you were on before.
- **A count of open tabs** after the + , and a setting for what the
  **mouse wheel over the tab strip** does: nothing, scroll a strip that
  is too long, or switch tabs.

## 2026-10-14 — websites look like websites again

- **Pictures keep their own colours.** Every dark theme put a
  `brightness(.94)` filter on every `<img>` and `<video>` on the web;
  that is gone. Sepia and Newspaper still tint and grey their photos —
  that is what those two are — but mildly, and no other theme touches a
  picture at all.
- **Text is checked before it is recoloured.** The site theming used to
  decide a colour from a selector ("every heading gold") or from
  brightness alone, which is how gold headlines ended up on the blue
  tagesschau panel and how Amazon's own light text ended up on a white
  one. Now every colour it writes is measured against what is really
  behind the text: under 4.5:1 it tries another, and text sitting on a
  photo or a gradient it leaves exactly as the site drew it.
- **Coloured buttons keep their colour.** "Add to cart" orange, a red
  error strip, a brand header: a fill with real colour in it is the
  site saying something and is no longer repainted in the palette.
  Cards, panels, table stripes and form fields — the greys and whites —
  still take the theme.
- **Icon fonts are left alone.** The theme's own face is now forced
  only on running text (body, paragraphs, headings, quotes). It used to
  be forced on links, buttons, list items, table cells and form fields
  as well, which took the icon font off anything wearing one — Material
  Icons and Font Awesome glyphs came out as the word "delete" or as an
  empty box — and changed text widths inside boxes that were measured
  for another face, so nav bars and buttons overflowed.
- **A page that paints itself late is noticed.** The pass used to look
  at an element once and keep that first look for ever, so a stylesheet
  that arrived after it (Wikipedia's table of contents), a single-page
  app re-rendering a row or a class landing on scroll stayed in the
  site's own colours — dark text on the dark page. It now tells its own
  work from the site's and reads an element again when the site has
  moved it.
- **Big pages are themed to the end.** It gave up after 8000 elements;
  the GNU bash manual has 19431 and the bottom half of it was raw.
- **The theme's texture stays under the page.** Scanlines, the Game Boy
  bezel, the steampunk brass grid and the vignettes were drawn above
  everything a site can position, dialogs and menus included. They now
  sit above the page and below anything the site puts on top, and the
  vignettes are about half as heavy, so photos near the edge of a page
  are not darkened.
- **No theme changes a site's layout.** Letter-spacing on the whole
  page (C64), padding on headlines (Newspaper) and a button that moved
  under the cursor (Game Boy) are gone; a check in the test suite now
  fails if any theme sets position, z-index, display, overflow, margin,
  padding, transform, line-height or a size on a site element.
- **Auto-darkening is decided in one place.** `page_darkening()` answers
  "nothing, the theme, or Chromium's inversion" for a page, and exactly
  one of the three is ever on, so a page can never be darkened twice.
- Google in light colours no longer turns pictures loaded as CSS
  backgrounds into negatives.
- The theming pass is faster where it matters: an element is queued
  once however often the page mentions it, the page is only re-read in
  full a few times, and it comes back for the next slice through a
  MessageChannel instead of a timer — a tab he has not looked at yet
  used to be themed at 600 elements a second, because Chromium throttles
  timers in a background tab to one a second.


## 2026-10-04 — websites in your theme

- **Websites take on the browser's theme.** Every site is recoloured in
  the palette of the theme you picked, and the character themes bring
  their own face (Terminal glows, Newspaper prints in serif). It is on
  by default and switched in Settings > Appearance > "Theme websites".
- **Right-click a page > "Don't theme this site"** for a site it gets
  wrong; "Theme this site" brings it back. Sites that are dark by design
  and Google (which has its own switch) are left alone.
- On a themed site auto-darken steps aside, so pages are not darkened
  twice; on everything else it works as before.
- Switching it off takes the theme off open tabs at once, without a
  reload. Pages no longer fade in from white as they load.
- Works on sites with a strict security policy, keeps cookie-banner
  backdrops see-through, and keeps up with pages that restyle themselves.
- The engine pane (Ctrl+Shift+E) says so instead of crashing on a page
  nested deeper than it can draw, and is no longer squashed to a strip
  on themed pages.
- The "page stopped responding" message is readable again.

## 2026-10-04 — Update never throws work away

- **Update no longer wipes uncommitted changes in a git copy.** When a
  pull could not fast-forward, it ran `git reset --hard origin/HEAD`:
  uncommitted edits were gone, unpushed commits dropped out of sight, and
  a feature branch was moved onto main - and it said "Updated!". Now it
  stops and says why when there are uncommitted changes, resets only onto
  the branch's own upstream, and keeps the old version as a branch
  `update-backup-<time>` first.
- The agent bridge socket is owner-only (0700) whatever the umask, and
  its `wait` answers no-such-tab instead of hanging when the tab closes.
- Widevine: WIDEVINE_PATH and Chrome's own updated copies are used again
  instead of being dropped when the proxy flags were installed.

## 2026-10-04 — the bug sweep (from the Windows edition)

- **Logins survive closing the browser.** It used to end itself before
  Chromium had written its cookies to disk (it does that only every
  thirty seconds or so), so whatever you had just signed in to was
  forgotten at the next start. The cookie jars are now closed properly
  first.
- **No more see-through window.** Every look made the window
  translucent, and Windows does not blur what is behind one: the
  desktop showed straight through, with a strip under the tabs that
  filled with leftover junk. The window is solid on Windows now, Liquid
  Glass included — it keeps its shapes on the theme's own base.
- **Themes are readable again.** Most of the "unreadable" was text
  drawn over the desktop through that hole. The browser also uses one
  style of its own on Windows now, instead of Windows 11's, which mixed
  light system colours into dark themes.
- **Search suggestions no longer run into each other.** The highlighted
  row stands out, the scroll bar is dark, and the last row is no longer
  cut off.
- **Update works.** A fresh install did not know which version it was,
  so it always said "Update available" and "Updated!" changed nothing;
  it now checks its own files. The check no longer uses GitHub's API,
  which stopped answering after sixty checks an hour from one network.
  An update is written beside the old files and swapped in, so an
  interrupted one cannot leave a broken browser behind.
- **Saved passwords are no longer destroyed on Windows.** Windows
  quietly turned every line-feed byte in the password files into two
  bytes, so after a restart the vault read as empty or the master
  password was refused. Fixed — and a vault damaged that way is
  repaired the next time it is opened, so passwords that "vanished"
  come back, as long as no password was saved since.
- **A lost password key no longer costs the vault.** The vault it
  belonged to is put aside as passwords.json.unreadable-… instead of
  being written over, so restoring the key from a backup still opens it.
- **No more crash when a site joins a call** (Meet, Discord): a
  Linux-only option ended the browser on the spot.
- **A website can no longer install a plugin without asking.** A
  download named *.user.js went straight into the plugins folder and ran
  on every site from then on. You are asked first now, and No saves it
  as an ordinary download.
- **Your data files are written safely.** Settings, history, bookmarks,
  downloads and known sites are written beside the old file and swapped
  in, so a crash or power cut mid-save leaves the old file rather than
  half of one; a file that cannot be read is put aside
  (name.corrupt-…), not silently replaced with nothing.
- **Open tabs survive a crash.** They are saved every thirty seconds,
  not only when the browser closes normally.
- **An unexpected error no longer makes the window vanish.** The
  browser keeps going and writes what happened to crash.log in its data
  folder.
- 1Password: names and passwords with umlauts are no longer garbled, and
  no console window flashes up on every call.
- A second Windows user on the same PC can open the browser while the
  first has it open.
- Downloads go to your real Downloads folder, even when it was moved to
  another drive.
- install.bat makes the shortcut start the same Python it installed
  into; with two Pythons on the PC the shortcut used to do nothing.
- "Open in player" finds VLC where Windows installs it.
- Crash detection works on Windows.
- **Esc leaves video fullscreen.** It reached the video and the window
  stayed fullscreen; closing or leaving that tab stranded the window
  with no tabs and no address bar.
- **Shift+Tab moves back through a form again.** It was taken for
  switching virtual browsers, which also closed Settings mid-form. That
  is Ctrl+Alt+PgDown / Ctrl+Alt+PgUp now.
- **Pop-ups need a click.** Any page could open tabs on its own.
- The address bar understands localhost:3000, 127.0.0.1:8000, router
  addresses, http://… and file:///… typed out, and a Windows path
  pasted from Explorer — instead of searching Google for them.
- Opening a new tab and closing it at once no longer crashes the
  browser.
- A link opened from a tab in another virtual browser lands in that
  browser instead of as an empty tab.
- Renaming a group keeps it in its own virtual browser; "Add tab to
  group" only offers the tab's own browser's groups.
- Closing the last private tab no longer kills its downloads, and
  closing a virtual browser with private tabs forgets their cookies.
- A permission question goes away with the tab that asked it.
- Picking a suggestion with Enter loads the page once, not twice.
- **A proxy profile with a bad port can no longer stop the browser
  starting**, and picking a proxy profile in Settings selects it
  instead of deleting it.
- Frutiger Aero: the bottom of the Settings sidebar and footer are
  readable again.
- One broken address in the history no longer hides every older entry;
  the time column no longer wraps in 12-hour locales.

## 2026-09-18 — Save any image

- **Right-click → *Save image* on anything drawn under the cursor.** The
  engine's own entry only appears on a bare `<img>`; this one looks at the
  whole stack under the pointer (`IMAGE_AT_POINT_JS`) and takes the first
  picture in it: an image under a transparent overlay, a `<picture>`, a
  video poster, a CSS background, an inline SVG, a canvas. Things with an
  address download through the engine as usual; a canvas or inline SVG has
  none and is written straight into the download folder, listed like a
  printed PDF. A spot with no picture says so in a tooltip.
- **`Shift` + right-click always opens the browser's menu**, even on sites
  that swallow the gesture to keep their pictures (`FORCE_MENU_JS`, capture
  phase on the window, every frame). A plain right-click is still the
  site's.
- `test_saveimage.py` covers all of it and is in `tools/runall.sh`.

## 2026-09-11 — An agent bridge: scripts can drive the tabs

- **A second local socket, `browser-agent`, lets a script on this
  machine drive the browser** (`agent_bridge.py`, client `agent.py`).
  One JSON request per line; open/close/select/nav a tab, run JS, read
  text or HTML, wait for a selector, click, type (native-setter inputs
  and contenteditable editors both react), press a key, scroll,
  screenshot, or ask for the browser's own restart. Everything works on
  background tabs and never raises the window: the point is that an
  assistant can use the web without taking the screen away from whoever
  is at the PC. `agent.py chatgpt "..."` is the one composite command —
  it keeps a hidden chatgpt.com tab and returns the finished answer.
- Off switch: `"agentBridge": false` in the config, or `BROWSER_NO_AGENT=1`.
  The socket is user-owned; it is not reachable from the network.
- `test_agent.py` (offscreen, scratch data, its own socket name) covers
  the whole protocol and is part of `tools/runall.sh`.

## 2026-08-14 — The browser says when a tab is on a call

- **A call in a tab is now announced to the rest of the machine.** While
  at least one tab holds a live microphone track, the browser keeps a
  file at `$XDG_RUNTIME_DIR/browser-call.on` (the temporary directory if
  there is no runtime one) and refreshes its timestamp every five
  seconds; it is removed when the last capture ends, when the capturing
  tab closes, and on the way out. Nothing is written *into* it — not the
  site, not the tab, not the number of tracks. Its existence is the
  whole message, and the timestamp is there so that a browser killed
  outright cannot leave a lie behind: anything reading it treats a file
  older than fifteen seconds as over.
  - Why: a desktop that mixes browser audio into a virtual microphone
    (to share a song into a call) feeds the call's own audio back into
    the microphone when the call is in the browser, and echo
    cancellation then eats the speaker's voice. The audio side can stop
    sharing while a call is up — it only needed to be told.
  - How: the engine has no per-page "is it capturing" to ask, so
    `getUserMedia` is wrapped in the page's own world — both the modern
    one and the callback-shaped one the engine still carries — and every
    audio track it hands out is counted as live until it ends, is
    stopped, or is replaced by a clone of itself. The wrapper is
    additive and nothing else: the original runs, with the original
    arguments, and its promise comes back with the same stream or the
    same error; the page's own `stop()` still runs, and runs first. Each
    wrapped function is a proxy of the one it replaces, so it carries
    the same name, the same arity and the same own properties a native
    method has — the one visible difference is that a proxied function
    prints without the method's name inside its `[native code]` string.
    Everything the wrapper uses after the page is allowed to run — the
    dispatcher, the listener, the promise's `then`, the `readyState`
    and `kind` accessors — is taken at document creation, before a line
    of the page's own script has run, so a site cannot hand itself the
    wrapper's internals or lie to it about its own microphone: a page
    holding the microphone cannot make this browser believe it is not.
    The count crosses to the browser in an isolated world, on a DOM
    event whose name is a fresh random token each run.
  - What this deliberately does not promise: a page can create an
    iframe of its own, replace that frame's dispatcher before the
    wrapper reaches it, and read the token out of the frame as soon as
    the frame captures anything — and with the token it can claim a
    call it is not on, or drop the count on one it is. Only for its own
    tab, and only for the flag: no other tab is reachable and nothing
    about the person using the browser is in the file at all. It is not
    fixable inside this design (the two worlds meet on the page's own
    DOM, so any rendezvous the wrapper can use, a page that owns the
    frame can eventually listen for), and the fix that would work —
    refusing to count in frames the embedder can reach into — would
    trade a nuisance for a real call going unnoticed, which is the echo
    this exists to stop. So it is written down instead.
  - Every cookie jar carries it, including a private tab's — a
    microphone held there is still a microphone held — and every frame,
    because a meeting is very often in an iframe.

## 2026-08-13 — A denied permission is not a life sentence

- **Reloading a page lets it ask again.** A "no" to a microphone, camera
  or notification card used to hold for the whole run of the browser —
  one mis-click and only a restart could take it back. Now the answer
  lasts until you reload: the toolbar button, Ctrl+R, F5 or the context
  menu all hand the site its questions back. Only your reloads count — a
  page reloading itself gets nothing — and only denials are forgotten;
  an "always allow" you granted stays granted.
- **Screen sharing actually shares.** The engine ships with screen
  capture switched off, and the way it says no is cruel: the picker and
  the compositor's dialogs all appear and work, and only after the last
  of them is answered does the stream die ("AbortError: Invalid
  state"). The capture switch is now on; the picker and the site's own
  controls still decide what is shared, this only stops the engine
  vetoing everyone at the finish line.

## 2026-08-11 — Looks: the browser in four shapes

- **A look is what shape the browser is, the way a theme is what colour it
  is.** There are four, in Settings → Look, and the setting is orthogonal
  to the theme: every look works with every one of the palettes, because a
  look owns geometry and never a colour. Switching one lands the way
  switching a theme lands — the window, the furniture, the cookie jars and
  every one of the browser's own pages that is already open, all at once,
  with nothing restarted.
  - **Classic** is the default and is the browser exactly as it was. It
    builds no widget and adds nothing at all to the stylesheet, so
    "unchanged" is enforced rather than promised — a test asserts the
    sheet is byte for byte the theme's own.
  - **Taskbar** puts a strip along the bottom of the window: a start
    button, your pinned sites, a `+` that pins the page you are on, and a
    clock. A pin whose site is already open is underlined, and clicking it
    brings that tab forward instead of opening the site twice. The start
    button opens a search box over a grid of the pins, which is the shape
    Windows 11 uses.
  - **Dock** floats a rounded island over the page with the same pins on
    it, magnifying under the cursor, and rounds and loosens the rest of
    the chrome to match. It also carries a now-playing widget: when a tab
    is making a sound, its title appears there and the three transport
    buttons work the site's own play, pause and skip.
  - **Circle** turns the start page into a ring — the search box in the
    middle, the quick links orbiting it, the mouse wheel turning them and
    the labels staying upright as they go. The caret still lands in the
    search box, as it always did.
- **Pinned sites are the start page's quick links.** One list, not two:
  pin from any page's right-click menu, from the `+` on the taskbar, or by
  adding a quick link on the start page, and the other places show it
  immediately — an open start page redraws without a reload. Only http(s)
  addresses are ever pinned, and never from a private tab.
- **A 115th theme: Frutiger Aero.** Deep sky, aqua glass and a white
  highlight down every panel — the y2k look, on the With character shelf.
  It is an ordinary palette in every other respect, so it works in all
  four looks like the rest of them.

## 2026-07-30 — Update says what is wrong

- **The Update button on a copy unpacked from a zip now says so**, instead
  of showing you a sentence about filesystem boundaries. A zip has no link
  back to GitHub, so there is nothing for the button to pull; it tells you
  that, and tells you the two ways to fix it — take the newest zip, or
  replace the folder with a clone.
- It no longer starts git at all in a folder that is not a working copy.
  That mattered for more than the message: git run inside such a folder
  hunts *upwards* for a repository, so a copy unpacked inside one — a
  Downloads folder that happens to sit under a checkout, say — could have
  had the wrong repository pulled underneath it.

## 2026-07-29 — The Favourites panel keeps its bottom row

- **The buttons along the bottom of the Favourites panel are not cut in
  half any more.** In a window with less room under the folder button
  than the panel wanted, the panel was drawn at the height its list
  asked for and then simply ran off the bottom edge of the window,
  which cut whatever was down there — usually straight through the
  middle of the letters on **Remove bookmark**, so the word was there
  but the lower half of it was not. The panel now measures the room it
  actually has and never asks for more than that, and it measures again
  every time the list under it changes rather than only when it opens.
  That last part is what made it turn up when it did: bookmarking the
  page you are on from the panel adds a row *and* changes that button
  to say Remove, so the panel grew past the edge at the very moment the
  new wording appeared on the button being cut.
- **A panel that has to be shorter than its list stops at a whole row.**
  It never ends halfway down one, because a row sliced through the
  middle looks exactly like text with its bottom cut off, which is the
  thing being fixed and not a thing to move somewhere else.
- **A row of the list grows with the writing in it.** Its height had
  been nailed to thirty pixels, which is right for the font it was
  drawn against and wrong for any larger one — a fixed height does not
  grow, it cuts. It is now a floor rather than a ceiling: the same
  thirty pixels at the size everyone sees, and taller when the writing
  is taller. Nothing looks different today; a bigger font later will
  not lose the tails of its g's and its ß's.
- There is a suite behind all of this now. Every text row of the panel
  — the title, the hint, the search box, the three buttons and the rows
  of the list — and every entry of a row's ⋯ menu is measured against
  the line its font actually draws, at three font sizes, in German
  where the words are longest and the umlauts sit highest; and the
  pixels are read back to check that nothing is drawn against the
  bottom edge of its own box. The card is measured against the window
  at five window heights and four collection sizes.

## 2026-07-29 — a master password

- **The passwords can be locked with a passphrase of your own, and
  until now they could not.** What was there before is worth saying
  plainly: the saved passwords were scrambled with a key kept in a file
  lying next to them, so anything running under your computer account
  could read both and therefore read the lot. Switch a master password
  on and the key stops being a file. It is worked out from the
  passphrase you type, every time, and there is nothing on this
  computer that can produce it while the vault is shut.
- **If you forget it, your passwords are gone.** There is no reset, no
  recovery key, no back way in, and nobody — not you, not the browser,
  not whoever wrote it — can get past it. That is not an oversight to
  be fixed later: a recovery key kept on this computer would be a
  second key to the same lock, sitting next to it, which is exactly the
  thing this feature exists to get rid of. The box that switches it on
  says so before you can switch it on, asks for the passphrase twice,
  and offers to export your passwords first so that a way back is
  something you chose knowingly.
- **Nothing changes until you ask for it.** It is off, and an install
  without a master password behaves in every respect the way it does
  today. It is under **Settings → Passwords** at any time, and **setup
  now asks about it on a page of its own** — the seventh of nine.
  It gets a page rather than a switch in a list because it is the only
  choice in setup you cannot take back afterwards, and that is worth
  stopping for. Setup only offers it on an install that has not got one
  already: changing the passphrase needs the old one, and that question
  belongs in Settings.
- **If the password manager is switched off, that page asks nothing.**
  It says there is nothing to lock, points you one step back if you
  want it, and lets you carry on.
- **Set in setup, it is in force the moment you finish.** Your saved
  passwords are sealed with it from then on and the key file is gone.
  The browser stays unlocked for that session, so the first login you
  make can still be offered for saving, and locks itself after fifteen
  minutes of not using your passwords.
- **Locked, the browser fills nothing and says nothing about it.** No
  sign-in form is filled, no account is listed, the chooser lists
  nothing, nothing is offered to be saved, and nothing at all is put
  into any page — so a website cannot tell a locked vault from an empty
  one. It does not nag either: no page ever raises the box, because a
  browser that asked on every login form would be asking six times a
  morning, and that is how people learn to click things away without
  reading them. You unlock when you want it: **Ctrl+Shift+L**, opening
  the password manager, the **@** account chooser, or Settings.
- **The passphrase is typed into a window of the browser’s own**, never
  into a page. A page that asked for your master password is a page a
  website could one day draw a convincing copy of.
- **It locks itself again after fifteen minutes** of the vault not
  being used, which you can set to anything from a minute to an hour,
  or to never. Ctrl+Shift+L shuts it there and then.
- **You can change the passphrase** without re-entering a single
  password, and switch the whole thing off again with everything still
  in it. Both directions survive being interrupted: the vault file is
  only ever replaced whole, in one step the filesystem either does or
  does not do, so a power cut in the middle leaves the file it started
  with rather than half of each.
- **With 1Password as the store,** a master password guards this
  computer’s way in rather than 1Password itself — nothing here could
  lock that. The service-account token is encrypted along with the
  vault, so a locked browser cannot speak to 1Password at all, and the
  token file on its own is unreadable.

## 2026-07-29 — Favourites, and folders inside folders

- **There is a folder in the toolbar now, and everything you have
  bookmarked is behind it.** Click it and a panel drops down: a title,
  a search box, and one list of everything you have kept. It is the
  button Edge calls Favourites, in the place Edge keeps it — just to
  the right of the address bar — because that is the browser some of us
  learned bookmarks in and there is no reason to make anybody learn
  them twice. `Ctrl+Shift+F` opens the same panel.
- **A folder opens where it is.** Click one and the list grows
  downwards to show what is inside it; click it again and it folds
  away. Nothing flies out sideways. A menu whose folders open sideways
  makes you hold the pointer inside a narrow corridor the whole way
  across, and one slip shuts the lot and you start again — which is a
  fiddly game at the best of times and an unkind one if your hands are
  not steady. This one stays where you put it, and a missed click costs
  nothing.
- **Type in the box at the top** and the list narrows to what matches,
  by name or by address, opening the folders that hold a hit so you can
  see where they were. Empty the box and everything goes back exactly
  as you had it.
- **Folders can go inside folders now**, as deep as you care to file.
  Before this they could not: every folder sat at the top level, and
  the browser quietly put one back there if you ever tried. Travel →
  Hotels → Vienna works, and so does whatever shape your own life is.
- **Renaming happens in the row itself.** No box in the middle of the
  screen to understand — the name turns into something you can type
  over, and Enter is the end of it. A new folder arrives that way too,
  already waiting for its name rather than sitting there called "New
  folder" for you to work out how to change later.
- **Every row has its own ⋯ at the right-hand end**, and it is always
  there rather than appearing when you happen to hover over it. It
  opens everything that can be done to that row: open it, put this page
  in it, make a folder in it, rename it, move it somewhere else, throw
  it away. A right-click on the row does the same, for anyone who has
  the habit — but nothing lives only there.
- **Drag things where you want them.** Pick a bookmark up and drop it
  into a folder, out of one, or between two rows to change the order.
  Folders can be dragged into folders too — never into themselves, and
  the browser will not draw a landing place for a move it is not going
  to allow. Dropping *into* a folder and dropping *between* two rows
  are different things, so they look different: a box around the folder
  for one, and for the other a line that starts where the rows it sits
  between start, so you can see which folder it is going into. The list
  scrolls itself if you drag near the top or the bottom of it, and
  letting go somewhere that means nothing does nothing.
- **You never have to drag.** Every row's ⋯ has **Move to folder** on
  it, with every folder listed and stepped in. Dragging is quicker if
  your hand is steady and the menu is there if it is not.
- **Bookmark this page, into the folder you choose.** The button along
  the bottom of the panel puts it at the top level, like the star and
  `Ctrl+D` always did; a folder's own ⋯ puts it in that folder. Either
  way, a page you had already bookmarked somewhere else is moved rather
  than copied, and the row it landed on is picked out so you can see
  where it went.
- Deleting a folder takes everything under it — folders inside it and
  their contents too — and says how many things that is before it does
  anything. Nothing is ever left pointing at a folder that has gone.
- **Nothing sits under the address bar any more.** The bookmarks bar
  used to appear by itself as soon as you had one bookmark. It does
  not: the folder button holds the whole collection, and a strip
  showing you the top level of the same thing is a second answer to a
  question that already has one, costing a row of the window for ever.
  `Ctrl+Shift+B` and the switch in **Settings → Toolbar** still bring
  it back, and if you had already switched it on it stays on — only
  the never-answered case changed.
- **The bookmarks bar itself is unchanged** for anyone who wants it.
  Its folders still drop their contents down as menus, which is what a
  bar wants, and they have grown New folder, Rename and Delete where
  you can see them. The bookmark manager now draws folders inside
  folders and has a **New folder** button beside every one of them.
- A `bookmarks.json` from before any of this loads exactly as it was.
  One edited by hand into a circle — a folder inside a folder inside
  the first one — no longer has to be right: the browser unties it on
  the way in, puts the tangle back at the top level and loses nothing,
  rather than walking round it for ever.
- The Favourites button ships switched on. **Settings → Toolbar** and a
  right-click on the toolbar can take it away again like any other
  button.

## 2026-07-29 — Zoom from the keyboard, and a tab that keeps nothing

- **Ctrl + and Ctrl − zoom the page, Ctrl 0 puts it back.** It steps
  the way browsers step — …67%, 80%, 90%, 100%, 110%, 125%… — fine
  where you are actually reading and coarse out at the ends, from 25%
  all the way to 500%. The level appears for a moment along the bottom
  of the window so you can see where you are, and see that Ctrl 0 did
  something.
- **Holding Ctrl and turning the wheel** climbs the same ladder. That
  one was already the engine's own doing, on that very ladder, and it
  is left to it — it lands where the wheel lands, which is more than
  this browser could promise, and a touchpad that reports the wheel in
  small pieces is its problem and it is good at it. What is new is that
  the browser notices: a tab you have wheeled keeps that size when you
  follow a link, Ctrl + carries on from there, and Ctrl 0 and the
  slider still reach it.
- **Zoom belongs to the tab.** Blowing up a comic strip does not blow up
  the mail tab next to it. Ctrl 0 goes back to the level **Settings →
  Appearance → Page zoom** is set to, and moving that slider still puts
  every tab there — so the number in Settings and the number a tab sits
  at can never drift apart.
- The zoom keys are about the page you can see. With Settings, history,
  downloads, bookmarks or the password manager open over the top of it,
  they do nothing at all: zooming the page behind a screen you cannot
  see past would look like the browser had ignored you. Ctrl+wheel
  inside one of those zooms the page you are pointing at and never the
  tab behind it, and it is back where the slider put it the next time
  you open it. The browser's own pages are not zoomed a tab at a time —
  they sit at whatever the Page zoom slider says, and move with it.
- **Ctrl+Shift+N opens a private tab**, and it is also in the menu you
  get by right-clicking a tab. It says **Private** next to the address
  bar — wherever you have moved the address bar to — wears a white line
  and a mark in the tab strip, and the window says it in its own name
  for as long as one is open.
- **A private tab leaves nothing behind.** No history. No entry in the
  address bar's suggestions, and nothing you type in it is sent off to
  be guessed at. No cookies or site storage once the last private tab
  closes — they were never written down in the first place, they only
  ever lived in memory. No saved password, and none offered: the
  password manager does not reach into a private tab at all, neither to
  fill nor to ask. The account chooser stays away too — the `@` in the
  address bar is gone, Ctrl+Shift+M does nothing, and no saved name is
  so much as read. A file you download still lands where files land,
  but it is not written into your downloads list — nor is a page you
  print to PDF out of one, and a userscript will not install itself out
  of one either. No favicon kept. It is never saved as a tab and never
  comes back at the next start, and Ctrl+Shift+T will not reopen it.
- Two private tabs are one place: a login in the first is still a login
  in the second, and a normal tab cannot see any of it. Close the last
  one and the whole thing is thrown away. A microphone or a camera you
  allowed in a private tab is forgotten with it, and one you allowed
  before cannot arm itself in one.
- Ctrl+D still saves a bookmark from a private tab. Asking for one is
  you saying "keep this", the same as asking for a download — what a
  private tab refuses to keep is the record it would have kept without
  being asked.

## 2026-07-29 — passwords a newer version saved

- **An older copy of the browser can no longer wipe your passwords.**
  If a newer version had saved them in a way this one does not
  understand, this one used to read the file as *no passwords at all*
  — and then the next time it saved anything, it wrote that nothing
  over the lot. Silently, with no error and nothing to undo. It now
  recognises a file it cannot read, refuses to touch it, and says so:
  nothing is shown and nothing is saved until you open it with the
  version that wrote it. Nothing is lost in the meantime.
- **Why this matters even though you only have one browser:** the
  Windows edition is rebuilt from the Linux one every so often, so for
  a while the two are not the same version — and going back to an
  earlier one, for any reason, used to carry the same risk.

## 2026-07-29 — a box to say which account

- **Two accounts on one site is no longer a coin toss.** With a work
  and a private Microsoft account saved, the browser filled whichever
  one you had used last and there was no way on the page to say you
  meant the other. Now, when more than one saved login matches the site
  you are on, the browser asks: a small panel listing the accounts by
  name, and the one you point at is the one that fills. One saved login
  is not a choice, so nothing about those sites changed — they fill on
  their own exactly as they always have.
- **Nothing goes into the form until you have chosen.** Not the
  password, and not the e-mail address either. While two accounts are
  saved for a site there is no answer to guess at, so the browser stops
  guessing: the sign-in form you are looking at is empty, and it stays
  empty if you dismiss the box without picking anything. Choosing is
  what fills it, both boxes at once.
- **The list is the browser's own window, not part of the page.** This
  is the whole reason it looks the way it does. A list of your accounts
  drawn into the page would be readable *by* the page, and then simply
  putting a sign-in form on screen would tell a site every account you
  keep there — before you had chosen, and whether or not you meant to
  sign in at all. The names never enter a web page: only the one
  account you point at crosses, and only to the site it was saved for.
- **Pointing at a name is the gesture that unlocks the password.** The
  rule that a saved password only reaches a page after you have really
  touched something is untouched — the touch is now a click on a panel
  of the browser's, which no website can reach, move, cover or fake.
  Nothing on the panel but the names: no password, no strength, no
  two-factor code, nothing worked out from a secret.
- **It also comes when you ask for it**, from the **@** in the left of
  the address bar or with **Ctrl+Shift+M** — after you have dismissed
  it, or to switch account later on the same page. The @ is only ever
  in the bar when that site really does have more than one account
  saved.
- **Two-step sign-ins work the way they read.** Microsoft asks for the
  e-mail on one screen and the password on the next, and swaps the form
  without ever reloading the page — the case that had been biting. The
  account you pick on the first screen is treated exactly as one you
  typed yourself, so the second screen, which has no e-mail box on it
  at all, still answers with that account and no other.

## 2026-07-28 — Settings, laid out

- **Settings looks designed now.** It was a column of outlined boxes
  all the same size, with headings floating above them in a type so
  small they read as captions rather than titles — everything one step
  apart from everything else, and nothing saying what belonged with
  what. Chrome's settings were the model for the fix, but only for the
  shape of it: settings that belong together are one raised card with a
  name on it, the hairlines run *between* the rows instead of drawing a
  box round every single one, the label and its plain-language line sit
  left with the control hard right down one axis your eye can run down,
  and the whole page was given room to breathe. Chrome's blue, its
  typeface, its rounded corners and its metrics were left where they
  were. This is his browser laid out properly, not Chrome in a
  Catppuccin coat.
- **There are four sizes of type doing four jobs.** The section title,
  the title of a card, the label of a row and the line of description
  under it. Before there were two sizes covering all four, which is
  most of why the page read as unfinished — a card heading was
  *smaller* than the row labels underneath it.
- **The search box moved out of the rail and across the top of the
  content**, where you are already looking, with "All settings" and the
  keyboard line beside it instead of stacked underneath. It sits just
  outside the pane it filters, on purpose: a search that matches
  nothing takes the pane away, and a search box that disappears the
  moment you mistype is one you cannot correct the typo in.
- **Not one new colour went in.** Every value on the page is still a
  palette token, so all 114 themes repaint the new cards exactly as
  they repainted the old boxes — a card is the same island colour the
  browser's own chrome uses, which on a light theme comes out as white
  cards on a grey page and on Mocha as his black-on-black. A colour
  written as a literal is the bug that made the Brave card a black box
  on light themes, and nothing here reintroduces it.
- **An empty "Not shown" list on the Toolbar page takes its card with
  it** rather than leaving an empty frame behind, now that the heading
  lives inside the card instead of floating above it.

## 2026-07-28 — Settings stops flashing

- **Settings no longer appears, vanishes and appears again.** Opening it
  a second time showed you the page for a moment, then your wallpaper
  through the gap where it had been, then the page once more. The pane
  was loading the whole document again on every open — and a load
  throws away what is on screen the instant it starts, so the page you
  had just been shown was taken down and rebuilt in front of you. The
  first open of a session was the only clean one, because that one had
  nothing to take down. It now keeps the page it already has and only
  loads again when something it shows has actually changed: a download
  that finished, a bookmark you added, a page you visited, a setting
  saved from somewhere else. Same for History, Downloads, Bookmarks and
  the password manager.
- **And the browser's own pages load once instead of twice.** Settings,
  the start page and the other four were asked for, refused, and asked
  for again — a whole extra trip through the engine, spent only so the
  page could be handed the right bridge on the way in. It is told which
  page it is opening before it opens it, so the first attempt is the
  one that arrives. Websites are unaffected: they are still refused the
  first time they try to reach across that line, and still never get
  the bridge.

## 2026-07-28 — a login that changes address is still your login

- **The other account's password could fill step two.** Sign-ins that
  ask for the e-mail on one screen and the password on the next often
  change host in between — signin.example.com hands you to
  account.example.com — and the browser was throwing away the account
  you had chosen at exactly that moment. Step two, which has no
  e-mail box on it and so nothing on screen to say whose box it is,
  was then read as a page asking for a password out of nowhere and
  filled with the newest password saved for the site. If you had
  cleared the box and typed a second account, that is somebody else's
  password, sent under the name you typed, into a session the site had
  just opened for it. It went out on the wire on one click.
- **The account you chose now reaches as far as the password does, and
  not one host further.** It carries to a subdomain, to a sibling that
  shares the same saved login, and from http to the site's https — the
  same steps the vault would have carried the password across anyway —
  and step two fills the account you chose, or nothing where you have
  nothing saved for it. An empty box is a nuisance; a stranger's
  password is not.
- **And nowhere else.** What the browser remembers is a name, and a
  name is only ever whatever some page wrote in a box. Off the site,
  it is not consulted at all: a page in the middle of a redirect chain
  cannot substitute one of your accounts for another and have the
  honest site's password step hand over the one it picked. Such a page
  is a fresh page, and fills from what is saved for it, exactly as
  before.
- **A password saved after a hop within the site is filed under the
  account you chose** instead of under a blank name, which is a row
  that could never have filled anything. After a hop off the site it
  is filed under no name at all, which is the honest answer.
- **Forty-three new checks** drive real sign-ins across sibling
  subdomains and through an open redirector, with real typing and real
  clicks, and watch both what reaches the page and what reaches the
  wire.

## 2026-07-28 — the toolbar tells everyone

- **A button on the toolbar can be switched off again.** Clicking a row
  in the Toolbar list moved the button up the bar instead of taking it
  off — and so did clicking dead centre of the switch itself, which is
  the one place aiming at it should have worked. The row is a `<label>`,
  and a `<label>` that is not told which control it belongs to takes the
  first one inside it. The up and down arrows sat ahead of the switch,
  and a `<button>` counts: the row belonged to the up arrow, so nothing
  you could hit with a mouse ever reached the switch. Every button
  already on the bar was stuck there unless you found it with the Tab
  key. The row names its switch now, and the arrows have moved to the
  far left of the row, the whole width of it away from the switch —
  reordering is a thing you aim at, not a thing you land on.
- **A row that cannot be switched off looks like one.** Back, forward,
  reload and the address bar had the same lit switch as everything else
  and simply ignored you. Their switch is dimmed, and clicking the row
  says what it will do instead: you can move it along the bar, but not
  take it away.
- **Settings no longer undoes a button you added from the right-click
  menu.** The Toolbar list read the row once, when the page opened, and
  wrote that whole list back every time you flipped a switch on it. So
  a button ticked on from the menu with Settings open was drawn
  unticked on the page — the switch said the opposite of the truth, and
  flipping anything else took the new button straight back off the bar
  and out of the config. The page is told when the row moves now, the
  same way the downloads and bookmarks pages are told, and a switch
  sends the one button it is about rather than its own copy of the
  whole order.
- **Switching Vault Password off takes the key button with it.** The
  button stayed on the bar with nothing behind it — it did nothing when
  clicked, and it had vanished from both the right-click menu and the
  Settings list, which are the only two places you could have taken it
  off from. There was no way to be rid of it short of a restart. It
  leaves the moment the vault does, and comes back the moment the vault
  does.
- **The star's tooltip changes language when you do.** Every other
  button was re-labelled on the spot; the star was left until the next
  time you went somewhere, because its tooltip says "Bookmark this
  page" or "Remove bookmark" and only the star itself knows which.
- **Setup tells you about a bad start-up address before it moves on.**
  Typing an address the browser cannot make sense of and pressing Next,
  rather than Save, walked you to the next step and put the complaint
  on the page you had just left, where nobody would ever see it. Next
  now waits for the browser to rule: a refused address keeps you on the
  step, under the box it is about. Pressing Next again goes — you are
  told once, not held there.

## 2026-07-28 — a light theme all the way down

- **A light theme no longer leaves the websites dark.** Auto-darkening
  is switched in two places — on the cookie jar, and on the page — and
  the page is the one that wins. Picking a light theme was switching it
  off on the jar and nowhere else, so every tab you had, every tab you
  opened and every tab after a restart came up with a darkened website
  inside a white browser. One question is asked in both places now.
- **And switching theme fixes the tabs you already have.** The page-side
  switch used to sit where it was until you navigated, so a browser you
  had just made light stayed dark until you went somewhere. Every tab
  and every pane is re-asked the moment the theme lands.
- **The quiet colours are a ladder again.** Making every one of them
  readable meant raising each until it cleared 4.5:1 — and a floor is
  where a colour stops, so five of them stopped on it together.
  Solarized Dark had its whole hierarchy inside four RGB units and a
  greyed-out menu entry 1.004:1 away from a live one; twenty themes had
  the hint under a field and the caption beside it as literally the
  same colour. Each rung now also has to stand a step clear of the one
  below it. Nothing got quieter to make room — the step only ever
  pushes a colour further from the background — and Catppuccin Mocha,
  which is the browser as it was drawn, comes out untouched.
- **The theme picker stopped arguing with itself.** Picking a theme
  wrote past the snapshot Settings redraws itself from, so the next
  redraw put the old theme's tick and the old theme's name back while
  the browser sat there in the new one. It goes through the same door
  every other setting goes through now.
- **A corrupted theme name no longer stops the browser starting.** The
  theme is read out of the config before there is any window to show an
  error in; a hand-edited file with a list where the name goes took the
  whole launch down. Anything that is not a name it knows falls back to
  the default.
- **Settings says so when a part of it will not draw.** The stages of
  the draw were each guarded, but the calls that start them were not —
  so one unreachable bridge call threw before the first guard and left
  no theme picker, no plugin list, no password summary and no red line
  to say why. The guard goes round the call now, and the page always
  ends up drawn.

## 2026-07-28 — the tab that was not there in the morning

- **A tab you opened and went straight to a page in is kept.** Press
  Ctrl+T, type an address, read the page, leave it there overnight —
  and in the morning the tab was gone, with no message and nothing to
  get it back with. A fresh tab is marked "opened, never taken
  anywhere" so that an empty tab is not written into the session and
  handed back at every launch, and the browser worked out where such a
  tab had come to rest from the first page that arrived in it. Type
  fast enough and the first page that arrives is the one *you* asked
  for: the browser filed your destination as "where an empty tab
  rests", and never counted the tab as yours again. It now reads that
  off the address the new tab was opened on and the navigations that
  follow from it, so a page you went to is a page you went to, whether
  or not the new-tab page had finished loading first.
- **What made it look random rather than like a rule.** Going
  somewhere a second time in that tab put it right, so the tab only
  vanished when you opened it, went to one page, and stayed — which is
  exactly what a tab left open for tomorrow looks like.
- **A new-tab page of your own that redirects, refreshes itself, or
  hops through a consent page is still an empty tab.** Only the
  plainest of those was recognised before; the other two quietly turned
  every untouched new tab into a real saved tab, which is the "it keeps
  opening itself" complaint one loading trick further along. The start
  page had the same thing happen to it and got away with it only
  because it is kept out of the session by name as well.
- **That name is now matched the way the rest of the browser matches
  it**, so the start page is still recognised when the cache-busting
  tail on its address is not the one this run generated.
- **And an address typed into the bar is written down as the tab's
  fallback** the way every other kind of load already wrote one down.

## 2026-07-28 — Esc asks first

- **Esc belongs to the page it is pressed on.** The five pages that
  live in a pane — settings, downloads, history, bookmarks, the
  password manager — never got to see it. One window-wide shortcut took
  every Esc and closed the pane, and nothing the page did could hold it
  back. So Esc over a half-typed password entry threw the whole pane
  away, the page was reloaded from scratch on the way back in, and the
  entry was gone; Esc in the settings search box, which was only ever
  meant to empty the box, closed settings instead. The pane now asks
  its page what Esc means there before it does anything: an open
  editor, a bookmark being renamed and a search box with something in
  it each take it and the pane stays. When the page has nothing to say
  — and for downloads and history it never does — Esc closes the pane
  exactly as it always did.
- **A password entry Esc closed is not lost.** Press Esc over one and
  the editor puts itself away, but what you had typed is kept: open the
  entry again and it is all still there. Cancel and Save are unchanged
  — those are you saying what should happen to it.
- **A page that stops answering cannot trap you.** The question the
  pane asks is on a quarter-second fuse. A wedged renderer, a page that
  threw on the way up, a document swapped out underneath — none of them
  can leave a pane on screen with no way out, and a second Esc while
  the first is still in the air closes it at once.
- **"Re-run setup" runs setup.** It used to hand the browser the word
  "nothing" where it meant "the start page", and the browser took that
  as "the page he set for new tabs" — so anyone who had set one got a
  new tab on that page, no wizard, and a setup flag left standing that
  would ambush them the next time a start page loaded. It asks for the
  start page by name now, and the wizard is up when it gets there.

## 2026-07-28 — setup catches up

- **Setup asks about the colours.** A new second step offers twelve of
  the 114 themes — four dark, four light, four with a character of
  their own — and picking one paints the browser while you are still
  standing in setup, because the page you are on is one of the
  browser's own. Twelve and not 114: that is a catalogue to browse, not
  a question to answer, and the line underneath points at Settings →
  Theme, which has all of them and a search box. Setup is eight steps
  now instead of seven.
- **Setup asks what the browser opens on.** "When the browser starts"
  has moved to the top of the start-page step: the start page, or an
  address you type. It is the same pair of cards Settings has, with the
  same address box and the same refusal — an address the browser cannot
  make sense of is turned down out loud and stays in the box, rather
  than quietly leaving you on the start page and wondering why.
- **Both are on the summary**, and both survive leaving setup with Esc
  and coming back — they are written the moment you pick them, the same
  as every other answer in there.
- **The wallpapers on that step go three to a row** instead of two, so
  the question above them does not push the rest off the bottom.

## 2026-07-28 — the buttons at the top are yours

- **Pick the buttons on the toolbar.** The row up there was whatever
  someone else had decided it should be. Now it is a list you own:
  right-click the toolbar for a menu of every button with a tick beside
  the ones that are there, or open Settings → Toolbar for the same list
  with switches, and arrows to push a button left or right along the
  row. Nothing moves on its own — the set you start with is exactly the
  set that was there before.
- **Eight buttons that were only ever shortcuts can come up.** New tab,
  find on page, history, downloads, bookmarks, the password manager,
  settings and full screen were all keys and nothing else. They are all
  switched off to begin with, and any of them can join the row.
- **Four of them stay.** Back, forward, reload and the address bar
  cannot be taken away. A browser with no way back is a broken browser,
  and there is no undoing it from a window you have just broken.
- **The star and the tab groups button can go too.** They do not live
  on the row — the star rides inside the address bar and the tab groups
  button sits in the corner of the tab strip — so they can be taken
  away but not moved, and Settings says so. With the star gone the
  address bar takes its margin back rather than leaving a gap.
- **A button you take away is gone, not hiding.** It comes off the row
  entirely instead of sitting there invisible. Its keyboard shortcut
  never knew about it and keeps working: Ctrl+P still prints with no
  print button, and the menu it used to drop from drops from the
  address bar instead, where you can see it.
- **A menu entry you cannot pick now looks like one.** The window's own
  stylesheet was setting the menu's text colour, which quietly overrode
  the greying-out, so an entry that did nothing looked exactly like one
  that did. Everywhere, not just here.

## 2026-07-28 — the themes, made readable

- **Every one of the 114 themes can now be read.** A palette used to be
  worked out by mixing: a hint, a placeholder or a disabled label sat a
  fixed fraction of the way from the background to the text. That keeps
  the proportion and throws the contrast away — on a pale background
  the same fraction is a far fainter colour, and on half the shelf the
  quiet text, the warning lines and the accent had faded into the page.
  The fraction is now only where the search starts: every colour is
  pushed out from there until it clears 4.5:1 against the page and
  against every island it can land on. The push is a straight walk
  towards white or black, so a pink stays a pink and only stops being
  pale.
- **Catppuccin Mocha is untouched.** It is written down in full and
  marked as such; the window's own stylesheet under it is identical to
  the byte.
- **A card under the mouse is no longer a black box.** One colour in
  Settings was written as a literal the theme engine had never heard
  of, so it survived into every theme: hover a search-engine card on a
  light theme and it turned near-black, with the theme's dark text
  still on it — 1.4:1 on Nord Snow Storm. That is the black Brave card
  in the photograph; it was Brave because that is where the mouse was.
  The same literal was on the search box in the rail. Both are palette
  colours now.
- **A texture is a background again.** Scanlines, hatch, drafting grid
  and brushed metal were painted on a sheet of glass over the whole
  page, so they ran through the start page's search box, through the
  quick links and through every button. They are painted on the page
  behind everything instead — Terminal Green, Amber CRT, Blueprint,
  Synthwave, Game Boy, Steampunk and Sepia Paper.
- **The start page over a photograph.** The wash behind the clock was
  black whatever the theme, so a light theme's dark text sat on a dark
  wash on a bright picture. The wash is the theme's own background now,
  and the clock and the date carry a halo of it, which reads on any
  photograph either way.
- **Colours a theme could never reach.** The password strength bar, the
  flags on a weak or reused password, the warning on a login whose site
  is not a host name, the vault line in Settings and the mark beside
  the virtual browser you are in were all written into the page's
  JavaScript as fixed Catppuccin colours. They read the palette now.
- **A selection and a keyboard focus** are painted out of the palette
  on every one of the browser's own pages, instead of whatever the
  engine felt like — which on a couple of themes could not be seen at
  all. The rail in Settings had a focus state with nothing to see; it
  has a ring.
- **A tab group's pill** takes a label that can be read on it. The
  colour of a group is yours and not the theme's, so the theme's
  background is used while it can be read on the pill and black or
  white when it cannot.
- All of it is measured rather than eyeballed: `test_contrast.py` puts
  6612 ratios on the table — every pair the pages and the window's own
  stylesheet produce, in every theme — and fails on any of them. Run
  against the palettes as they were it fails five ways over 88 of the
  114 themes; 70.3% of the pairs cleared WCAG outright before, 87.9%
  do now, and none is quieter than Mocha.

## 2026-07-28 — The e-mail box lets go

- **When you clear the sign-in box to type your other account, it
  stays clear.** The browser filled the saved address, and every time
  you emptied the box to put the second account in, the address came
  straight back — often landing in front of what you had just started
  typing, so the box ended up holding both addresses stuck together.
  Microsoft's sign-in rebuilds that box constantly, and a rebuilt box
  is an empty one, which the browser was reading as "nobody is signing
  in here yet, fill the saved account".
- The rule now is the one the password box already followed: **the
  browser fills the account once, and the moment you change or clear
  it, that is your choice for the rest of the page.** It does not
  matter how often the site redraws, whether the page finishes loading
  a second time, or whether the box is thrown away and built again.
- The first fill is untouched, and so is the two-step flow — the
  address you give on the first screen is still the one the password
  is filled for on the second. Going to a genuinely new page fills the
  saved address again, as it always did.

## 2026-07-28 — The browser's own pages stop being pages

- **Settings, Downloads, History, Bookmarks and the password manager
  now open over what you were looking at, and Esc puts it back.** They
  were pages you navigated to; four of them cost you a tab, an entry in
  your own history, and the address bar for as long as they were up.
  None of them does any of that now.
- **Esc is the way out of all five**, and it leaves you exactly where
  you were — the same tab, on the same page, scrolled where you left
  it. Previously, closing one of these could hand you a fresh start
  page instead of the page you came from, which is the thing that made
  them feel like somewhere you had gone rather than something you had
  opened.
- **The keys you know now work both ways.** Ctrl+, Ctrl+H, Ctrl+J,
  Ctrl+Shift+O and Ctrl+Shift+P open their page, and pressing the same
  keys again closes it.
- **They are not in the tab strip and not in the address bar.** There
  is nothing to navigate to, no `file://` address to see or copy, and
  no second copy to end up with — opening one twice brings up the one
  you already had.
- **They are never reopened as tabs when the browser starts.** If an
  older version left one saved in your session, it is quietly dropped
  rather than restored, so you no longer come back to a stale Downloads
  or Bookmarks tab that no longer works.
- Each is loaded fresh every time it comes up, so it shows what is true
  now — a download that finished while it was closed, a bookmark added
  from the bar, a password saved from another window.
- **The password manager was the last one still a page**, and it is a
  pane now too. If you have not installed Vault Password, Ctrl+Shift+P
  does nothing, exactly as before.
- Ctrl+Shift+G still copies a fresh password to the clipboard without
  opening anything.
- A link inside one of these pages that genuinely leads elsewhere —
  "View history", a bookmark, Greasy Fork — still opens as a normal
  tab, and closes the pane on its way out.

## 2026-07-28 — The page you start on, and the way back to it

- **"When the browser starts" is a setting of its own now.** It sits in
  **Settings → Browsing**, just above "What a new tab shows": the start
  page, or an address you type. Put YouTube there and the browser opens
  on YouTube — while a new tab still shows the start page. The two
  settings are separate and neither one writes the other.
- Tabs from last time still win. With "reopen tabs from last time" on
  and something to come back to, those come back, and no start-up page
  is pushed on top of them.
- **Alt+Home goes to the start page, and there is a ⌂ button next to
  reload.** Once you set a page of your own for new tabs there was no
  way back to the start page at all: it is a file on this computer with
  a name nobody could type, and the address bar keeps itself empty
  while it is up. Now there are two.
- **An empty tab is no longer remembered as a tab.** A new tab you
  opened and never went anywhere in is not written into the session, so
  it does not come back at the next start. With a page of your own set
  for new tabs, every empty tab used to become a real saved tab and the
  strip grew at every launch. Go somewhere in it and it is remembered
  again, exactly as before — including on the pages that move without
  loading anything, the way a webmail changes the address when you open
  a message.
- **The address boxes save themselves.** The page promises every change
  is saved the moment you make it, and these were the only controls
  that broke that promise — typing an address and closing Settings
  wrote nothing at all. They now save when you leave the box, as well
  as on Save and on Enter. Clearing one puts the choice back on "The
  start page" instead of leaving "A page you choose" ticked over an
  empty box.
- **An address the browser will not take says what is still in force.**
  The red line names the address that is still being used instead of
  only saying no.
- **"Right after this tab" stays inside the virtual browser you are
  in.** A tab opened for another one could be slid into the block of
  the one on screen; it goes to the end of its own now. The card also
  says out loud that from the last tab in the strip, "right after this
  tab" and "at the end" are the same place — which is why the setting
  looked dead when you tried it there.
- Every setting on the page is written through one place now. A setting
  you changed could be repainted a moment later from the page's own
  stale copy of how things were when it opened, which is what made
  "where a new tab opens" look like it did nothing.
- **Settings can no longer come up blank.** If any one part of the page
  failed to draw, the whole page used to stop there and say nothing —
  an empty pane over the tab, with no rail and nothing in it. Each part
  now stands on its own, whatever did not draw says which part it was
  in a line at the top, and the page always ends up with a rail and one
  section showing. A search that matches nothing still hides the
  content, and the "All settings" button in the rail still brings it
  back.
- `BROWSER_TIMING=1` prints one line per phase while Settings opens, for
  chasing the slow open on a machine it actually happens on. Silent
  unless you ask for it.

## 2026-07-28 — Two accounts on one sign-in

- **Picking the other account works.** Microsoft, Google and anyone
  else who shows you a row of account tiles swap the password screen in
  without ever reloading the page. The browser used to decide whose
  login this was the first time you touched the box and then stop
  listening, so choosing the second account off a tile changed nothing:
  it went on holding the first one, and at the password step it either
  filled the wrong password or, when the account you picked was one it
  had never saved, filled nothing at all and said nothing about why.
  It now follows the box.
- **The browser no longer reaches for a password it was not asked
  for.** If the page is showing an account, only that account's
  password is offered there. Where it used to fall back to "the most
  recent login on this site" beside a name it did not recognise, it now
  offers nothing — a wrong password submitted for you is worse than an
  empty box.
- **And a password already filled is taken back when the account
  changes under it.** This is the everyday version of the same bug, and
  it is the one you actually hit: the browser fills in the account it
  knows, your click into the e-mail box to change it is what puts that
  account's password in the box below, and then you type your second
  address over the first. The password stayed. It went out with the
  form, under the wrong name. Now it is removed as soon as the account
  stops matching — but only ever the browser's own value, never a
  character you typed or pasted yourself.
  <br>Not a promise that this can never happen: a page that rebuilds
  its password box from scratch, or adds a second one, or submits
  itself within the moment before the browser has looked again, can
  still carry off a value already filled. It is the same password, for
  the same account, on the same site it was saved for — but under
  another name on the form, and worth knowing about.
- **An account you typed stays yours.** Once you have typed an address
  into a sign-in, that login is hand-chosen for good: going Back,
  reloading, or the page writing a different address into the box
  cannot turn it back into something the browser feels free to guess
  around. And a sign-in that is halfway through gets that account's
  password or none — never the site's most recent login instead.
- **The Site box in the password manager takes a URL.** Paste
  `https://login.live.com/` into it and it is understood as
  `login.live.com`, with the port and the path and the `www.` taken
  off, and `http://` remembered as `http://`. It is the same reading
  the CSV import and 1Password already got.
- **Logins already saved with a URL in the Site box are repaired.** The
  browser tidies them as it loads them, so they start filling again on
  their own. A Site it cannot make a host name out of is left exactly
  as it was — nothing is thrown away on your behalf.
- **A login that can never fill now says so.** Open it in the password
  manager and a line under the Site says the Site is not a host name,
  so this login never fills anywhere. Nothing else in the browser would
  ever have mentioned it; the row simply did nothing, for ever.

## 2026-07-27 — 114 themes

- The browser is no longer one colour scheme. **Settings → Theme** has
  114 of them, on three shelves: Dark, Light and With character. Type
  in the box above the list to find one, or type its name into the
  search on the left — the whole catalogue is searchable either way.
- Each theme is its own card, painted in its own colours: the window,
  an island on it, a line of text and the accent. The list is the
  preview.
- Clicking one applies it **immediately** — the window, the tabs, the
  address bar, the menus, and every page the browser brings with it
  (start, settings, history, downloads, bookmarks, passwords). Nothing
  is reloaded and nothing has to be restarted.
- Most are well-known palettes, credited on the card: Catppuccin,
  Gruvbox, Nord, Dracula, Solarized, Tokyo Night, Everforest, Rosé
  Pine, Kanagawa, Monokai, One, Ayu, Material, Oxocarbon, Nightfox,
  GitHub, VS Code and more. The rest are drawn here — Steam, Autumn,
  Nautical, Deep Sea, Volcano, Cyberpunk and so on.
- Nine of them are more than a palette. **Steampunk** brings brass,
  oxblood and a slab serif with a rule under every heading;
  **Terminal Green** and **Amber CRT** bring scanlines and a phosphor
  glow; **Blueprint** brings drafting paper; **Newspaper** and **Sepia
  Paper** bring print; **Synthwave '84**, **Game Boy** and
  **Commodore 64** bring what their names say.
- **Nothing changes unless you change it.** The theme you already have
  is called Catppuccin Mocha and it is still the default, down to the
  last hex digit.
- **Light themes and websites.** Which version of itself a website
  serves — its light one or its dark one — is decided when the browser
  starts and cannot be changed while it runs. Pick a light theme and
  the browser is light straight away; a line under the list says
  websites are still being asked for their dark version and offers to
  restart. While a light theme is on, "auto-darken light websites" is
  held off, so a white browser is never full of black pages. Your
  setting is left exactly where you put it.
- Websites themselves are never repainted by a theme, and neither is
  anyone else's HTML file you happen to open. A theme is the browser,
  not the web.

## 2026-07-27 — Settings, cleaned up

- **The bar that crept along the top of Settings is gone.** It measured
  how far down the list of sections you were, which is not a thing
  anyone needed measured, and it re-drew itself every time you clicked.
- **Searching Settings now points at the setting, not just the
  section.** Type a word and the rail says how many settings in each
  section answer to it; inside the section the ones that match keep
  their colour and get a mark down the left, and the rest step back.
  The page scrolls to the first match instead of leaving you to find it.
- **The search box keeps the keyboard.** ↑ and ↓ walk the sections that
  matched, Enter drops you onto the first setting one of them found —
  ready to switch or type into — and Esc empties the box. Esc anywhere
  else still closes Settings, as before.
- **Switches can be reached with Tab now**, and flipped with Space.
- Settings moves a little: a section slides up a few pixels as it
  arrives, the rail lights up under the pointer, the switches slide
  rather than jump. All of it is off if your system asks for less
  motion.
- Settings that belong together share their hairlines instead of each
  drawing its own box, the title of the page sits above a rule of its
  own, and the spacing was tightened throughout.

## 2026-07-27 — Vault Password is yours to install

- The password manager is now called **Vault Password**, and it is
  optional. Setup asks whether you want it, and Settings → Plugins,
  under Built-in features, switches it on or off whenever you like.
- Off means off. The part that watches for logins is never put into a
  page at all, so no form is looked at, nothing is offered to save, and
  nothing is written to the vault. The Passwords section leaves Settings
  and Ctrl+Shift+P does nothing.
- Switching it off **deletes nothing**. Your saved logins stay on this
  computer exactly as they are, and they are all there again the moment
  you switch it back on. Settings says so, right under the switch.
- Switching it on or off takes effect on the next page you open — no
  restart.
- Nothing changes for anyone already using it: an install that has been
  through setup keeps the password manager switched on, as does one with
  saved logins on disk. Only a brand-new install starts without it and
  gets asked.

## 2026-07-27

- Saved passwords fill when you click the box you want filled. Clicking
  into the e-mail or password field was the one gesture that did
  nothing, so the commonest way to start a login was the way that never
  worked — you had to click the heading, or press Tab, to get your
  password. It still takes a real click or keystroke; it just counts
  the one you were already making.
- A click beside the form, or Tab with nothing focused, counts too. The
  filler was only listening inside the `<form>`, so those went unheard.
- Changing account no longer submits the previous account's password.
  Pressing Ctrl, Shift or an arrow key used to be read as "done here"
  and dropped the last-used account's password into the box, where
  nothing could replace it — so you signed in with one account's name
  and another's password. Only Enter and Tab mean "done" now, and if
  you pick a different account the password is corrected.
- Typing your own password over a filled one clears ours first, instead
  of leaving you typing onto the end of a value you cannot see.
- Exporting passwords to CSV no longer crashes on Windows.

## 2026-07-26 — the password manager

- A password manager of its own (Ctrl+Shift+P, or from Settings): every
  login, plus secure notes, payment cards and identities, with search
  across everything, tags, favourites and a detail panel
- Nothing on that page holds a secret. Passwords, card numbers, CVVs,
  note bodies and two-factor seeds stay in the browser and are handed
  over one field at a time, by name, after you ask for them
- A password generator (also Ctrl+Shift+G, straight to the clipboard),
  and the save prompt now says where to find it
- Two-factor codes: paste an `otpauth://` link or the base32 secret and
  the code is on the page with its countdown ring. "Copy code" copies
  the six digits — never the seed they are made from
- A health check that runs entirely on this computer, with no breach
  API and no network call of any kind: reused, weak and never-changed
  passwords, and a reason for each
- Import and export as Chrome/Firefox CSV. The export says out loud
  what it is about to write before it writes it, the file is
  owner-only from the moment it exists, and no cell in it can be
  turned into a spreadsheet formula. Only the vault on this computer
  can be exported — 1Password does not hand the passwords over, so
  that file would look like a backup without being one
- Secrets can live in 1Password instead, over the `op` command-line
  tool and a service-account token. The token is kept in its own
  owner-only file — never in config.json, never in an argument list,
  never shown again — and so are your passwords on their way to `op`
- Nothing is copied or moved when you switch stores: each keeps what
  it already had. If 1Password cannot be reached, the browser opens on
  the vault on this computer and says why, in plain words
- 1Password cannot show the browser your passwords, only that they
  exist — so the health check says it could not run rather than
  reporting a clean bill of health it has no basis for
- The window no longer waits for 1Password: startup, the store list
  and every save, delete and import happen off to one side, so a slow
  or hanging `op` costs a moment's "reaching for 1Password…" instead of
  twenty seconds of frozen browser
- Importing a full-sized Chrome export takes a moment rather than a
  minute
- Saved logins from earlier versions come across untouched, and an
  older build can still read what this one writes
- Settings keeps one line about the vault — where it is kept, what is
  in it, whether the health check could run — and a button to the
  manager. The list, the add-login form and the never-saved list that
  used to live there are on the manager page now

## 2026-07-26

- Logins that ask in two steps (Amazon, Google, Microsoft: e-mail
  first, password on the next screen) fill in properly now — the
  browser works out which of the two the page is asking for, and
  remembers the account from the first screen. Type a different
  e-mail than the one it filled and it uses that account's password
- Settings fills the whole window now — address bar and tabs included —
  instead of sitting below them; Esc or the ✕ closes it
- Settings is sorted into General / Privacy / Advanced / Browser, and the
  page says which section you are in
- The page-zoom and minimum-text-size sliders are actually visible on the
  black theme: a filled track and a square white handle
- Settings is no longer auto-darkened on top of its own dark theme
- Find in page (Ctrl+F): match count, Enter / Shift+Enter to step,
  match case, Esc to close; follows the tab you switch to
- Print and Save as PDF (Ctrl+P), also from the toolbar printer button;
  the PDF lands in your download folder and on the downloads page
- Reopen closed tab (Ctrl+Shift+T), back in its group and its
  virtual browser
- Tab search (Ctrl+Shift+A): every open tab across every virtual
  browser, filtered as you type
- Bookmarks: a star in the address bar (Ctrl+D), a bookmarks bar with
  favicons under the toolbar (Ctrl+Shift+B), folders, and a bookmark
  manager page (Ctrl+Shift+O) to search, rename, reorder and delete
- Microphone works: clicking Allow now actually reaches the engine,
  so a site that asks for the mic really records (camera too)
- Setup wizard rebuilt as a full-screen, seven-page walk-through:
  language, search engine, wallpaper and search-bar placement (with a
  live preview of the start page), how websites look, privacy, quick
  links, and a summary of everything picked
- Setup can be left with Esc without pretending to be finished, picks
  up where it left off, and shows your current choices when re-run
- New privacy switch: offer to save passwords
- Screen sharing asks at last: a black picker listing your screens and
  windows, where before every screen-share attempt failed instantly
- Permissions are remembered per site, not per host name: allowing the
  mic on one site no longer quietly allows the same name on another port
- A local HTML file gets its own answer instead of sharing one with
  every other file on the disk, and it is never remembered for good
- Settings now looks like the setup wizard: the same left rail with a
  marker on where you are, the same big title with a line under it, the
  same option cards and square switches, the same footer — and a filter
  box, because the list of settings keeps growing
- Offer to save passwords is in Settings too, not only in setup
- Search suggestions can be switched off: nothing you type in the
  address bar is sent to the search engine
- New switches: block videos from playing on their own, smooth
  scrolling, open PDFs in the browser instead of downloading them,
  check spelling as you type (with its own language)
- Pick your download folder, or keep ~/Downloads
- Clear history and/or cookies when the browser closes
- Choose where a new tab opens (at the end, or right after this tab)
  and what it shows (the start page, or an address you pick)
- "Right after this tab" no longer scrambles the tab strip when the
  browser reopens the tabs from last time
- The settings filter searches everything on the page, not just the
  words that were there before it loaded: search engines, spell-check
  languages, saved logins, proxy profiles, the option cards
- Filtering to nothing leaves no half-open section behind, and there is
  an "All settings" button to get back
- Clear history / cookies when the browser closes survives a crash: a
  wipe the last run did not get to do happens at the next start
- Changing the browser's language moves the spell checker with it
- The new-tab address says what it turned into, and says so when it is
  not an address at all instead of quietly falling back

## 2026-07-23

- Pitch-black theme with square corners; no blue accents in the chrome
- Google pages repainted true black
- Faster loading on natively dark sites (GitHub, YouTube, …)
- First-run setup wizard: drag the search bar anywhere, pick a wallpaper
- Update button in settings + update-available popup at startup
- Esc closes the history page back into the settings panel
- Light-colored settings switches; various start-page fixes

## 2026-07-22

- First release: tabs, smart address bar, downloads bar, history,
  start page with quick links and backgrounds, single instance,
  fullscreen video, default-browser support
