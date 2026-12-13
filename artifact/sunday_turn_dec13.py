#!/usr/bin/env python3
# Sunday Dec 13 day-turn: close Saturday (1-0-3 with a late 10:09 PM failure,
# overnight clean), open the light Sunday, roll chart to Sun Dec 13 - Sat Dec 19,
# ages +1. Silent weekend turn.
PATH = '/tmp/claude-0/-home-user-VirtualAssistant/0af16204-cd56-5143-a762-994dc26f51d4/scratchpad/page-template.html'
t = open(PATH).read()
pre = {s: t.count(s) for s in [
    'day ninety-eight', 'day ninety-seven', 'night ninety', 'day eighty-nine;',
    'ninety-two days past', 'eighty-two days past', 'sixty-third day double-approved',
    'day sixty-three', 'Sixty days past', 'sixty days past', '(sixty days)',
    'Day fifty-five', 'at day fifty-five</b>', '118 days old', 'twenty-third day',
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
rep('2026-12-12T21:07:00-06:00', '2026-12-13T07:07:00-06:00', 2)
rep('Brief compiled</b> Sat 7:07 AM &middot; data checked Sat 9:07 PM CT',
    'Brief compiled</b> Sun 7:07 AM &middot; data checked Sun 7:07 AM CT', 1)
rep('Saturday, December 12', 'Sunday, December 13', 1)
rep('Good evening, Bodhi.', 'Good morning, Bodhi.', 1)

# ---------- A2: masthead ----------
splice(
    'Friday closed <b>2&ndash;0&ndash;2</b> &mdash; verified this morning',
    'No reactions saved.</p>',
    'Saturday closed <b>1&ndash;0&ndash;3</b> &mdash; verified this morning with trash included: <b>an After Hours Handled at 9:49 AM, Izzy - Night Handleds at 7:19 and 7:21 PM, then a lone failure at 10:09 PM</b> &mdash; the eleventh straight evening with one &mdash; and <b>the overnight into Sunday was clean</b>. Three days on the new model now read <b>1&ndash;0&ndash;1, 2&ndash;0&ndash;2 and 1&ndash;0&ndash;3</b>: Handleds now outnumber failures and the old model&rsquo;s 5&ndash;9-alert days have not returned, but the nightly window is unbroken &mdash; <b>Tuesday&rsquo;s 10 AM Izzy check-in is where it gets raised</b>. <b>Today is the light one</b>: Pilates 9:30, the red-light bed 10:30, nothing else. Then <b>Matt&rsquo;s first Monday</b>: Product Sync 8, onboarding 9:15&ndash;11, the Sydney Liu intro at 1 &mdash; the payroll wire already went out Friday. Still owed: <b>Crexendo&rsquo;s 10 AM Central yes</b>. Still in the folder: the <b>draft to Matt</b>. Still open: the <b>Exit Code ACH re-send (twenty-third day)</b>. No reactions saved.</p>',
    'masthead')

# ---------- A3: ledger tail ----------
splice(
    'Friday closed <b>2&ndash;0&ndash;2</b> &mdash; verified Saturday morning',
    '0&ndash;0&ndash;3 by 9:07 PM, window open</b>; no failure yet tonight.',
    'Saturday closed <b>1&ndash;0&ndash;3</b> &mdash; verified Sunday morning with trash included: <b>an After Hours Handled at 9:49 AM, evening Handleds at 7:19 and 7:21 PM, then a lone Izzy - Night failure at 10:09 PM</b> &mdash; the eleventh straight evening window, its latest-arriving failure yet, and the first day successes outnumbered it three to one. <b>The overnight into Sunday was clean.</b> Sunday opens <b>0&ndash;0&ndash;0 by 7:07 AM, window open</b>.',
    'ledger')

# ---------- A4: flag ----------
rep('Two days on the new model: 1&ndash;0&ndash;1 then 2&ndash;0&ndash;2 &mdash; smaller windows, not yet zero',
    'Three days on the new model: one failure a night &mdash; Tuesday&rsquo;s check-in is the raise point', 1)
splice(
    '<p><b>The run is ten days old; the new model&rsquo;s first two days closed 1&ndash;0&ndash;1 and 2&ndash;0&ndash;2.</b>',
    'so that one is moving without you.</p>',
    '<p><b>The run is eleven days old; the new model&rsquo;s three days read 1&ndash;0&ndash;1, 2&ndash;0&ndash;2 and 1&ndash;0&ndash;3.</b> Every evening still brings a window &mdash; Saturday&rsquo;s failure came late, at <b>10:09 PM</b> &mdash; but it is one failure a night against the old model&rsquo;s 5&ndash;9-alert days, and Handleds now outnumber failures. <b>Tuesday&rsquo;s 10 AM Izzy check-in is where the run gets raised</b> &mdash; this week&rsquo;s notes never captured it, so it is still an open question for Tim and Adam. Also live: the <b>Exit Code re-send (twenty-third day)</b>.</p>',
    'flag-p')

# ---------- A5: today note + schedule ----------
rep('Saturday &mdash; 6h &mdash; Daybreaker, then Gevity&rsquo;s party',
    'Sunday &mdash; 2h &mdash; Pilates, then the red-light bed', 1)
splice(
    '<div class="card sched" id="todaysched">',
    '</section>',
    '''<div class="card sched" id="todaysched">
        <div class="slot free"><div class="t">&ndash;9:30</div><div class="w">Open<small>Slow Sunday morning after the double</small></div></div>
        <div class="slot"><div class="t">9:30&ndash;10:30</div><div class="w">Mat Pilates<small>Recovery, part one</small></div></div>
        <div class="slot"><div class="t">10:30&ndash;11:30</div><div class="w">Recovery Red Light Bed<small>Recovery, part two</small></div></div>
        <div class="slot free"><div class="t">11:30&ndash;7:00</div><div class="w">Open<small>Nothing scheduled &mdash; the week ahead is set</small></div></div>
        <div class="slot free"><div class="t">7:00&ndash;</div><div class="w">Wind down<small>Matt&rsquo;s first Monday starts with Product Sync at 8</small></div></div>
      </div>
    </section>''',
    'sched')

# ---------- A6: chart roll (drop Sat Dec 12, append Sat Dec 19 zero-bar) ----------
mstart = '<span>8h sustainable load</span></div>\n'
bstart = '        </div>\n        <div class="xaxis"'
assert t.count(mstart) == 1 and t.count(bstart) == 1
i = t.index(mstart) + len(mstart)
j = t.index(bstart, i)
region = t[i:j]
satbar = ('          <div class="bar"><div class="tot" style="bottom:calc(42.86% + 6px)">6</div>\n'
          '            <div class="seg m" style="height:42.86%"></div></div>\n')
assert region.count(satbar) == 1, 'Sat 6 bar not found once'
zerobar = '          <div class="bar"><div class="tot" style="bottom:calc(0% + 6px)">0</div></div>'
assert region.count(zerobar) == 1, 'expected one zero bar before roll'
tail = region[len(region.rstrip('\n')):]
core = region.replace(satbar, '', 1).rstrip('\n')
t = t[:i] + core + '\n' + zerobar + tail + t[j:]

rep('<div><b>Sat</b>12</div><div><b>Sun</b>13</div>\n          <div><b>Mon</b>14</div><div><b>Tue</b>15</div><div><b>Wed</b>16</div><div><b>Thu</b>17</div><div><b>Fri</b>18</div>',
    '<div><b>Sun</b>13</div><div><b>Mon</b>14</div>\n          <div><b>Tue</b>15</div><div><b>Wed</b>16</div><div><b>Thu</b>17</div><div><b>Fri</b>18</div><div><b>Sat</b>19</div>', 1)
rep('Sat Dec 12 &ndash; Fri Dec 18', 'Sun Dec 13 &ndash; Sat Dec 19', 1)

# ---------- A7: markers ----------
rep('The new model&rsquo;s first two days closed <b>1&ndash;0&ndash;1 and 2&ndash;0&ndash;2</b> &mdash; the evening window persists (ten straight nights) but the old model&rsquo;s 5&ndash;9-alert days have not returned; every failure is still Izzy - Night.',
    'The new model&rsquo;s first three days closed <b>1&ndash;0&ndash;1, 2&ndash;0&ndash;2 and 1&ndash;0&ndash;3</b> &mdash; one failure a night (eleven straight) against the old model&rsquo;s 5&ndash;9-alert days; every failure is still Izzy - Night.', 1)
rep('the re-send is on its twenty-second day', 'the re-send is on its twenty-third day', 1)

# ---------- A8: project-brief Vapi line ----------
rep('and its first two days closed <b>1&ndash;0&ndash;1 and 2&ndash;0&ndash;2</b> &mdash; windows still arrive nightly, but far below the old model&rsquo;s 5&ndash;9-alert days; the weekend finishes the read.',
    'and its first three days closed <b>1&ndash;0&ndash;1, 2&ndash;0&ndash;2 and 1&ndash;0&ndash;3</b> &mdash; one failure a night, far below the old model&rsquo;s 5&ndash;9-alert days; Tuesday&rsquo;s check-in carries the read.', 1)

# ---------- A9: coming up ----------
rep('A double Saturday &mdash; then a light Sunday and Matt&rsquo;s first Monday',
    'A light Sunday &mdash; then Matt&rsquo;s first Monday and the Tuesday stack', 1)
splice(
    'Today is the <b>double: Daybreaker 10&ndash;1',
    'is on its twenty-second day</b>.</p>',
    'Today is the <b>light one: Pilates 9:30 and the red-light bed 10:30, 2h</b>, nothing else. <b>Monday Dec 14 is Matt&rsquo;s first day and runs about 6.6h</b>: Product Sync 8, <b>onboarding Matt 9:15&ndash;11</b>, DW 11:15&ndash;2 with the <b>Sydney Liu intro 1&ndash;1:20</b> inside it, TTT 2&ndash;3 &mdash; the payroll wire already went out Friday. <b>Tuesday Dec 15 is an 8h stack</b>: Izzy check-in 10, ATS 10:30 and GamifyOS&rsquo;s goal-and-vision session 11&ndash;1, all inside DW 10&ndash;2. <b>Wednesday Dec 16 runs 7h</b>: Sustainable Ambition 9:30, then the <b>email-migration huddle with Ashlyn, 11&ndash;12</b>, inside DW 11&ndash;3. <b>Thursday Dec 17 runs 6h</b>: the <b>Rev.io usage-tracking call, 9&ndash;9:30</b>, inside DW 8:30&ndash;12:30, then Reserved 3:30 and <b>Scott Van Camp at 4</b>. <b>Friday Dec 18 and Saturday Dec 19 are clear so far.</b> Carried: <b>the Cathy call</b> (sixty days), <b>the CCI booking</b>, the drip campaign (<b>in build, target Christmas</b>) and performance reports, the ATS five, the Whova trio, the Sahiti intro, and the <b>draft to Matt</b> &mdash; the <b>Exit Code re-send is on its twenty-third day</b>.</p>',
    'coming-up')

# ---------- B: ages +1 (Dec 13) ----------
rep('sixty-second day double-approved', 'sixty-third day double-approved', 1)
rep('day ninety-seven', 'day ninety-eight', 3)
rep('day ninety-six', 'day ninety-seven', 3)
rep('night eighty-nine', 'night ninety', 2)
rep('day eighty-eight;', 'day eighty-nine;', 1)
rep('ninety-one days past', 'ninety-two days past', 4)
rep('eighty-one days past', 'eighty-two days past', 1)
rep('day sixty-two', 'day sixty-three', 2)
rep('Fifty-nine days past', 'Sixty days past', 2)
rep('fifty-nine days past', 'sixty days past', 2)
rep('(fifty-nine days)', '(sixty days)', 1)  # second rewritten in A9
rep('at day fifty-four</b>', 'at day fifty-five</b>', 1)
rep('Day fifty-four', 'Day fifty-five', 3)
rep('117 days old', '118 days old', 1)
rep('Ages as of Dec 12', 'Ages as of Dec 13', 1)

# ---------- C: final sanity asserts (write only after all pass) ----------
c = t.count
assert c('__CC_STATE__') == 1 and c('__CC_TEMPLATE__') == 1
assert c('2026-12-13T07:07:00-06:00') == 2 and c('2026-12-12T21:07:00-06:00') == 0
assert c('Good morning, Bodhi.') == 1 and c('Good evening, Bodhi.') == 0
assert c('Sunday, December 13') == 1 and c('Saturday, December 12') == 0
assert c('window open') == 2
assert c('No reactions saved.') == 1
assert c('class="slot free"') == 5
assert c('class="bar"') == 7
assert c('calc(0% + 6px)">0') == 2
assert c('data-react-task="') == 59
assert c('twenty-second day') == 0
assert c('twenty-third day') == pre['twenty-third day'] + 4
assert c('day thirteen') == 1
assert c('fifty-nine days') == 0
assert c('day ninety-eight') == pre['day ninety-eight'] + 3
assert c('day ninety-seven') == 3
assert c('day ninety-six') == 0
assert c('night ninety') == pre['night ninety'] + 2 and c('night eighty-nine') == 0
assert c('day eighty-nine;') == pre['day eighty-nine;'] + 1
assert c('ninety-two days past') == pre['ninety-two days past'] + 4
assert c('eighty-two days past') == pre['eighty-two days past'] + 1
assert c('sixty-third day double-approved') == 1
assert c('day sixty-three') == pre['day sixty-three'] + 2
assert c('Sixty days past') == pre['Sixty days past'] + 2
assert c('sixty days past') == pre['sixty days past'] + 2
assert c('(sixty days)') == pre['(sixty days)'] + 2
assert c('Day fifty-five') == pre['Day fifty-five'] + 3
assert c('at day fifty-five</b>') == pre['at day fifty-five</b>'] + 1
assert c('118 days old') == pre['118 days old'] + 1
assert c('Ages as of Dec 13') == 1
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
print(f'Sunday turn applied; template now {len(t)} chars')
