#!/usr/bin/env python3
# Wednesday Dec 2 day-turn: close Tuesday 10-0-1, open Wednesday (11.5h, Karissa call new),
# GigTel onboarding booked Fri 7:30, roll chart Wed Dec 2 - Tue Dec 8, ages +1.
import sys

P = 'page-template.html'
s = open(P).read()

def rep(old, new, n):
    c = s.count(old)
    assert c == n, f"rep count {c} != {n} for: {old[:70]!r}"
    return s.replace(old, new)

# ---------- A1: stamps, brief line, eyebrow, greeting ----------
s = rep('2026-12-01T21:07:00-06:00', '2026-12-02T06:10:00-06:00', 2)
s = rep('Brief compiled</b> Tue 6:11 AM &middot; data checked Tue 9:07 PM CT',
        'Brief compiled</b> Wed 6:10 AM &middot; data checked Wed 6:10 AM CT', 1)
s = rep('Tuesday, December 1', 'Wednesday, December 2', 1)
s = rep('Good evening, Bodhi.', 'Good morning, Bodhi.', 1)

# ---------- A2: masthead index-splice ----------
m_start = 'Monday closed <b>3&ndash;1&ndash;1</b>, the first full day on the successor model'
m_end = 'No reactions saved.</p>'
assert s.count(m_start) == 1 and s.count(m_end) == 1
a = s.index(m_start); b = s.index(m_end) + len(m_end)
masthead_new = ('Tuesday closed <b>10&ndash;0&ndash;1</b> &mdash; ten failures against a lone 7:21 PM success, most in an <b>eight-failure evening run from 6:07 to 8:05</b>; after Monday&rsquo;s evening cluster, that is <b>two heavy evening windows in a row on the successor model, and the call logs are the morning&rsquo;s first stop</b>. A <b>failure at 5:26 AM</b> has already opened Wednesday. The peak day itself delivered &mdash; all eight calls ran &mdash; and <b>GigTel wasted no time: onboarding is booked for Friday 7:30 AM</b> with Corey, Thomas and Tanner. '
 'Today grew again overnight: a <b>Karissa (ATS) marketing-collateral call at 3</b> lands on top of TTT, making <b>Wednesday 11.5h</b> with the Dustin + Taylor GamifyOS call at 1 and <b>Asymmetric Austin 5:30&ndash;7:30</b>. '
 'Out of Tuesday&rsquo;s meetings: <b>RV Country is a churn risk</b> (Izzy check-in), <b>FieldRoutes is off the table</b> at ATS, and the <b>DeSimone MCP setup moved to next steps</b>. '
 'Still open: the <b>Caroline and Smart City drafts</b> (days seven and eight), the <b>Exit Code ACH re-send (twelfth day)</b>, and <b>Chandler&rsquo;s Tess admin login</b>. No reactions saved.</p>')
s = s[:a] + masthead_new + s[b:]

# ---------- A3: ledger tail ----------
s = rep('The overnight into Tuesday was clean; failures at <b>6:52 and 7:24 AM</b> opened the day, and the <b>evening window returned hard: failures at 6:07, 6:16, 6:18, 6:31, 7:12, 7:20, 7:40 and 8:05 PM</b> around a lone <b>success at 7:21</b> &mdash; <b>10&ndash;0&ndash;1 by 9:07, window open</b>.',
        'Tuesday closed <b>10&ndash;0&ndash;1</b> &mdash; failures at 6:52 and 7:24 AM, then an <b>eight-failure evening run (6:07, 6:16, 6:18, 6:31, 7:12, 7:20, 7:40, 8:05 PM)</b> around a lone <b>7:21 success</b> &mdash; verified Wednesday morning with trash included; eleven alerts, the heaviest day since Sunday&rsquo;s seventeen. A <b>failure at 5:26 AM</b> opened Wednesday &mdash; <b>1&ndash;0&ndash;0 by 6:10, window open</b>.', 1)

# ---------- A4: flag h3 + p ----------
s = rep('The week&rsquo;s peak day &mdash; 12h &mdash; and the Lakeland review landed ahead of the Iris sessions',
        'Two evening failure windows in a row &mdash; the call logs are today&rsquo;s first stop', 1)
f_start = '<p>The <b>Gusto decision (4 PM) and the Level app release call (2:30)</b> moved from Monday'
f_end = 'the <b>Exit Code re-send (eleventh day)</b>.</p>'
assert s.count(f_start) == 1 and s.count(f_end) == 1
a = s.index(f_start); b = s.index(f_end) + len(f_end)
flag_new = ('<p><b>Tuesday ran ten failures against one success</b>, most in an evening window 6:07&ndash;8:05 PM &mdash; the same pattern as Monday evening, two days into the successor model, and a <b>5:26 AM failure has already opened today</b>. The alerts alone don&rsquo;t say whether this is one customer or many, which is why <b>the call logs need eyes this morning</b> &mdash; the natural slot is early DW, before the 1 PM GamifyOS call. '
 'The day itself is <b>11.5h</b>: Sustainable Ambition 9:30, Board Group 10:30, <b>Dustin + Taylor at 1</b> inside DW 11&ndash;3, the <b>new Karissa marketing-collateral call at 3</b> (sharing the hour with TTT, with the ATS AI Assist brand kit in hand), and <b>Asymmetric Austin 5:30&ndash;7:30</b>. '
 'The pipeline moved overnight too: <b>GigTel onboarding is on Friday&rsquo;s calendar at 7:30 AM</b>, booked within hours of their &ldquo;we&rsquo;re moving forward.&rdquo; '
 'Still open: the <b>Caroline and Smart City drafts</b>, the <b>Exit Code re-send (twelfth day)</b>, and <b>Chandler&rsquo;s Tess admin login</b> (the broken password reset fix is still with Voxtell).</p>')
s = s[:a] + flag_new + s[b:]

# ---------- A5: todaynote + sched ----------
s = rep('Tuesday &mdash; the peak &mdash; eight calls, 12h',
        'Wednesday &mdash; 11.5h &mdash; community morning, client afternoon, Zilker evening', 1)
sc_start = '<div class="card sched" id="todaysched">'
assert s.count(sc_start) == 1
a = s.index(sc_start); b = s.index('</section>', a)
sched_new = '''<div class="card sched" id="todaysched">
        <div class="slot"><div class="t">9:00&ndash;9:30</div><div class="w">Recover + Shower</div></div>
        <div class="slot"><div class="t">9:30&ndash;10:30</div><div class="w">Sustainable Ambition &mdash; Weekly Gathering</div></div>
        <div class="slot"><div class="t">10:30&ndash;11:30</div><div class="w">Sustainable Ambition Board Group</div></div>
        <div class="slot"><div class="t">11:00&ndash;3:00</div><div class="w">Deep Work (Project Engineering)<small>First stop: <b>Tuesday&rsquo;s call logs</b> &mdash; ten failures, one success, mostly the evening run</small></div></div>
        <div class="slot"><div class="t">1:00&ndash;2:00</div><div class="w">Dustin + Taylor/Bodhi (GamifyOS)<small>New overnight &mdash; follows Monday&rsquo;s scope-creep and retainer discussion</small></div></div>
        <div class="slot"><div class="t">3:00&ndash;4:00</div><div class="w">Karissa &mdash; ATS marketing collateral<small>New overnight, shares the hour with TTT &mdash; the ATS AI Assist brand kit arrived yesterday</small></div></div>
        <div class="slot"><div class="t">3:00&ndash;4:00</div><div class="w">Transition, Talking, Triage<small>Squeezed by the Karissa call</small></div></div>
        <div class="slot free"><div class="t">4:00&ndash;5:30</div><div class="w">Open<small>The <b>Caroline</b> and <b>Smart City</b> drafts are one click from sent</small></div></div>
        <div class="slot"><div class="t">5:30&ndash;7:30</div><div class="w">Asymmetric Austin: AI Leaders and Experts<small>Zilker Brewing, outdoors &mdash; the weather looks good</small></div></div>
        <div class="slot free"><div class="t">7:30&ndash;</div><div class="w">Evening<small>Clear</small></div></div>
      </div>
    '''
s = s[:a] + sched_new + s[b:]

# ---------- A6: chart bars, xaxis, weeknote ----------
marker = '<span>8h sustainable load</span></div>\n'
assert s.count(marker) == 1
a = s.index(marker) + len(marker)
b = s.index('        </div>\n        <div class="xaxis"')
bars_new = '''          <div class="bar"><div class="tot" style="bottom:calc(82.14% + 6px)">11.5</div>
            <div class="seg p" style="height:3.57%"></div><div class="seg m" style="height:42.86%"></div><div class="seg f" style="height:35.71%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(71.43% + 6px)">10</div>
            <div class="seg m" style="height:39.29%"></div><div class="seg f" style="height:32.14%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(21.43% + 6px)">3</div>
            <div class="seg m" style="height:21.43%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(0% + 6px)">0</div>
            </div>
          <div class="bar"><div class="tot" style="bottom:calc(14.29% + 6px)">2</div>
            <div class="seg p" style="height:14.29%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(41.07% + 6px)">5.75</div>
            <div class="seg m" style="height:5.36%"></div><div class="seg f" style="height:35.71%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(69.64% + 6px)">9.75</div>
            <div class="seg m" style="height:33.93%"></div><div class="seg f" style="height:35.71%"></div></div>
'''
s = s[:a] + bars_new + s[b:]
s = rep('<div><b>Tue</b>1</div><div><b>Wed</b>2</div>\n          <div><b>Thu</b>3</div><div><b>Fri</b>4</div><div><b>Sat</b>5</div><div><b>Sun</b>6</div><div><b>Mon</b>7</div>',
        '<div><b>Wed</b>2</div><div><b>Thu</b>3</div>\n          <div><b>Fri</b>4</div><div><b>Sat</b>5</div><div><b>Sun</b>6</div><div><b>Mon</b>7</div><div><b>Tue</b>8</div>', 1)
s = rep('Tue Dec 1 &ndash; Mon Dec 7', 'Wed Dec 2 &ndash; Tue Dec 8', 1)

# ---------- A7: markers opening + Exit Code ----------
s = rep('Sunday closed 10&ndash;1&ndash;6 and <b>Monday closed 3&ndash;1&ndash;1</b> &mdash; the first day on the successor model ran quiet until the evening window (a 4:27 needs-attention, failures at 6:00, 6:04 and 8:59, a 6:46 success); Sunday&rsquo;s two failure clusters still make those call logs worth a look. Pipeline:',
        'Monday closed 3&ndash;1&ndash;1 and <b>Tuesday closed 10&ndash;0&ndash;1</b> &mdash; ten failures against a lone success, with an <b>eight-failure evening run 6:07&ndash;8:05 PM</b>; two heavy evening windows in a row on the successor model make <b>those call logs urgent</b>. Pipeline:', 1)
s = rep('the re-send is on its eleventh day', 'the re-send is on its twelfth day', 1)

# ---------- A8: project-brief Vapi line ----------
s = rep('Vapi retired the Claude model and auto-migrated your affected assistant Monday (4:31 AM notice); <b>Monday&rsquo;s calls closed 3&ndash;1&ndash;1</b> &mdash; an evening cluster worth a skim, nothing systemic.',
        'Vapi retired the Claude model and auto-migrated your affected assistant Monday (4:31 AM notice); since then <b>Monday ran 3&ndash;1&ndash;1 and Tuesday 10&ndash;0&ndash;1</b>, both with evening failure windows &mdash; no longer a skim item: <b>the call logs need review</b>.', 1)

# ---------- A9: coming-up h4 + p ----------
s = rep('The peak lands today &mdash; social evenings midweek, then the week eases',
        'An 11.5h Wednesday, the Soir&eacute;e Thursday, a four-call Friday morning, then a quiet weekend', 1)
c_start = 'Today is the <b>peak &mdash; 12h</b>:'
c_end = 'the <b>Exit Code re-send is on its eleventh day</b>.</p>'
assert s.count(c_start) == 1 and s.count(c_end) == 1
a = s.index(c_start); b = s.index(c_end) + len(c_end)
coming_new = ('Today runs <b>11.5h</b> &mdash; community morning (Sustainable Ambition 9:30, Board Group 10:30), DW 11&ndash;3 with the <b>Dustin + Taylor GamifyOS call at 1</b>, the <b>new Karissa / ATS collateral call at 3</b>, and <b>Asymmetric Austin at Zilker 5:30&ndash;7:30</b>. '
 'Tomorrow, Thursday Dec 3 &mdash; 10h: DW 8:30&ndash;12:30 with the <b>11 AM webinar</b> inside it, the 2 PM appointment, Reserved 3:30, <b>Scott Van Camp at 4</b>, and the <b>AI Community Holiday Soir&eacute;e 6&ndash;9 PM</b>. '
 'Friday is now a <b>four-call morning</b>: <b>GigTel onboarding at 7:30</b> (new &mdash; booked within hours of their yes), the <b>Crexendo EVP intro at 11</b>, <b>Access Systems at 11:30</b>, and <b>Mike Markwood of GeoStar at 12:30</b>. '
 'Saturday is clear, <b>Pilates and the red-light bed return Sunday</b>, Monday Dec 7 is a light 5.75h, and <b>Tuesday Dec 8 is the next stack &mdash; 9.75h</b> (Monthly Iris Sync 9, Izzy 10, ATS 10:30, GamifyOS noon, Iris training 1, Parr PT 3:15). '
 'Carried: <b>the Cathy call</b> (forty-nine days), <b>the CCI booking</b>, the drip campaign (<b>in build, target Christmas</b>) and performance reports, the ATS five, the Whova trio, and the Sahiti intro &mdash; the <b>second $5,000 SpectrumVoIP invoice is still in their approval queue</b>, and the <b>Exit Code re-send is on its twelfth day</b>.</p>')
s = s[:a] + coming_new + s[b:]

# ---------- B: ages +1 (Dec 1 -> Dec 2) ----------
s = rep('day eighty-six', 'day eighty-seven', 3)
s = rep('day eighty-five', 'day eighty-six', 3)
s = rep('night seventy-eight', 'night seventy-nine', 2)
s = rep('day seventy-seven', 'day seventy-eight', 1)
s = rep('eighty days past', 'eighty-one days past', 4)
s = rep('seventy days past', 'seventy-one days past', 1)
s = rep('fifty-first day double-approved', 'fifty-second day double-approved', 1)
s = rep('day fifty-one', 'day fifty-two', 2)
s = rep('Forty-eight days past', 'Forty-nine days past', 2)
s = rep('forty-eight days past', 'forty-nine days past', 2)
s = rep('(forty-eight days)', '(forty-nine days)', 1)   # second instance was in the respliced coming-up p
s = rep('Day forty-three', 'Day forty-four', 3)
s = rep('day forty-three', 'day forty-four', 1)         # second instance was in the respliced sched
s = rep('106 days old', '107 days old', 1)
s = rep('Ages as of Dec 1', 'Ages as of Dec 2', 1)

# ---------- C: global sanity asserts ----------
assert s.count('__CC_STATE__') == 1
assert s.count('__CC_TEMPLATE__') == 1
assert s.count('data-react-task="') == 59, s.count('data-react-task="')
assert s.count('class="bar"') == 7
assert s.count('class="slot free"') == 4, s.count('class="slot free"')
assert s.count('2026-12-02T06:10:00-06:00') == 2
assert s.count('2026-12-01T21:07:00-06:00') == 0
assert s.count('window open') == 2
assert s.count('Good morning, Bodhi.') == 1
assert s.count('No reactions saved.') == 1
assert s.count('hit day thirty') == 1
assert s.count('thirty-three days now') == 1
assert s.count('day forty-six of billed Logs') == 1
assert s.count('eleventh day') == 0
assert s.count('twelfth day') == 4  # masthead, flag, coming-up, markers
assert s.count('the re-send is on its twelfth day') == 1
assert s.count('tomorrow') == 2
for bad in ['ebccf397','atscall','3,082','Jose Luiz','5WY67Sa2','PasswordReset','billcenter.net',
            'hw7Mh6cK','pY3DM73R','bT5uDhjRSBk3','mm7me9zr','fK9Bn7og','quoter.com','smartkonnect.app',
            'jY9Li67u','vercel-dns','vee.js','claude-sonnet','claude-haiku','spa-jzeq-dqt',
            '3786223867732','120836304','televolve','209.189.202.13','199.191.62.116',
            'humenetwork.com','275255105845747','bE3ze98A','desimonelawoffice','832) 621-0011','Vee live']:
    assert bad not in s, f"bad string present: {bad}"

open(P, 'w').write(s)
print("Wednesday day-turn applied OK; template chars:", len(s))
