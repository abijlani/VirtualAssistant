#!/usr/bin/env python3
# Wednesday Dec 9 day-turn: close Tuesday (1-0-1, lightest day of the run),
# open Wednesday (8.5h, Heart-Led first biweekly session, Vapi migration eve),
# roll chart to Wed Dec 9 - Tue Dec 15, retire the drafts watch (folder emptied
# overnight, nothing in sent mail), ages +1.
import sys

PATH = '/tmp/claude-0/-home-user-VirtualAssistant/0af16204-cd56-5143-a762-994dc26f51d4/scratchpad/page-template.html'
t = open(PATH).read()
pre = {s: t.count(s) for s in [
    'day ninety-four', 'day ninety-three', 'night eighty-six', 'day eighty-five;',
    'eighty-eight days past', 'seventy-eight days past', 'fifty-ninth day double-approved',
    'day fifty-nine', 'Fifty-six days past', 'fifty-six days past', '(fifty-six days)',
    'Day fifty-one', 'at day fifty-one</b>', '114 days old', 'nineteenth day', 'day fourteen',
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
rep('2026-12-08T21:07:00-06:00', '2026-12-09T06:09:00-06:00', 2)
rep('Brief compiled</b> Tue 6:09 AM &middot; data checked Tue 9:07 PM CT',
    'Brief compiled</b> Wed 6:09 AM &middot; data checked Wed 6:09 AM CT', 1)
rep('Tuesday, December 8', 'Wednesday, December 9', 1)
rep('Good evening, Bodhi.', 'Good morning, Bodhi.', 1)

# ---------- A2: masthead ----------
splice(
    'Monday closed <b>5&ndash;0&ndash;0</b> &mdash; one 7:18 AM failure',
    'No reactions saved.</p>',
    'Tuesday closed <b>1&ndash;0&ndash;1</b> &mdash; the lightest day of the run: a <b>7:26 AM Handled success on the new name After Hours</b>, a clean day end to end, then a lone <b>Izzy - Night failure at 6:31 PM</b> &mdash; and <b>the overnight into Wednesday was clean</b>. Today is a gentler <b>8.5h</b>: Sustainable Ambition 9:30, then <b>Heart-Led Wellness&rsquo;s first biweekly session with Ashlyn and Taylor, 11:30&ndash;1:30</b>, sits inside Deep Work 11&ndash;3, and TTT closes at 3. <b>Tomorrow is Vapi migration day</b> &mdash; gpt-5 retires and affected assistants auto-migrate, the same mechanism that opened the failure run, so <b>today is the day to check which assistants are on it</b>. Tuesday moved things along: <b>Matt confirmed his Voxtell email access</b>, <b>Alex Penichet got the NetSapiens enablement docs at 1:57</b>, Laura scoped the Iris video to <b>reporting, usage and how to ask Iris to optimize</b>, and the Izzy check-in logged a healthy pipeline plus <b>Adam&rsquo;s full-message-alert request</b> &mdash; the failure run never made the notes, so it is still an open question for Tim and Adam. Still owed: <b>the Revio-vs-Voxtell billing-comparison reply to Laura and LeVarr</b> (their 5:20 PM ask) and <b>Crexendo&rsquo;s 10 AM Central yes</b>. One change overnight: <b>the drafts folder is empty</b> &mdash; the Caroline, Wheelock and Smart City drafts are gone, and none of them shows in sent mail, so they look discarded rather than sent. Still open: the <b>Exit Code ACH re-send (nineteenth day)</b>, with Mercury&rsquo;s payment-delay notice from last evening worth keeping in mind. No reactions saved.</p>',
    'masthead')

# ---------- A3: ledger tail ----------
splice(
    'Monday closed <b>5&ndash;0&ndash;0</b> &mdash; verified Tuesday morning',
    '<b>1&ndash;0&ndash;1 by 9:07, window open</b>.',
    'Tuesday closed <b>1&ndash;0&ndash;1</b> &mdash; verified Wednesday morning with trash included: a <b>7:26 AM Handled on the new name After Hours</b> (via the Smart Konnect notification service), a clean day end to end, then <b>the evening window returned, reduced to a single Izzy - Night failure at 6:31 PM</b> &mdash; the lightest day since the run began, and nothing after it. <b>The overnight into Wednesday was clean.</b> Wednesday: <b>0&ndash;0&ndash;0 by 6:09 AM, window open</b>.',
    'ledger')

# ---------- A4: flag ----------
rep('Six days of Izzy - Night failures &mdash; raise it at the 10 AM check-in; Vapi&rsquo;s migration lands Thursday',
    'Migration eve: Vapi retires gpt-5 tomorrow &mdash; Tuesday was the run&rsquo;s lightest day', 1)
splice(
    '<p><b>The run is now six days old and has a shape.</b>',
    'Exit Code re-send (eighteenth day)</b>.</p>',
    '<p><b>The run is seven days old, and Tuesday was its lightest day.</b> Sunday failed all day (11&ndash;0&ndash;4), Monday ran an evening window of four with zero successes, and Tuesday narrowed to <b>a single 6:31 PM failure against a 7:26 AM success</b> &mdash; every failure since Saturday night is still <b>Izzy - Night</b>. Yesterday&rsquo;s check-in notes stayed on caller authentication and pipeline, so <b>the run is still an open question for Tim and Adam</b>. The stakes land <b>tomorrow: Dec 10, Vapi retires gpt-5 and auto-migrates affected assistants</b> &mdash; the same mechanism that opened this run. Today: <b>check which assistants are on it, and watch tonight&rsquo;s window on both sides of the change</b>. Also new: <b>the drafts folder emptied overnight</b> &mdash; the Caroline and Wheelock drafts are gone without appearing in sent mail &mdash; and the <b>Exit Code re-send (nineteenth day)</b>.</p>',
    'flag-p')

# ---------- A5: today note + schedule ----------
rep('Tuesday &mdash; 9.75h &mdash; the Dec 8 stack; Iris Sync canceled, Deep Work carries the rest',
    'Wednesday &mdash; 8.5h &mdash; Sustainable Ambition, Heart-Led&rsquo;s first biweekly session, Deep Work', 1)
splice(
    '<div class="card sched" id="todaysched">',
    '</section>',
    '''<div class="card sched" id="todaysched">
        <div class="slot free"><div class="t">&ndash;9:00</div><div class="w">Open<small>Room for the <b>Revio-vs-Voxtell billing reply</b> to Laura and LeVarr</small></div></div>
        <div class="slot"><div class="t">9:00&ndash;9:30</div><div class="w">Recover + Shower</div></div>
        <div class="slot"><div class="t">9:30&ndash;10:30</div><div class="w">Sustainable Ambition<small>Weekly gathering</small></div></div>
        <div class="slot free"><div class="t">10:30&ndash;11:00</div><div class="w">Open<small>Half an hour before the long block</small></div></div>
        <div class="slot"><div class="t">11:00&ndash;3:00</div><div class="w">Deep Work (Project Engineering)<small><b>Heart-Led Wellness&rsquo;s first biweekly session with Ashlyn and Taylor sits inside it, 11:30&ndash;1:30</b></small></div></div>
        <div class="slot"><div class="t">3:00&ndash;4:00</div><div class="w">Transition, Talking, Triage</div></div>
        <div class="slot free"><div class="t">4:00&ndash;</div><div class="w">Rest of day<small>Clear &mdash; tonight&rsquo;s alert window is the thing to watch, with the migration tomorrow</small></div></div>
      </div>
    </section>''',
    'sched')

# ---------- A6: chart roll (drop Tue Dec 8, append Tue Dec 15 = 8h) ----------
mstart = '<span>8h sustainable load</span></div>\n'
bstart = '        </div>\n        <div class="xaxis"'
assert t.count(mstart) == 1 and t.count(bstart) == 1
i = t.index(mstart) + len(mstart)
j = t.index(bstart, i)
region = t[i:j]
firstbar = ('          <div class="bar"><div class="tot" style="bottom:calc(69.64% + 6px)">9.75</div>\n'
            '            <div class="seg m" style="height:33.93%"></div><div class="seg f" style="height:35.71%"></div></div>\n')
assert region.count(firstbar) == 1, 'first bar (Tue 9.75) not found once'
tail = region[len(region.rstrip('\n')):]
core = region.replace(firstbar, '', 1).rstrip('\n')
tuebar = ('          <div class="bar"><div class="tot" style="bottom:calc(57.14% + 6px)">8</div>\n'
          '            <div class="seg m" style="height:21.43%"></div><div class="seg f" style="height:35.71%"></div></div>')
t = t[:i] + core + '\n' + tuebar + tail + t[j:]

rep('<div><b>Tue</b>8</div><div><b>Wed</b>9</div>\n          <div><b>Thu</b>10</div><div><b>Fri</b>11</div><div><b>Sat</b>12</div><div><b>Sun</b>13</div><div><b>Mon</b>14</div>',
    '<div><b>Wed</b>9</div><div><b>Thu</b>10</div>\n          <div><b>Fri</b>11</div><div><b>Sat</b>12</div><div><b>Sun</b>13</div><div><b>Mon</b>14</div><div><b>Tue</b>15</div>', 1)
rep('Tue Dec 8 &ndash; Mon Dec 14', 'Wed Dec 9 &ndash; Tue Dec 15', 1)

# ---------- A7: markers ----------
rep('Sunday closed 11&ndash;0&ndash;4 and <b>Monday closed 5&ndash;0&ndash;0, an evening window of four with zero successes</b> &mdash; every failure since Saturday night is Izzy - Night; the watch-point is the <b>Dec 10 Vapi migration</b>.',
    'Monday closed 5&ndash;0&ndash;0 and <b>Tuesday closed 1&ndash;0&ndash;1, the run&rsquo;s lightest day</b> &mdash; every failure since Saturday night is Izzy - Night; the watch-point is the <b>Vapi migration tomorrow</b>.', 1)
rep('the re-send is on its eighteenth day', 'the re-send is on its nineteenth day', 1)

# ---------- A8: project-brief Vapi line ----------
rep('Thursday was the only clean evening since the migration &mdash; <b>Friday through Monday all ran windows: Sunday (11&ndash;0&ndash;4) all day, Monday (5&ndash;0&ndash;0) in the evening with zero successes</b>. Next: <b>Vapi retires gpt-5 on Dec 10</b> and will auto-migrate affected assistants again (Friday 3:12 AM notice) &mdash; worth checking which assistants are on it beforehand.',
    'Thursday was the only clean evening since the migration &mdash; <b>Friday through Tuesday all ran windows: Sunday (11&ndash;0&ndash;4) all day, Monday (5&ndash;0&ndash;0) with zero successes, Tuesday (1&ndash;0&ndash;1) down to a single failure</b>. Next: <b>Vapi retires gpt-5 tomorrow, Dec 10</b>, and will auto-migrate affected assistants again (Friday 3:12 AM notice) &mdash; today is the day to check which assistants are on it.', 1)

# ---------- A9: coming up ----------
rep('A 9.75h Tuesday stack &mdash; then Heart-Led Wednesday and Vapi migration Thursday',
    'An 8.5h Heart-Led Wednesday &mdash; then Vapi migration Thursday', 1)
splice(
    'Today runs <b>9.75h</b>',
    'is on its eighteenth day</b>.</p>',
    'Today runs <b>8.5h</b> &mdash; Sustainable Ambition 9:30&ndash;10:30, then DW 11&ndash;3 with <b>Heart-Led Wellness&rsquo;s first biweekly session (Ashlyn and Taylor) inside it, 11:30&ndash;1:30</b>, and TTT 3&ndash;4. <b>Thursday Dec 10 is 7.5h</b>: DW 8:30&ndash;12:30 with your <b>content-creation workshop 10&ndash;12</b> inside it, Reserved 1:30, and <b>Scott Van Camp at 2</b> &mdash; plus it&rsquo;s <b>Vapi migration day</b>. <b>Friday Dec 11 is still clear</b>. Saturday Dec 12 doubles up: <b>Daybreaker 10&ndash;1</b> and <b>Gevity&rsquo;s anniversary and holiday party, 7&ndash;10 PM</b>. <b>Sunday Dec 13 is Pilates and the red-light bed, 2h</b>, and <b>Monday Dec 14 runs light at about 6h</b> with the <b>Sydney Liu intro at 1 PM</b> inside it. <b>Tuesday Dec 15 is an 8h stack</b>: Izzy check-in 10, ATS 10:30 and GamifyOS&rsquo;s goal-and-vision session 11&ndash;1, all inside DW 10&ndash;2. Carried: <b>the Cathy call</b> (fifty-six days), <b>the CCI booking</b>, the drip campaign (<b>in build, target Christmas</b>) and performance reports, the ATS five, the Whova trio, and the Sahiti intro &mdash; <b>the drafts folder emptied overnight</b> (the Caroline and Wheelock drafts are gone without being sent), and the <b>Exit Code re-send is on its nineteenth day</b>.</p>',
    'coming-up')

# ---------- B: ages +1 (Dec 9) ----------
rep('fifty-eighth day double-approved', 'fifty-ninth day double-approved', 1)
rep('day ninety-three', 'day ninety-four', 3)
rep('day ninety-two', 'day ninety-three', 3)
rep('night eighty-five', 'night eighty-six', 2)
rep('day eighty-four;', 'day eighty-five;', 1)
rep('eighty-seven days past', 'eighty-eight days past', 4)
rep('seventy-seven days past', 'seventy-eight days past', 1)
rep('day fifty-eight', 'day fifty-nine', 2)
rep('Fifty-five days past', 'Fifty-six days past', 2)
rep('fifty-five days past', 'fifty-six days past', 2)
rep('(fifty-five days)', '(fifty-six days)', 1)  # second one rewritten in A9
rep('at day fifty</b>', 'at day fifty-one</b>', 1)
assert t.count('Day fifty-') == 0, 'unexpected Day fifty- already present'
rep('Day fifty', 'Day fifty-one', 3)
rep('113 days old', '114 days old', 1)
rep('Ages as of Dec 8', 'Ages as of Dec 9', 1)

# ---------- C: final sanity asserts (write only after all pass) ----------
c = t.count
assert c('__CC_STATE__') == 1 and c('__CC_TEMPLATE__') == 1
assert c('2026-12-09T06:09:00-06:00') == 2 and c('2026-12-08T21:07:00-06:00') == 0
assert c('Good morning, Bodhi.') == 1 and c('Good evening, Bodhi.') == 0
assert c('Wednesday, December 9') == 1 and c('Tuesday, December 8') == 0
assert c('window open') == 2
assert c('No reactions saved.') == 1
assert c('class="slot free"') == 5
assert c('class="bar"') == 7
assert c('data-react-task="') == 59
assert c('eighteenth day') == 0
assert c('nineteenth day') == pre['nineteenth day'] + 4
assert c('day thirteen') == 1                      # historical 'weekday thirteen' only
assert c('day fourteen') == pre['day fourteen']    # drafts retired, no new mentions
assert c('9.75') == 0
assert c('fifty-five days') == 0
assert c('day ninety-four') == pre['day ninety-four'] + 3
assert c('day ninety-three') == 3
assert c('day ninety-two') == 0
assert c('night eighty-six') == pre['night eighty-six'] + 2 and c('night eighty-five') == 0
assert c('day eighty-five;') == pre['day eighty-five;'] + 1
assert c('eighty-eight days past') == pre['eighty-eight days past'] + 4 and c('eighty-seven days past') == 0
assert c('seventy-eight days past') == pre['seventy-eight days past'] + 1
assert c('fifty-ninth day double-approved') == 1
assert c('day fifty-nine') == pre['day fifty-nine'] + 2
assert c('Fifty-six days past') == pre['Fifty-six days past'] + 2
assert c('fifty-six days past') == pre['fifty-six days past'] + 2
assert c('(fifty-six days)') == pre['(fifty-six days)'] + 2
assert c('Day fifty-one') == pre['Day fifty-one'] + 3
assert c('at day fifty-one</b>') == pre['at day fifty-one</b>'] + 1
assert c('114 days old') == pre['114 days old'] + 1
assert c('Ages as of Dec 9') == 1
# frozen
assert c('hit day thirty') == 1
assert c('thirty-three days now') == 1
assert c('day forty-six of billed Logs') == 1
assert c('eighteenth day') == 0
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
            'Lapakan', 'sydliu', 'jgi-cczg-mkr', 'doxy.me']:
    assert bad not in t, f'banned string on page: {bad}'

open(PATH, 'w').write(t)
print(f'Wednesday turn applied; template now {len(t)} chars')
