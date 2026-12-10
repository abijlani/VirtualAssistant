#!/usr/bin/env python3
# Thursday Dec 10 day-turn: close Wednesday (6-0-3, heaviest since Sunday),
# open Thursday (8h, MIGRATION DAY: Vapi retires gpt-5 today; billing call 1,
# Scott 2, payroll by 6 PM), roll chart to Thu Dec 10 - Wed Dec 16, ages +1.
PATH = '/tmp/claude-0/-home-user-VirtualAssistant/0af16204-cd56-5143-a762-994dc26f51d4/scratchpad/page-template.html'
t = open(PATH).read()
pre = {s: t.count(s) for s in [
    'day ninety-five', 'day ninety-four', 'night eighty-seven', 'day eighty-six;',
    'eighty-nine days past', 'seventy-nine days past', 'sixtieth day double-approved',
    'day sixty', 'Fifty-seven days past', 'fifty-seven days past', '(fifty-seven days)',
    'Day fifty-two', 'at day fifty-two</b>', '115 days old', 'twentieth day',
]}

def rep(old, new, n):
    global t
    c = t.count(old)
    assert c == n, f'rep count {c} != {n} for {old[:60]!r}'
    t = t.replace(old, new)

def splice(a, b, new, tag):
    global t
    assert t.count(a) == 1, f'splice start not unique ({tag})'
    i = t.index(a)
    j = t.index(b, i) + len(b)
    t = t[:i] + new + t[j:]

# ---------- A1: stamps, brief line, eyebrow, greeting ----------
rep('2026-12-09T21:07:00-06:00', '2026-12-10T06:09:00-06:00', 2)
rep('Brief compiled</b> Wed 6:09 AM &middot; data checked Wed 9:07 PM CT',
    'Brief compiled</b> Thu 6:09 AM &middot; data checked Thu 6:09 AM CT', 1)
rep('Wednesday, December 9', 'Thursday, December 10', 1)
rep('Good evening, Bodhi.', 'Good morning, Bodhi.', 1)

# ---------- A2: masthead ----------
splice(
    'Tuesday closed <b>1&ndash;0&ndash;1</b> &mdash; the lightest day of the run',
    'No reactions saved.</p>',
    'Wednesday closed <b>6&ndash;0&ndash;3</b> &mdash; the heaviest day since Sunday: a <b>7:18 AM failure answered by a 7:20 Handled</b>, a clean day, then <b>five evening failures (6:08, 6:18, 7:32, 7:58 and 8:43 PM) against Handleds at 6:03 and 7:38</b>, all Izzy - Night &mdash; and <b>the overnight into Thursday was clean</b>. <b>Today is migration day: Vapi retires gpt-5 and auto-migrates affected assistants</b>, the same mechanism that opened this run &mdash; worth <b>checking which assistants are on it this morning</b>, and <b>tonight&rsquo;s window is the first read on the new model</b>. The day runs <b>8h</b>: DW 8:30&ndash;12:30 with your <b>content-creation workshop 10&ndash;12</b> inside it, the <b>billing call at 1</b> (Shanon accepted; the invite carries the Direction-field and minutes-column questions to settle), Reserved 1:30, then <b>Scott Van Camp at 2</b>. One hard deadline: <b>Gusto payroll (Nov 16&ndash;29) is due by 6 PM Central today</b>. Still owed: <b>Crexendo&rsquo;s 10 AM Central yes</b>. Still open: the <b>Exit Code ACH re-send (twentieth day)</b> with Mercury&rsquo;s Tuesday payment-delay notice in mind, and <b>the drafts folder is still empty</b> &mdash; the Caroline and Wheelock drafts were cleared without being sent. No reactions saved.</p>',
    'masthead')

# ---------- A3: ledger tail ----------
splice(
    'Tuesday closed <b>1&ndash;0&ndash;1</b> &mdash; verified Wednesday morning',
    '<b>6&ndash;0&ndash;3 by 9:07 PM, window open</b>.',
    'Wednesday closed <b>6&ndash;0&ndash;3</b> &mdash; verified Thursday morning with trash included: a <b>7:18 AM Izzy - Night failure answered by a 7:20 Handled</b>, a clean day, then <b>the heaviest evening window since Sunday: failures at 6:08, 6:18, 7:32, 7:58 and 8:43 PM against Handleds at 6:03 and 7:38</b> &mdash; nine alerts, all Izzy - Night. <b>The overnight into Thursday was clean.</b> Thursday &mdash; migration day &mdash; opens <b>0&ndash;0&ndash;0 by 6:09 AM, window open</b>.',
    'ledger')

# ---------- A4: flag ----------
rep('Migration eve: Vapi retires gpt-5 tomorrow &mdash; Tuesday was the run&rsquo;s lightest day',
    'Migration day: gpt-5 retires today &mdash; last night ran the heaviest window since Sunday', 1)
splice(
    '<p><b>The run is seven days old, and Tuesday was its lightest day.</b>',
    'Exit Code re-send (nineteenth day)</b>.</p>',
    '<p><b>The run is eight days old, and it swung back up on migration eve.</b> Tuesday was the lightest day (1&ndash;0&ndash;1); Wednesday closed <b>6&ndash;0&ndash;3</b> with <b>five failures in the evening window</b>, the heaviest since Sunday &mdash; and every failure since Saturday night is still <b>Izzy - Night</b>. <b>Today Vapi retires gpt-5 and auto-migrates affected assistants, the same mechanism that opened this run</b>: check which assistants are on it this morning, then read tonight&rsquo;s window against last night&rsquo;s as the before-and-after. The <b>Tuesday 10 AM Izzy check-in is the next natural escalation point</b> &mdash; this week&rsquo;s check-in notes never captured the failure run, so it is still an open question for Tim and Adam. Also today: the <b>billing call at 1</b>, <b>payroll by 6 PM</b>, and the <b>Exit Code re-send (twentieth day)</b>.</p>',
    'flag-p')

# ---------- A5: today note + schedule ----------
rep('Wednesday &mdash; 8.5h &mdash; Sustainable Ambition, Heart-Led&rsquo;s first biweekly session, Deep Work',
    'Thursday &mdash; 8h &mdash; migration day; the workshop, the billing call, Scott Van Camp', 1)
splice(
    '<div class="card sched" id="todaysched">',
    '</section>',
    '''<div class="card sched" id="todaysched">
        <div class="slot free"><div class="t">&ndash;8:30</div><div class="w">Open<small><b>Check which assistants are on gpt-5</b> before the migration lands</small></div></div>
        <div class="slot"><div class="t">8:30&ndash;12:30</div><div class="w">Deep Work (Project Engineering)<small><b>Your content-creation workshop sits inside it, 10&ndash;12</b></small></div></div>
        <div class="slot free"><div class="t">12:30&ndash;1:00</div><div class="w">Open<small>Half an hour before the billing call</small></div></div>
        <div class="slot"><div class="t">1:00&ndash;1:30</div><div class="w">Billing call<small><b>The Revio minutes discrepancy</b> &mdash; Shanon accepted; Jr in as optional</small></div></div>
        <div class="slot"><div class="t">1:30&ndash;2:00</div><div class="w">Reserved</div></div>
        <div class="slot"><div class="t">2:00&ndash;3:00</div><div class="w">Call with Scott Van Camp</div></div>
        <div class="slot free"><div class="t">3:00&ndash;</div><div class="w">Rest of day<small><b>Payroll by 6 PM</b>; tonight&rsquo;s window is the migration&rsquo;s first read</small></div></div>
      </div>
    </section>''',
    'sched')

# ---------- A6: chart roll (drop Wed Dec 9, append Wed Dec 16 = 7h) ----------
mstart = '<span>8h sustainable load</span></div>\n'
bstart = '        </div>\n        <div class="xaxis"'
assert t.count(mstart) == 1 and t.count(bstart) == 1
i = t.index(mstart) + len(mstart)
j = t.index(bstart, i)
region = t[i:j]
firstbar = ('          <div class="bar"><div class="tot" style="bottom:calc(60.71% + 6px)">8.5</div>\n'
            '            <div class="seg p" style="height:3.57%"></div><div class="seg m" style="height:21.43%"></div><div class="seg f" style="height:35.71%"></div></div>\n')
assert region.count(firstbar) == 1, 'first bar (Wed 8.5) not found once'
tail = region[len(region.rstrip('\n')):]
core = region.replace(firstbar, '', 1).rstrip('\n')
wedbar = ('          <div class="bar"><div class="tot" style="bottom:calc(50% + 6px)">7</div>\n'
          '            <div class="seg m" style="height:14.29%"></div><div class="seg f" style="height:35.71%"></div></div>')
t = t[:i] + core + '\n' + wedbar + tail + t[j:]

rep('<div><b>Wed</b>9</div><div><b>Thu</b>10</div>\n          <div><b>Fri</b>11</div><div><b>Sat</b>12</div><div><b>Sun</b>13</div><div><b>Mon</b>14</div><div><b>Tue</b>15</div>',
    '<div><b>Thu</b>10</div><div><b>Fri</b>11</div>\n          <div><b>Sat</b>12</div><div><b>Sun</b>13</div><div><b>Mon</b>14</div><div><b>Tue</b>15</div><div><b>Wed</b>16</div>', 1)
rep('Wed Dec 9 &ndash; Tue Dec 15', 'Thu Dec 10 &ndash; Wed Dec 16', 1)

# ---------- A7: markers ----------
rep('Monday closed 5&ndash;0&ndash;0 and <b>Tuesday closed 1&ndash;0&ndash;1, the run&rsquo;s lightest day</b> &mdash; every failure since Saturday night is Izzy - Night; the watch-point is the <b>Vapi migration tomorrow</b>.',
    'Tuesday closed 1&ndash;0&ndash;1 and <b>Wednesday closed 6&ndash;0&ndash;3, the heaviest day since Sunday</b> &mdash; every failure since Saturday night is Izzy - Night; <b>the Vapi migration lands today</b>.', 1)
rep('the re-send is on its nineteenth day', 'the re-send is on its twentieth day', 1)

# ---------- A8: project-brief Vapi line ----------
rep('Thursday was the only clean evening since the migration &mdash; <b>Friday through Tuesday all ran windows: Sunday (11&ndash;0&ndash;4) all day, Monday (5&ndash;0&ndash;0) with zero successes, Tuesday (1&ndash;0&ndash;1) down to a single failure</b>. Next: <b>Vapi retires gpt-5 tomorrow, Dec 10</b>, and will auto-migrate affected assistants again (Friday 3:12 AM notice) &mdash; today is the day to check which assistants are on it.',
    'Thursday was the only clean evening since the migration &mdash; <b>Friday through Wednesday all ran windows: Sunday (11&ndash;0&ndash;4) all day, Monday (5&ndash;0&ndash;0) with zero successes, Tuesday (1&ndash;0&ndash;1), then Wednesday (6&ndash;0&ndash;3) swinging back up</b>. <b>Today Vapi retires gpt-5</b> and auto-migrates affected assistants (Friday 3:12 AM notice) &mdash; check which assistants are on it this morning; tonight&rsquo;s window is the first read on the new model.', 1)

# ---------- A9: coming up ----------
rep('An 8.5h Heart-Led Wednesday &mdash; then Vapi migration Thursday',
    'An 8h migration-day Thursday &mdash; then a clear Friday and a double Saturday', 1)
splice(
    'Today runs <b>8.5h</b>',
    'is on its nineteenth day</b>.</p>',
    'Today runs <b>8h</b> &mdash; DW 8:30&ndash;12:30 with your <b>content-creation workshop 10&ndash;12</b> inside it, the <b>billing call 1&ndash;1:30</b>, Reserved 1:30, and <b>Scott Van Camp at 2</b> &mdash; plus <b>Vapi retires gpt-5 today</b> and <b>payroll is due by 6 PM</b>. <b>Friday Dec 11 is still clear</b>. Saturday Dec 12 doubles up: <b>Daybreaker 10&ndash;1</b> and <b>Gevity&rsquo;s anniversary and holiday party, 7&ndash;10 PM</b>. <b>Sunday Dec 13 is Pilates and the red-light bed, 2h</b>, and <b>Monday Dec 14 runs light at about 6h</b> with the <b>Sydney Liu intro at 1 PM</b> inside it. <b>Tuesday Dec 15 is an 8h stack</b>: Izzy check-in 10, ATS 10:30 and GamifyOS&rsquo;s goal-and-vision session 11&ndash;1, all inside DW 10&ndash;2. <b>Wednesday Dec 16 runs 7h</b>: Sustainable Ambition 9:30, then the <b>email-migration huddle with Ashlyn, 11&ndash;12</b>, inside DW 11&ndash;3 &mdash; and the next <b>Heart-Led and GamifyOS sessions both moved to Monday Dec 21</b>. Carried: <b>the Cathy call</b> (fifty-seven days), <b>the CCI booking</b>, the drip campaign (<b>in build, target Christmas</b>) and performance reports, the ATS five, the Whova trio, and the Sahiti intro &mdash; the <b>drafts folder is still empty</b> (the Caroline and Wheelock drafts were never sent), and the <b>Exit Code re-send is on its twentieth day</b>.</p>',
    'coming-up')

# ---------- B: ages +1 (Dec 10) ----------
rep('fifty-ninth day double-approved', 'sixtieth day double-approved', 1)
rep('day ninety-four', 'day ninety-five', 3)
rep('day ninety-three', 'day ninety-four', 3)
rep('night eighty-six', 'night eighty-seven', 2)
rep('day eighty-five;', 'day eighty-six;', 1)
rep('eighty-eight days past', 'eighty-nine days past', 4)
rep('seventy-eight days past', 'seventy-nine days past', 1)
rep('day fifty-nine', 'day sixty', 2)
rep('Fifty-six days past', 'Fifty-seven days past', 2)
rep('fifty-six days past', 'fifty-seven days past', 2)
rep('(fifty-six days)', '(fifty-seven days)', 1)  # second rewritten in A9
rep('at day fifty-one</b>', 'at day fifty-two</b>', 1)
assert t.count('Day fifty-two') == pre['Day fifty-two'], 'unexpected Day fifty-two already present'
rep('Day fifty-one', 'Day fifty-two', 3)
rep('114 days old', '115 days old', 1)
rep('Ages as of Dec 9', 'Ages as of Dec 10', 1)

# ---------- C: final sanity asserts (write only after all pass) ----------
c = t.count
assert c('__CC_STATE__') == 1 and c('__CC_TEMPLATE__') == 1
assert c('2026-12-10T06:09:00-06:00') == 2 and c('2026-12-09T21:07:00-06:00') == 0
assert c('Good morning, Bodhi.') == 1 and c('Good evening, Bodhi.') == 0
assert c('Thursday, December 10') == 1 and c('Wednesday, December 9') == 0
assert c('window open') == 2
assert c('No reactions saved.') == 1
assert c('class="slot free"') == 5
assert c('class="bar"') == 7
assert c('data-react-task="') == 59
assert c('nineteenth day') == 0
assert c('twentieth day') == pre['twentieth day'] + 4
assert c('day thirteen') == 1
assert c('8.5') == 0
assert c('fifty-six days') == 0
assert c('day ninety-five') == pre['day ninety-five'] + 3
assert c('day ninety-four') == 3
assert c('day ninety-three') == 0
assert c('night eighty-seven') == pre['night eighty-seven'] + 2 and c('night eighty-six') == 0
assert c('day eighty-six;') == pre['day eighty-six;'] + 1
assert c('eighty-nine days past') == pre['eighty-nine days past'] + 4 and c('eighty-eight days past') == 0
assert c('seventy-nine days past') == pre['seventy-nine days past'] + 1
assert c('sixtieth day double-approved') == 1
assert c('day sixty') == pre['day sixty'] + 2
assert c('Fifty-seven days past') == pre['Fifty-seven days past'] + 2
assert c('fifty-seven days past') == pre['fifty-seven days past'] + 2
assert c('(fifty-seven days)') == pre['(fifty-seven days)'] + 2
assert c('Day fifty-two') == pre['Day fifty-two'] + 3
assert c('at day fifty-two</b>') == pre['at day fifty-two</b>'] + 1
assert c('115 days old') == pre['115 days old'] + 1
assert c('Ages as of Dec 10') == 1
# frozen
assert c('hit day thirty') == 1
assert c('thirty-three days now') == 1
assert c('day forty-six of billed Logs') == 1
assert c('11001045') == 1
# banned strings
for bad in ['ebccf397', 'atscall', '3,082', 'Jose Luiz', '5WY67Sa2', 'PasswordReset',
            'billcenter.net', 'hw7Mh6cK', 'pY3DM73R', 'bT5uDhjRSBk3', 'mm7me9zr',
            'fK9Bn7og', 'quoter.com', 'smartkonnect.app', 'jY9Li67u', 'vercel-dns',
            'vee.js', 'claude-sonnet', 'claude-haiku', 'spa-jzeq-dqt', '3786223867732',
            '120836304', 'televolve', '209.189.202.13', '199.191.62.116',
            'humenetwork.com', '275255105845747', 'bE3ze98A', 'desimonelawoffice',
            '832) 621-0011', 'Vee live', 'DOCL-9803123', 'customer.voxtell.com',
            '714875', '43667201', 'gpt-5.6-luna', '268b-195a47bf', 'concierge@',
            'team.voxtell.com', 'kzy-cfyy-cqo', '4378289206833', '965609337',
            'Lapakan', 'sydliu', 'jgi-cczg-mkr', 'doxy.me', 'Slonim', 'Collision King',
            '271125290583760', '287734699729723', 'hsh-docf-sdp', 'bxe-xdtp-ohs']:
    assert bad not in t, f'banned string on page: {bad}'

open(PATH, 'w').write(t)
print(f'Thursday turn applied; template now {len(t)} chars')
