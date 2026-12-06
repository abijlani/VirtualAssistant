#!/usr/bin/env python3
# Sunday Dec 6 day-turn: close Saturday 5-0-2 (evening window ran again: 5:19/10:41 PM GARV,
# 6:04/8:14 Izzy-Night failures around a 7:39 success; 10:41 arrived post-tick), note the
# 1:01 AM overnight failure (Sunday opens 1-0-0), open Sunday (2h: Pilates 9:30 + red-light
# bed 10:30), roll chart Sun Dec 6 - Sat Dec 12 (Fri 11 clear, Sat 12 Gevity party 3h), ages +1.
import sys

P = 'page-template.html'
s = open(P).read()

def rep(old, new, n):
    c = s.count(old)
    assert c == n, f"rep count {c} != {n} for: {old[:70]!r}"
    return s.replace(old, new)

# ---------- A1: stamps, brief line, eyebrow, greeting ----------
s = rep('2026-12-05T21:07:00-06:00', '2026-12-06T07:07:00-06:00', 2)
s = rep('Brief compiled</b> Sat 7:07 AM &middot; data checked Sat 9:07 PM CT',
        'Brief compiled</b> Sun 7:07 AM &middot; data checked Sun 7:07 AM CT', 1)
s = rep('Saturday, December 5', 'Sunday, December 6', 1)
s = rep('Good evening, Bodhi.', 'Good morning, Bodhi.', 1)

# ---------- A2: masthead index-splice ----------
m_start = 'Friday closed <b>10&ndash;0&ndash;4</b> &mdash; fourteen alerts, the heaviest day'
m_end = 'No reactions saved.</p>'
assert s.count(m_start) == 1 and s.count(m_end) == 1
a = s.index(m_start); b = s.index(m_end) + len(m_end)
masthead_new = ('Saturday closed <b>5&ndash;0&ndash;2</b> &mdash; quiet all afternoon through the solo stack, then <b>the evening window ran again</b>: failures at 5:19 and 10:41 PM (<b>Great American RV - Service</b>, a new name on the board) and 6:04 and 8:14 (Izzy - Night), around a 7:39 success. The overnight into Sunday carried <b>one more failure at 1:01 AM</b>. That is three evening windows in the last four days &mdash; the call-log review and <b>Wednesday&rsquo;s eve of the Dec 10 Vapi migration</b> both matter more now. '
 'Today is light: <b>Pilates at 9:30 and the red-light bed at 10:30</b>, clear after 11:30. '
 'From Saturday: a <b>$449.78 payment posted on the past-due billing account</b> (the charge hit Jr&rsquo;s card), partial against the $1,086.29 notice. '
 'Drafts: <b>Caroline is on day eleven</b>, and the <b>Wheelock reply is one click from sent</b>. The suspicious billing-style emails from Wednesday are <b>still worth a verify-and-report decision</b>. Still open: the <b>Exit Code ACH re-send (sixteenth day)</b>. No reactions saved.</p>')
s = s[:a] + masthead_new + s[b:]

# ---------- A3: ledger tail (index-splice over the evolved tick text) ----------
l_start = 'Friday closed <b>10&ndash;0&ndash;4</b> &mdash; a 7:26 AM failure'
l_end = '<b>4&ndash;0&ndash;2 by 9:07, window open</b>'
assert s.count(l_start) == 1 and s.count(l_end) == 1
a = s.index(l_start); b = s.index(l_end) + len(l_end)
ledger_new = ('Saturday closed <b>5&ndash;0&ndash;2</b> &mdash; a 7:10 AM failure and 7:11 success opened the day, the afternoon stayed clean through the solo stack, then <b>the evening window ran: failures at 5:19 and 10:41 PM (Great American RV - Service) and 6:04 and 8:14 (Izzy - Night), around a 7:39 success</b> &mdash; verified Sunday morning with trash included; seven alerts. The overnight into Sunday carried one more: <b>an Izzy - Night failure at 1:01 AM</b> &mdash; <b>1&ndash;0&ndash;0 by 7:07, window open</b>')
s = s[:a] + ledger_new + s[b:]

# ---------- A4: flag h3 + p ----------
s = rep('The evening window returned Friday &mdash; Vapi&rsquo;s Dec 10 migration is now the test',
        'Three evening windows in four days &mdash; and Vapi&rsquo;s Dec 10 migration lands Thursday', 1)
f_start = '<p><b>The evening window returned.</b>'
f_end = '(one click from sent since Thursday 9:05 AM), and the <b>Exit Code re-send (fifteenth day)</b>.</p>'
assert s.count(f_start) == 1 and s.count(f_end) == 1
a = s.index(f_start); b = s.index(f_end) + len(f_end)
flag_new = ('<p><b>The evening window is a pattern again.</b> After Thursday&rsquo;s clean evening, <b>Friday closed 10&ndash;0&ndash;4</b> (the heaviest day since the migration) and <b>Saturday closed 5&ndash;0&ndash;2</b>, with evening failures at 5:19, 6:04, 8:14 and 10:41 PM and one more at 1:01 AM overnight. Three names carry it: <b>Izzy - Night</b> (ten failures across Friday and Saturday), <b>Cannonsburg</b> (three for three on failures Friday), and <b>Great American RV - Service</b>, new on the board Saturday with two evening failures. The call-log review you planned is due, and the stakes rise Thursday: <b>Dec 10, Vapi retires gpt-5 and auto-migrates affected assistants</b> &mdash; the same mechanism that opened this run &mdash; worth checking which assistants are affected before it lands. '
 'Open items: the <b>Caroline draft (day eleven)</b>, the <b>Wheelock reply draft</b> (one click from sent since Thursday 9:05 AM), and the <b>Exit Code re-send (sixteenth day)</b>.</p>')
s = s[:a] + flag_new + s[b:]

# ---------- A5: todaynote + sched ----------
s = rep('Saturday &mdash; 5.5h &mdash; finances at 10, then a five-block solo stack',
        'Sunday &mdash; 2h &mdash; Pilates and the red-light bed, clear after 11:30', 1)
sc_start = '<div class="card sched" id="todaysched">'
assert s.count(sc_start) == 1
a = s.index(sc_start); b = s.index('</section>', a)
sched_new = '''<div class="card sched" id="todaysched">
        <div class="slot free"><div class="t">&ndash;9:30</div><div class="w">Open<small>The <b>Caroline</b> (day eleven) and <b>Wheelock</b> drafts are one click from sent</small></div></div>
        <div class="slot"><div class="t">9:30&ndash;10:30</div><div class="w">Mat Pilates</div></div>
        <div class="slot"><div class="t">10:30&ndash;11:30</div><div class="w">Recovery Red Light Bed</div></div>
        <div class="slot free"><div class="t">11:30&ndash;</div><div class="w">Rest of day<small>Clear</small></div></div>
      </div>
    '''
s = s[:a] + sched_new + s[b:]

# ---------- A6: chart bars, xaxis, weeknote (Sun Dec 6 - Sat Dec 12) ----------
marker = '<span>8h sustainable load</span></div>\n'
assert s.count(marker) == 1
a = s.index(marker) + len(marker)
b = s.index('        </div>\n        <div class="xaxis"')
bars_new = '''          <div class="bar"><div class="tot" style="bottom:calc(14.29% + 6px)">2</div>
            <div class="seg p" style="height:14.29%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(51.79% + 6px)">7.25</div>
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
'''
s = s[:a] + bars_new + s[b:]
s = rep('<div><b>Sat</b>5</div><div><b>Sun</b>6</div>\n          <div><b>Mon</b>7</div><div><b>Tue</b>8</div><div><b>Wed</b>9</div><div><b>Thu</b>10</div><div><b>Fri</b>11</div>',
        '<div><b>Sun</b>6</div><div><b>Mon</b>7</div>\n          <div><b>Tue</b>8</div><div><b>Wed</b>9</div><div><b>Thu</b>10</div><div><b>Fri</b>11</div><div><b>Sat</b>12</div>', 1)
s = rep('Sat Dec 5 &ndash; Fri Dec 11', 'Sun Dec 6 &ndash; Sat Dec 12', 1)

# ---------- A7: markers opening + Exit Code ----------
s = rep('Thursday closed 2&ndash;0&ndash;1 with a clean evening, then <b>Friday closed 10&ndash;0&ndash;4 with the evening window back</b> and Cannonsburg failing as a new name; the watch-point is the <b>Dec 10 Vapi migration</b>. Pipeline:',
        'Friday closed 10&ndash;0&ndash;4 and <b>Saturday closed 5&ndash;0&ndash;2 with the evening window running again</b> &mdash; Great American RV - Service joined Cannonsburg as new failing names; the watch-point is the <b>Dec 10 Vapi migration</b>. Pipeline:', 1)

# ---------- A8: project-brief Vapi line ----------
s = rep('Monday through Wednesday ran evening failure windows, Thursday was clean, then <b>Friday&rsquo;s evening window returned (10&ndash;0&ndash;4, the heaviest day since the migration)</b>.',
        'Thursday was the only clean evening since the migration &mdash; <b>Friday (10&ndash;0&ndash;4) and Saturday (5&ndash;0&ndash;2) both ran evening windows</b>.', 1)

# ---------- A9: coming-up h4 + p ----------
s = rep('A 5.5h Saturday &mdash; finances, then a five-block solo stack &mdash; a 2h Sunday, and the Dec 8 stack ahead',
        'A 2h Sunday &mdash; Pilates and the red-light bed &mdash; then a 7.25h Monday and the Dec 8 stack', 1)
c_start = 'Today runs <b>5.5h</b>'
c_end = 'the <b>Exit Code re-send is on its fifteenth day</b>.</p>'
assert s.count(c_start) == 1 and s.count(c_end) == 1
a = s.index(c_start); b = s.index(c_end) + len(c_end)
coming_new = ('Today runs <b>2h</b> &mdash; <b>Pilates 9:30 and the red-light bed 10:30</b>, clear after 11:30. '
 'Tomorrow, Monday Dec 7, is 7.25h (Weekly Product Sync 8, DW 10&ndash;2 with a <b>10:30 interview follow-up</b> inside it, the <b>2 PM Regina call</b> inside TTT), and <b>Tuesday Dec 8 is the next stack &mdash; 8.75h</b> (Monthly Iris Sync 9, Izzy 10, ATS 10:30, GamifyOS noon, Parr PT 3:15 &mdash; <b>Iris training paused Dec 8 and 15 at Jason Dow&rsquo;s ask, resuming Dec 22</b>; the paused invite still sits on the calendar). '
 '<b>Wednesday Dec 9 brings the first biweekly Heart-Led session 11:30&ndash;1:30</b> inside an 8.5h day, and <b>Thursday Dec 10 is 7.5h</b>: DW 8:30&ndash;12:30 with your <b>content-creation workshop 10&ndash;12</b> inside it, Reserved 1:30, and <b>Scott Van Camp at 2</b> &mdash; plus it&rsquo;s <b>Vapi migration day</b>. <b>Friday Dec 11 is clear so far</b>, and <b>Saturday Dec 12 is Gevity&rsquo;s anniversary and holiday party, 7&ndash;10 PM</b>. '
 'Carried: <b>the Cathy call</b> (fifty-three days), <b>the CCI booking</b>, the drip campaign (<b>in build, target Christmas</b>) and performance reports, the ATS five, the Whova trio, and the Sahiti intro &mdash; the <b>Caroline draft is on day eleven</b>, the <b>Wheelock reply draft from Thursday is one click from sent</b>, and the <b>Exit Code re-send is on its sixteenth day</b>.</p>')
s = s[:a] + coming_new + s[b:]

# ---------- B: ages +1 (Dec 5 -> Dec 6), descending ----------
s = rep('day ninety', 'day ninety-one', 3)
s = rep('day eighty-nine', 'day ninety', 3)
s = rep('night eighty-two', 'night eighty-three', 2)
s = rep('day eighty-one;', 'day eighty-two;', 1)
s = rep('eighty-four days past', 'eighty-five days past', 4)
s = rep('seventy-four days past', 'seventy-five days past', 1)
s = rep('fifty-fifth day double-approved', 'fifty-sixth day double-approved', 1)
s = rep('day fifty-five', 'day fifty-six', 2)
s = rep('Fifty-two days past', 'Fifty-three days past', 2)
s = rep('fifty-two days past', 'fifty-three days past', 2)
s = rep('(fifty-two days)', '(fifty-three days)', 1)   # second instance was in the respliced coming-up p
s = rep('Day forty-seven', 'Day forty-eight', 3)
s = rep('at day forty-seven</b>', 'at day forty-eight</b>', 1)  # frozen 'day forty-six of billed Logs' untouched
s = rep('110 days old', '111 days old', 1)
s = rep('Ages as of Dec 5', 'Ages as of Dec 6', 1)
s = rep('the re-send is on its fifteenth day', 'the re-send is on its sixteenth day', 1)  # markers

# ---------- C: global sanity asserts ----------
import re as _re
assert s.count('__CC_STATE__') == 1
assert s.count('__CC_TEMPLATE__') == 1
assert s.count('data-react-task="') == 59, s.count('data-react-task="')
assert s.count('class="bar"') == 7
assert s.count('class="slot free"') == 4, s.count('class="slot free"')
assert s.count('2026-12-06T07:07:00-06:00') == 2
assert s.count('2026-12-05T21:07:00-06:00') == 0
assert s.count('window open') == 2
assert s.count('Good morning, Bodhi.') == 1
assert s.count('No reactions saved.') == 1
assert s.count('hit day thirty') == 1
assert s.count('thirty-three days now') == 1
assert s.count('day forty-six of billed Logs') == 1
assert s.count('day forty-six') == 1
assert s.count('fifteenth day') == 0
assert s.count('sixteenth day') == 4          # masthead, flag, coming-up, markers
assert s.count('the re-send is on its sixteenth day') == 1
assert s.count('day ten') == 0
assert s.count('day eleven') == 4             # masthead, sched, flag, coming-up
assert s.count('tomorrow') == 2
assert s.count('Sunday, December 6') == 1
assert s.count('Today runs <b>2h</b>') == 1
assert s.count('5&ndash;0&ndash;2') == 8      # 5 new (masthead, ledger, flag, markers, brief) + 3 historical
for bad in ['ebccf397','atscall','3,082','Jose Luiz','5WY67Sa2','PasswordReset','billcenter.net',
            'hw7Mh6cK','pY3DM73R','bT5uDhjRSBk3','mm7me9zr','fK9Bn7og','quoter.com','smartkonnect.app',
            'jY9Li67u','vercel-dns','vee.js','claude-sonnet','claude-haiku','spa-jzeq-dqt',
            '3786223867732','120836304','televolve','209.189.202.13','199.191.62.116',
            'humenetwork.com','275255105845747','bE3ze98A','desimonelawoffice','832) 621-0011','Vee live',
            'DOCL-9803123','customer.voxtell.com','714875','43667201','gpt-5.6-luna','268b-195a47bf',
            'concierge@','team.voxtell.com']:
    assert bad not in s, f"bad string present: {bad}"

open(P, 'w').write(s)
print("Sunday day-turn applied OK; template chars:", len(s))
