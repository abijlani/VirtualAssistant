#!/usr/bin/env python3
# Saturday Dec 5 day-turn: close Friday 10-0-4 (evening window returned: 7:39/9:06/9:41 PM
# failures, 9:42/9:57 successes; Cannonsburg x3; heaviest day since migration), open Saturday
# (5.5h: finances 10-12 + five-block solo stack noon-3:30, added by Bodhi Friday afternoon),
# roll chart Sat Dec 5 - Fri Dec 11 (Fri 11 clear so far), ages +1.
import sys

P = 'page-template.html'
s = open(P).read()

def rep(old, new, n):
    c = s.count(old)
    assert c == n, f"rep count {c} != {n} for: {old[:70]!r}"
    return s.replace(old, new)

# ---------- A1: stamps, brief line, eyebrow, greeting ----------
s = rep('2026-12-04T21:07:00-06:00', '2026-12-05T07:07:00-06:00', 2)
s = rep('Brief compiled</b> Fri 6:10 AM &middot; data checked Fri 9:07 PM CT',
        'Brief compiled</b> Sat 7:07 AM &middot; data checked Sat 7:07 AM CT', 1)
s = rep('Friday, December 4', 'Saturday, December 5', 1)
s = rep('Good evening, Bodhi.', 'Good morning, Bodhi.', 1)

# ---------- A2: masthead index-splice ----------
m_start = 'Thursday closed <b>2&ndash;0&ndash;1</b> &mdash; failures at 6:53 and 7:11 AM around a 7:23 success'
m_end = 'No reactions saved.</p>'
assert s.count(m_start) == 1 and s.count(m_end) == 1
a = s.index(m_start); b = s.index(m_end) + len(m_end)
masthead_new = ('Friday closed <b>10&ndash;0&ndash;4</b> &mdash; fourteen alerts, the heaviest day since the migration, and <b>the evening window returned</b>: failures at 7:39, 9:06 and 9:41 PM, then successes at 9:42 and 9:57. <b>Cannonsburg</b>, the new name on the board, failed three times Friday afternoon. The overnight into Saturday was clean. '
 'All four Friday calls ran, and the Heart-Led block closed the afternoon ahead of Wednesday&rsquo;s first biweekly session; Jr&rsquo;s forward of Michael Ruggiere&rsquo;s billing-platform next-steps note is still worth a read before Monday&rsquo;s syncs. '
 'Today is lighter but not empty: <b>personal finances 10&ndash;12</b>, then the <b>five-block solo stack you added Friday afternoon</b> &mdash; the Spectrum sales-demo agent at noon, ATS collateral for Karissa at 12:30, the Level App Store deploy at 1, the DeSimone assistant at 1:30, and Spectrum PM load balancing 2:30&ndash;3:30. '
 'One date to watch: <b>Vapi retires gpt-5 on Dec 10</b> and will auto-migrate affected assistants &mdash; worth checking which assistants are on it beforehand. '
 'Drafts: <b>Caroline is on day ten</b>, and the <b>Wheelock reply is one click from sent</b>. The suspicious billing-style emails from Wednesday are <b>still worth a verify-and-report decision</b>. Still open: the <b>Exit Code ACH re-send (fifteenth day)</b>. No reactions saved.</p>')
s = s[:a] + masthead_new + s[b:]

# ---------- A3: ledger tail (index-splice over the evolved tick text) ----------
l_start = 'Thursday closed <b>2&ndash;0&ndash;1</b> &mdash; failures at 6:53 and 7:11 AM around a <b>7:23 success</b>'
l_end = '&mdash; quiet since the 3:11 Cannonsburg failure'
assert s.count(l_start) == 1 and s.count(l_end) == 1
a = s.index(l_start); b = s.index(l_end) + len(l_end)
ledger_new = ('Friday closed <b>10&ndash;0&ndash;4</b> &mdash; a 7:26 AM failure around successes at 6:52 and 7:17, the midday cluster (<b>Cannonsburg failures at 1:11, 2:59 and 3:11</b>; Izzy - Night at 1:25, 1:26 and 1:28 PM), and <b>the evening window returned: failures at 7:39, 9:06 and 9:41 PM, then successes at 9:42 and 9:57</b> &mdash; verified Saturday morning with trash included; fourteen alerts, the heaviest day since the migration. The overnight into Saturday was clean &mdash; <b>0&ndash;0&ndash;0 by 7:07, window open</b>')
s = s[:a] + ledger_new + s[b:]

# ---------- A4: flag h3 + p ----------
s = rep('The evening failure streak broke Thursday &mdash; next watch-point is Vapi&rsquo;s Dec 10 migration',
        'The evening window returned Friday &mdash; Vapi&rsquo;s Dec 10 migration is now the test', 1)
f_start = '<p><b>The evening failure streak broke.</b>'
f_end = '(one click from sent since Thursday 9:05 AM), and the <b>Exit Code re-send (fourteenth day)</b>.</p>'
assert s.count(f_start) == 1 and s.count(f_end) == 1
a = s.index(f_start); b = s.index(f_end) + len(f_end)
flag_new = ('<p><b>The evening window returned.</b> After Thursday&rsquo;s clean evening, <b>Friday closed 10&ndash;0&ndash;4</b> &mdash; the heaviest day since the migration &mdash; with evening failures at 7:39, 9:06 and 9:41 PM before successes at 9:42 and 9:57. Two threads to pull when you review the call logs: <b>Izzy - Night carried seven of the ten failures</b>, and <b>Cannonsburg</b>, new on the board Friday, failed three times (1:11, 2:59 and 3:11 PM) with no success yet. '
 'The watch-point stands: <b>Dec 10, Vapi retires gpt-5 and auto-migrates affected assistants</b> &mdash; the same mechanism that opened this run &mdash; worth checking which assistants are affected before it lands. '
 'Open items: the <b>Caroline draft (day ten)</b>, the <b>Wheelock reply draft</b> (one click from sent since Thursday 9:05 AM), and the <b>Exit Code re-send (fifteenth day)</b>.</p>')
s = s[:a] + flag_new + s[b:]

# ---------- A5: todaynote + sched ----------
s = rep('Friday &mdash; 7.5h &mdash; four-call morning, Heart-Led afternoon, 6:30 light bed',
        'Saturday &mdash; 5.5h &mdash; finances at 10, then a five-block solo stack', 1)
sc_start = '<div class="card sched" id="todaysched">'
assert s.count(sc_start) == 1
a = s.index(sc_start); b = s.index('</section>', a)
sched_new = '''<div class="card sched" id="todaysched">
        <div class="slot free"><div class="t">&ndash;10:00</div><div class="w">Open<small>The <b>Caroline</b> (day ten) and <b>Wheelock</b> drafts are one click from sent</small></div></div>
        <div class="slot"><div class="t">10:00&ndash;12:00</div><div class="w">Personal finances<small>Your checklist is on the event</small></div></div>
        <div class="slot"><div class="t">12:00&ndash;12:30</div><div class="w">Validate Spectrum sales demo agent<small>Cole&rsquo;s use cases from the Dec 1 email</small></div></div>
        <div class="slot"><div class="t">12:30&ndash;1:00</div><div class="w">Finish ATS marketing collateral<small>For Karissa</small></div></div>
        <div class="slot"><div class="t">1:00&ndash;1:30</div><div class="w">Deploy Level to the App Store</div></div>
        <div class="slot"><div class="t">1:30&ndash;2:30</div><div class="w">ITC &mdash; DeSimone AI Assistant</div></div>
        <div class="slot"><div class="t">2:30&ndash;3:30</div><div class="w">Spectrum &mdash; PM load balancing</div></div>
        <div class="slot free"><div class="t">3:30&ndash;</div><div class="w">Evening<small>Clear</small></div></div>
      </div>
    '''
s = s[:a] + sched_new + s[b:]

# ---------- A6: chart bars, xaxis, weeknote (Sat Dec 5 - Fri Dec 11) ----------
marker = '<span>8h sustainable load</span></div>\n'
assert s.count(marker) == 1
a = s.index(marker) + len(marker)
b = s.index('        </div>\n        <div class="xaxis"')
bars_new = '''          <div class="bar"><div class="tot" style="bottom:calc(39.29% + 6px)">5.5</div>
            <div class="seg m" style="height:39.29%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(14.29% + 6px)">2</div>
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
'''
s = s[:a] + bars_new + s[b:]
s = rep('<div><b>Fri</b>4</div><div><b>Sat</b>5</div>\n          <div><b>Sun</b>6</div><div><b>Mon</b>7</div><div><b>Tue</b>8</div><div><b>Wed</b>9</div><div><b>Thu</b>10</div>',
        '<div><b>Sat</b>5</div><div><b>Sun</b>6</div>\n          <div><b>Mon</b>7</div><div><b>Tue</b>8</div><div><b>Wed</b>9</div><div><b>Thu</b>10</div><div><b>Fri</b>11</div>', 1)
s = rep('Fri Dec 4 &ndash; Thu Dec 10', 'Sat Dec 5 &ndash; Fri Dec 11', 1)

# ---------- A7: markers opening + Exit Code ----------
s = rep('Wednesday closed 5&ndash;0&ndash;1 and <b>Thursday closed 2&ndash;0&ndash;1 with no evening window</b> &mdash; the evening failure streak broke; the next watch-point is the <b>Dec 10 Vapi migration</b>. Pipeline:',
        'Thursday closed 2&ndash;0&ndash;1 with a clean evening, then <b>Friday closed 10&ndash;0&ndash;4 with the evening window back</b> and Cannonsburg failing as a new name; the watch-point is the <b>Dec 10 Vapi migration</b>. Pipeline:', 1)

# ---------- A8: project-brief Vapi line ----------
s = rep('Monday through Wednesday each ran an evening failure window, then <b>Thursday closed 2&ndash;0&ndash;1 with a clean evening &mdash; the streak broke</b>.',
        'Monday through Wednesday ran evening failure windows, Thursday was clean, then <b>Friday&rsquo;s evening window returned (10&ndash;0&ndash;4, the heaviest day since the migration)</b>.', 1)

# ---------- A9: coming-up h4 + p ----------
s = rep('A 7.5h Friday &mdash; four calls, a Heart-Led block, a 6:30 light bed &mdash; a finances Saturday, and the Dec 8 stack ahead',
        'A 5.5h Saturday &mdash; finances, then a five-block solo stack &mdash; a 2h Sunday, and the Dec 8 stack ahead', 1)
c_start = 'Today runs <b>7.5h</b>'
c_end = 'the <b>Exit Code re-send is on its fourteenth day</b>.</p>'
assert s.count(c_start) == 1 and s.count(c_end) == 1
a = s.index(c_start); b = s.index(c_end) + len(c_end)
coming_new = ('Today runs <b>5.5h</b>, all solo blocks &mdash; <b>personal finances 10&ndash;12</b>, then the <b>afternoon stack you added Friday</b>: the Spectrum sales-demo agent at noon, ATS collateral for Karissa at 12:30, the Level App Store deploy at 1, the DeSimone assistant at 1:30, and Spectrum PM load balancing 2:30&ndash;3:30. '
 'Tomorrow, Sunday, is <b>Pilates 9:30 and the red-light bed 10:30</b>. '
 'Monday Dec 7 is 7.25h (Weekly Product Sync 8, DW 10&ndash;2 with a <b>10:30 interview follow-up</b> inside it, the <b>2 PM Regina call</b> inside TTT), and <b>Tuesday Dec 8 is the next stack &mdash; 8.75h</b> (Monthly Iris Sync 9, Izzy 10, ATS 10:30, GamifyOS noon, Parr PT 3:15 &mdash; <b>Iris training paused Dec 8 and 15 at Jason Dow&rsquo;s ask, resuming Dec 22</b>; the paused invite still sits on the calendar). '
 '<b>Wednesday Dec 9 brings the first biweekly Heart-Led session 11:30&ndash;1:30</b> inside an 8.5h day, and <b>Thursday Dec 10 is 7.5h</b>: DW 8:30&ndash;12:30 with your <b>content-creation workshop 10&ndash;12</b> inside it, Reserved 1:30, and <b>Scott Van Camp at 2</b> &mdash; plus it&rsquo;s <b>Vapi migration day</b>. <b>Friday Dec 11 is clear so far.</b> Saturday Dec 12 is <b>Gevity&rsquo;s anniversary and holiday party, 7&ndash;10 PM</b>. '
 'Carried: <b>the Cathy call</b> (fifty-two days), <b>the CCI booking</b>, the drip campaign (<b>in build, target Christmas</b>) and performance reports, the ATS five, the Whova trio, and the Sahiti intro &mdash; the <b>Caroline draft is on day ten</b>, the <b>Wheelock reply draft from Thursday is one click from sent</b>, and the <b>Exit Code re-send is on its fifteenth day</b>.</p>')
s = s[:a] + coming_new + s[b:]

# ---------- B: ages +1 (Dec 4 -> Dec 5), descending ----------
s = rep('day eighty-nine', 'day ninety', 3)
s = rep('day eighty-eight', 'day eighty-nine', 3)
s = rep('night eighty-one', 'night eighty-two', 2)
s = rep('day eighty;', 'day eighty-one;', 1)
s = rep('eighty-three days past', 'eighty-four days past', 4)
s = rep('seventy-three days past', 'seventy-four days past', 1)
s = rep('fifty-fourth day double-approved', 'fifty-fifth day double-approved', 1)
s = rep('day fifty-four', 'day fifty-five', 2)
s = rep('Fifty-one days past', 'Fifty-two days past', 2)
s = rep('fifty-one days past', 'fifty-two days past', 2)
s = rep('(fifty-one days)', '(fifty-two days)', 1)   # second instance was in the respliced coming-up p
s = rep('Day forty-six', 'Day forty-seven', 3)
s = rep('at day forty-six</b>', 'at day forty-seven</b>', 1)  # frozen 'day forty-six of billed Logs' untouched
s = rep('109 days old', '110 days old', 1)
s = rep('Ages as of Dec 4', 'Ages as of Dec 5', 1)
s = rep('the re-send is on its fourteenth day', 'the re-send is on its fifteenth day', 1)  # markers

# ---------- C: global sanity asserts ----------
assert s.count('__CC_STATE__') == 1
assert s.count('__CC_TEMPLATE__') == 1
assert s.count('data-react-task="') == 59, s.count('data-react-task="')
assert s.count('class="bar"') == 7
assert s.count('class="slot free"') == 4, s.count('class="slot free"')
assert s.count('2026-12-05T07:07:00-06:00') == 2
assert s.count('2026-12-04T21:07:00-06:00') == 0
assert s.count('window open') == 2
assert s.count('Good morning, Bodhi.') == 1
assert s.count('No reactions saved.') == 1
assert s.count('hit day thirty') == 1
assert s.count('thirty-three days now') == 1
assert s.count('day forty-six of billed Logs') == 1
assert s.count('day forty-six') == 1          # only the frozen Logs phrase remains
assert s.count('fourteenth day') == 0
assert s.count('fifteenth day') == 4          # masthead, flag, coming-up, markers
assert s.count('the re-send is on its fifteenth day') == 1
import re as _re
assert not _re.search(r'day nine(?!ty)', s)   # 'day ninety' is fine; bare 'day nine' must be gone
assert s.count('day ten') == 4                # masthead, sched, flag, coming-up
assert s.count('tomorrow') == 2
assert s.count('Saturday, December 5') == 1
assert s.count('Today runs <b>5.5h</b>') == 1
assert s.count('10&ndash;0&ndash;4') == 5     # masthead, ledger, flag, markers, project brief
for bad in ['ebccf397','atscall','3,082','Jose Luiz','5WY67Sa2','PasswordReset','billcenter.net',
            'hw7Mh6cK','pY3DM73R','bT5uDhjRSBk3','mm7me9zr','fK9Bn7og','quoter.com','smartkonnect.app',
            'jY9Li67u','vercel-dns','vee.js','claude-sonnet','claude-haiku','spa-jzeq-dqt',
            '3786223867732','120836304','televolve','209.189.202.13','199.191.62.116',
            'humenetwork.com','275255105845747','bE3ze98A','desimonelawoffice','832) 621-0011','Vee live',
            'DOCL-9803123','customer.voxtell.com','714875','43667201','gpt-5.6-luna','268b-195a47bf','concierge@']:
    assert bad not in s, f"bad string present: {bad}"

open(P, 'w').write(s)
print("Saturday day-turn applied OK; template chars:", len(s))
