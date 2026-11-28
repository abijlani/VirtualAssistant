#!/usr/bin/env python3
# Saturday Nov 28 weekend day-turn (light-tick pattern, sunday_turn_nov22 precedent):
# close Friday 2-1-2, open Saturday 1-0-0, Threshold CORS update, task-block schedule,
# chart roll Sat 28 - Fri Dec 4, ages +1.
import re, sys

P = 'page-template.html'
s = open(P).read()

def rep(old, new, n):
    global s
    c = s.count(old)
    assert c == n, f"count {c} != {n} for {old[:70]!r}"
    s = s.replace(old, new)

# ---------- SECTION A: content splices ----------

# A1 stamps / brief / eyebrow / greeting
rep('2026-11-27T21:07:00-06:00', '2026-11-28T07:07:00-06:00', 2)
rep('Brief compiled</b> Fri 6:11 AM &middot; data checked Fri 9:07 PM CT',
    'Brief compiled</b> Fri 6:11 AM &middot; data checked Sat 7:07 AM CT', 1)
rep('Friday, November 27', 'Saturday, November 28', 1)
rep('Good evening, Bodhi.', 'Good morning, Bodhi.', 1)

# A2 masthead splice
i = s.index('The quiet day finally came:')
j = s.index('No reactions saved.</p>')
assert i < j and (j - i) < 1200
NEWMAST = ('The holiday quiet did not hold: <b>Friday closed 2&ndash;1&ndash;2</b> &mdash; a needs-attention and two '
 'failures in the evening, a late success at 11:14 PM &mdash; and Saturday opened with a <b>failure at 7:06 AM</b>. '
 'Today has <b>three task blocks at 11&ndash;1:50</b>: the GamifyOS website build, the patient intake form, and the '
 'health-insurance decision. <b>Chandler replied overnight</b> &mdash; the Tess button now loads but its API calls '
 'are blocked by CORS, and the ball is back with you and Jr. The <b>Smart Oracle update is due today</b>, both '
 'replies are <b>still in Drafts</b>, the <b>Exit Code ACH is on its eighth day</b>, the <b>$5,000 invoice crossed '
 'thirty days past due</b>, and <b>Vapi&rsquo;s model retirement is Monday</b>. ')
s = s[:i] + NEWMAST + s[j:]

# A3 ledger tail
rep('The evening answered Thursday&rsquo;s question: a <b>needs-attention at 6:27 PM</b> and <b>failures at 6:42 and 7:08 PM</b> put events back in the window &mdash; <b>2&ndash;1&ndash;1 by 9:07, window open</b>.',
    'The evening answered Thursday&rsquo;s question &mdash; a needs-attention at 6:27 PM, failures at 6:42 and 7:08 PM &mdash; and a late <b>success at 11:14 PM</b> ended it: <b>Friday closes 2&ndash;1&ndash;2</b>, verified Saturday morning with trash included. Saturday opened with a <b>failure at 7:06 AM</b> &mdash; <b>1&ndash;0&ndash;0 by 7:07, window open</b>.', 1)

# A4 Today flag
rep('A clear day &mdash; two drafts to send and one weekend app deadline',
    'Three task blocks, the Threshold CORS ask, and the Smart Oracle deadline', 1)
rep('Nothing is on the calendar today. The <b>Caroline workshop reply</b> (drafted Wednesday 9:01 AM, cc Ellie) and the <b>Smart City reply to Emilio</b> are both still sitting in Drafts &mdash; each is one click from sent. New and small: <b>Dan Lievens wrote Wednesday afternoon that the old Smart Oracle version stops working this weekend</b> &mdash; update the app from the App Store before Saturday. Still open: the <b>Exit Code re-send (seventh day)</b>, the <b>Iris audit</b> you promised Laura ahead of the Dec 1 sessions, and <b>Vapi&rsquo;s Monday model retirement</b> &mdash; the weekend is the last window to check the affected assistants.',
    'Three blocks you set from your personal account run <b>11 to 1:50</b>: the GamifyOS website build, the patient intake form for next week&rsquo;s appointment, and the health-insurance decision (keep the plan, switch, or set up time with Andy). <b>Chandler&rsquo;s overnight reply moves Threshold back to you and Jr</b>: the Tess button loads, but its API calls fail CORS preflight from his customer-portal domains &mdash; he asked for them to be allowed on the API, error responses included. The <b>Smart Oracle update is due today</b>, the <b>Caroline and Smart City replies are still in Drafts</b>, and still open: the <b>Exit Code re-send (eighth day)</b>, the <b>Iris audit</b> you promised Laura ahead of the Dec 1 sessions, and <b>Vapi&rsquo;s Monday model retirement</b> &mdash; this weekend is the last check on the affected assistants.', 1)

# A5 todaynote + todaysched splice
rep('Friday &mdash; nothing scheduled &mdash; 0h', 'Saturday &mdash; three task blocks &mdash; 2.8h', 1)
i = s.index('<div class="card sched" id="todaysched">')
j = s.index('</section>', i)
NEW_SCHED = '''<div class="card sched" id="todaysched">
        <div class="slot free"><div class="t">7:00&ndash;11:00</div><div class="w">Open morning<small>Clear &mdash; the <b>Smart Oracle update</b> and the <b>Threshold CORS ask</b> are the loose ends</small></div></div>
        <div class="slot"><div class="t">11:00&ndash;1:00</div><div class="w">Build the GamifyOS website</div></div>
        <div class="slot"><div class="t">1:00&ndash;1:20</div><div class="w">Patient intake form for next week&rsquo;s appointment</div></div>
        <div class="slot"><div class="t">1:20&ndash;1:50</div><div class="w">Health-insurance decision &mdash; keep, switch, or meet with Andy</div></div>
        <div class="slot free"><div class="t">1:50&ndash;8:00</div><div class="w">Open afternoon &amp; evening<small>Clear &mdash; a good slot for the <b>Vapi assistant check</b> before Monday&rsquo;s retirement</small></div></div>
      </div>
    '''
s = s[:i] + NEW_SCHED + s[j:]

# A6 chart: bars splice + xaxis + weeknote
a = s.index('<span>8h sustainable load</span></div>\n')
a = s.index('\n', a + 10) + 1          # start of first bar line
b = s.index('        </div>\n        <div class="xaxis"')
assert a < b and (b - a) < 2200
NEW_BARS = '''          <div class="bar"><div class="tot" style="bottom:calc(20.24% + 6px)">2.83</div>
            <div class="seg m" style="height:20.24%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(0% + 6px)">0</div>
            </div>
          <div class="bar"><div class="tot" style="bottom:calc(41.07% + 6px)">5.75</div>
            <div class="seg m" style="height:5.36%"></div><div class="seg f" style="height:35.71%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(67.86% + 6px)">9.5</div>
            <div class="seg m" style="height:39.29%"></div><div class="seg f" style="height:28.57%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(53.57% + 6px)">7.5</div>
            <div class="seg p" style="height:3.57%"></div><div class="seg m" style="height:14.29%"></div><div class="seg f" style="height:35.71%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(46.43% + 6px)">6.5</div>
            <div class="seg m" style="height:14.29%"></div><div class="seg f" style="height:32.14%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(10.71% + 6px)">1.5</div>
            <div class="seg m" style="height:10.71%"></div></div>
'''
s = s[:a] + NEW_BARS + s[b:]
rep('<div><b>Fri</b>27</div><div><b>Sat</b>28</div>\n          <div><b>Sun</b>29</div><div><b>Mon</b>30</div><div><b>Tue</b>1</div><div><b>Wed</b>2</div><div><b>Thu</b>3</div>',
    '<div><b>Sat</b>28</div><div><b>Sun</b>29</div>\n          <div><b>Mon</b>30</div><div><b>Tue</b>1</div><div><b>Wed</b>2</div><div><b>Thu</b>3</div><div><b>Fri</b>4</div>', 1)
rep('Fri Nov 27 &ndash; Thu Dec 3', 'Sat Nov 28 &ndash; Fri Dec 4', 1)

# A7 markers: day-close opening + Threshold + Exit Code day
rep('Thanksgiving closed <b>0&ndash;0&ndash;0</b> &mdash; the first zero-event day on the ledger, ending sixteen straight evenings with events (Wednesday before it had closed 5&ndash;0&ndash;2, five failures between 6:28 and 8:12 PM). Whether the quiet was the holiday or a real shift shows up tonight; Sunday&rsquo;s mid-day flip is still worth a look in the call logs.',
    'Thanksgiving&rsquo;s 0&ndash;0&ndash;0 was the holiday, not a shift: <b>Friday closed 2&ndash;1&ndash;2</b> &mdash; the evening window came back with a needs-attention at 6:27 and failures at 6:42 and 7:08, and a success at 11:14 PM ended the day &mdash; and Saturday opened with a 7:06 AM failure. Sunday&rsquo;s mid-day flip is still worth a look in the call logs.', 1)
rep('<b>Threshold &mdash; Chandler&rsquo;s snag is answered</b>: the PHP and Dial Translation are in, the config button was not appearing on his test setup, and <b>Jr sent a config guide Wednesday morning</b> after your reply &mdash; the ball is back with Threshold; countersignature still the last step, Inteliquent confirmed;',
    '<b>Threshold &mdash; the configs are in and the Tess button loads</b>, but its API calls fail CORS preflight from Chandler&rsquo;s customer-portal domains and <b>he asked Saturday morning for them to be allowed on the API</b> &mdash; the ball is back with Voxtell; countersignature still the last step, Inteliquent confirmed;', 1)
rep('the re-send is on its seventh day', 'the re-send is on its eighth day', 1)

# A9 coming-up h4
rep('A clear long weekend, then the Dec 1 peak', 'Task blocks today, a clear Sunday, then the Dec 1 peak', 1)

# ---------- SECTION B: age bumps ----------
rep('day eighty-two', 'day eighty-three', 3)
rep('day eighty-one', 'day eighty-two', 3)
rep('night seventy-four', 'night seventy-five', 2)
rep('day seventy-three', 'day seventy-four', 1)
rep('seventy-six days past', 'seventy-seven days past', 4)
rep('sixty-six days past', 'sixty-seven days past', 1)
rep('forty-seventh day double-approved', 'forty-eighth day double-approved', 1)
rep('Iris, day forty-seven', 'Iris, day forty-eight', 1)
rep('day forty-seven', 'day forty-eight', 1)   # Promised Sep 15 context
rep('Forty-four days past', 'Forty-five days past', 2)
rep('forty-four days past', 'forty-five days past', 2)
rep('(forty-four days)', '(forty-five days)', 2)
rep('Day thirty-nine', 'Day forty', 2)
rep('day thirty-nine', 'day forty', 1)
rep('102 days old', '103 days old', 1)
rep('Ages as of Nov 27', 'Ages as of Nov 28', 1)
rep('twenty-nine days past due', 'thirty days past due', 2)

# ---------- SECTION C: sanity asserts ----------
assert s.count('__CC_STATE__') == 1 and s.count('__CC_TEMPLATE__') == 1
assert s.count('data-react-task="') == 59
assert s.count('class="bar"') == 7
assert s.count('2026-11-28T07:07:00-06:00') == 2
assert s.count('window open') == 2
assert s.count('Good morning, Bodhi.') == 1
assert s.count('Good evening, Bodhi.') == 0
assert s.count('No reactions saved.') == 1
assert s.count('hit day thirty') == 1
assert s.count('thirty-three days now') == 1
assert s.count('day forty-six of billed Logs') == 1
assert s.count('seventh day') == 0
assert s.count('twenty-nine days past due') == 0
assert s.count('Saturday, November 28') == 1
assert s.count('class="slot free"') == 4   # 2 in sched + 2 in JS
for bad in ['ebccf397','atscall','3,082','Jose Luiz','5WY67Sa2','PasswordReset','billcenter.net',
            'hw7Mh6cK','pY3DM73R','bT5uDhjRSBk3','mm7me9zr','fK9Bn7og','quoter.com','smartkonnect.app',
            'jY9Li67u','vercel-dns','vee.js','claude-sonnet','claude-haiku','spa-jzeq-dqt','3786223867732',
            '120836304','televolve','209.189.202.13','199.191.62.116','humenetwork.com','275255105845747','bE3ze98A']:
    assert bad not in s, bad

open(P, 'w').write(s)
print("saturday turn ok", len(s))
