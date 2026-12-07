# Monday Dec 7 day-turn: close Sunday (11-0-4, all-day Izzy - Night run), open Monday (7.25h),
# roll chart Mon Dec 7 - Sun Dec 13, ages +1. Precedent: sunday_turn_dec6.py.
import re

p = 'page-template.html'
s = open(p, encoding='utf-8').read()

def rep(old, new, n):
    global s
    c = s.count(old)
    assert c == n, f"count {c}!={n} for {old[:70]!r}"
    s = s.replace(old, new)

def splice(start, end, new, tag):
    global s
    assert s.count(start) == 1, f"{tag}: start not unique ({s.count(start)})"
    i = s.index(start)
    j = s.index(end, i)
    assert j >= 0, f"{tag}: end not found"
    s = s[:i] + new + s[j + len(end):]

# ---------- A1: stamps, brief line, eyebrow, greeting ----------
rep('2026-12-06T21:07:00-06:00', '2026-12-07T06:09:00-06:00', 2)
rep('Brief compiled</b> Sun 7:07 AM &middot; data checked Sun 9:07 PM CT',
    'Brief compiled</b> Mon 6:09 AM &middot; data checked Mon 6:09 AM CT', 1)
rep('Sunday, December 6', 'Monday, December 7', 1)
rep('Good evening, Bodhi.', 'Good morning, Bodhi.', 1)

# ---------- A2: masthead ----------
splice('Saturday closed <b>5&ndash;0&ndash;2</b> &mdash; quiet all afternoon',
       'No reactions saved.</p>',
       'Sunday closed <b>11&ndash;0&ndash;4</b> &mdash; an all-day <b>Izzy - Night</b> failure run from 1:01 AM to a lone 7:29 PM evening failure, the heaviest single-assistant day on the ledger &mdash; but <b>the overnight into Monday was clean</b>: no alerts since. The call-log review is due and <b>Vapi&rsquo;s Dec 10 migration lands Thursday</b>. Today runs <b>7.25h</b>: Product Sync at 8, Deep Work 10&ndash;2 with the <b>Matheus interview follow-up at 10:30</b> inside it, and the <b>Regina call at 2</b> inside TTT. On the SpectrumVoIP billing platform: after Jr endorsed the spec Saturday, <b>Jeff Ogden raised &ldquo;Project Sphere&rdquo; planning and Jr agreed Sunday evening it can be orchestrated as the core from the start</b> &mdash; worth a skim before the 8 AM sync. A <b>security-incident notice styled as Synthflow arrived at 5:37 AM</b> &mdash; verify through the vendor&rsquo;s own site, don&rsquo;t click its links. Drafts: <b>Caroline is on day twelve</b>, and the <b>Wheelock reply is one click from sent</b>. Still open: the <b>Exit Code ACH re-send (seventeenth day)</b>. No reactions saved.</p>',
       'masthead')

# ---------- A3: ledger tail (close Sunday, open Monday; exactly ONE "window open" in new text) ----------
splice('Saturday closed <b>5&ndash;0&ndash;2</b> &mdash; a 7:10 AM failure',
       'Saturday&rsquo;s Daily Digests arrived at 7:00.',
       'Sunday closed <b>11&ndash;0&ndash;4</b> &mdash; an all-day Izzy - Night failure run, verified Monday morning with trash included: an overnight failure at 1:01 AM, a <b>morning cluster at 9:04, 9:08 and 10:00</b> around a 9:34 success, <b>midday failures at 11:33, 11:46, 12:22 and 12:29</b> around an 11:52 success, a 1:19 PM failure, successes at 2:31 and 3:40 around a 3:14 failure, then a lone <b>7:29 PM evening failure</b> &mdash; fifteen alerts, every failure on one assistant, the heaviest single-assistant day on the ledger. <b>The overnight into Monday was clean.</b> Monday: <b>0&ndash;0&ndash;0 by 6:09 AM, window open</b>.',
       'ledger')

# ---------- A4: flag h3 + p ----------
rep('Three evening windows in four days &mdash; and Vapi&rsquo;s Dec 10 migration lands Thursday',
    'Sunday ran all day on Izzy - Night &mdash; and Vapi&rsquo;s Dec 10 migration lands Thursday', 1)
splice('<p><b>The evening window is a pattern again.</b>',
       'Exit Code re-send (sixteenth day)</b>.</p>',
       '<p><b>The window stopped being an evening thing.</b> Sunday ran failures from 1:01 AM to 7:29 PM &mdash; eleven in all, every one <b>Izzy - Night</b>, against four successes &mdash; after three evening windows in the four days before it. The overnight into Monday came up clean, but the shape has changed: this is no longer a window, it&rsquo;s one assistant failing around the clock. The call-log review you planned is now squarely an <b>Izzy - Night log review</b> &mdash; today&rsquo;s Deep Work block fits it &mdash; and the stakes rise Thursday: <b>Dec 10, Vapi retires gpt-5 and auto-migrates affected assistants</b> &mdash; the same mechanism that opened this run &mdash; worth checking which assistants are affected before it lands. Open items: the <b>Caroline draft (day twelve)</b>, the <b>Wheelock reply draft</b> (one click from sent since Thursday 9:05 AM), and the <b>Exit Code re-send (seventeenth day)</b>.</p>',
       'flag-p')

# ---------- A5: today note + schedule ----------
rep('Sunday &mdash; 2h &mdash; Pilates and the red-light bed, clear after 11:30',
    'Monday &mdash; 7.25h &mdash; Product Sync, Deep Work with the interview follow-up, and the Regina call', 1)
splice('<div class="card sched" id="todaysched">', '</section>',
       '''<div class="card sched" id="todaysched">
        <div class="slot free"><div class="t">&ndash;8:00</div><div class="w">Open<small>The <b>Caroline</b> (day twelve) and <b>Wheelock</b> drafts are one click from sent</small></div></div>
        <div class="slot"><div class="t">8:00&ndash;8:45</div><div class="w">Weekly Product Sync<small>Eelco and Jr &mdash; the weekend&rsquo;s billing-platform thread is worth a skim first</small></div></div>
        <div class="slot free"><div class="t">8:45&ndash;10:00</div><div class="w">Open<small>Fits the <b>Izzy - Night call-log review</b> if Deep Work fills up</small></div></div>
        <div class="slot"><div class="t">10:00&ndash;2:00</div><div class="w">Deep Work (Engineering)<small><b>Interview follow-up 10:30&ndash;11:30</b> (Matheus) sits inside it</small></div></div>
        <div class="slot"><div class="t">2:00&ndash;3:00</div><div class="w">Transition, Talking, Triage<small><b>Regina call 2:00&ndash;2:30</b> sits inside it</small></div></div>
        <div class="slot free"><div class="t">3:00&ndash;</div><div class="w">Rest of day<small>Clear</small></div></div>
      </div>
    </section>''',
       'sched')

# ---------- A6: chart bars (Mon Dec 7 - Sun Dec 13), xaxis, weeknote ----------
marker = '<span>8h sustainable load</span></div>\n'
assert s.count(marker) == 1
a = s.index(marker) + len(marker)
b = s.index('        </div>\n        <div class="xaxis"')
bars_new = '''          <div class="bar"><div class="tot" style="bottom:calc(51.79% + 6px)">7.25</div>
            <div class="seg m" style="height:16.07%"></div><div class="seg f" style="height:35.71%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(62.5% + 6px)">8.75</div>
            <div class="seg m" style="height:26.79%"></div><div class="seg f" style="height:35.71%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(60.71% + 6px)">8.5</div>
            <div class="seg p" style="height:3.57%"></div><div class="seg m" style="height:21.43%"></div><div class="seg f" style="height:35.71%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(53.57% + 6px)">7.5</div>
            <div class="seg m" style="height:21.43%"></div><div class="seg f" style="height:32.14%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(0% + 6px)">0</div></div>
          <div class="bar"><div class="tot" style="bottom:calc(21.43% + 6px)">3</div>
            <div class="seg m" style="height:21.43%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(14.29% + 6px)">2</div>
            <div class="seg p" style="height:14.29%"></div></div>
'''
s = s[:a] + bars_new + s[b:]
rep('<div><b>Sun</b>6</div><div><b>Mon</b>7</div>\n          <div><b>Tue</b>8</div><div><b>Wed</b>9</div><div><b>Thu</b>10</div><div><b>Fri</b>11</div><div><b>Sat</b>12</div>',
    '<div><b>Mon</b>7</div><div><b>Tue</b>8</div>\n          <div><b>Wed</b>9</div><div><b>Thu</b>10</div><div><b>Fri</b>11</div><div><b>Sat</b>12</div><div><b>Sun</b>13</div>', 1)
rep('Sun Dec 6 &ndash; Sat Dec 12', 'Mon Dec 7 &ndash; Sun Dec 13', 1)

# ---------- A7: markers opening + Exit Code ----------
rep('Friday closed 10&ndash;0&ndash;4 and <b>Saturday closed 5&ndash;0&ndash;2 with the evening window running again</b> &mdash; Great American RV - Service joined Cannonsburg as new failing names; the watch-point is the <b>Dec 10 Vapi migration</b>. Pipeline:',
    'Saturday closed 5&ndash;0&ndash;2 and <b>Sunday closed 11&ndash;0&ndash;4, an all-day Izzy - Night failure run</b> &mdash; the heaviest single-assistant day on the ledger; the watch-point is the <b>Dec 10 Vapi migration</b>. Pipeline:', 1)
rep('the re-send is on its sixteenth day', 'the re-send is on its seventeenth day', 1)

# ---------- A8: project-brief Vapi line ----------
rep('Thursday was the only clean evening since the migration &mdash; <b>Friday (10&ndash;0&ndash;4) and Saturday (5&ndash;0&ndash;2) both ran evening windows</b>.',
    'Thursday was the only clean evening since the migration &mdash; <b>Friday (10&ndash;0&ndash;4) and Saturday (5&ndash;0&ndash;2) ran evening windows, and Sunday (11&ndash;0&ndash;4) ran all day on Izzy - Night</b>.', 1)

# ---------- A9: coming-up h4 + p ----------
rep('A 2h Sunday &mdash; Pilates and the red-light bed &mdash; then a 7.25h Monday and the Dec 8 stack',
    'A 7.25h Monday &mdash; the interview follow-up and the Regina call &mdash; then the 8.75h Dec 8 stack', 1)
splice('Today runs <b>2h</b>',
       'the <b>Exit Code re-send is on its sixteenth day</b>.</p>',
       'Today runs <b>7.25h</b> &mdash; <b>Weekly Product Sync 8</b>, DW 10&ndash;2 with the <b>10:30 interview follow-up</b> inside it, and the <b>2 PM Regina call</b> inside TTT. <b>Tuesday Dec 8 is the next stack &mdash; 8.75h</b> (Monthly Iris Sync 9, Izzy 10, ATS 10:30, GamifyOS noon, Parr PT 3:15 &mdash; <b>Iris training paused Dec 8 and 15 at Jason Dow&rsquo;s ask, resuming Dec 22</b>; the paused invite still sits on the calendar). <b>Wednesday Dec 9 brings the first biweekly Heart-Led session 11:30&ndash;1:30</b> inside an 8.5h day, and <b>Thursday Dec 10 is 7.5h</b>: DW 8:30&ndash;12:30 with your <b>content-creation workshop 10&ndash;12</b> inside it, Reserved 1:30, and <b>Scott Van Camp at 2</b> &mdash; plus it&rsquo;s <b>Vapi migration day</b>. <b>Friday Dec 11 is clear so far</b>, <b>Saturday Dec 12 is Gevity&rsquo;s anniversary and holiday party, 7&ndash;10 PM</b>, and <b>Sunday Dec 13 is Pilates and the red-light bed again, 2h</b>. Carried: <b>the Cathy call</b> (fifty-four days), <b>the CCI booking</b>, the drip campaign (<b>in build, target Christmas</b>) and performance reports, the ATS five, the Whova trio, and the Sahiti intro &mdash; the <b>Caroline draft is on day twelve</b>, the <b>Wheelock reply draft from Thursday is one click from sent</b>, and the <b>Exit Code re-send is on its seventeenth day</b>.</p>',
       'coming-up')

# ---------- B: ages +1 (descending; splices above already wrote day twelve / seventeenth / fifty-four) ----------
rep('day ninety-one', 'day ninety-two', 3)
pat = re.compile(r'day ninety(?!-)')
m = len(pat.findall(s)); assert m == 3, f"day ninety standalone {m}!=3"
s = pat.sub('day ninety-one', s)
rep('night eighty-three', 'night eighty-four', 2)
rep('day eighty-two;', 'day eighty-three;', 1)
rep('eighty-five days past', 'eighty-six days past', 4)
rep('seventy-five days past', 'seventy-six days past', 1)
rep('fifty-sixth day double-approved', 'fifty-seventh day double-approved', 1)
rep('day fifty-six', 'day fifty-seven', 2)
rep('Fifty-three days past', 'Fifty-four days past', 2)
rep('fifty-three days past', 'fifty-four days past', 2)
rep('(fifty-three days)', '(fifty-four days)', 1)   # second instance was in the respliced coming-up p
rep('Day forty-eight', 'Day forty-nine', 3)
rep('at day forty-eight</b>', 'at day forty-nine</b>', 1)  # frozen 'day forty-six of billed Logs' untouched
rep('111 days old', '112 days old', 1)
rep('Ages as of Dec 6', 'Ages as of Dec 7', 1)

# ---------- C: sanity asserts ----------
assert s.count('__CC_STATE__') == 1 and s.count('__CC_TEMPLATE__') == 1
assert s.count('data-react-task="') == 59
assert s.count('class="bar"') == 7
assert s.count('2026-12-07T06:09:00-06:00') == 2
assert s.count('window open') == 2
assert s.count('Good morning, Bodhi.') == 1
assert s.count('Good evening, Bodhi.') == 0
assert s.count('No reactions saved.') == 1
assert s.count('class="slot free"') == 5  # 3 in todaysched + 2 elsewhere
assert s.count('hit day thirty') == 1
assert s.count('thirty-three days now') == 1
assert s.count('day forty-six of billed Logs') == 1
assert s.count('day forty-six') == 1
assert s.count('sixteenth day') == 0
assert s.count('seventeenth day') == 4          # masthead, flag, coming-up, markers
assert s.count('the re-send is on its seventeenth day') == 1
assert s.count('day eleven') == 0
assert s.count('day twelve') == 4               # masthead, sched, flag, coming-up
assert s.count('11&ndash;0&ndash;4') >= 3
assert s.count('Monday, December 7') == 1
assert s.count('Mon Dec 7 &ndash; Sun Dec 13') == 1
for bad in ['ebccf397','atscall','3,082','Jose Luiz','5WY67Sa2','PasswordReset','billcenter.net','hw7Mh6cK','pY3DM73R','bT5uDhjRSBk3','mm7me9zr','fK9Bn7og','quoter.com','smartkonnect.app','jY9Li67u','vercel-dns','vee.js','claude-sonnet','claude-haiku','spa-jzeq-dqt','3786223867732','120836304','televolve','209.189.202.13','199.191.62.116','humenetwork.com','275255105845747','bE3ze98A','desimonelawoffice','832) 621-0011','Vee live','DOCL-9803123','customer.voxtell.com','714875','43667201','gpt-5.6-luna','268b-195a47bf','concierge@','team.voxtell.com']:
    assert bad not in s, f"bad string {bad}"
assert s.count('11001045') == 1

open(p, 'w', encoding='utf-8').write(s)
print("OK len", len(s))
