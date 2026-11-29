#!/usr/bin/env python3
# Sunday Nov 30 weekend day-turn: close Saturday 1-0-1, open clear Sunday 0-0-0,
# chart roll Sun 29 - Sat Dec 5, coming-up refresh, ages +1.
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
rep('2026-11-28T21:07:00-06:00', '2026-11-29T07:07:00-06:00', 2)
rep('Brief compiled</b> Fri 6:11 AM &middot; data checked Sat 9:07 PM CT',
    'Brief compiled</b> Fri 6:11 AM &middot; data checked Sun 7:07 AM CT', 1)
rep('Saturday, November 28', 'Sunday, November 29', 1)
rep('Good evening, Bodhi.', 'Good morning, Bodhi.', 1)

# A2 masthead splice
i = s.index('The holiday quiet did not hold:')
j = s.index('No reactions saved.</p>')
assert i < j and (j - i) < 1300
NEWMAST = ('Saturday closed <b>1&ndash;0&ndash;1</b> &mdash; a 7:06 AM failure, a 7:25 PM success, nothing else. '
 'Today is <b>completely clear</b>, the last open day before the week lands: <b>Vapi retires the model your '
 'assistants run on tomorrow</b> and will auto-migrate them, and Tuesday is the 8.5h peak. <b>Chandler&rsquo;s '
 'CORS ask from Saturday is still open</b> &mdash; the Tess button loads but its API calls are blocked, ball '
 'with you and Jr. The <b>Caroline and Smart City replies are still in Drafts</b>, the <b>Exit Code ACH is on '
 'its ninth day</b>, and the <b>$5,000 invoice is thirty-one days past due</b>. ')
s = s[:i] + NEWMAST + s[j:]

# A3 ledger tail
rep('Saturday opened with a <b>failure at 7:06 AM</b>, and a <b>success at 7:25 PM</b> put the evening on the board &mdash; <b>1&ndash;0&ndash;1 by 9:07, window open</b>.',
    'Saturday closed <b>1&ndash;0&ndash;1</b> &mdash; a failure at 7:06 AM, a success at 7:25 PM &mdash; verified Sunday morning with trash included. The overnight into Sunday was clean &mdash; <b>0&ndash;0&ndash;0 by 7:07, window open</b>.', 1)

# A4 Today flag
rep('Three task blocks, the Threshold CORS ask, and the Smart Oracle deadline',
    'A clear Sunday &mdash; the last open day before Vapi&rsquo;s Monday retirement', 1)
rep('Three blocks you set from your personal account run <b>11 to 1:50</b>: the GamifyOS website build, the patient intake form for next week&rsquo;s appointment, and the health-insurance decision (keep the plan, switch, or set up time with Andy). <b>Chandler&rsquo;s overnight reply moves Threshold back to you and Jr</b>: the Tess button loads, but its API calls fail CORS preflight from his customer-portal domains &mdash; he asked for them to be allowed on the API, error responses included. The <b>Smart Oracle update is due today</b>, the <b>Caroline and Smart City replies are still in Drafts</b>, and still open: the <b>Exit Code re-send (eighth day)</b>, the <b>Iris audit</b> you promised Laura ahead of the Dec 1 sessions, and <b>Vapi&rsquo;s Monday model retirement</b> &mdash; this weekend is the last check on the affected assistants.',
    'Nothing is on the calendar today, and it is the last open day before the week lands. <b>Vapi retires the model your assistants run on tomorrow</b> and will auto-migrate them &mdash; today is the last full day to check the affected assistants. <b>Chandler&rsquo;s CORS ask from Saturday is still open</b>: the Tess button loads, but its API calls fail preflight from his customer-portal domains, and the ball is with you and Jr. The <b>Caroline and Smart City replies are still in Drafts</b>, the <b>Smart Oracle update window was this weekend</b>, and still open: the <b>Exit Code re-send (ninth day)</b> and the <b>Iris audit</b> you promised Laura ahead of Tuesday&rsquo;s sessions.', 1)

# A5 todaynote + todaysched splice
rep('Saturday &mdash; three task blocks &mdash; 2.8h', 'Sunday &mdash; nothing scheduled &mdash; 0h', 1)
i = s.index('<div class="card sched" id="todaysched">')
j = s.index('</section>', i)
NEW_SCHED = '''<div class="card sched" id="todaysched">
        <div class="slot free"><div class="t">7:00&ndash;12:00</div><div class="w">Open morning<small>Clear &mdash; last full day for the <b>Vapi assistant check</b> before tomorrow&rsquo;s retirement</small></div></div>
        <div class="slot free"><div class="t">12:00&ndash;4:00</div><div class="w">Open afternoon<small>Clear &mdash; the <b>Caroline</b> and <b>Smart City</b> drafts are one click from sent</small></div></div>
        <div class="slot free"><div class="t">4:00&ndash;8:00</div><div class="w">Open evening<small>Clear &mdash; the mid-day flip in the call logs is still worth a look</small></div></div>
      </div>
    '''
s = s[:i] + NEW_SCHED + s[j:]

# A6 chart: bars splice + xaxis + weeknote
a = s.index('<span>8h sustainable load</span></div>\n')
a = s.index('\n', a + 10) + 1
b = s.index('        </div>\n        <div class="xaxis"')
assert a < b and (b - a) < 2200
NEW_BARS = '''          <div class="bar"><div class="tot" style="bottom:calc(0% + 6px)">0</div>
            </div>
          <div class="bar"><div class="tot" style="bottom:calc(41.07% + 6px)">5.75</div>
            <div class="seg m" style="height:5.36%"></div><div class="seg f" style="height:35.71%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(60.71% + 6px)">8.5</div>
            <div class="seg m" style="height:32.14%"></div><div class="seg f" style="height:28.57%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(53.57% + 6px)">7.5</div>
            <div class="seg p" style="height:3.57%"></div><div class="seg m" style="height:14.29%"></div><div class="seg f" style="height:35.71%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(46.43% + 6px)">6.5</div>
            <div class="seg m" style="height:14.29%"></div><div class="seg f" style="height:32.14%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(10.71% + 6px)">1.5</div>
            <div class="seg m" style="height:10.71%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(0% + 6px)">0</div>
            </div>
'''
s = s[:a] + NEW_BARS + s[b:]
rep('<div><b>Sat</b>28</div><div><b>Sun</b>29</div>\n          <div><b>Mon</b>30</div><div><b>Tue</b>1</div><div><b>Wed</b>2</div><div><b>Thu</b>3</div><div><b>Fri</b>4</div>',
    '<div><b>Sun</b>29</div><div><b>Mon</b>30</div>\n          <div><b>Tue</b>1</div><div><b>Wed</b>2</div><div><b>Thu</b>3</div><div><b>Fri</b>4</div><div><b>Sat</b>5</div>', 1)
rep('Sat Nov 28 &ndash; Fri Dec 4', 'Sun Nov 29 &ndash; Sat Dec 5', 1)

# A7 markers: day-close opening + Exit Code day
rep('Thanksgiving&rsquo;s 0&ndash;0&ndash;0 was the holiday, not a shift: <b>Friday closed 2&ndash;1&ndash;2</b> &mdash; the evening window came back with a needs-attention at 6:27 and failures at 6:42 and 7:08, and a success at 11:14 PM ended the day &mdash; and Saturday opened with a 7:06 AM failure. Sunday&rsquo;s mid-day flip is still worth a look in the call logs.',
    'Friday closed 2&ndash;1&ndash;2 and <b>Saturday closed 1&ndash;0&ndash;1</b> &mdash; a 7:06 AM failure and a 7:25 PM success, the quietest full day since Thanksgiving. Sunday&rsquo;s mid-day flip is still worth a look in the call logs.', 1)

# A9 coming-up h4 + stale opening
rep('Task blocks today, a clear Sunday, then the Dec 1 peak',
    'A clear Sunday, Vapi&rsquo;s retirement Monday, then the Dec 1 peak', 1)
rep('Today and Saturday are completely clear, and the <b>Sunday Pilates and red-light slots came off the calendar</b> &mdash; the whole long weekend is open. Monday Nov 30 &mdash; 5.75h:',
    'Today is the last clear day of the long weekend. Tomorrow, Monday Nov 30 &mdash; 5.75h:', 1)

# ---------- SECTION B: age bumps ----------
rep('day eighty-three', 'day eighty-four', 3)
rep('day eighty-two', 'day eighty-three', 3)
rep('night seventy-five', 'night seventy-six', 2)
rep('day seventy-four', 'day seventy-five', 1)
rep('seventy-seven days past', 'seventy-eight days past', 4)
rep('sixty-seven days past', 'sixty-eight days past', 1)
rep('forty-eighth day double-approved', 'forty-ninth day double-approved', 1)
rep('Iris, day forty-eight', 'Iris, day forty-nine', 1)
rep('day forty-eight', 'day forty-nine', 1)   # Promised Sep 15 context
rep('Forty-five days past', 'Forty-six days past', 2)
rep('forty-five days past', 'forty-six days past', 2)
rep('(forty-five days)', '(forty-six days)', 2)
# bare 'Day forty'/'day forty' with hyphen guard (excludes day forty-nine / forty-six of billed Logs)
assert len(re.findall(r'Day forty(?!-)', s)) == 2
s = re.sub(r'Day forty(?!-)', 'Day forty-one', s)
assert len(re.findall(r'day forty(?!-)', s)) == 1
s = re.sub(r'day forty(?!-)', 'day forty-one', s)
rep('103 days old', '104 days old', 1)
rep('Ages as of Nov 28', 'Ages as of Nov 29', 1)
rep('thirty days past due', 'thirty-one days past due', 2)
rep('the re-send is on its eighth day', 'the re-send is on its ninth day', 1)

# ---------- SECTION C: sanity asserts ----------
assert s.count('__CC_STATE__') == 1 and s.count('__CC_TEMPLATE__') == 1
assert s.count('data-react-task="') == 59
assert s.count('class="bar"') == 7
assert s.count('2026-11-29T07:07:00-06:00') == 2
assert s.count('window open') == 2
assert s.count('Good morning, Bodhi.') == 1
assert s.count('Good evening, Bodhi.') == 0
assert s.count('No reactions saved.') == 1
assert s.count('hit day thirty') == 1
assert s.count('thirty-three days now') == 1
assert s.count('day forty-six of billed Logs') == 1
assert s.count('eighth day') == 0
assert s.count('thirty days past due') == 0
assert s.count('Sunday, November 29') == 1
assert s.count('class="slot free"') == 5   # 3 in sched + 2 in JS
for bad in ['ebccf397','atscall','3,082','Jose Luiz','5WY67Sa2','PasswordReset','billcenter.net',
            'hw7Mh6cK','pY3DM73R','bT5uDhjRSBk3','mm7me9zr','fK9Bn7og','quoter.com','smartkonnect.app',
            'jY9Li67u','vercel-dns','vee.js','claude-sonnet','claude-haiku','spa-jzeq-dqt','3786223867732',
            '120836304','televolve','209.189.202.13','199.191.62.116','humenetwork.com','275255105845747','bE3ze98A']:
    assert bad not in s, bad

open(P, 'w').write(s)
print("sunday turn ok", len(s))
