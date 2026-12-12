#!/usr/bin/env python3
# Saturday Dec 12 day-turn: close Friday (2-0-2, second day on the new model,
# overnight clean), open the double Saturday (Daybreaker + Gevity party),
# roll chart to Sat Dec 12 - Fri Dec 18, ages +1. Silent weekend turn.
PATH = '/tmp/claude-0/-home-user-VirtualAssistant/0af16204-cd56-5143-a762-994dc26f51d4/scratchpad/page-template.html'
t = open(PATH).read()
pre = {s: t.count(s) for s in [
    'day ninety-seven', 'day ninety-six', 'night eighty-nine', 'day eighty-eight;',
    'ninety-one days past', 'eighty-one days past', 'sixty-second day double-approved',
    'day sixty-two', 'Fifty-nine days past', 'fifty-nine days past', '(fifty-nine days)',
    'Day fifty-four', 'at day fifty-four</b>', '117 days old', 'twenty-second day',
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
rep('2026-12-11T21:07:00-06:00', '2026-12-12T07:07:00-06:00', 2)
rep('Brief compiled</b> Fri 6:09 AM &middot; data checked Fri 9:07 PM CT',
    'Brief compiled</b> Sat 7:07 AM &middot; data checked Sat 7:07 AM CT', 1)
rep('Friday, December 11', 'Saturday, December 12', 1)
rep('Good evening, Bodhi.', 'Good morning, Bodhi.', 1)

# ---------- A2: masthead ----------
splice(
    'Thursday closed <b>1&ndash;0&ndash;1</b> &mdash; the first day on the new model',
    'No reactions saved.</p>',
    'Friday closed <b>2&ndash;0&ndash;2</b> &mdash; verified this morning with trash included: <b>two morning Handleds (7:12 and 7:20), a clean day, then Izzy - Night failures at 6:58 and 7:15 PM</b> &mdash; and <b>the overnight into Saturday was clean</b>. Two full days on the new model now read <b>1&ndash;0&ndash;1 and 2&ndash;0&ndash;2</b> against the old model&rsquo;s 5&ndash;9-alert days: the evening window still shows up every night (ten straight), but it has shrunk to one or two calls. <b>Today is the double</b>: Daybreaker 10&ndash;1, then <b>Gevity&rsquo;s anniversary and holiday party, 7&ndash;10 PM</b>. Carried from Friday: <b>Adam Steele&rsquo;s In-Telecom dispatch ask still wants a reply</b> (their test-lab digest started arriving this morning, so they&rsquo;re already poking at it), the <b>Rev.io usage-tracking call is booked and accepted for Thursday 9&ndash;9:30</b>, the <b>payroll wire is done</b> ($2,773.75, three days early), Mercury&rsquo;s payment processing is back, and the <b>draft to Matt</b> still sits in the folder. Still owed: <b>Crexendo&rsquo;s 10 AM Central yes</b>. Still open: the <b>Exit Code ACH re-send (twenty-second day)</b>. No reactions saved.</p>',
    'masthead')

# ---------- A3: ledger tail ----------
splice(
    'Thursday closed <b>1&ndash;0&ndash;1</b> &mdash; verified Friday morning',
    '2&ndash;0&ndash;2 by 9:07 PM, window open</b>.',
    'Friday closed <b>2&ndash;0&ndash;2</b> &mdash; verified Saturday morning with trash included: <b>Handleds at 7:12 and 7:20 AM, a clean day, then Izzy - Night failures at 6:58 and 7:15 PM</b> &mdash; the tenth straight evening window, and the new model&rsquo;s second day staying far below the old model&rsquo;s volume. <b>The overnight into Saturday was clean.</b> Saturday opens <b>0&ndash;0&ndash;0 by 7:07 AM, window open</b>.',
    'ledger')

# ---------- A4: flag ----------
rep('First read on the new model: Thursday fell to 1&ndash;0&ndash;1 &mdash; the weekend confirms it',
    'Two days on the new model: 1&ndash;0&ndash;1 then 2&ndash;0&ndash;2 &mdash; smaller windows, not yet zero', 1)
splice(
    '<p><b>The run is nine days old, and the first day on the new model was its lightest.</b>',
    'Exit Code re-send (twenty-first day)</b>.</p>',
    '<p><b>The run is ten days old; the new model&rsquo;s first two days closed 1&ndash;0&ndash;1 and 2&ndash;0&ndash;2.</b> The evening window has now appeared ten nights straight &mdash; Friday&rsquo;s came at <b>6:58 and 7:15 PM</b> &mdash; but the old model&rsquo;s 5&ndash;9-alert days have not returned. <b>The weekend windows finish the read, and Tuesday&rsquo;s 10 AM Izzy check-in is where the run gets raised either way</b> &mdash; this week&rsquo;s notes never captured it, so it is still an open question for Tim and Adam. Also live: <b>Adam Steele&rsquo;s In-Telecom dispatch ask</b> (unanswered since Friday 12:21) and the <b>Exit Code re-send (twenty-second day)</b>.</p>',
    'flag-p')

# ---------- A5: today note + schedule ----------
rep('Friday &mdash; clear &mdash; nothing on your calendar; Jr runs the Nortec setup call',
    'Saturday &mdash; 6h &mdash; Daybreaker, then Gevity&rsquo;s party', 1)
splice(
    '<div class="card sched" id="todaysched">',
    '</section>',
    '''<div class="card sched" id="todaysched">
        <div class="slot free"><div class="t">&ndash;10:00</div><div class="w">Open<small>Slow morning before Daybreaker</small></div></div>
        <div class="slot"><div class="t">10:00&ndash;1:00</div><div class="w">Daybreaker<small>Half one of the double</small></div></div>
        <div class="slot free"><div class="t">1:00&ndash;7:00</div><div class="w">Open<small>Six open hours between the two &mdash; the In-Telecom reply is there if you want it off the list</small></div></div>
        <div class="slot"><div class="t">7:00&ndash;10:00</div><div class="w">Gevity&rsquo;s Anniversary &amp; Holiday Party<small>Half two &mdash; celebrating their first year</small></div></div>
        <div class="slot free"><div class="t">10:00&ndash;</div><div class="w">Wind down<small>Pilates and the red-light bed tomorrow at 9:30</small></div></div>
      </div>
    </section>''',
    'sched')

# ---------- A6: chart roll (drop Fri Dec 11 zero-bar, append Fri Dec 18 zero-bar) ----------
mstart = '<span>8h sustainable load</span></div>\n'
bstart = '        </div>\n        <div class="xaxis"'
assert t.count(mstart) == 1 and t.count(bstart) == 1
i = t.index(mstart) + len(mstart)
j = t.index(bstart, i)
region = t[i:j]
zerobar = '          <div class="bar"><div class="tot" style="bottom:calc(0% + 6px)">0</div></div>\n'
assert region.count(zerobar) == 1, 'zero bar not found once'
tail = region[len(region.rstrip('\n')):]
core = region.replace(zerobar, '', 1).rstrip('\n')
t = t[:i] + core + '\n' + zerobar.rstrip('\n') + tail + t[j:]

rep('<div><b>Fri</b>11</div><div><b>Sat</b>12</div>\n          <div><b>Sun</b>13</div><div><b>Mon</b>14</div><div><b>Tue</b>15</div><div><b>Wed</b>16</div><div><b>Thu</b>17</div>',
    '<div><b>Sat</b>12</div><div><b>Sun</b>13</div>\n          <div><b>Mon</b>14</div><div><b>Tue</b>15</div><div><b>Wed</b>16</div><div><b>Thu</b>17</div><div><b>Fri</b>18</div>', 1)
rep('Fri Dec 11 &ndash; Thu Dec 17', 'Sat Dec 12 &ndash; Fri Dec 18', 1)

# ---------- A7: markers ----------
rep('Wednesday closed 6&ndash;0&ndash;3 and <b>Thursday &mdash; the first day on the new model &mdash; closed 1&ndash;0&ndash;1, the lightest window of the run</b>; every failure is still Izzy - Night, and the weekend windows are the confirmation read.',
    'The new model&rsquo;s first two days closed <b>1&ndash;0&ndash;1 and 2&ndash;0&ndash;2</b> &mdash; the evening window persists (ten straight nights) but the old model&rsquo;s 5&ndash;9-alert days have not returned; every failure is still Izzy - Night.', 1)
rep('the re-send is on its twenty-first day', 'the re-send is on its twenty-second day', 1)

# ---------- A8: project-brief Vapi line ----------
rep('and the first day on the new model closed <b>1&ndash;0&ndash;1, the lightest window of the run</b> &mdash; the weekend is the confirmation read.',
    'and its first two days closed <b>1&ndash;0&ndash;1 and 2&ndash;0&ndash;2</b> &mdash; windows still arrive nightly, but far below the old model&rsquo;s 5&ndash;9-alert days; the weekend finishes the read.', 1)

# ---------- A9: coming up ----------
rep('A clear Friday &mdash; then a double Saturday and a reshaped Monday',
    'A double Saturday &mdash; then a light Sunday and Matt&rsquo;s first Monday', 1)
splice(
    'Today is <b>clear</b>',
    'is on its twenty-first day</b>.</p>',
    'Today is the <b>double: Daybreaker 10&ndash;1, then Gevity&rsquo;s anniversary and holiday party, 7&ndash;10 PM</b> (6h, all social). <b>Sunday Dec 13 is Pilates and the red-light bed, 2h</b>. <b>Monday Dec 14 is Matt&rsquo;s first day and runs about 6.6h</b>: Product Sync 8, <b>onboarding Matt 9:15&ndash;11</b>, DW 11:15&ndash;2 with the <b>Sydney Liu intro 1&ndash;1:20</b> inside it, TTT 2&ndash;3 &mdash; the payroll wire already went out Friday. <b>Tuesday Dec 15 is an 8h stack</b>: Izzy check-in 10, ATS 10:30 and GamifyOS&rsquo;s goal-and-vision session 11&ndash;1, all inside DW 10&ndash;2. <b>Wednesday Dec 16 runs 7h</b>: Sustainable Ambition 9:30, then the <b>email-migration huddle with Ashlyn, 11&ndash;12</b>, inside DW 11&ndash;3. <b>Thursday Dec 17 runs 6h</b>: the <b>Rev.io usage-tracking call, 9&ndash;9:30, now accepted</b>, inside DW 8:30&ndash;12:30, then Reserved 3:30 and <b>Scott Van Camp at 4</b>. <b>Friday Dec 18 is clear so far.</b> Carried: <b>the Cathy call</b> (fifty-nine days), <b>the CCI booking</b>, the drip campaign (<b>in build, target Christmas</b>) and performance reports, the ATS five, the Whova trio, the Sahiti intro, <b>Adam Steele&rsquo;s dispatch ask</b>, and the <b>draft to Matt</b> &mdash; the <b>Exit Code re-send is on its twenty-second day</b>.</p>',
    'coming-up')

# ---------- B: ages +1 (Dec 12) ----------
rep('sixty-first day double-approved', 'sixty-second day double-approved', 1)
rep('day ninety-six', 'day ninety-seven', 3)
rep('day ninety-five', 'day ninety-six', 3)
rep('night eighty-eight', 'night eighty-nine', 2)
rep('day eighty-seven;', 'day eighty-eight;', 1)
rep('ninety days past', 'ninety-one days past', 4)
rep('eighty days past', 'eighty-one days past', 1)
rep('day sixty-one', 'day sixty-two', 2)
rep('Fifty-eight days past', 'Fifty-nine days past', 2)
rep('fifty-eight days past', 'fifty-nine days past', 2)
rep('(fifty-eight days)', '(fifty-nine days)', 1)  # second rewritten in A9
rep('at day fifty-three</b>', 'at day fifty-four</b>', 1)
rep('Day fifty-three', 'Day fifty-four', 3)
rep('116 days old', '117 days old', 1)
rep('Ages as of Dec 11', 'Ages as of Dec 12', 1)

# ---------- C: final sanity asserts (write only after all pass) ----------
c = t.count
assert c('__CC_STATE__') == 1 and c('__CC_TEMPLATE__') == 1
assert c('2026-12-12T07:07:00-06:00') == 2 and c('2026-12-11T21:07:00-06:00') == 0
assert c('Good morning, Bodhi.') == 1 and c('Good evening, Bodhi.') == 0
assert c('Saturday, December 12') == 1 and c('Friday, December 11') == 0
assert c('window open') == 2
assert c('No reactions saved.') == 1
assert c('class="slot free"') == 5
assert c('class="bar"') == 7
assert c('data-react-task="') == 59
assert c('twenty-first day') == 0
assert c('twenty-second day') == pre['twenty-second day'] + 4
assert c('day thirteen') == 1
assert c('fifty-eight days') == 0
assert c('day ninety-seven') == pre['day ninety-seven'] + 3
assert c('day ninety-six') == 3
assert c('day ninety-five') == 0
assert c('night eighty-nine') == pre['night eighty-nine'] + 2 and c('night eighty-eight') == 0
assert c('day eighty-eight;') == pre['day eighty-eight;'] + 1
assert c('ninety-one days past') == pre['ninety-one days past'] + 4
assert c('eighty-one days past') == pre['eighty-one days past'] + 1
assert c('sixty-second day double-approved') == 1
assert c('day sixty-two') == pre['day sixty-two'] + 2
assert c('Fifty-nine days past') == pre['Fifty-nine days past'] + 2
assert c('fifty-nine days past') == pre['fifty-nine days past'] + 2
assert c('(fifty-nine days)') == pre['(fifty-nine days)'] + 2
assert c('Day fifty-four') == pre['Day fifty-four'] + 3
assert c('at day fifty-four</b>') == pre['at day fifty-four</b>'] + 1
assert c('117 days old') == pre['117 days old'] + 1
assert c('Ages as of Dec 12') == 1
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
            'matheusdavidmedeiros9', '2245930593425897', '8yB2pq99',
            'O27qd90MsAfDN6KKyX', '933095480', 'portalrev.io', 'RsrQSjGz4I4lLlBOLQ',
            'vOUMNfodAI8QutDfvt', '685144531', 'ticket 8387', 'xey-pzpq-xwz',
            '885478973', '5614637231227', '1479696700943', '4287759491881',
            '869587407']:
    assert bad not in t, f'banned string on page: {bad}'

open(PATH, 'w').write(t)
print(f'Saturday turn applied; template now {len(t)} chars')
