#!/usr/bin/env python3
# Friday Dec 4 day-turn: close Thursday 2-0-1 (streak broke, no evening window),
# open Friday (7h: four-call morning + Heart-Led block 1-5), Chandler login RESOLVED,
# Vapi gpt-5 Dec 10 migration notice, new Wheelock draft, roll chart Fri Dec 4 - Thu Dec 10, ages +1.
import sys

P = 'page-template.html'
s = open(P).read()

def rep(old, new, n):
    c = s.count(old)
    assert c == n, f"rep count {c} != {n} for: {old[:70]!r}"
    return s.replace(old, new)

# ---------- A1: stamps, brief line, eyebrow, greeting ----------
s = rep('2026-12-03T21:07:00-06:00', '2026-12-04T06:10:00-06:00', 2)
s = rep('Brief compiled</b> Thu 6:10 AM &middot; data checked Thu 9:07 PM CT',
        'Brief compiled</b> Fri 6:10 AM &middot; data checked Fri 6:10 AM CT', 1)
s = rep('Thursday, December 3', 'Friday, December 4', 1)
s = rep('Good evening, Bodhi.', 'Good morning, Bodhi.', 1)

# ---------- A2: masthead index-splice ----------
m_start = 'Wednesday closed <b>5&ndash;0&ndash;1</b> &mdash; quieter than Tuesday&rsquo;s ten'
m_end = 'No reactions saved.</p>'
assert s.count(m_start) == 1 and s.count(m_end) == 1
a = s.index(m_start); b = s.index(m_end) + len(m_end)
masthead_new = ('Thursday closed <b>2&ndash;0&ndash;1</b> &mdash; failures at 6:53 and 7:11 AM around a 7:23 success, and <b>no evening window: the first clean evening since the migration</b>. The overnight into Friday was clean too. '
 'Two closes overnight: <b>Chandler is in &mdash; his 6:07 PM reply confirmed the login works</b> (&ldquo;I am in the system. I will start working on things&rdquo;), ending the Tess admin chase &mdash; and the <b>hernia consult recommended robotic surgery</b>; timing and next steps are in the meeting note. '
 'Today is the <b>four-call morning</b>: <b>GigTel onboarding at 7:30</b> with Corey, Thomas and Tanner, the <b>Crexendo EVP intro at 11</b>, <b>Access Systems at 11:30</b>, and <b>Mike Markwood of GeoStar at 12:30</b> &mdash; then a <b>new Heart-Led Wellness work block 1&ndash;5</b>. '
 'One date to watch: <b>Vapi retires gpt-5 on Dec 10</b> and will auto-migrate affected assistants (3:12 AM notice) &mdash; the last migration preceded three evening failure windows. '
 'Drafts: <b>Caroline is on day nine</b>, and your <b>Wheelock reply drafted Thursday morning is still unsent</b>. The suspicious billing-style emails from Wednesday are <b>still worth a verify-and-report decision</b>. Still open: the <b>Exit Code ACH re-send (fourteenth day)</b>. No reactions saved.</p>')
s = s[:a] + masthead_new + s[b:]

# ---------- A3: ledger tail (index-splice over the evolved tick text) ----------
l_start = 'Wednesday closed <b>5&ndash;0&ndash;1</b> &mdash; failures at 5:26 and 7:26 AM'
l_end = 'the first quiet evening since the migration</b>.'
assert s.count(l_start) == 1 and s.count(l_end) == 1
a = s.index(l_start); b = s.index(l_end) + len(l_end)
ledger_new = ('Thursday closed <b>2&ndash;0&ndash;1</b> &mdash; failures at 6:53 and 7:11 AM around a <b>7:23 success</b>, and <b>no evening window: the first clean evening since the migration</b> &mdash; verified Friday morning with trash included; three alerts, the lightest day since the migration. The overnight into Friday was clean &mdash; <b>0&ndash;0&ndash;0 by 6:10, window open</b>.')
s = s[:a] + ledger_new + s[b:]

# ---------- A4: flag h3 + p ----------
s = rep('Three evening failure windows in a row &mdash; the call logs can&rsquo;t wait another day',
        'The evening failure streak broke Thursday &mdash; next watch-point is Vapi&rsquo;s Dec 10 migration', 1)
f_start = '<p><b>Wednesday closed 5&ndash;0&ndash;1</b>: failures at 5:26 and 7:26 AM'
f_end = 'Still open: the <b>Caroline draft</b> (day eight &mdash; Smart City went out Wednesday), the <b>Exit Code re-send (thirteenth day)</b>, and <b>Chandler&rsquo;s Tess admin login</b> (the broken password reset fix is still with Voxtell).</p>'
assert s.count(f_start) == 1 and s.count(f_end) == 1
a = s.index(f_start); b = s.index(f_end) + len(f_end)
flag_new = ('<p><b>The evening failure streak broke.</b> Monday, Tuesday and Wednesday each ran an evening failure window after the Vapi migration; <b>Thursday closed 2&ndash;0&ndash;1 with a clean evening</b> &mdash; two early-morning failures, a 7:23 success, nothing after. The call logs are still worth the look you planned (knowing why it stopped matters as much as that it stopped), but the pressure is off. '
 'The next watch-point is <b>Dec 10: Vapi retires gpt-5 and auto-migrates affected assistants</b> &mdash; the same mechanism that opened this week&rsquo;s story &mdash; worth checking which assistants are affected before it lands. '
 '<b>Chandler&rsquo;s Tess admin login is resolved</b> &mdash; he confirmed access at 6:07 PM and is starting work &mdash; so the open items are down to the <b>Caroline draft (day nine)</b>, the <b>Wheelock reply draft</b> (one click from sent since Thursday 9:05 AM), and the <b>Exit Code re-send (fourteenth day)</b>.</p>')
s = s[:a] + flag_new + s[b:]

# ---------- A5: todaynote + sched ----------
s = rep('Thursday &mdash; 10h &mdash; deep-work morning, client afternoon, Soir&eacute;e evening',
        'Friday &mdash; 7h &mdash; four-call morning, Heart-Led afternoon block', 1)
sc_start = '<div class="card sched" id="todaysched">'
assert s.count(sc_start) == 1
a = s.index(sc_start); b = s.index('</section>', a)
sched_new = '''<div class="card sched" id="todaysched">
        <div class="slot"><div class="t">7:30&ndash;8:30</div><div class="w">Voxtell AI &lt;&gt; GigTel onboarding<small>Corey, Thomas and Tanner, with Jr &mdash; booked within hours of their yes</small></div></div>
        <div class="slot free"><div class="t">8:30&ndash;11:00</div><div class="w">Open<small>The <b>Caroline</b> (day nine) and <b>Wheelock</b> drafts are one click from sent</small></div></div>
        <div class="slot"><div class="t">11:00&ndash;11:30</div><div class="w">Crexendo &mdash; EVP Program Introduction<small>Jessie Mabanglo, Ross Weber, Nishith Chudasama</small></div></div>
        <div class="slot"><div class="t">11:30&ndash;12:30</div><div class="w">Access Systems follow-up<small>Nicole Berry and team</small></div></div>
        <div class="slot"><div class="t">12:30&ndash;1:00</div><div class="w">Mike Markwood &mdash; GeoStar Communications</div></div>
        <div class="slot"><div class="t">1:00&ndash;5:00</div><div class="w">Heart-Led Wellness work (Ashlyn)<small>New block &mdash; ahead of the first biweekly session Wednesday</small></div></div>
        <div class="slot free"><div class="t">5:00&ndash;</div><div class="w">Evening<small>Clear</small></div></div>
      </div>
    '''
s = s[:a] + sched_new + s[b:]

# ---------- A6: chart bars, xaxis, weeknote ----------
marker = '<span>8h sustainable load</span></div>\n'
assert s.count(marker) == 1
a = s.index(marker) + len(marker)
b = s.index('        </div>\n        <div class="xaxis"')
bars_new = '''          <div class="bar"><div class="tot" style="bottom:calc(50% + 6px)">7</div>
            <div class="seg m" style="height:50%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(14.29% + 6px)">2</div>
            <div class="seg m" style="height:14.29%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(14.29% + 6px)">2</div>
            <div class="seg p" style="height:14.29%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(44.64% + 6px)">6.25</div>
            <div class="seg m" style="height:8.93%"></div><div class="seg f" style="height:35.71%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(62.5% + 6px)">8.75</div>
            <div class="seg m" style="height:26.79%"></div><div class="seg f" style="height:35.71%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(60.71% + 6px)">8.5</div>
            <div class="seg p" style="height:3.57%"></div><div class="seg m" style="height:21.43%"></div><div class="seg f" style="height:35.71%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(53.57% + 6px)">7.5</div>
            <div class="seg m" style="height:21.43%"></div><div class="seg f" style="height:32.14%"></div></div>
'''
s = s[:a] + bars_new + s[b:]
s = rep('<div><b>Thu</b>3</div><div><b>Fri</b>4</div>\n          <div><b>Sat</b>5</div><div><b>Sun</b>6</div><div><b>Mon</b>7</div><div><b>Tue</b>8</div><div><b>Wed</b>9</div>',
        '<div><b>Fri</b>4</div><div><b>Sat</b>5</div>\n          <div><b>Sun</b>6</div><div><b>Mon</b>7</div><div><b>Tue</b>8</div><div><b>Wed</b>9</div><div><b>Thu</b>10</div>', 1)
s = rep('Thu Dec 3 &ndash; Wed Dec 9', 'Fri Dec 4 &ndash; Thu Dec 10', 1)

# ---------- A7: markers opening + Exit Code ----------
s = rep('Tuesday closed 10&ndash;0&ndash;1 and <b>Wednesday closed 5&ndash;0&ndash;1</b> &mdash; evening failures at 6:03, 6:51 and 8:41 PM; <b>three evening failure windows in a row on the successor model</b> make <b>those call logs urgent</b>. Pipeline:',
        'Wednesday closed 5&ndash;0&ndash;1 and <b>Thursday closed 2&ndash;0&ndash;1 with no evening window</b> &mdash; the evening failure streak broke; the next watch-point is the <b>Dec 10 Vapi migration</b>. Pipeline:', 1)
s = rep('the re-send is on its thirteenth day', 'the re-send is on its fourteenth day', 1)

# ---------- A8: project-brief Vapi line ----------
s = rep('Vapi retired the Claude model and auto-migrated your affected assistant Monday (4:31 AM notice); since then <b>Monday ran 3&ndash;1&ndash;1, Tuesday 10&ndash;0&ndash;1 and Wednesday 5&ndash;0&ndash;1</b> &mdash; three evening failure windows in a row: <b>the call logs need review</b>.',
        'Vapi retired the Claude model and auto-migrated your affected assistant Monday (4:31 AM notice); Monday through Wednesday each ran an evening failure window, then <b>Thursday closed 2&ndash;0&ndash;1 with a clean evening &mdash; the streak broke</b>. Next: <b>Vapi retires gpt-5 on Dec 10</b> and will auto-migrate affected assistants again (Friday 3:12 AM notice) &mdash; worth checking which assistants are on it beforehand.', 1)

# ---------- A9: coming-up h4 + p ----------
s = rep('A 10h Thursday ending at the Soir&eacute;e, a four-call Friday morning, then a quiet weekend',
        'A 7h Friday &mdash; four calls, then a Heart-Led block &mdash; a finances Saturday, and the Dec 8 stack ahead', 1)
c_start = 'Today runs <b>10h</b>'
c_end = 'the <b>Exit Code re-send is on its thirteenth day</b>.</p>'
assert s.count(c_start) == 1 and s.count(c_end) == 1
a = s.index(c_start); b = s.index(c_end) + len(c_end)
coming_new = ('Today runs <b>7h</b> &mdash; the <b>four-call morning</b> (GigTel onboarding 7:30, Crexendo EVP 11, Access Systems 11:30, GeoStar 12:30), then a <b>new Heart-Led Wellness work block 1&ndash;5</b>. '
 'Tomorrow, Saturday, has one block &mdash; <b>personal finances 10&ndash;12</b> &mdash; and <b>Pilates and the red-light bed return Sunday</b>. '
 'Monday Dec 7 is 6.25h (Weekly Product Sync 8, DW 10&ndash;2, the <b>2 PM Regina call</b> inside TTT), and <b>Tuesday Dec 8 is the next stack &mdash; 8.75h</b> (Monthly Iris Sync 9, Izzy 10, ATS 10:30, GamifyOS noon, Parr PT 3:15 &mdash; <b>Iris training paused Dec 8 and 15 at Jason Dow&rsquo;s ask, resuming Dec 22</b>; the paused invite still sits on the calendar). '
 '<b>Wednesday Dec 9 brings the first biweekly Heart-Led session 11:30&ndash;1:30</b> inside an 8.5h day, and <b>Thursday Dec 10 is 7.5h</b>: DW 8:30&ndash;12:30 with your <b>content-creation workshop 10&ndash;12</b> inside it, Reserved 1:30, and <b>Scott Van Camp at 2</b> &mdash; plus it&rsquo;s <b>Vapi migration day</b>. Saturday Dec 12 is <b>Gevity&rsquo;s anniversary and holiday party, 7&ndash;10 PM</b>. '
 'Carried: <b>the Cathy call</b> (fifty-one days), <b>the CCI booking</b>, the drip campaign (<b>in build, target Christmas</b>) and performance reports, the ATS five, the Whova trio, and the Sahiti intro &mdash; the <b>Caroline draft is on day nine</b>, the <b>Wheelock reply draft from Thursday is one click from sent</b>, and the <b>Exit Code re-send is on its fourteenth day</b>.</p>')
s = s[:a] + coming_new + s[b:]

# ---------- B: ages +1 (Dec 3 -> Dec 4) ----------
s = rep('day eighty-eight', 'day eighty-nine', 3)
s = rep('day eighty-seven', 'day eighty-eight', 3)
s = rep('night eighty', 'night eighty-one', 2)
s = rep('day seventy-nine', 'day eighty', 1)
s = rep('eighty-two days past', 'eighty-three days past', 4)
s = rep('seventy-two days past', 'seventy-three days past', 1)
s = rep('fifty-third day double-approved', 'fifty-fourth day double-approved', 1)
s = rep('day fifty-three', 'day fifty-four', 2)
s = rep('Fifty days past', 'Fifty-one days past', 2)
s = rep('fifty days past', 'fifty-one days past', 2)
s = rep('(fifty days)', '(fifty-one days)', 1)   # second instance was in the respliced coming-up p
s = rep('Day forty-five', 'Day forty-six', 3)
s = rep('day forty-five', 'day forty-six', 1)
s = rep('108 days old', '109 days old', 1)
s = rep('Ages as of Dec 3', 'Ages as of Dec 4', 1)

# ---------- C: global sanity asserts ----------
assert s.count('__CC_STATE__') == 1
assert s.count('__CC_TEMPLATE__') == 1
assert s.count('data-react-task="') == 59, s.count('data-react-task="')
assert s.count('class="bar"') == 7
assert s.count('class="slot free"') == 4, s.count('class="slot free"')
assert s.count('2026-12-04T06:10:00-06:00') == 2
assert s.count('2026-12-03T21:07:00-06:00') == 0
assert s.count('window open') == 2
assert s.count('Good morning, Bodhi.') == 1
assert s.count('No reactions saved.') == 1
assert s.count('hit day thirty') == 1
assert s.count('thirty-three days now') == 1
assert s.count('day forty-six of billed Logs') == 1
assert s.count('thirteenth day') == 0
assert s.count('fourteenth day') == 4  # masthead, flag, coming-up, markers
assert s.count('the re-send is on its fourteenth day') == 1
assert s.count('tomorrow') == 2
assert s.count('Friday, December 4') == 1
assert s.count('Today runs <b>7h</b>') == 1
for bad in ['ebccf397','atscall','3,082','Jose Luiz','5WY67Sa2','PasswordReset','billcenter.net',
            'hw7Mh6cK','pY3DM73R','bT5uDhjRSBk3','mm7me9zr','fK9Bn7og','quoter.com','smartkonnect.app',
            'jY9Li67u','vercel-dns','vee.js','claude-sonnet','claude-haiku','spa-jzeq-dqt',
            '3786223867732','120836304','televolve','209.189.202.13','199.191.62.116',
            'humenetwork.com','275255105845747','bE3ze98A','desimonelawoffice','832) 621-0011','Vee live',
            'DOCL-9803123','customer.voxtell.com','714875','43667201','gpt-5.6-luna']:
    assert bad not in s, f"bad string present: {bad}"

open(P, 'w').write(s)
print("Friday day-turn applied OK; template chars:", len(s))
