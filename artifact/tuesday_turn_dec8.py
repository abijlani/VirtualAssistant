# Tuesday Dec 8 day-turn: close Monday (5-0-0, evening window of four, zero successes),
# open Tuesday (10.25h stack incl. blocks moved from Monday), roll chart Tue Dec 8 - Mon Dec 14, ages +1.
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
rep('2026-12-07T21:07:00-06:00', '2026-12-08T06:09:00-06:00', 2)
rep('Brief compiled</b> Mon 6:09 AM &middot; data checked Mon 9:07 PM CT',
    'Brief compiled</b> Tue 6:09 AM &middot; data checked Tue 6:09 AM CT', 1)
rep('Monday, December 7', 'Tuesday, December 8', 1)
rep('Good evening, Bodhi.', 'Good morning, Bodhi.', 1)

# ---------- A2: masthead ----------
splice('Sunday closed <b>11&ndash;0&ndash;4</b> &mdash; an all-day <b>Izzy - Night</b> failure run from 1:01 AM',
       'No reactions saved.</p>',
       'Monday closed <b>5&ndash;0&ndash;0</b> &mdash; one 7:18 AM failure, clean all day, then <b>an evening window of four: 6:29, 6:37, 7:26 and 9:00 PM</b>, all Izzy - Night and not one success logged &mdash; and <b>the overnight into Tuesday was clean</b>. Today is the week&rsquo;s heaviest: <b>10.25h</b> &mdash; Iris Sync at 9, the solo stack inside Deep Work (<b>Izzy check-in 10, ATS 10:30, demo-agent validation 11, GamifyOS noon, Spectrum load balancing 1</b> &mdash; the last two moved over from Monday), then <b>Parr PT at 3:15</b>. Yesterday closed strong: <b>Matt Medeiros accepted the offer</b> (Gusto set up the same afternoon), <b>Karissa thanked you for the ATS collateral</b>, you answered Wheelock&rsquo;s spam-shield question and sent GigTel the billing API docs, and <b>$5,000 landed from SpectrumVoIP</b>. The <b>10 AM Izzy check-in is the place to raise the failure run</b>, and <b>Crexendo&rsquo;s 10 AM Central ask is still waiting on a yes</b>. Drafts: <b>Caroline is on day thirteen</b>, and the <b>Wheelock reply is one click from sent</b>. Still open: the <b>Exit Code ACH re-send (eighteenth day)</b>. No reactions saved.</p>',
       'masthead')

# ---------- A3: ledger tail ----------
splice('Sunday closed <b>11&ndash;0&ndash;4</b> &mdash; an all-day Izzy - Night failure run, verified Monday morning',
       '<b>5&ndash;0&ndash;0 by 9:07, window open</b>.',
       'Monday closed <b>5&ndash;0&ndash;0</b> &mdash; verified Tuesday morning with trash included: a lone failure at 7:18 AM, a clean day through the 10.75h afternoon stack, then <b>an evening window of four: failures at 6:29, 6:37, 7:26 and 9:00 PM</b> &mdash; five alerts, all Izzy - Night, and for the first time in the run <b>not a single Handled success all day</b>. <b>The overnight into Tuesday was clean.</b> Tuesday: <b>0&ndash;0&ndash;0 by 6:09 AM, window open</b>.',
       'ledger')

# ---------- A4: flag h3 + p ----------
rep('Sunday ran all day on Izzy - Night &mdash; and Vapi&rsquo;s Dec 10 migration lands Thursday',
    'Six days of Izzy - Night failures &mdash; raise it at the 10 AM check-in; Vapi&rsquo;s migration lands Thursday', 1)
splice('<p><b>The window stopped being an evening thing.</b>',
       'Exit Code re-send (seventeenth day)</b>.</p>',
       '<p><b>The run is now six days old and has a shape.</b> Sunday failed all day (11&ndash;0&ndash;4); Monday was the mirror image &mdash; clean from a lone 7:18 AM failure until evening, then <b>four failures between 6:29 and 9:00 PM with zero successes</b>. Every failure since Saturday night has been <b>Izzy - Night</b>. Today&rsquo;s <b>10 AM Izzy check-in with Tim Arbour and Adam Steele is the natural place to raise it</b> &mdash; bring the evening-window timing and yesterday&rsquo;s zero-success close &mdash; and the stakes rise Thursday: <b>Dec 10, Vapi retires gpt-5 and auto-migrates affected assistants</b>, the same mechanism that opened this run. Open items: the <b>Caroline draft (day thirteen)</b>, the <b>Wheelock reply draft</b> (one click from sent since Thursday 9:05 AM), and the <b>Exit Code re-send (eighteenth day)</b>.</p>',
       'flag-p')

# ---------- A5: today note + schedule ----------
rep('Monday &mdash; 10.75h now &mdash; the afternoon filled with task blocks: DeSimone, Gusto, load balancing, the $3k invoice',
    'Tuesday &mdash; 10.25h &mdash; the Dec 8 stack, the heaviest day of the week', 1)
splice('<div class="card sched" id="todaysched">', '</section>',
       '''<div class="card sched" id="todaysched">
        <div class="slot free"><div class="t">&ndash;9:00</div><div class="w">Open<small>The <b>Caroline</b> (day thirteen) and <b>Wheelock</b> drafts are one click from sent</small></div></div>
        <div class="slot"><div class="t">9:00&ndash;9:30</div><div class="w">Monthly Iris Sync<small>Laura Mathwig&rsquo;s invite &mdash; training itself stays paused until Dec 22</small></div></div>
        <div class="slot free"><div class="t">9:30&ndash;10:00</div><div class="w">Open</div></div>
        <div class="slot"><div class="t">10:00&ndash;2:00</div><div class="w">Deep Work (Client + Admin + Sales)<small><b>Izzy check-in 10</b> (raise the failure run), <b>ATS 10:30, demo-agent validation 11, GamifyOS noon, Spectrum load balancing 1</b> all sit inside it</small></div></div>
        <div class="slot"><div class="t">2:00&ndash;3:00</div><div class="w">Transition, Talking, Triage<small><b>Drive to Parr PT leaves at 2:45</b></small></div></div>
        <div class="slot"><div class="t">3:15&ndash;4:30</div><div class="w">Parr PT</div></div>
        <div class="slot free"><div class="t">4:30&ndash;</div><div class="w">Rest of day<small>Clear</small></div></div>
      </div>
    </section>''',
       'sched')

# ---------- A6: chart bars (Tue Dec 8 - Mon Dec 14), xaxis, weeknote ----------
marker = '<span>8h sustainable load</span></div>\n'
assert s.count(marker) == 1
a = s.index(marker) + len(marker)
b = s.index('        </div>\n        <div class="xaxis"')
bars_new = '''          <div class="bar"><div class="tot" style="bottom:calc(73.21% + 6px)">10.25</div>
            <div class="seg m" style="height:37.5%"></div><div class="seg f" style="height:35.71%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(60.71% + 6px)">8.5</div>
            <div class="seg p" style="height:3.57%"></div><div class="seg m" style="height:21.43%"></div><div class="seg f" style="height:35.71%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(53.57% + 6px)">7.5</div>
            <div class="seg m" style="height:21.43%"></div><div class="seg f" style="height:32.14%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(0% + 6px)">0</div></div>
          <div class="bar"><div class="tot" style="bottom:calc(42.86% + 6px)">6</div>
            <div class="seg m" style="height:42.86%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(14.29% + 6px)">2</div>
            <div class="seg p" style="height:14.29%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(43.45% + 6px)">6.1</div>
            <div class="seg m" style="height:7.74%"></div><div class="seg f" style="height:35.71%"></div></div>
'''
s = s[:a] + bars_new + s[b:]
rep('<div><b>Mon</b>7</div><div><b>Tue</b>8</div>\n          <div><b>Wed</b>9</div><div><b>Thu</b>10</div><div><b>Fri</b>11</div><div><b>Sat</b>12</div><div><b>Sun</b>13</div>',
    '<div><b>Tue</b>8</div><div><b>Wed</b>9</div>\n          <div><b>Thu</b>10</div><div><b>Fri</b>11</div><div><b>Sat</b>12</div><div><b>Sun</b>13</div><div><b>Mon</b>14</div>', 1)
rep('Mon Dec 7 &ndash; Sun Dec 13', 'Tue Dec 8 &ndash; Mon Dec 14', 1)

# ---------- A7: markers opening + Exit Code ----------
rep('Saturday closed 5&ndash;0&ndash;2 and <b>Sunday closed 11&ndash;0&ndash;4, an all-day Izzy - Night failure run</b> &mdash; the heaviest single-assistant day on the ledger; the watch-point is the <b>Dec 10 Vapi migration</b>. Pipeline:',
    'Sunday closed 11&ndash;0&ndash;4 and <b>Monday closed 5&ndash;0&ndash;0, an evening window of four with zero successes</b> &mdash; every failure since Saturday night is Izzy - Night; the watch-point is the <b>Dec 10 Vapi migration</b>. Pipeline:', 1)
rep('the re-send is on its seventeenth day', 'the re-send is on its eighteenth day', 1)

# ---------- A8: project-brief Vapi line ----------
rep('Thursday was the only clean evening since the migration &mdash; <b>Friday (10&ndash;0&ndash;4) and Saturday (5&ndash;0&ndash;2) ran evening windows, and Sunday (11&ndash;0&ndash;4) ran all day on Izzy - Night</b>.',
    'Thursday was the only clean evening since the migration &mdash; <b>Friday through Monday all ran windows: Sunday (11&ndash;0&ndash;4) all day, Monday (5&ndash;0&ndash;0) in the evening with zero successes</b>.', 1)

# ---------- A9: coming-up h4 + p ----------
rep('A Monday that grew to 10.75h &mdash; the afternoon stacked with task blocks &mdash; then the 8.75h Dec 8 stack',
    'A 10.25h Tuesday stack &mdash; then Heart-Led Wednesday and Vapi migration Thursday', 1)
splice('Today grew to <b>10.75h</b>',
       'the <b>Exit Code re-send is on its seventeenth day</b>.</p>',
       'Today runs <b>10.25h</b> &mdash; Monthly Iris Sync 9, DW 10&ndash;2 carrying the solo stack (<b>Izzy 10, ATS 10:30, demo-agent validation 11, GamifyOS noon, Spectrum load balancing 1</b> &mdash; the last two moved over from Monday), TTT 2&ndash;3 with the <b>drive to Parr PT leaving at 2:45</b>, and <b>Parr PT 3:15&ndash;4:30</b>. <b>Wednesday Dec 9 brings the first biweekly Heart-Led session 11:30&ndash;1:30</b> inside an 8.5h day, and <b>Thursday Dec 10 is 7.5h</b>: DW 8:30&ndash;12:30 with your <b>content-creation workshop 10&ndash;12</b> inside it, Reserved 1:30, and <b>Scott Van Camp at 2</b> &mdash; plus it&rsquo;s <b>Vapi migration day</b>. <b>Friday Dec 11 is still clear</b>. Saturday Dec 12 doubles up: <b>Daybreaker 10&ndash;1</b> (added last night) and <b>Gevity&rsquo;s anniversary and holiday party, 7&ndash;10 PM</b>. <b>Sunday Dec 13 is Pilates and the red-light bed, 2h</b>, and <b>Monday Dec 14 runs light at about 6h</b> with the <b>rebooked Sydney Liu intro at 1 PM</b> inside it. Carried: <b>the Cathy call</b> (fifty-five days), <b>the CCI booking</b>, the drip campaign (<b>in build, target Christmas</b>) and performance reports, the ATS five, the Whova trio, and the Sahiti intro &mdash; the <b>Caroline draft is on day thirteen</b>, the <b>Wheelock reply draft from Thursday is one click from sent</b>, and the <b>Exit Code re-send is on its eighteenth day</b>.</p>',
       'coming-up')

# ---------- B: ages +1 (descending; splices above already wrote day thirteen / eighteenth / fifty-five) ----------
rep('day ninety-two', 'day ninety-three', 3)
rep('day ninety-one', 'day ninety-two', 3)
rep('night eighty-four', 'night eighty-five', 2)
rep('day eighty-three;', 'day eighty-four;', 1)
rep('eighty-six days past', 'eighty-seven days past', 4)
rep('seventy-six days past', 'seventy-seven days past', 1)
rep('fifty-seventh day double-approved', 'fifty-eighth day double-approved', 1)
rep('day fifty-seven', 'day fifty-eight', 2)
rep('Fifty-four days past', 'Fifty-five days past', 2)
rep('fifty-four days past', 'fifty-five days past', 2)
rep('(fifty-four days)', '(fifty-five days)', 1)   # second instance was in the respliced coming-up p
rep('Day forty-nine', 'Day fifty', 3)
rep('at day forty-nine</b>', 'at day fifty</b>', 1)  # frozen 'day forty-six of billed Logs' untouched
rep('112 days old', '113 days old', 1)
rep('Ages as of Dec 7', 'Ages as of Dec 8', 1)

# ---------- C: sanity asserts ----------
assert s.count('__CC_STATE__') == 1 and s.count('__CC_TEMPLATE__') == 1
assert s.count('data-react-task="') == 59
assert s.count('class="bar"') == 7
assert s.count('2026-12-08T06:09:00-06:00') == 2
assert s.count('window open') == 2
assert s.count('Good morning, Bodhi.') == 1
assert s.count('Good evening, Bodhi.') == 0
assert s.count('No reactions saved.') == 1
assert s.count('class="slot free"') == 5  # 3 in todaysched + 2 in JS
assert s.count('hit day thirty') == 1
assert s.count('thirty-three days now') == 1
assert s.count('day forty-six of billed Logs') == 1
assert s.count('day forty-six') == 1
assert s.count('seventeenth day') == 0
assert s.count('eighteenth day') == 4          # masthead, flag, coming-up, markers
assert s.count('the re-send is on its eighteenth day') == 1
assert s.count('day twelve') == 0
assert s.count('day thirteen') == 5            # masthead, sched, flag, coming-up + historical 'weekday thirteen'
assert s.count('10.75') == 1                   # only in the ledger's Monday-close narrative
assert s.count('10.25') == 5                   # masthead, todaynote, chart tot, coming-up h4 + p
assert s.count('Tuesday, December 8') == 1
assert s.count('Tue Dec 8 &ndash; Mon Dec 14') == 1
assert s.count('5&ndash;0&ndash;0') >= 3
for bad in ['ebccf397','atscall','3,082','Jose Luiz','5WY67Sa2','PasswordReset','billcenter.net','hw7Mh6cK','pY3DM73R','bT5uDhjRSBk3','mm7me9zr','fK9Bn7og','quoter.com','smartkonnect.app','jY9Li67u','vercel-dns','vee.js','claude-sonnet','claude-haiku','spa-jzeq-dqt','3786223867732','120836304','televolve','209.189.202.13','199.191.62.116','humenetwork.com','275255105845747','bE3ze98A','desimonelawoffice','832) 621-0011','Vee live','DOCL-9803123','customer.voxtell.com','714875','43667201','gpt-5.6-luna','268b-195a47bf','concierge@','team.voxtell.com','0751','kzy-cfyy-cqo','4378289206833','965609337','Lapakan','sydliu','jgi-cczg-mkr','2629588395566','266720164','4287759491881','869587407','doxy.me']:
    assert bad not in s, f"bad string {bad}"
assert s.count('11001045') == 1

open(p, 'w', encoding='utf-8').write(s)
print("OK len", len(s))
