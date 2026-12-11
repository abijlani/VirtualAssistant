#!/usr/bin/env python3
# Friday Dec 11 day-turn: close Thursday (1-0-1, lightest window of the run,
# first day on the new model), open a clear Friday, reshape Monday around
# Matt's onboarding (6.6h), roll chart to Fri Dec 11 - Thu Dec 17, ages +1.
PATH = '/tmp/claude-0/-home-user-VirtualAssistant/0af16204-cd56-5143-a762-994dc26f51d4/scratchpad/page-template.html'
t = open(PATH).read()
pre = {s: t.count(s) for s in [
    'day ninety-six', 'day ninety-five', 'night eighty-eight', 'day eighty-seven;',
    'ninety days past', 'eighty days past', 'sixty-first day double-approved',
    'day sixty-one', 'Fifty-eight days past', 'fifty-eight days past', '(fifty-eight days)',
    'Day fifty-three', 'at day fifty-three</b>', '116 days old', 'twenty-first day',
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
rep('2026-12-10T21:07:00-06:00', '2026-12-11T06:09:00-06:00', 2)
rep('Brief compiled</b> Thu 6:09 AM &middot; data checked Thu 9:07 PM CT',
    'Brief compiled</b> Fri 6:09 AM &middot; data checked Fri 6:09 AM CT', 1)
rep('Thursday, December 10', 'Friday, December 11', 1)
rep('Good evening, Bodhi.', 'Good morning, Bodhi.', 1)

# ---------- A2: masthead ----------
splice(
    'Wednesday closed <b>6&ndash;0&ndash;3</b> &mdash; the heaviest day since Sunday',
    'No reactions saved.</p>',
    'Thursday closed <b>1&ndash;0&ndash;1</b> &mdash; the first day on the new model, and the lightest evening window of the run: <b>a 6:07 PM Handled and a lone 7:04 Izzy - Night failure</b>, against Wednesday&rsquo;s 6&ndash;0&ndash;3 the night before &mdash; and <b>the overnight into Friday was clean</b>. One clean read isn&rsquo;t a trend, but it points the right way; <b>the weekend windows are the confirmation</b>. <b>Today is clear</b>: the only thing on the calendar is <b>Jr&rsquo;s Nortec setup call at 10, which you declined</b> &mdash; room to breathe before Saturday&rsquo;s double. Moving overnight: <b>Shanon sent Alan&rsquo;s usage scripts at 11:26 PM</b> (they pull daily usage from the Voxtell API at 4 AM into summary tables, so the billing comparison now has both sides&rsquo; data), yesterday&rsquo;s <b>billing call pinned root causes and queued open questions for a Revio-side meeting</b>, and <b>Matt accepted Monday&rsquo;s onboarding, 9:15&ndash;11, plus the Product Sync</b>. Worth a glance: <b>Gusto flagged that Matt&rsquo;s personal and bank details were updated this morning</b> &mdash; expected mid-onboarding, but check it before <b>Monday&rsquo;s payroll wire (funds received by 2:15 PM Central)</b>. A <b>new draft to Matt</b> from Thursday evening sits in the folder. Still owed: <b>Crexendo&rsquo;s 10 AM Central yes</b>. Still open: the <b>Exit Code ACH re-send (twenty-first day)</b>. No reactions saved.</p>',
    'masthead')

# ---------- A3: ledger tail ----------
splice(
    'Wednesday closed <b>6&ndash;0&ndash;3</b> &mdash; verified Thursday morning',
    '<b>1&ndash;0&ndash;1 by 9:07 PM, window open</b>.',
    'Thursday closed <b>1&ndash;0&ndash;1</b> &mdash; verified Friday morning with trash included: migration day ran clean end to end (both waves landed, 8:33 AM and 4:35 PM), then the evening window arrived on the new model and stayed small: <b>a Handled at 6:07 PM, a lone Izzy - Night failure at 7:04</b> &mdash; the ninth straight evening window, and the lightest of the run. <b>The overnight into Friday was clean.</b> Friday opens <b>0&ndash;0&ndash;0 by 6:09 AM, window open</b>.',
    'ledger')

# ---------- A4: flag ----------
rep('Migration day: gpt-5 retires today &mdash; last night ran the heaviest window since Sunday',
    'First read on the new model: Thursday fell to 1&ndash;0&ndash;1 &mdash; the weekend confirms it', 1)
splice(
    '<p><b>The run is eight days old, and it swung back up on migration eve.</b>',
    'Exit Code re-send (twentieth day)</b>.</p>',
    '<p><b>The run is nine days old, and the first day on the new model was its lightest.</b> Wednesday closed 6&ndash;0&ndash;3 on the old model; after <b>both migration waves landed Thursday (8:33 AM and 4:35 PM)</b>, Thursday closed <b>1&ndash;0&ndash;1</b> &mdash; the ninth straight evening with a failure, but the smallest window yet. <b>One day is not a trend: the weekend windows are the confirmation read</b>, and <b>Tuesday&rsquo;s 10 AM Izzy check-in is where the run gets raised either way</b> &mdash; this week&rsquo;s notes never captured it, so it is still an open question for Tim and Adam. Also live: the <b>payroll wire by Monday 2:15 PM Central</b> (with Gusto&rsquo;s note about Matt&rsquo;s bank-detail update worth a glance first) and the <b>Exit Code re-send (twenty-first day)</b>.</p>',
    'flag-p')

# ---------- A5: today note + schedule ----------
rep('Thursday &mdash; 8h &mdash; migration day; the workshop, the billing call, Scott Van Camp',
    'Friday &mdash; clear &mdash; nothing on your calendar; Jr runs the Nortec setup call', 1)
splice(
    '<div class="card sched" id="todaysched">',
    '</section>',
    '''<div class="card sched" id="todaysched">
        <div class="slot free"><div class="t">&ndash;10:00</div><div class="w">Open<small>Clear morning &mdash; Shanon&rsquo;s script data is in the inbox if you want the billing thread moving</small></div></div>
        <div class="slot free"><div class="t">10:00&ndash;11:00</div><div class="w">Open<small><b>Jr runs the Nortec setup call now</b> &mdash; you declined it, so it isn&rsquo;t in your load</small></div></div>
        <div class="slot free"><div class="t">11:00&ndash;</div><div class="w">Rest of day<small>Clear &mdash; recovery room before Saturday&rsquo;s double (Daybreaker 10&ndash;1, Gevity party 7&ndash;10)</small></div></div>
      </div>
    </section>''',
    'sched')

# ---------- A6: chart roll (drop Thu Dec 10, reshape Mon, append Thu Dec 17 = 5.5h) ----------
mstart = '<span>8h sustainable load</span></div>\n'
bstart = '        </div>\n        <div class="xaxis"'
assert t.count(mstart) == 1 and t.count(bstart) == 1
i = t.index(mstart) + len(mstart)
j = t.index(bstart, i)
region = t[i:j]
firstbar = ('          <div class="bar"><div class="tot" style="bottom:calc(57.14% + 6px)">8</div>\n'
            '            <div class="seg m" style="height:25%"></div><div class="seg f" style="height:32.14%"></div></div>\n')
assert region.count(firstbar) == 1, 'first bar (Thu 8) not found once'
monbar_old = ('          <div class="bar"><div class="tot" style="bottom:calc(43.45% + 6px)">6.1</div>\n'
              '            <div class="seg m" style="height:7.74%"></div><div class="seg f" style="height:35.71%"></div></div>')
assert region.count(monbar_old) == 1, 'Mon 6.1 bar not found once'
monbar_new = ('          <div class="bar"><div class="tot" style="bottom:calc(47.02% + 6px)">6.6</div>\n'
              '            <div class="seg m" style="height:20.24%"></div><div class="seg f" style="height:26.79%"></div></div>')
tail = region[len(region.rstrip('\n')):]
core = region.replace(firstbar, '', 1).replace(monbar_old, monbar_new, 1).rstrip('\n')
thubar = ('          <div class="bar"><div class="tot" style="bottom:calc(39.29% + 6px)">5.5</div>\n'
          '            <div class="seg m" style="height:7.14%"></div><div class="seg f" style="height:32.14%"></div></div>')
t = t[:i] + core + '\n' + thubar + tail + t[j:]

rep('<div><b>Thu</b>10</div><div><b>Fri</b>11</div>\n          <div><b>Sat</b>12</div><div><b>Sun</b>13</div><div><b>Mon</b>14</div><div><b>Tue</b>15</div><div><b>Wed</b>16</div>',
    '<div><b>Fri</b>11</div><div><b>Sat</b>12</div>\n          <div><b>Sun</b>13</div><div><b>Mon</b>14</div><div><b>Tue</b>15</div><div><b>Wed</b>16</div><div><b>Thu</b>17</div>', 1)
rep('Thu Dec 10 &ndash; Wed Dec 16', 'Fri Dec 11 &ndash; Thu Dec 17', 1)

# ---------- A7: markers ----------
rep('Tuesday closed 1&ndash;0&ndash;1 and <b>Wednesday closed 6&ndash;0&ndash;3, the heaviest day since Sunday</b> &mdash; every failure since Saturday night is Izzy - Night; <b>the Vapi migration lands today</b>.',
    'Wednesday closed 6&ndash;0&ndash;3 and <b>Thursday &mdash; the first day on the new model &mdash; closed 1&ndash;0&ndash;1, the lightest window of the run</b>; every failure is still Izzy - Night, and the weekend windows are the confirmation read.', 1)
rep('the re-send is on its twentieth day', 'the re-send is on its twenty-first day', 1)

# ---------- A8: project-brief Vapi line ----------
rep('Thursday was the only clean evening since the migration &mdash; <b>Friday through Wednesday all ran windows: Sunday (11&ndash;0&ndash;4) all day, Monday (5&ndash;0&ndash;0) with zero successes, Tuesday (1&ndash;0&ndash;1), then Wednesday (6&ndash;0&ndash;3) swinging back up</b>. <b>The migration landed today at 8:33 AM</b>: Vapi confirmed the affected assistant was moved off gpt-5 onto its replacement model &mdash; tonight&rsquo;s window is the first read on it.',
    'Only one evening since the first migration ran clean (Dec 4) &mdash; <b>windows every night since, peaking Sunday (11&ndash;0&ndash;4) and again Wednesday (6&ndash;0&ndash;3)</b>. <b>The gpt-5 retirement landed Thursday in two waves (8:33 AM and 4:35 PM)</b>, and the first day on the new model closed <b>1&ndash;0&ndash;1, the lightest window of the run</b> &mdash; the weekend is the confirmation read.', 1)

# ---------- A9: coming up ----------
rep('An 8h migration-day Thursday &mdash; then a clear Friday and a double Saturday',
    'A clear Friday &mdash; then a double Saturday and a reshaped Monday', 1)
splice(
    'Today runs <b>8h</b>',
    'is on its twentieth day</b>.</p>',
    'Today is <b>clear</b> &mdash; nothing on your calendar (Jr runs the Nortec setup call at 10). Saturday Dec 12 doubles up: <b>Daybreaker 10&ndash;1</b> and <b>Gevity&rsquo;s anniversary and holiday party, 7&ndash;10 PM</b>. <b>Sunday Dec 13 is Pilates and the red-light bed, 2h</b>. <b>Monday Dec 14 was reshaped around Matt&rsquo;s first day and now runs about 6.6h</b>: Product Sync 8, <b>onboarding Matt 9:15&ndash;11</b>, DW 11:15&ndash;2 with the <b>Sydney Liu intro 1&ndash;1:20</b> inside it, TTT 2&ndash;3 &mdash; plus the <b>payroll wire lands by 2:15 PM</b>. <b>Tuesday Dec 15 is an 8h stack</b>: Izzy check-in 10, ATS 10:30 and GamifyOS&rsquo;s goal-and-vision session 11&ndash;1, all inside DW 10&ndash;2. <b>Wednesday Dec 16 runs 7h</b>: Sustainable Ambition 9:30, then the <b>email-migration huddle with Ashlyn, 11&ndash;12</b>, inside DW 11&ndash;3. <b>Thursday Dec 17 runs 5.5h</b>: DW 8:30&ndash;12:30, Reserved 3:30, and <b>Scott Van Camp at 4</b>. Carried: <b>the Cathy call</b> (fifty-eight days), <b>the CCI booking</b>, the drip campaign (<b>in build, target Christmas</b>) and performance reports, the ATS five, the Whova trio, and the Sahiti intro &mdash; a <b>new draft to Matt from Thursday evening</b> sits in the folder, and the <b>Exit Code re-send is on its twenty-first day</b>.</p>',
    'coming-up')

# ---------- B: ages +1 (Dec 11) ----------
rep('sixtieth day double-approved', 'sixty-first day double-approved', 1)
rep('day ninety-five', 'day ninety-six', 3)
rep('day ninety-four', 'day ninety-five', 3)
rep('night eighty-seven', 'night eighty-eight', 2)
rep('day eighty-six;', 'day eighty-seven;', 1)
rep('eighty-nine days past', 'ninety days past', 4)
rep('seventy-nine days past', 'eighty days past', 1)
rep('day sixty', 'day sixty-one', 2)
rep('Fifty-seven days past', 'Fifty-eight days past', 2)
rep('fifty-seven days past', 'fifty-eight days past', 2)
rep('(fifty-seven days)', '(fifty-eight days)', 1)  # second rewritten in A9
rep('at day fifty-two</b>', 'at day fifty-three</b>', 1)
assert t.count('Day fifty-three') == pre['Day fifty-three'], 'unexpected Day fifty-three already present'
rep('Day fifty-two', 'Day fifty-three', 3)
rep('115 days old', '116 days old', 1)
rep('Ages as of Dec 10', 'Ages as of Dec 11', 1)

# ---------- C: final sanity asserts (write only after all pass) ----------
c = t.count
assert c('__CC_STATE__') == 1 and c('__CC_TEMPLATE__') == 1
assert c('2026-12-11T06:09:00-06:00') == 2 and c('2026-12-10T21:07:00-06:00') == 0
assert c('Good morning, Bodhi.') == 1 and c('Good evening, Bodhi.') == 0
assert c('Friday, December 11') == 1 and c('Thursday, December 10') == 0
assert c('window open') == 2
assert c('No reactions saved.') == 1
assert c('class="slot free"') == 5
assert c('class="bar"') == 7
assert c('data-react-task="') == 59
assert c('twentieth day') == 0
assert c('twenty-first day') == pre['twenty-first day'] + 4
assert c('day thirteen') == 1
assert c('fifty-seven days') == 0
assert c('day ninety-six') == pre['day ninety-six'] + 3
assert c('day ninety-five') == 3
assert c('day ninety-four') == 0
assert c('night eighty-eight') == pre['night eighty-eight'] + 2 and c('night eighty-seven') == 0
assert c('day eighty-seven;') == pre['day eighty-seven;'] + 1
assert c('ninety days past') == pre['ninety days past'] + 4 and c('eighty-nine days past') == 0
assert c('eighty days past') == pre['eighty days past'] + 1
assert c('sixty-first day double-approved') == 1
assert c('day sixty-one') == pre['day sixty-one'] + 2
assert c('Fifty-eight days past') == pre['Fifty-eight days past'] + 2
assert c('fifty-eight days past') == pre['fifty-eight days past'] + 2
assert c('(fifty-eight days)') == pre['(fifty-eight days)'] + 2
assert c('Day fifty-three') == pre['Day fifty-three'] + 3
assert c('at day fifty-three</b>') == pre['at day fifty-three</b>'] + 1
assert c('116 days old') == pre['116 days old'] + 1
assert c('Ages as of Dec 11') == 1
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
            '271125290583760', '287734699729723', 'hsh-docf-sdp', 'bxe-xdtp-ohs',
            'eji-eczp-jyn', 'ifn-apbi-vgh', '506646657', 'Boulevard Automotive',
            'matheusdavidmedeiros9']:
    assert bad not in t, f'banned string on page: {bad}'

open(PATH, 'w').write(t)
print(f'Friday turn applied; template now {len(t)} chars')
