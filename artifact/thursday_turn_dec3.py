#!/usr/bin/env python3
# Thursday Dec 3 day-turn: close Wednesday 5-0-1 (third straight evening window),
# open Thursday (10h, webinar inside DW, Glover 2, Scott 4, Soiree 6-9),
# Chandler->Eelco forward, GamifyOS take-aways, roll chart Thu Dec 3 - Wed Dec 9, ages +1.
import sys

P = 'page-template.html'
s = open(P).read()

def rep(old, new, n):
    c = s.count(old)
    assert c == n, f"rep count {c} != {n} for: {old[:70]!r}"
    return s.replace(old, new)

# ---------- A1: stamps, brief line, eyebrow, greeting ----------
s = rep('2026-12-02T21:07:00-06:00', '2026-12-03T06:10:00-06:00', 2)
s = rep('Brief compiled</b> Wed 6:10 AM &middot; data checked Wed 9:07 PM CT',
        'Brief compiled</b> Thu 6:10 AM &middot; data checked Thu 6:10 AM CT', 1)
s = rep('Wednesday, December 2', 'Thursday, December 3', 1)
# greeting already reads 'Good morning, Bodhi.' (asserted below)

# ---------- A2: masthead index-splice ----------
m_start = 'Tuesday closed <b>10&ndash;0&ndash;1</b> &mdash; ten failures against a lone 7:21 PM success'
m_end = 'No reactions saved.</p>'
assert s.count(m_start) == 1 and s.count(m_end) == 1
a = s.index(m_start); b = s.index(m_end) + len(m_end)
masthead_new = ('Wednesday closed <b>5&ndash;0&ndash;1</b> &mdash; quieter than Tuesday&rsquo;s ten, but the <b>evening window came back a third night running: failures at 6:03, 6:51 and 8:41 PM</b>. Three straight evenings since the migration make <b>the call logs the morning&rsquo;s first stop</b> &mdash; the natural slot is the front of DW, before the 11 AM webinar. The overnight into Thursday was clean. '
 'Today is <b>10h</b>: DW 8:30&ndash;12:30 with the <b>2027 AI predictions webinar at 11</b> inside it, <b>Mark Glover at 2</b>, Reserved 3:30, <b>Scott Van Camp at 4</b>, and the <b>AI Community Holiday Soir&eacute;e 6&ndash;9 at Pershing Hall</b>. '
 'New since the evening brief: <b>Chandler replied on the Threshold thread at 5:02 PM, and you forwarded it to Eelco at 7:02 asking for ideas</b> &mdash; once he weighs in, Chandler is owed an answer. '
 'Out of yesterday&rsquo;s GamifyOS call: <b>they want Voxtell as a possible implementation partner</b> on their enterprise platform play; your take-aways are a <b>light technical-diligence call with the platform&rsquo;s founder</b>, and Dustin pegged a <b>Diego strategy meeting for today that isn&rsquo;t on your calendar</b>. '
 '<b>Emilio is back today</b> &mdash; watch for a Smart City reply &mdash; and Friday opens with the <b>GigTel onboarding at 7:30 AM</b>. Yesterday&rsquo;s two <b>suspicious billing-style emails are still worth a verify-and-report decision</b>; treat with care, open nothing. '
 'Still open: the <b>Caroline draft (day eight, the last one standing)</b>, the <b>Exit Code ACH re-send (thirteenth day)</b>, and <b>Chandler&rsquo;s Tess admin login</b>. No reactions saved.</p>')
s = s[:a] + masthead_new + s[b:]

# ---------- A3: ledger tail ----------
s = rep('Tuesday closed <b>10&ndash;0&ndash;1</b> &mdash; failures at 6:52 and 7:24 AM, then an <b>eight-failure evening run (6:07, 6:16, 6:18, 6:31, 7:12, 7:20, 7:40, 8:05 PM)</b> around a lone <b>7:21 success</b> &mdash; verified Wednesday morning with trash included; eleven alerts, the heaviest day since Sunday&rsquo;s seventeen. A <b>failure at 5:26 AM</b> opened Wednesday; a <b>success at 7:10</b> and a <b>failure at 7:26</b> followed, and the <b>evening window returned with failures at 6:03, 6:51 and 8:41 PM</b> &mdash; <b>5&ndash;0&ndash;1 by 9:07, window open</b>.',
        'Wednesday closed <b>5&ndash;0&ndash;1</b> &mdash; failures at 5:26 and 7:26 AM around a <b>7:10 success</b>, then a <b>third straight evening window: failures at 6:03, 6:51 and 8:41 PM</b> &mdash; verified Thursday morning with trash included; six alerts, roughly half of Tuesday&rsquo;s load. The overnight into Thursday was clean &mdash; <b>0&ndash;0&ndash;0 by 6:10, window open</b>.', 1)

# ---------- A4: flag h3 + p ----------
s = rep('Two evening failure windows in a row &mdash; the call logs are today&rsquo;s first stop',
        'Three evening failure windows in a row &mdash; the call logs can&rsquo;t wait another day', 1)
f_start = '<p><b>Tuesday ran ten failures against one success</b>, most in an evening window 6:07&ndash;8:05 PM'
f_end = 'Still open: the <b>Caroline draft</b> (Smart City went out Wednesday afternoon), the <b>Exit Code re-send (twelfth day)</b>, and <b>Chandler&rsquo;s Tess admin login</b> (the broken password reset fix is still with Voxtell).</p>'
assert s.count(f_start) == 1 and s.count(f_end) == 1
a = s.index(f_start); b = s.index(f_end) + len(f_end)
flag_new = ('<p><b>Wednesday closed 5&ndash;0&ndash;1</b>: failures at 5:26 and 7:26 AM around a 7:10 success, then <b>the third evening failure window in a row &mdash; 6:03, 6:51 and 8:41 PM</b>. Monday clustered in the evening, Tuesday ran eight failures 6:07&ndash;8:05, Wednesday did it again &mdash; every evening since the migration. The alerts alone still don&rsquo;t say whether this is one customer or many, which is why <b>the call logs need eyes this morning</b>; the natural slot is the front of DW 8:30&ndash;12:30, before the 11 AM webinar. '
 'Also moved overnight: <b>Chandler answered on the Threshold thread at 5:02 PM</b>, and you forwarded it to Eelco at 7:02 &mdash; <b>&ldquo;I&rsquo;m not sure what to say to him&rdquo;</b> &mdash; so when Eelco responds, Chandler is owed a reply. '
 'Still open: the <b>Caroline draft</b> (day eight &mdash; Smart City went out Wednesday), the <b>Exit Code re-send (thirteenth day)</b>, and <b>Chandler&rsquo;s Tess admin login</b> (the broken password reset fix is still with Voxtell).</p>')
s = s[:a] + flag_new + s[b:]

# ---------- A5: todaynote + sched ----------
s = rep('Wednesday &mdash; 12h &mdash; community morning, client afternoon, light bed, Zilker evening',
        'Thursday &mdash; 10h &mdash; deep-work morning, client afternoon, Soir&eacute;e evening', 1)
sc_start = '<div class="card sched" id="todaysched">'
assert s.count(sc_start) == 1
a = s.index(sc_start); b = s.index('</section>', a)
sched_new = '''<div class="card sched" id="todaysched">
        <div class="slot"><div class="t">8:30&ndash;12:30</div><div class="w">Deep Work (Project Engineering)<small>First stop: <b>the call logs</b> &mdash; three evening failure windows in a row</small></div></div>
        <div class="slot"><div class="t">11:00&ndash;11:30</div><div class="w">Webinar: Your 2027 AI Plan<small>Inside DW &mdash; IT Voice&rsquo;s three predictions for the year ahead</small></div></div>
        <div class="slot free"><div class="t">12:30&ndash;2:00</div><div class="w">Open<small>The <b>Caroline draft</b> is one click from sent &mdash; and <b>Emilio is back today</b></small></div></div>
        <div class="slot"><div class="t">2:00&ndash;3:00</div><div class="w">Mark Glover &mdash; Hernia Specialist</div></div>
        <div class="slot"><div class="t">3:30&ndash;4:00</div><div class="w">Reserved</div></div>
        <div class="slot"><div class="t">4:00&ndash;5:00</div><div class="w">Call with Scott Van Camp</div></div>
        <div class="slot free"><div class="t">5:00&ndash;6:00</div><div class="w">Open<small>Buffer before the Soir&eacute;e</small></div></div>
        <div class="slot"><div class="t">6:00&ndash;9:00</div><div class="w">Austin AI Community: Holiday Soir&eacute;e<small>Pershing Hall &mdash; Dustin pegged a Diego strategy meeting for today that never landed on your calendar</small></div></div>
      </div>
    '''
s = s[:a] + sched_new + s[b:]

# ---------- A6: chart bars, xaxis, weeknote ----------
marker = '<span>8h sustainable load</span></div>\n'
assert s.count(marker) == 1
a = s.index(marker) + len(marker)
b = s.index('        </div>\n        <div class="xaxis"')
bars_new = '''          <div class="bar"><div class="tot" style="bottom:calc(71.43% + 6px)">10</div>
            <div class="seg m" style="height:39.29%"></div><div class="seg f" style="height:32.14%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(21.43% + 6px)">3</div>
            <div class="seg m" style="height:21.43%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(0% + 6px)">0</div>
            </div>
          <div class="bar"><div class="tot" style="bottom:calc(14.29% + 6px)">2</div>
            <div class="seg p" style="height:14.29%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(41.07% + 6px)">5.75</div>
            <div class="seg m" style="height:5.36%"></div><div class="seg f" style="height:35.71%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(62.5% + 6px)">8.75</div>
            <div class="seg m" style="height:26.79%"></div><div class="seg f" style="height:35.71%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(60.71% + 6px)">8.5</div>
            <div class="seg p" style="height:3.57%"></div><div class="seg m" style="height:21.43%"></div><div class="seg f" style="height:35.71%"></div></div>
'''
s = s[:a] + bars_new + s[b:]
s = rep('<div><b>Wed</b>2</div><div><b>Thu</b>3</div>\n          <div><b>Fri</b>4</div><div><b>Sat</b>5</div><div><b>Sun</b>6</div><div><b>Mon</b>7</div><div><b>Tue</b>8</div>',
        '<div><b>Thu</b>3</div><div><b>Fri</b>4</div>\n          <div><b>Sat</b>5</div><div><b>Sun</b>6</div><div><b>Mon</b>7</div><div><b>Tue</b>8</div><div><b>Wed</b>9</div>', 1)
s = rep('Wed Dec 2 &ndash; Tue Dec 8', 'Thu Dec 3 &ndash; Wed Dec 9', 1)

# ---------- A7: markers opening + Exit Code ----------
s = rep('Monday closed 3&ndash;1&ndash;1 and <b>Tuesday closed 10&ndash;0&ndash;1</b> &mdash; ten failures against a lone success, with an <b>eight-failure evening run 6:07&ndash;8:05 PM</b>; two heavy evening windows in a row on the successor model make <b>those call logs urgent</b>. Pipeline:',
        'Tuesday closed 10&ndash;0&ndash;1 and <b>Wednesday closed 5&ndash;0&ndash;1</b> &mdash; evening failures at 6:03, 6:51 and 8:41 PM; <b>three evening failure windows in a row on the successor model</b> make <b>those call logs urgent</b>. Pipeline:', 1)
s = rep('the re-send is on its twelfth day', 'the re-send is on its thirteenth day', 1)

# ---------- A8: project-brief Vapi line ----------
s = rep('Vapi retired the Claude model and auto-migrated your affected assistant Monday (4:31 AM notice); since then <b>Monday ran 3&ndash;1&ndash;1 and Tuesday 10&ndash;0&ndash;1</b>, both with evening failure windows &mdash; no longer a skim item: <b>the call logs need review</b>.',
        'Vapi retired the Claude model and auto-migrated your affected assistant Monday (4:31 AM notice); since then <b>Monday ran 3&ndash;1&ndash;1, Tuesday 10&ndash;0&ndash;1 and Wednesday 5&ndash;0&ndash;1</b> &mdash; three evening failure windows in a row: <b>the call logs need review</b>.', 1)

# ---------- A9: coming-up h4 + p ----------
s = rep('An 11.5h Wednesday, the Soir&eacute;e Thursday, a four-call Friday morning, then a quiet weekend',
        'A 10h Thursday ending at the Soir&eacute;e, a four-call Friday morning, then a quiet weekend', 1)
c_start = 'Today runs <b>12h</b>'
c_end = 'the <b>Exit Code re-send is on its twelfth day</b>.</p>'
assert s.count(c_start) == 1 and s.count(c_end) == 1
a = s.index(c_start); b = s.index(c_end) + len(c_end)
coming_new = ('Today runs <b>10h</b> &mdash; DW 8:30&ndash;12:30 with the <b>11 AM webinar</b> inside it, <b>Mark Glover at 2</b>, Reserved 3:30, <b>Scott Van Camp at 4</b>, and the <b>AI Community Holiday Soir&eacute;e 6&ndash;9 PM at Pershing Hall</b>. '
 'Tomorrow, Friday Dec 4, is the <b>four-call morning</b>: <b>GigTel onboarding at 7:30</b>, the <b>Crexendo EVP intro at 11</b>, <b>Access Systems at 11:30</b>, and <b>Mike Markwood of GeoStar at 12:30</b> &mdash; then the afternoon is clear. '
 'Saturday is clear, <b>Pilates and the red-light bed return Sunday</b>, Monday Dec 7 is a light 5.75h, and <b>Tuesday Dec 8 is the next stack &mdash; 8.75h</b> (Monthly Iris Sync 9, Izzy 10, ATS 10:30, GamifyOS noon, Parr PT 3:15 &mdash; <b>Iris training paused Dec 8 and 15 at Jason Dow&rsquo;s ask, resuming Dec 22</b>; the paused session still sits on the calendar, so expect the invite to come down). '
 '<b>Wednesday Dec 9 brings the first biweekly Heart-Led Wellness session, 11:30&ndash;1:30</b>, inside an 8.5h day. '
 'Carried: <b>the Cathy call</b> (fifty days), <b>the CCI booking</b>, the drip campaign (<b>in build, target Christmas</b>) and performance reports, the ATS five, the Whova trio, and the Sahiti intro &mdash; the <b>Caroline draft is the last one standing (day eight)</b>, and the <b>Exit Code re-send is on its thirteenth day</b>.</p>')
s = s[:a] + coming_new + s[b:]

# ---------- B: ages +1 (Dec 2 -> Dec 3) ----------
s = rep('day eighty-seven', 'day eighty-eight', 3)
s = rep('day eighty-six', 'day eighty-seven', 3)
s = rep('night seventy-nine', 'night eighty', 2)
s = rep('day seventy-eight', 'day seventy-nine', 1)
s = rep('eighty-one days past', 'eighty-two days past', 4)
s = rep('seventy-one days past', 'seventy-two days past', 1)
s = rep('fifty-second day double-approved', 'fifty-third day double-approved', 1)
s = rep('day fifty-two', 'day fifty-three', 2)
s = rep('Forty-nine days past', 'Fifty days past', 2)
s = rep('forty-nine days past', 'fifty days past', 2)
s = rep('(forty-nine days)', '(fifty days)', 1)   # second instance was in the respliced coming-up p
s = rep('Day forty-four', 'Day forty-five', 3)
s = rep('day forty-four', 'day forty-five', 1)
s = rep('107 days old', '108 days old', 1)
s = rep('Ages as of Dec 2', 'Ages as of Dec 3', 1)

# ---------- C: global sanity asserts ----------
assert s.count('__CC_STATE__') == 1
assert s.count('__CC_TEMPLATE__') == 1
assert s.count('data-react-task="') == 59, s.count('data-react-task="')
assert s.count('class="bar"') == 7
assert s.count('class="slot free"') == 4, s.count('class="slot free"')
assert s.count('2026-12-03T06:10:00-06:00') == 2
assert s.count('2026-12-02T21:07:00-06:00') == 0
assert s.count('window open') == 2
assert s.count('Good morning, Bodhi.') == 1
assert s.count('No reactions saved.') == 1
assert s.count('hit day thirty') == 1
assert s.count('thirty-three days now') == 1
assert s.count('day forty-six of billed Logs') == 1
assert s.count('twelfth day') == 0
assert s.count('thirteenth day') == 4  # masthead, flag, coming-up, markers
assert s.count('the re-send is on its thirteenth day') == 1
assert s.count('tomorrow') == 2
assert s.count('Thursday, December 3') == 1
assert s.count('Today runs <b>10h</b>') == 1
for bad in ['ebccf397','atscall','3,082','Jose Luiz','5WY67Sa2','PasswordReset','billcenter.net',
            'hw7Mh6cK','pY3DM73R','bT5uDhjRSBk3','mm7me9zr','fK9Bn7og','quoter.com','smartkonnect.app',
            'jY9Li67u','vercel-dns','vee.js','claude-sonnet','claude-haiku','spa-jzeq-dqt',
            '3786223867732','120836304','televolve','209.189.202.13','199.191.62.116',
            'humenetwork.com','275255105845747','bE3ze98A','desimonelawoffice','832) 621-0011','Vee live',
            'DOCL-9803123','customer.voxtell.com']:
    assert bad not in s, f"bad string present: {bad}"

open(P, 'w').write(s)
print("Thursday day-turn applied OK; template chars:", len(s))
