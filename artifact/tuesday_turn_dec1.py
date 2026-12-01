#!/usr/bin/env python3
# Tuesday Dec 1 day-turn: close Monday 3-1-1, open Tuesday (12h peak), roll chart Tue Dec 1 - Mon Dec 7, ages +1.
import sys

P = 'page-template.html'
s = open(P).read()

def rep(old, new, n):
    c = s.count(old)
    assert c == n, f"rep count {c} != {n} for: {old[:70]!r}"
    return s.replace(old, new)

# ---------- A1: stamps, brief line, eyebrow, greeting ----------
s = rep('2026-11-30T21:07:00-06:00', '2026-12-01T06:11:00-06:00', 2)
s = rep('Brief compiled</b> Mon 6:11 AM &middot; data checked Mon 9:07 PM CT',
        'Brief compiled</b> Tue 6:11 AM &middot; data checked Tue 6:11 AM CT', 1)
s = rep('Monday, November 30', 'Tuesday, December 1', 1)
s = rep('Good evening, Bodhi.', 'Good morning, Bodhi.', 1)

# ---------- A2: masthead index-splice ----------
m_start = 'Sunday closed <b>10&ndash;1&ndash;6</b> &mdash; 17 alerts, tying the ledger'
m_end = 'No reactions saved.</p>'
assert s.count(m_start) == 1 and s.count(m_end) == 1
a = s.index(m_start); b = s.index(m_end) + len(m_end)
masthead_new = ('Monday closed <b>3&ndash;1&ndash;1</b>, the first full day on the successor model &mdash; quiet until a 4:27 PM needs-attention, then an evening run of calls. '
 'Today is the <b>peak of the week, now 12h</b>: the <b>Gusto decision and the Level app call both moved in from yesterday</b>, stacking <b>eight calls between 10 and 5</b> &mdash; Izzy, ATS, GamifyOS, <b>Iris training at 1</b>, the follow-up at 2, Level at 2:30, the BFS demo at 3, Gusto at 4 &mdash; before the barbershop run 5:30&ndash;7:30. '
 'For the Iris sessions, <b>the Lakeland review is delivered</b>: Laura thanked you Monday afternoon and forwarded it to Erik, who is in touch with Randell. '
 'On Threshold, Chandler&rsquo;s <b>Tess admin login is still blocked on the broken password reset</b> &mdash; that fix is with Voxtell. '
 'The <b>Caroline and Smart City replies are still in Drafts</b>, and the <b>Exit Code ACH is on its eleventh day</b>. No reactions saved.</p>')
s = s[:a] + masthead_new + s[b:]

# ---------- A3: ledger tail ----------
s = rep('The overnight into Monday was clean, and the day stayed silent until a <b>needs-attention at 4:27 PM</b>; the evening window followed with <b>failures at 6:00 and 6:04 PM</b>, then a <b>success at 6:46</b> and a late <b>failure at 8:59</b> &mdash; <b>3&ndash;1&ndash;1 by 9:07, window open</b>.',
        'Monday closed <b>3&ndash;1&ndash;1</b> &mdash; the first full day on the successor model: silent until a <b>needs-attention at 4:27 PM</b>, then the evening window &mdash; <b>failures at 6:00 and 6:04</b>, a <b>success at 6:46</b>, a late <b>failure at 8:59</b> &mdash; verified Tuesday morning with trash included. The overnight into Tuesday was clean &mdash; <b>0&ndash;0&ndash;0 by 6:11, window open</b>.', 1)

# ---------- A4: flag h3 + p ----------
s = rep('Vapi&rsquo;s migration ran overnight &mdash; and three new blocks make Monday an 8.25h day',
        'The week&rsquo;s peak day &mdash; 12h &mdash; and the Lakeland review landed ahead of the Iris sessions', 1)
f_start = '<p><b>Vapi&rsquo;s 4:31 AM notice confirms the migration</b>'
f_end = 'ahead of tomorrow&rsquo;s sessions.</p>'
assert s.count(f_start) == 1 and s.count(f_end) == 1
a = s.index(f_start); b = s.index(f_end) + len(f_end)
flag_new = ('<p>The <b>Gusto decision (4 PM) and the Level app release call (2:30)</b> moved from Monday onto today, lifting it to <b>12h</b>: Izzy 10, ATS 10:30, GamifyOS noon and <b>Iris training at 1</b> inside DW Client 10&ndash;2, then the <b>Iris follow-up at 2</b>, the <b>BFS x GamifyOS demo at 3</b>, and the barbershop run 5:30&ndash;7:30 &mdash; the 11 o&rsquo;clock hour is the only daylight gap. '
 'The <b>Iris audit is in</b>: Laura thanked you for the Lakeland review Monday at 3:25 PM and forwarded it to Erik, who is in communication with Randell &mdash; you walk into the 1 PM training with that done. '
 'On Threshold, Chandler&rsquo;s <b>Tess admin login is still blocked: the password reset sends nothing</b> (his 3:53 PM report) &mdash; the fix is with Voxtell, then branding items. '
 'Still open: the <b>Caroline and Smart City drafts</b> and the <b>Exit Code re-send (eleventh day)</b>.</p>')
s = s[:a] + flag_new + s[b:]

# ---------- A5: todaynote + sched ----------
s = rep('Monday &mdash; six blocks, three new overnight &mdash; 8.25h',
        'Tuesday &mdash; the peak &mdash; eight calls, 12h', 1)
sc_start = '<div class="card sched" id="todaysched">'
assert s.count(sc_start) == 1
a = s.index(sc_start); b = s.index('</section>', a)
sched_new = '''<div class="card sched" id="todaysched">
        <div class="slot"><div class="t">10:00&ndash;2:00</div><div class="w">Deep Work (Client + Admin + Sales)<small>Four calls sit inside it &mdash; effective focus is the 11 o&rsquo;clock hour plus scraps</small></div></div>
        <div class="slot"><div class="t">10:00&ndash;10:30</div><div class="w">Izzy Weekly Check-in<small>Tim&rsquo;s Oracle record &mdash; day forty-three &mdash; is the standing item</small></div></div>
        <div class="slot"><div class="t">10:30&ndash;11:00</div><div class="w">ATS/Voxtell weekly catch-up<small>The five open ATS items</small></div></div>
        <div class="slot free"><div class="t">11:00&ndash;12:00</div><div class="w">Open hour<small>The only daylight gap &mdash; the <b>Caroline</b> and <b>Smart City</b> drafts are one click from sent</small></div></div>
        <div class="slot"><div class="t">12:00&ndash;1:00</div><div class="w">GamifyOS Sync<small>BFS demo prep doubles up here</small></div></div>
        <div class="slot"><div class="t">1:00&ndash;2:00</div><div class="w">Iris Training &mdash; how to sell Iris<small>Laura&rsquo;s team &mdash; your Lakeland review is already in Erik&rsquo;s hands</small></div></div>
        <div class="slot"><div class="t">2:00&ndash;2:30</div><div class="w">Iris onboarding follow-up<small>Back-to-back with training</small></div></div>
        <div class="slot"><div class="t">2:30&ndash;3:00</div><div class="w">Level app &mdash; next version release<small>Moved from Monday</small></div></div>
        <div class="slot"><div class="t">3:00&ndash;4:00</div><div class="w">BFS x GamifyOS: Demo<small>The live demo slot</small></div></div>
        <div class="slot"><div class="t">4:00&ndash;5:00</div><div class="w">Health insurance / Gusto<small>Moved from Monday &mdash; the keep / switch / meet-Andy decision</small></div></div>
        <div class="slot"><div class="t">5:30&ndash;7:30</div><div class="w">Birds Barbershop run<small>Drive out 5:30, shortcut + beard trim with Miriam D. at 6, home by 7:30</small></div></div>
        <div class="slot free"><div class="t">7:30&ndash;</div><div class="w">Evening<small>First clear air of the day</small></div></div>
      </div>
    '''
s = s[:a] + sched_new + s[b:]

# ---------- A6: chart bars, xaxis, weeknote ----------
marker = '<span>8h sustainable load</span></div>\n'
assert s.count(marker) == 1
a = s.index(marker) + len(marker)
b = s.index('        </div>\n        <div class="xaxis"')
bars_new = '''          <div class="bar"><div class="tot" style="bottom:calc(85.71% + 6px)">12</div>
            <div class="seg m" style="height:57.14%"></div><div class="seg f" style="height:28.57%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(67.86% + 6px)">9.5</div>
            <div class="seg p" style="height:3.57%"></div><div class="seg m" style="height:28.57%"></div><div class="seg f" style="height:35.71%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(71.43% + 6px)">10</div>
            <div class="seg m" style="height:39.29%"></div><div class="seg f" style="height:32.14%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(10.71% + 6px)">1.5</div>
            <div class="seg m" style="height:10.71%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(0% + 6px)">0</div>
            </div>
          <div class="bar"><div class="tot" style="bottom:calc(14.29% + 6px)">2</div>
            <div class="seg p" style="height:14.29%"></div></div>
          <div class="bar"><div class="tot" style="bottom:calc(41.07% + 6px)">5.75</div>
            <div class="seg m" style="height:5.36%"></div><div class="seg f" style="height:35.71%"></div></div>
'''
s = s[:a] + bars_new + s[b:]
s = rep('<div><b>Mon</b>30</div><div><b>Tue</b>1</div>\n          <div><b>Wed</b>2</div><div><b>Thu</b>3</div><div><b>Fri</b>4</div><div><b>Sat</b>5</div><div><b>Sun</b>6</div>',
        '<div><b>Tue</b>1</div><div><b>Wed</b>2</div>\n          <div><b>Thu</b>3</div><div><b>Fri</b>4</div><div><b>Sat</b>5</div><div><b>Sun</b>6</div><div><b>Mon</b>7</div>', 1)
s = rep('Mon Nov 30 &ndash; Sun Dec 6', 'Tue Dec 1 &ndash; Mon Dec 7', 1)

# ---------- A7: markers opening + Exit Code ----------
s = rep('Saturday closed 1&ndash;0&ndash;1 and <b>Sunday closed 10&ndash;1&ndash;6</b> &mdash; 17 alerts with two mid-day failure clusters; those call logs are worth a look, doubly so with <b>the Vapi migration live since 4:31 AM</b>. Pipeline:',
        'Sunday closed 10&ndash;1&ndash;6 and <b>Monday closed 3&ndash;1&ndash;1</b> &mdash; the first day on the successor model ran quiet until the evening window (a 4:27 needs-attention, failures at 6:00, 6:04 and 8:59, a 6:46 success); Sunday&rsquo;s two failure clusters still make those call logs worth a look. Pipeline:', 1)
s = rep('the re-send is on its tenth day', 'the re-send is on its eleventh day', 1)

# ---------- A8: project-brief Vapi line ----------
s = rep('Done Monday morning: <b>Vapi retired the Claude model and auto-migrated your affected assistant</b> (4:31 AM notice) &mdash; verify behavior on today&rsquo;s calls.',
        'Vapi retired the Claude model and auto-migrated your affected assistant Monday (4:31 AM notice); <b>Monday&rsquo;s calls closed 3&ndash;1&ndash;1</b> &mdash; an evening cluster worth a skim, nothing systemic.', 1)

# ---------- A9: coming-up h4 + p ----------
s = rep('A heavy Monday and Tuesday, social evenings midweek, then the week eases',
        'The peak lands today &mdash; social evenings midweek, then the week eases', 1)
c_start = 'Today runs <b>8.25h</b> &mdash; Sync 8, SpectrumVoIP 9:30'
c_end = 'the <b>W9 is sent</b>.</p>'
assert s.count(c_start) == 1 and s.count(c_end) == 1
a = s.index(c_start); b = s.index(c_end) + len(c_end)
coming_new = ('Today is the <b>peak &mdash; 12h</b>: eight calls between 10 and 5 (the <b>Gusto decision and Level app call both moved in from Monday</b>), then the barbershop run 5:30&ndash;7:30. '
 'Tomorrow, Wednesday Dec 2 &mdash; 9.5h, with <b>Asymmetric Austin 5:30&ndash;7:30 PM</b> on top of Recover 9, Sustainable Ambition 9:30, Board Group 10:30, DW 11&ndash;3, TTT 3. '
 'Thursday Dec 3 &mdash; now 10h: DW 8:30&ndash;12:30 with a <b>new 11 AM webinar</b> inside it, the 2 PM appointment, Reserved 3:30, <b>Scott Van Camp at 4</b>, and the <b>AI Community Holiday Soir&eacute;e 6&ndash;9 PM</b>. '
 'Friday eases &mdash; the <b>Crexendo EVP intro at 11</b> and the <b>Access Systems follow-up at 11:30</b>; Saturday is clear, <b>Pilates and the red-light bed return Sunday morning</b>, and Monday Dec 7 is a light 5.75h before the <b>Dec 8 stack</b> (Monthly Iris Sync 9, Heart-Led x GamifyOS 11, Parr PT 3:15). '
 'Carried: <b>the Cathy call</b> (forty-eight days), <b>the CCI booking</b>, the drip and performance reports, the ATS five, the Whova trio, the Sahiti intro, and the <b>Rev.io sessions ask</b> &mdash; the <b>second $5,000 SpectrumVoIP invoice is in their approval queue</b>, and the <b>Exit Code re-send is on its eleventh day</b>.</p>')
s = s[:a] + coming_new + s[b:]

# ---------- B: ages +1 (Nov 30 -> Dec 1) ----------
s = rep('day eighty-five', 'day eighty-six', 3)
s = rep('day eighty-four', 'day eighty-five', 3)
s = rep('night seventy-seven', 'night seventy-eight', 2)
s = rep('day seventy-six', 'day seventy-seven', 1)
s = rep('seventy-nine days past', 'eighty days past', 4)
s = rep('sixty-nine days past', 'seventy days past', 1)
s = rep('fiftieth day double-approved', 'fifty-first day double-approved', 1)
s = rep('day fifty', 'day fifty-one', 2)
s = rep('Forty-seven days past', 'Forty-eight days past', 2)
s = rep('forty-seven days past', 'forty-eight days past', 2)
s = rep('(forty-seven days)', '(forty-eight days)', 1)   # second instance was in the respliced coming-up p
s = rep('Day forty-two', 'Day forty-three', 3)
s = rep('day forty-two', 'day forty-three', 1)
s = rep('105 days old', '106 days old', 1)
s = rep('Ages as of Nov 30', 'Ages as of Dec 1', 1)

# ---------- C: global sanity asserts ----------
assert s.count('__CC_STATE__') == 1
assert s.count('__CC_TEMPLATE__') == 1
assert s.count('data-react-task="') == 59, s.count('data-react-task="')
assert s.count('class="bar"') == 7
assert s.count('class="slot free"') == 4, s.count('class="slot free"')
assert s.count('2026-12-01T06:11:00-06:00') == 2
assert s.count('2026-11-30T21:07:00-06:00') == 0
assert s.count('window open') == 2
assert s.count('Good morning, Bodhi.') == 1
assert s.count('No reactions saved.') == 1
assert s.count('hit day thirty') == 1
assert s.count('thirty-three days now') == 1
assert s.count('day forty-six of billed Logs') == 1
assert s.count('tenth day') == 0
assert 'tomorrow&rsquo;s sessions' not in s
assert s.count('eleventh day') == 4  # masthead, flag, markers, coming-up
for bad in ['ebccf397','atscall','3,082','Jose Luiz','5WY67Sa2','PasswordReset','billcenter.net',
            'hw7Mh6cK','pY3DM73R','bT5uDhjRSBk3','mm7me9zr','fK9Bn7og','quoter.com','smartkonnect.app',
            'jY9Li67u','vercel-dns','vee.js','claude-sonnet','claude-haiku','spa-jzeq-dqt',
            '3786223867732','120836304','televolve','209.189.202.13','199.191.62.116',
            'humenetwork.com','275255105845747','bE3ze98A']:
    assert bad not in s, f"bad string present: {bad}"

open(P, 'w').write(s)
print("Tuesday day-turn applied OK; template chars:", len(s))
