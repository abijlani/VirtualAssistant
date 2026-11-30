#!/usr/bin/env python3
# Monday Nov 30 FULL day-turn: close Sunday 10-1-6 (17 alerts), open Monday 0-0-0,
# Vapi migration landed 4:31 AM, Jr looped Eelco into Threshold CORS, three new
# Monday blocks -> 8.25h day, chart roll Mon 30 - Sun Dec 6, ages +1.
import re

P = 'page-template.html'
s = open(P).read()

def rep(old, new, n):
    global s
    c = s.count(old)
    assert c == n, f"count {c} != {n} for {old[:70]!r}"
    s = s.replace(old, new)

# ---------- SECTION A: content splices ----------

# A1 stamps / brief / eyebrow / greeting
rep('2026-11-29T21:07:00-06:00', '2026-11-30T06:11:00-06:00', 2)
rep('Brief compiled</b> Fri 6:11 AM &middot; data checked Sun 9:07 PM CT',
    'Brief compiled</b> Mon 6:11 AM &middot; data checked Mon 6:11 AM CT', 1)
rep('Sunday, November 29', 'Monday, November 30', 1)
rep('Good evening, Bodhi.', 'Good morning, Bodhi.', 1)

# A2 masthead splice
MAST_START = 'Saturday closed <b>1&ndash;0&ndash;1</b> &mdash; a 7:06 AM failure'
assert s.count(MAST_START) == 1
i = s.index(MAST_START)
j = s.index('No reactions saved.</p>')
assert i < j and (j - i) < 1300
NEWMAST = ('Sunday closed <b>10&ndash;1&ndash;6</b> &mdash; 17 alerts, tying the ledger&rsquo;s single-day record. '
 '<b>Vapi&rsquo;s retirement ran overnight</b>: the 4:31 AM notice confirms your affected assistant was '
 'auto-moved to the successor model &mdash; verify call behavior as today&rsquo;s calls land. The calendar '
 'filled in too: <b>three new blocks on today</b> push it to <b>8.25h, over the line</b> &mdash; SpectrumVoIP '
 'consulting 9:30, the health-insurance decision 1:30, the Level app release 2:30. On Threshold, <b>Jr looped '
 'Eelco in Sunday</b> &mdash; the CORS fix is with engineering. The <b>Caroline and Smart City replies are '
 'still in Drafts</b>, the <b>Exit Code ACH is on its tenth day</b>, and the <b>$5,000 invoice is thirty-two '
 'days past due</b>. ')
s = s[:i] + NEWMAST + s[j:]

# A3 ledger tail: close Sunday, open Monday
OLD_LEDGER = ('The overnight into Sunday was clean and <b>successes at 7:44 and 8:26 AM</b> opened the day; '
 'then came <b>three failures in six minutes &mdash; 9:08, 9:10 and 9:13 AM</b>, the mid-day cluster the '
 'markers have been watching; a <b>success at 10:11</b> and a <b>failure at 10:30</b> followed, then a '
 '<b>success at 11:58</b>; the lunch hour brought a <b>failure at 12:17</b>, a <b>needs-attention at 12:25</b> '
 'and a <b>failure at 12:41</b>; another <b>failure at 2:02</b>, then a <b>success and a failure at 2:10</b> '
 'and a <b>failure at 2:18</b>, then a <b>success at 3:25</b> and a <b>failure at 4:10</b> &mdash; '
 '<b>10&ndash;1&ndash;6 by 9:07, window open</b>.')
NEW_LEDGER = ('Sunday closed <b>10&ndash;1&ndash;6</b> &mdash; 17 alerts, tying the single-day record: successes '
 'opened at 7:44 and 8:26 AM, a <b>three-failure cluster hit 9:08&ndash;9:13</b>, a second cluster took the '
 'lunch hour (<b>12:17, a 12:25 needs-attention, 12:41</b>), the 2 o&rsquo;clock hour added three more, and a '
 '<b>failure at 4:10 PM</b> closed it &mdash; verified Monday morning with trash included. The overnight into '
 'Monday was clean &mdash; <b>0&ndash;0&ndash;0 by 6:11, window open</b>.')
rep(OLD_LEDGER, NEW_LEDGER, 1)

# A4 Today flag
rep('A clear Sunday &mdash; the last open day before Vapi&rsquo;s Monday retirement',
    'Vapi&rsquo;s migration ran overnight &mdash; and three new blocks make Monday an 8.25h day', 1)
rep('Nothing is on the calendar today, and it is the last open day before the week lands. <b>Vapi retires the model your assistants run on tomorrow</b> and will auto-migrate them &mdash; today is the last full day to check the affected assistants. <b>Chandler&rsquo;s CORS ask from Saturday is still open</b>: the Tess button loads, but its API calls fail preflight from his customer-portal domains, and the ball is with you and Jr. The <b>Caroline and Smart City replies are still in Drafts</b>, the <b>Smart Oracle update window was this weekend</b>, and still open: the <b>Exit Code re-send (ninth day)</b> and the <b>Iris audit</b> you promised Laura ahead of Tuesday&rsquo;s sessions.',
    '<b>Vapi&rsquo;s 4:31 AM notice confirms the migration</b>: the retired model is gone and your affected assistant now runs its successor &mdash; verify call behavior as today&rsquo;s calls come in. Three blocks landed on today overnight: <b>SpectrumVoIP consulting at 9:30</b> (overlapping the first half-hour of Deep Work), the <b>health-insurance / Gusto decision at 1:30</b>, and the <b>Level app release call at 2:30</b> &mdash; with Sync at 8, the day runs <b>8.25h, over the line</b>. On Threshold, <b>Jr looped Eelco in Sunday</b> to allow Chandler&rsquo;s portal domains on the API &mdash; watch the thread for his fix. Still open: the <b>Caroline and Smart City drafts</b>, the <b>Exit Code re-send (tenth day)</b>, and the <b>Iris audit</b> you promised Laura ahead of tomorrow&rsquo;s sessions.', 1)

# A5 todaynote + todaysched splice
rep('Sunday &mdash; nothing scheduled &mdash; 0h', 'Monday &mdash; six blocks, three new overnight &mdash; 8.25h', 1)
i = s.index('<div class="card sched" id="todaysched">')
j = s.index('</section>', i)
NEW_SCHED = '''<div class="card sched" id="todaysched">
        <div class="slot"><div class="t">8:00&ndash;8:45</div><div class="w">Weekly Product Sync<small>Eelco and Jr &mdash; first sync since the <b>Vapi migration</b> and the Threshold CORS handoff</small></div></div>
        <div class="slot free"><div class="t">8:45&ndash;9:30</div><div class="w">Open<small>The one real gap of the morning</small></div></div>
        <div class="slot"><div class="t">9:30&ndash;10:30</div><div class="w">SpectrumVoIP Consulting<small>New overnight &mdash; Lakeland, Alex and Jason&rsquo;s team; overlaps the first half-hour of Deep Work</small></div></div>
        <div class="slot"><div class="t">10:00&ndash;2:00</div><div class="w">Deep Work (Engineering)<small>Effective ~10:30&ndash;1:30 around the overlaps</small></div></div>
        <div class="slot"><div class="t">1:30&ndash;2:30</div><div class="w">Health insurance / Gusto<small>The keep / switch / meet-Andy decision, now a scheduled block</small></div></div>
        <div class="slot"><div class="t">2:00&ndash;3:00</div><div class="w">Transition, Talking, Triage<small>Shares its hour with Gusto and the Level app call</small></div></div>
        <div class="slot"><div class="t">2:30&ndash;3:00</div><div class="w">Level app &mdash; next version release<small>New overnight</small></div></div>
        <div class="slot free"><div class="t">3:00&ndash;8:00</div><div class="w">Open evening<small>Clear &mdash; the <b>Caroline</b> and <b>Smart City</b> drafts are one click from sent</small></div></div>
      </div>
    '''
s = s[:i] + NEW_SCHED + s[j:]

# A6 chart: bars splice + xaxis + weeknote
a = s.index('<span>8h sustainable load</span></div>\n')
a = s.index('\n', a + 10) + 1
b = s.index('        </div>\n        <div class="xaxis"')
assert a < b and (b - a) < 2200
NEW_BARS = '''          <div class="bar"><div class="tot" style="bottom:calc(58.93% + 6px)">8.25</div>
            <div class="seg m" style="height:23.21%"></div><div class="seg f" style="height:35.71%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(75% + 6px)">10.5</div>
            <div class="seg m" style="height:46.43%"></div><div class="seg f" style="height:28.57%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(67.86% + 6px)">9.5</div>
            <div class="seg p" style="height:3.57%"></div><div class="seg m" style="height:28.57%"></div><div class="seg f" style="height:35.71%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(67.86% + 6px)">9.5</div>
            <div class="seg m" style="height:35.71%"></div><div class="seg f" style="height:32.14%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(10.71% + 6px)">1.5</div>
            <div class="seg m" style="height:10.71%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(0% + 6px)">0</div>
            </div>
          <div class="bar"><div class="tot" style="bottom:calc(14.29% + 6px)">2</div>
            <div class="seg p" style="height:14.29%"></div></div>
'''
s = s[:a] + NEW_BARS + s[b:]
rep('<div><b>Sun</b>29</div><div><b>Mon</b>30</div>\n          <div><b>Tue</b>1</div><div><b>Wed</b>2</div><div><b>Thu</b>3</div><div><b>Fri</b>4</div><div><b>Sat</b>5</div>',
    '<div><b>Mon</b>30</div><div><b>Tue</b>1</div>\n          <div><b>Wed</b>2</div><div><b>Thu</b>3</div><div><b>Fri</b>4</div><div><b>Sat</b>5</div><div><b>Sun</b>6</div>', 1)
rep('Sun Nov 29 &ndash; Sat Dec 5', 'Mon Nov 30 &ndash; Sun Dec 6', 1)

# A7 markers: day-close opening + Threshold handoff
rep('Friday closed 2&ndash;1&ndash;2 and <b>Saturday closed 1&ndash;0&ndash;1</b> &mdash; a 7:06 AM failure and a 7:25 PM success, the quietest full day since Thanksgiving. Sunday&rsquo;s mid-day flip is still worth a look in the call logs. Pipeline: ',
    'Saturday closed 1&ndash;0&ndash;1 and <b>Sunday closed 10&ndash;1&ndash;6</b> &mdash; 17 alerts with two mid-day failure clusters; those call logs are worth a look, doubly so with <b>the Vapi migration live since 4:31 AM</b>. Pipeline: ', 1)
rep('but its API calls fail CORS preflight from Chandler&rsquo;s customer-portal domains and <b>he asked Saturday morning for them to be allowed on the API</b> &mdash; the ball is back with Voxtell; countersignature',
    'but its API calls fail CORS preflight from Chandler&rsquo;s customer-portal domains; <b>Jr looped Eelco in Sunday</b> to allow them on the API &mdash; the fix is with engineering; countersignature', 1)

# A8 project brief Vapi line
rep('Monday: <b>Vapi retires the Claude model your assistants run on Nov 30</b> and will auto-migrate them &mdash; the weekend is the last window to check the affected assistants.',
    'Done Monday morning: <b>Vapi retired the Claude model and auto-migrated your affected assistant</b> (4:31 AM notice) &mdash; verify behavior on today&rsquo;s calls.', 1)

# A9 coming-up h4 + paragraph
rep('A clear Sunday, Vapi&rsquo;s retirement Monday, then the Dec 1 peak',
    'A heavy Monday and Tuesday, social evenings midweek, then the week eases', 1)
rep('Today is the last clear day of the long weekend. Tomorrow, Monday Nov 30 &mdash; 5.75h: Sync 8, DW Engineering 10&ndash;2, TTT 2; it is also <b>Vapi&rsquo;s model-retirement day</b>. Tuesday Dec 1 is the <b>peak of the stretch &mdash; 8.5h, just over the line</b> (Heart-Led x GamifyOS moved Saturday to <b>Tuesday Dec 8 at 11</b>, opening the 11 o&rsquo;clock hour): Izzy 10, ATS 10:30, GamifyOS noon and <b>Iris training 1</b> inside DW Client 10&ndash;2, then the <b>Iris onboarding follow-up at 2</b> and the <b>BFS x GamifyOS demo at 3</b>. Wednesday Dec 2 &mdash; 7.5h: Recover 9, Sustainable Ambition 9:30, Board Group 10:30, DW 11&ndash;3, TTT 3. Thursday Dec 3 &mdash; 6.5h: DW 8:30&ndash;12:30, the 2 PM appointment, Reserved 3:30 and <b>Scott Van Camp at 4</b>; Dec 4 brings the <b>Crexendo EVP intro at 11</b> and the <b>Access Systems follow-up at 11:30</b>.',
    'Today runs <b>8.25h</b> &mdash; Sync 8, SpectrumVoIP 9:30, DW Engineering 10&ndash;2, Gusto 1:30, TTT 2, Level app 2:30. Tomorrow, Tuesday Dec 1, is the <b>peak &mdash; 8.5h of work plus the barbershop run</b>: Izzy 10, ATS 10:30, GamifyOS noon and <b>Iris training 1</b> inside DW Client 10&ndash;2, the <b>Iris onboarding follow-up at 2</b>, the <b>BFS x GamifyOS demo at 3</b>, then the haircut 5:30&ndash;7:30. Wednesday Dec 2 &mdash; 9.5h, with <b>Asymmetric Austin 5:30&ndash;7:30 PM</b> on top of Recover 9, Sustainable Ambition 9:30, Board Group 10:30, DW 11&ndash;3, TTT 3. Thursday Dec 3 &mdash; 9.5h: DW 8:30&ndash;12:30, the 2 PM appointment, Reserved 3:30, <b>Scott Van Camp at 4</b>, and the <b>AI Community Holiday Soir&eacute;e 6&ndash;9 PM</b>. Friday eases &mdash; the <b>Crexendo EVP intro at 11</b> and the <b>Access Systems follow-up at 11:30</b>; Saturday is clear, and <b>Pilates and the red-light bed are back Sunday morning</b>.', 1)

# ---------- SECTION B: age bumps ----------
rep('day eighty-four', 'day eighty-five', 3)
rep('day eighty-three', 'day eighty-four', 3)
rep('night seventy-six', 'night seventy-seven', 2)
rep('day seventy-five', 'day seventy-six', 1)
rep('seventy-eight days past', 'seventy-nine days past', 4)
rep('sixty-eight days past', 'sixty-nine days past', 1)
rep('forty-ninth day double-approved', 'fiftieth day double-approved', 1)
rep('day forty-nine', 'day fifty', 2)   # Iris x2
rep('Forty-six days past', 'Forty-seven days past', 2)
rep('forty-six days past', 'forty-seven days past', 2)
rep('(forty-six days)', '(forty-seven days)', 2)
rep('Day forty-one', 'Day forty-two', 3)
rep('day forty-one', 'day forty-two', 1)
rep('104 days old', '105 days old', 1)
rep('Ages as of Nov 29', 'Ages as of Nov 30', 1)
rep('thirty-one days past due', 'thirty-two days past due', 2)
rep('the re-send is on its ninth day', 'the re-send is on its tenth day', 1)

# ---------- SECTION C: sanity asserts ----------
assert s.count('__CC_STATE__') == 1 and s.count('__CC_TEMPLATE__') == 1
assert s.count('data-react-task="') == 59
assert s.count('class="bar"') == 7
assert s.count('2026-11-30T06:11:00-06:00') == 2
assert s.count('window open') == 2
assert s.count('Good morning, Bodhi.') == 1
assert s.count('Good evening, Bodhi.') == 0
assert s.count('No reactions saved.') == 1
assert s.count('hit day thirty') == 1
assert s.count('thirty-three days now') == 1
assert s.count('day forty-six of billed Logs') == 1
assert s.count('ninth day') == 0
assert s.count('eighth day') == 0
assert s.count('thirty-one days past due') == 0
assert s.count('Sunday, November 29') == 0
assert s.count('Monday, November 30') == 1
assert s.count('class="slot free"') == 4   # 2 in sched + 2 in JS
assert s.count('tenth day') == 3           # masthead / flag / markers
assert s.count('thirty-two days past due') == 3
for bad in ['ebccf397','atscall','3,082','Jose Luiz','5WY67Sa2','PasswordReset','billcenter.net',
            'hw7Mh6cK','pY3DM73R','bT5uDhjRSBk3','mm7me9zr','fK9Bn7og','quoter.com','smartkonnect.app',
            'jY9Li67u','vercel-dns','vee.js','claude-sonnet','claude-haiku','spa-jzeq-dqt','3786223867732',
            '120836304','televolve','209.189.202.13','199.191.62.116','humenetwork.com','275255105845747','bE3ze98A']:
    assert bad not in s, bad

open(P, 'w').write(s)
print("monday turn ok", len(s))
