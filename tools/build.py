"""Generates the static HTML pages for Sayyed Law Chamber (run once; output is committed)."""
import pathlib, sys

ROOT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent

PHONE_DISPLAY = "+91 80771 79927"
PHONE_TEL = "+918077179927"
EMAIL = "legalsayyed@gmail.com"
RES_ADDR = "536/2/619, Madehganj, Khadra, Lucknow, Uttar Pradesh – 226020"
CHAMBER_ADDR = "Shop No. 4, Opposite Shia P.G. College, Lucknow"
MAPS = "https://www.google.com/maps/search/?api=1&query=Shia+P.G.+College+Lucknow"

ICON = {
    "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
    "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4"><rect x="3" y="5" width="18" height="14" rx="1"/><path d="m3 7 9 6 9-6"/></svg>',
    "home": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/></svg>',
}


def head(title, desc, p):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta name="theme-color" content="#0d1726">
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' fill='%230d1726'/%3E%3Crect x='6' y='6' width='52' height='52' fill='none' stroke='%23b8945a' stroke-width='2'/%3E%3Ctext x='32' y='43' font-family='Georgia,serif' font-size='30' fill='%23b8945a' text-anchor='middle'%3ESL%3C/text%3E%3C/svg%3E">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Mulish:wght@400;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{p}assets/css/style.css">
</head>
<body>
"""


def header(p, active):
    home = f"{p}index.html" if p else ""
    def cls(name):
        return ' class="is-active"' if name == active else ""
    return f"""
<div class="topbar">
  <div class="container">
    <div class="topbar__group">
      <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>
      <a href="mailto:{EMAIL}">{EMAIL}</a>
    </div>
    <div class="topbar__group topbar__group--secondary">
      <span>Allahabad High Court &middot; Lucknow Bench</span>
    </div>
  </div>
</div>

<header class="header">
  <div class="container">
    <a class="brand" href="{p}index.html" aria-label="Sayyed Law Chamber — home">
      <span class="brand__mark">S</span>
      <span>
        <span class="brand__name">Sayyed Law Chamber</span>
        <span class="brand__tag">Advocates &amp; Legal Consultants</span>
      </span>
    </a>
    <button class="nav-toggle" aria-label="Open menu" aria-expanded="false" aria-controls="site-nav">
      <span></span><span></span><span></span>
    </button>
    <nav class="nav" id="site-nav">
      <a href="{home}#about"{cls('about')}>About</a>
      <a href="{home}#practice"{cls('practice')}>Practice Areas</a>
      <a href="{home}#team"{cls('team')}>Our Advocates</a>
      <a href="{p}blog/index.html"{cls('blog')}>Insights</a>
      <a class="btn btn--gold" href="{home}#contact">Consultation</a>
    </nav>
  </div>
</header>
"""


def footer(p):
    home = f"{p}index.html" if p else ""
    return f"""
<footer class="footer">
  <div class="container">
    <div class="footer__top">
      <div>
        <a class="brand" href="{p}index.html">
          <span class="brand__mark">S</span>
          <span>
            <span class="brand__name">Sayyed Law Chamber</span>
            <span class="brand__tag">Advocates &amp; Legal Consultants</span>
          </span>
        </a>
        <p class="footer__disclaimer">This website provides general information about the chamber and its advocates in accordance with Rule 36 of the Bar Council of India Rules. It does not constitute legal advice or solicitation, and no advocate–client relationship is created by visiting it.</p>
      </div>
      <div>
        <h4>Chamber</h4>
        <ul>
          <li><a href="{home}#about">About the Chamber</a></li>
          <li><a href="{home}#profile">Principal Advocate</a></li>
          <li><a href="{home}#team">Our Advocates</a></li>
          <li><a href="{p}blog/index.html">Legal Insights</a></li>
        </ul>
      </div>
      <div>
        <h4>Practice</h4>
        <ul>
          <li><a href="{home}#practice">Criminal &amp; Banking Law</a></li>
          <li><a href="{home}#practice">Writs &amp; Constitutional Law</a></li>
          <li><a href="{home}#practice">Family &amp; Matrimonial</a></li>
          <li><a href="{home}#practice">RERA, NGT &amp; Service</a></li>
        </ul>
      </div>
      <div>
        <h4>Contact</h4>
        <ul>
          <li>{CHAMBER_ADDR}</li>
          <li><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        </ul>
      </div>
    </div>
    <div class="footer__bottom">
      <span>&copy; <span data-year>2026</span> Sayyed Law Chamber, Lucknow. All rights reserved.</span>
      <span>Enrolled with the Bar Council of Uttar Pradesh</span>
    </div>
  </div>
</footer>

<div class="disclaimer" id="disclaimer" role="dialog" aria-modal="true" aria-labelledby="disclaimer-title">
  <div class="disclaimer__box">
    <span class="eyebrow">Disclaimer</span>
    <h2 id="disclaimer-title">Before you proceed</h2>
    <p>The Bar Council of India does not permit advocates to advertise or solicit work. By clicking &ldquo;I Agree&rdquo;, you acknowledge that:</p>
    <ul>
      <li>you are seeking information about Sayyed Law Chamber of your own accord, and there has been no advertisement, solicitation, invitation or inducement of any sort from the chamber or its members;</li>
      <li>the information on this website is for general informational purposes only and is not legal advice;</li>
      <li>no advocate–client relationship is created by accessing this website or by sending us any communication through it;</li>
      <li>the chamber is not liable for any consequence of any action taken by relying on material provided on this website.</li>
    </ul>
    <div class="disclaimer__actions">
      <button class="btn btn--gold" data-agree>I Agree</button>
      <a class="btn btn--outline" href="https://www.google.com">Leave Site</a>
    </div>
  </div>
</div>

<script src="{p}assets/js/main.js"></script>
</body>
</html>
"""


def portrait(slug, initials, name, p, extra=""):
    return (f'<figure class="portrait{extra}" data-initials="{initials}">'
            f'<img src="{p}assets/img/team/{slug}.jpg" alt="{name}" onerror="this.remove()">'
            f'</figure>')


# ---------------------------------------------------------------------------
# Data
# ---------------------------------------------------------------------------

PRACTICE = [
    ("Criminal Law", "Bail, anticipatory bail, quashing petitions, trials and criminal appeals before the High Court and subordinate courts."),
    ("Banking Law", "Loan recovery, SARFAESI proceedings, disputes with banks and financial institutions, and account-related grievances."),
    ("Writ Petitions", "Petitions under Article 226 against arbitrary State action, enforcement of fundamental and statutory rights."),
    ("Appeals &amp; Revisions", "First and second appeals, revisions and review applications in civil and criminal matters."),
    ("Constitutional Law", "Challenges to the validity of laws, executive orders and administrative decisions on constitutional grounds."),
    ("Public Interest Litigation", "PILs on matters of public concern, governance and the rights of those unable to approach the court themselves."),
    ("Cyber Law", "Online fraud, identity theft, defamation, data misuse and offences under the Information Technology Act, 2000."),
    ("Matrimonial &amp; Family", "Divorce, maintenance, custody, domestic violence and mediation in matrimonial disputes."),
    ("Civil &amp; Property Law", "Title, partition, possession and tenancy disputes, injunctions, recovery and specific performance suits."),
    ("RERA Matters", "Complaints before U.P. RERA for delayed possession, refund with interest and other allottee grievances."),
    ("Service Matters", "Appointments, promotions, seniority, disciplinary proceedings, pension and retirement benefits."),
    ("NGT &amp; Environment", "Applications and appeals before the National Green Tribunal on pollution and environmental compliance."),
]

TEAM = [
    # (slug, initials, name, rank, focus tags)
    ("fazal-haider-zaidi", "FZ", "Fazal Haider Zaidi", "02", ["Civil Law"]),
    ("mohd-faheem", "MF", "Mohd Faheem", "03", ["Criminal Law"]),
    ("mohd-dilshad-khan", "DK", "Mohd Dilshad Khan", "04", ["Property Law"]),
    ("al-shifa", "AS", "Al Shifa", "05", ["Family Law"]),
    ("arbiya-khan", "AK", "Arbiya Khan", "06", ["Family Law"]),
]

POSTS = [
    {
        "slug": "writ-petition-article-226",
        "cat": "constitutional", "cat_label": "Constitutional Law",
        "title": "Writ Petitions under Article 226: When and How to Approach the High Court",
        "excerpt": "Article 226 lets a High Court correct unlawful action by the State. Here is when a writ is the right remedy, and what you need before filing one.",
        "date": "10 December 2026", "read": "6 min read",
    },
    {
        "slug": "online-fraud-first-steps",
        "cat": "cyber", "cat_label": "Cyber &amp; Banking",
        "title": "Lost Money to Online Fraud? What to Do in the First Few Hours",
        "excerpt": "Speed decides how much of the money can be traced and frozen. A step-by-step guide to the helpline, your bank, the RBI framework and preserving evidence.",
        "date": "3 December 2026", "read": "5 min read",
    },
    {
        "slug": "up-rera-complaint-guide",
        "cat": "rera", "cat_label": "Real Estate (RERA)",
        "title": "Delayed Flat Possession? Filing a Complaint before U.P. RERA",
        "excerpt": "Homebuyers in Uttar Pradesh can claim refund with interest, or interest for every month of delay. An overview of your rights and the complaint process.",
        "date": "26 November 2026", "read": "6 min read",
    },
]


def post_card(post, p, reveal=True):
    href = f"{p}blog/{post['slug']}.html"
    r = " reveal" if reveal else ""
    return f"""
      <article class="post-card{r}" data-category="{post['cat']}">
        <a class="post-card__cover" href="{href}" aria-hidden="true" tabindex="-1"><span class="post-card__cat">{post['cat_label']}</span></a>
        <div class="post-card__body">
          <div class="post-card__meta">{post['date']} &middot; {post['read']}</div>
          <h3><a href="{href}">{post['title']}</a></h3>
          <p>{post['excerpt']}</p>
          <a class="read-more" href="{href}">Read article</a>
        </div>
      </article>"""


# ---------------------------------------------------------------------------
# Home page
# ---------------------------------------------------------------------------

def build_home():
    p = ""
    practice_html = "".join(
        f"""
      <div class="practice reveal">
        <div class="practice__num">{i:02d}</div>
        <h3>{t}</h3>
        <p>{d}</p>
      </div>""" for i, (t, d) in enumerate(PRACTICE, 1))

    team_html = "".join(
        f"""
      <article class="member reveal">
        {portrait(slug, ini, name, p)}
        <div class="member__body">
          <div class="member__rank">No. {rank}</div>
          <h3>{name}</h3>
          <div class="member__title">Advocate</div>
          <ul class="tags">{''.join(f'<li>{t}</li>' for t in tags)}</ul>
        </div>
      </article>""" for slug, ini, name, rank, tags in TEAM)

    posts_html = "".join(post_card(x, p) for x in POSTS)

    body = f"""
<main>

<!-- Hero -->
<section class="hero">
  <div class="container">
    <div>
      <span class="eyebrow">Advocates &middot; Lucknow, Uttar Pradesh</span>
      <h1>Counsel built on <em>integrity</em>, advocacy built on <em>preparation</em>.</h1>
      <p class="hero__lead">Sayyed Law Chamber is a Lucknow-based chamber of advocates appearing before the High Court of Judicature at Allahabad and its Lucknow Bench, in criminal, banking, constitutional, family and civil matters.</p>
      <div class="hero__actions">
        <a class="btn btn--gold" href="#contact">Book a Consultation</a>
        <a class="btn btn--ghost" href="#practice">Our Practice</a>
      </div>
    </div>
    <div class="hero__art" aria-hidden="true">
      <svg viewBox="0 0 400 400" fill="none" stroke-linecap="round" stroke-linejoin="round">
        <defs>
          <linearGradient id="g-gold" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0" stop-color="#e3cb9d"/><stop offset="1" stop-color="#a9834b"/>
          </linearGradient>
          <linearGradient id="g-fill" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stop-color="#b8945a" stop-opacity="0.22"/><stop offset="1" stop-color="#b8945a" stop-opacity="0.04"/>
          </linearGradient>
        </defs>
        <circle cx="200" cy="200" r="182" stroke="#b8945a" stroke-opacity="0.18"/>
        <circle cx="200" cy="200" r="166" stroke="#b8945a" stroke-opacity="0.10" stroke-dasharray="2 7"/>
        <!-- sound block -->
        <g stroke="url(#g-gold)" stroke-width="2">
          <path d="M92 300 v22 a108 22 0 0 0 216 0 v-22" fill="url(#g-fill)"/>
          <ellipse cx="200" cy="300" rx="108" ry="22" fill="#13233a"/>
          <ellipse cx="200" cy="300" rx="84" ry="14" stroke-opacity="0.45"/>
        </g>
        <!-- gavel -->
        <g transform="rotate(-32 200 190)" stroke="url(#g-gold)" stroke-width="2">
          <rect x="192" y="196" width="16" height="150" rx="8" fill="url(#g-fill)"/>
          <circle cx="200" cy="352" r="11" fill="#13233a"/>
          <rect x="198" y="210" width="4" height="120" rx="2" stroke-opacity="0.35"/>
          <rect x="118" y="146" width="164" height="56" rx="10" fill="#13233a"/>
          <rect x="100" y="136" width="26" height="76" rx="7" fill="url(#g-fill)"/>
          <rect x="274" y="136" width="26" height="76" rx="7" fill="url(#g-fill)"/>
          <line x1="150" y1="148" x2="150" y2="200" stroke-opacity="0.5"/>
          <line x1="250" y1="148" x2="250" y2="200" stroke-opacity="0.5"/>
          <rect x="184" y="190" width="32" height="12" rx="4" fill="#13233a"/>
        </g>
        <!-- strike lines -->
        <g stroke="#d6bb8a" stroke-width="2" stroke-opacity="0.55">
          <line x1="70" y1="262" x2="52" y2="252"/><line x1="76" y1="244" x2="62" y2="228"/>
          <line x1="330" y1="262" x2="348" y2="252"/><line x1="324" y1="244" x2="338" y2="228"/>
        </g>
      </svg>
    </div>
  </div>
  <div class="stats">
    <div class="container">
      <div class="stat"><div class="stat__num">5+</div><div class="stat__label">Years of practice</div></div>
      <div class="stat"><div class="stat__num">6</div><div class="stat__label">Advocates</div></div>
      <div class="stat"><div class="stat__num">12</div><div class="stat__label">Practice areas</div></div>
      <div class="stat"><div class="stat__num">2</div><div class="stat__label">High Court benches</div></div>
    </div>
  </div>
</section>

<!-- About -->
<section class="section" id="about">
  <div class="container about">
    <div class="about__text reveal">
      <span class="eyebrow">About the Chamber</span>
      <h2>A chamber where every brief receives personal attention.</h2>
      <p>Sayyed Law Chamber was founded by Advocate Sayyed Ali Hashmi to offer clients direct, considered representation in matters that shape their lives and livelihoods. From bail and quashing petitions to banking disputes, writs and matrimonial proceedings, each matter is handled by advocates who know the file thoroughly.</p>
      <p class="about__quote">&ldquo;Our duty is to the court and to the client: to present every case honestly, fully and fearlessly.&rdquo;</p>
      <p>The chamber works from Shop No. 4, opposite Shia P.G. College in Lucknow, within easy reach of the Lucknow Bench of the High Court.</p>
    </div>
    <div class="values reveal">
      <div class="value"><div class="value__num">I.</div><h3>Integrity</h3><p>Candid advice on the strengths and risks of every case, with no false assurances.</p></div>
      <div class="value"><div class="value__num">II.</div><h3>Preparation</h3><p>Thorough research and drafting so that each hearing is argued from a position of strength.</p></div>
      <div class="value"><div class="value__num">III.</div><h3>Confidentiality</h3><p>Client information is held in strict professional confidence at every stage.</p></div>
      <div class="value"><div class="value__num">IV.</div><h3>Accessibility</h3><p>Clients are kept informed of the progress of their matter and can always reach the chamber.</p></div>
    </div>
  </div>
</section>

<!-- Principal advocate -->
<section class="section section--ivory" id="profile">
  <div class="container profile">
    <div class="profile__media reveal">
      <!-- Photo: save as assets/img/team/sayyed-ali-hashmi.jpg (portrait, approx. 4:5) -->
      {portrait('sayyed-ali-hashmi', 'SAH', 'Advocate Sayyed Ali Hashmi', p)}
    </div>
    <div class="reveal">
      <span class="eyebrow">Principal Advocate &middot; No. 01</span>
      <h2>Sayyed Ali Hashmi</h2>
      <div class="profile__role">Advocate &middot; Advocate-on-Record, Allahabad High Court</div>
      <p class="profile__bio">Advocate Sayyed Ali Hashmi heads Sayyed Law Chamber and has over five years of practice before the High Court of Judicature at Allahabad and its Lucknow Bench, where he is an Advocate-on-Record. His practice centres on criminal law and banking law, with a particular focus on writ petitions and appeals.</p>
      <p class="profile__bio">Alongside his core practice, he represents clients in cyber law, constitutional and public interest litigation, matrimonial disputes, real estate (RERA), service matters and proceedings before the National Green Tribunal.</p>

      <dl class="facts">
        <div class="fact"><dt>Experience</dt><dd>5+ years</dd></div>
        <div class="fact"><dt>Enrolment</dt><dd>Bar Council of Uttar Pradesh</dd></div>
        <div class="fact"><dt>Advocate-on-Record</dt><dd>Allahabad High Court &amp; Lucknow Bench</dd></div>
        <div class="fact"><dt>Specialisation</dt><dd>Writs &amp; Appeals</dd></div>
      </dl>

      <div class="profile__subhead">Expertise</div>
      <ul class="tags tags--gold">
        <li>Criminal Law</li><li>Banking Law</li><li>Writs</li><li>Appeals</li>
      </ul>
      <div class="profile__subhead">Also practises in</div>
      <ul class="tags">
        <li>Cyber Law</li><li>Constitutional Law</li><li>PIL</li><li>Matrimonial Disputes</li>
        <li>RERA</li><li>Service Matters</li><li>NGT</li>
      </ul>
    </div>
  </div>
</section>

<!-- Practice areas -->
<section class="section section--dark" id="practice">
  <div class="container">
    <div class="section-head section-head--center reveal">
      <span class="eyebrow">Practice Areas</span>
      <h2>Representation across the matters that matter most.</h2>
      <p>The chamber advises and appears in a broad range of litigation, from the trial court to the High Court and specialised tribunals.</p>
    </div>
    <div class="practice-grid">{practice_html}
    </div>
  </div>
</section>

<!-- Team -->
<section class="section" id="team">
  <div class="container">
    <div class="section-head reveal">
      <span class="eyebrow">Our Advocates</span>
      <h2>The team behind every brief.</h2>
      <p>Working under the guidance of the Principal Advocate, the chamber's associates bring focused experience in civil, property, criminal and family law.</p>
    </div>
    <div class="team-grid">{team_html}
    </div>
  </div>
</section>

<!-- Forums -->
<section class="section section--ivory" style="padding:80px 0">
  <div class="container">
    <div class="section-head section-head--center reveal" style="margin-bottom:44px">
      <span class="eyebrow">Courts &amp; Forums</span>
      <h2>Where we appear</h2>
    </div>
    <div class="forums reveal">
      <div class="forum"><h4>Allahabad High Court</h4><p>High Court of Judicature at Allahabad, Principal Seat at Prayagraj</p></div>
      <div class="forum"><h4>Lucknow Bench</h4><p>Lucknow Bench of the High Court, for matters arising in the Avadh region</p></div>
      <div class="forum"><h4>National Green Tribunal</h4><p>Environmental applications and appeals</p></div>
      <div class="forum"><h4>U.P. RERA</h4><p>Uttar Pradesh Real Estate Regulatory Authority</p></div>
    </div>
  </div>
</section>

<!-- Blog preview -->
<section class="section" id="insights">
  <div class="container">
    <div class="section-head reveal" style="display:flex;justify-content:space-between;align-items:flex-end;gap:30px;max-width:none;flex-wrap:wrap">
      <div style="max-width:620px">
        <span class="eyebrow">Legal Insights</span>
        <h2>From the chamber's desk</h2>
        <p>Plain-language notes on the law, written to help you understand your rights and options.</p>
      </div>
      <a class="btn btn--outline" href="blog/index.html">All Articles</a>
    </div>
    <div class="blog-grid">{posts_html}
    </div>
  </div>
</section>

<!-- Contact -->
<section class="section section--dark" id="contact">
  <div class="container contact">
    <div class="reveal">
      <span class="eyebrow">Contact</span>
      <h2 style="font-size:clamp(34px,4vw,48px)">Speak with the chamber.</h2>
      <p style="color:#9aa4b2">Meetings are by prior appointment. Please call or write to fix a convenient time.</p>
      <ul class="contact-list">
        <li><span class="ico">{ICON['pin']}</span><div><h4>Chamber</h4><p>{CHAMBER_ADDR}<br><a href="{MAPS}" target="_blank" rel="noopener">View on map &rarr;</a></p></div></li>
        <li><span class="ico">{ICON['home']}</span><div><h4>Office Address</h4><p>{RES_ADDR}</p></div></li>
        <li><span class="ico">{ICON['phone']}</span><div><h4>Phone</h4><p><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> &middot; <a href="https://wa.me/918077179927" target="_blank" rel="noopener">WhatsApp</a></p></div></li>
        <li><span class="ico">{ICON['mail']}</span><div><h4>Email</h4><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div></li>
      </ul>
    </div>
    <form class="form reveal" id="consult-form">
      <h3>Request a consultation</h3>
      <p>Share a brief outline of your matter. Submitting opens your email app with the details ready to send.</p>
      <div class="form-row">
        <div class="field"><label for="f-name">Full name</label><input id="f-name" name="name" required autocomplete="name"></div>
        <div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" required autocomplete="tel"></div>
      </div>
      <div class="form-row">
        <div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email"></div>
        <div class="field">
          <label for="f-matter">Nature of matter</label>
          <select id="f-matter" name="matter">
            <option>Criminal</option><option>Banking</option><option>Writ / Constitutional</option>
            <option>Cyber</option><option>Matrimonial / Family</option><option>Civil</option><option>Property</option>
            <option>RERA</option><option>Service</option><option>NGT / Environment</option><option>Other</option>
          </select>
        </div>
      </div>
      <div class="field"><label for="f-msg">Brief description</label><textarea id="f-msg" name="message" required></textarea></div>
      <button class="btn btn--gold" type="submit">Send Request</button>
      <p class="form__note">Please do not share confidential documents until an engagement has been confirmed.</p>
    </form>
  </div>
</section>

</main>
"""
    html = (head("Sayyed Law Chamber | Advocates, Allahabad High Court & Lucknow Bench",
                 "Sayyed Law Chamber, Lucknow: Advocate Sayyed Ali Hashmi and associates. Criminal, banking, writs, constitutional, cyber, family, RERA, service and NGT matters before the Allahabad High Court and Lucknow Bench.", p)
            + header(p, "") + body + footer(p))
    (ROOT / "index.html").write_text(html)


# ---------------------------------------------------------------------------
# Blog index
# ---------------------------------------------------------------------------

def build_blog_index():
    p = "../"
    cats = []
    for x in POSTS:
        if (x["cat"], x["cat_label"]) not in cats:
            cats.append((x["cat"], x["cat_label"]))
    chips = '<button class="chip is-active" data-filter="all">All</button>' + "".join(
        f'<button class="chip" data-filter="{c}">{l}</button>' for c, l in cats)
    cards = "".join(post_card(x, p, reveal=False) for x in POSTS)
    body = f"""
<main>
<section class="page-hero">
  <div class="container">
    <div class="breadcrumb"><a href="../index.html">Home</a><span>/</span>Insights</div>
    <h1>Legal Insights</h1>
    <p>Notes from Sayyed Law Chamber on criminal, banking, constitutional, cyber, family and real estate law, written in plain language.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="blog-filters">{chips}</div>
    <div class="blog-grid">{cards}
    </div>
    <p class="empty-state">No articles in this category yet.</p>
  </div>
</section>
</main>
"""
    html = head("Legal Insights | Sayyed Law Chamber",
                "Articles and legal notes from Sayyed Law Chamber, Lucknow.", p) + header(p, "blog") + body + footer(p)
    (ROOT / "blog" / "index.html").write_text(html)


# ---------------------------------------------------------------------------
# Blog posts
# ---------------------------------------------------------------------------

def build_post(post, content):
    p = "../"
    others = "".join(f'<li><a href="{x["slug"]}.html">{x["title"]}</a></li>' for x in POSTS if x is not post)
    body = f"""
<main>
<section class="page-hero">
  <div class="container">
    <div class="breadcrumb"><a href="../index.html">Home</a><span>/</span><a href="index.html">Insights</a><span>/</span>{post['cat_label']}</div>
    <h1>{post['title']}</h1>
    <div class="article-meta">
      <span><strong>{post['cat_label']}</strong></span>
      <span>{post['date']}</span>
      <span>{post['read']}</span>
    </div>
  </div>
</section>

<div class="container article-wrap">
  <article class="article">
{content}
    <div class="note"><strong>Disclaimer:</strong> This article is for general information only and is not legal advice. The law and its interpretation change over time, and the right course of action depends on the facts of each case. Please consult an advocate about your specific situation.</div>
  </article>

  <aside class="sidebar">
    <div class="side-card">
      <div class="author">
        {portrait('sayyed-ali-hashmi', 'SAH', 'Advocate Sayyed Ali Hashmi', p)}
        <div><strong>Sayyed Law Chamber</strong><span>Lucknow &middot; Allahabad High Court</span></div>
      </div>
    </div>
    <div class="side-card side-card--dark">
      <h4>Need advice on your matter?</h4>
      <p>Arrange a consultation with the chamber to discuss your case.</p>
      <a class="btn btn--gold" href="../index.html#contact">Contact the Chamber</a>
    </div>
    <div class="side-card">
      <h4>More insights</h4>
      <ul>{others}</ul>
    </div>
  </aside>
</div>
</main>
"""
    html = (head(f"{post['title']} | Sayyed Law Chamber", post["excerpt"], p)
            + header(p, "blog") + body + footer(p))
    (ROOT / "blog" / f"{post['slug']}.html").write_text(html)


ARTICLES = {}

ARTICLES["writ-petition-article-226"] = """
    <p class="lead">When a government department, public authority or official acts without legal authority, ignores a statutory duty or decides without hearing the person affected, Article 226 of the Constitution gives the High Court power to step in. This remedy is called a writ petition.</p>

    <h2>What Article 226 provides</h2>
    <p>Article 226 empowers every High Court to issue directions, orders or writs to any person or authority within its territorial jurisdiction, both for the enforcement of fundamental rights and &ldquo;for any other purpose&rdquo;. That last phrase makes the High Court's writ jurisdiction wider than the Supreme Court's under Article 32, which is confined to fundamental rights.</p>

    <h2>The five writs</h2>
    <ul>
      <li><strong>Habeas corpus:</strong> to produce a person who is being detained, so that the court can examine whether the detention is lawful.</li>
      <li><strong>Mandamus:</strong> to direct a public authority to perform a public duty it is legally bound to perform.</li>
      <li><strong>Certiorari:</strong> to quash an order passed by an authority or tribunal acting without jurisdiction, in breach of natural justice or with an error apparent on the face of the record.</li>
      <li><strong>Prohibition:</strong> to stop a lower tribunal or authority from proceeding in a matter outside its jurisdiction.</li>
      <li><strong>Quo warranto:</strong> to question the legal right of a person to hold a public office.</li>
    </ul>

    <h2>When is a writ the right remedy?</h2>
    <p>Writs are generally available against the &ldquo;State&rdquo; and authorities performing public functions, not against purely private disputes between individuals. Common examples include illegal cancellation of a licence or allotment, arbitrary action in service matters, inaction by the police or administration, and decisions taken without giving the affected person a hearing.</p>

    <h3>The rule of alternative remedy</h3>
    <p>If a statute provides an appeal or another effective remedy, the High Court will usually expect you to use it first. This is a rule of discretion, not a bar. The Supreme Court in <em>Whirlpool Corporation v. Registrar of Trade Marks</em> (1998) recognised that a writ may be entertained despite an alternative remedy where:</p>
    <ol>
      <li>the petition seeks enforcement of a fundamental right;</li>
      <li>there has been a violation of the principles of natural justice;</li>
      <li>the order or proceeding is wholly without jurisdiction; or</li>
      <li>the vires of an Act or rule is under challenge.</li>
    </ol>

    <blockquote>A writ is a discretionary remedy. How promptly and how candidly you approach the court can matter as much as the merits of your case.</blockquote>

    <h3>Delay and laches</h3>
    <p>There is no fixed limitation period for writ petitions, but unexplained delay can lead the court to decline relief. Approach the court as soon as the cause of action arises, and explain any delay honestly in the petition.</p>

    <h2>Allahabad or Lucknow?</h2>
    <p>The High Court of Judicature at Allahabad sits at its Principal Seat in Prayagraj and at the Lucknow Bench. Which one hears your petition depends on the district in which the cause of action arose. Filing before the correct seat avoids objections and delay.</p>

    <h2>What to keep ready</h2>
    <ul>
      <li>a copy of the order or action you wish to challenge;</li>
      <li>your representations or applications to the authority, with proof of delivery;</li>
      <li>correspondence, notices and any replies received;</li>
      <li>identity proof and documents establishing your interest in the matter;</li>
      <li>a clear chronology of events with dates.</li>
    </ul>
    <p>A well-drafted petition sets out the facts, the legal right infringed and the precise relief sought. The quality of that drafting often decides whether the court issues notice at the first hearing.</p>
"""

ARTICLES["online-fraud-first-steps"] = """
    <p class="lead">An unexpected debit, a fake customer-care call or a link that emptied an account can happen to anyone. What you do in the first few hours often decides how much money can still be traced and frozen.</p>

    <h2>1. Call 1930 immediately</h2>
    <p>The National Cyber Crime Helpline <strong>1930</strong> connects to a system that alerts banks and payment intermediaries so that the money can be put on hold while it is still moving through accounts. Have the transaction IDs, dates, amounts and the account or UPI ID the money went to ready when you call.</p>

    <h2>2. Register a complaint online</h2>
    <p>File a complaint on the National Cyber Crime Reporting Portal at <strong>cybercrime.gov.in</strong> and note the acknowledgement number. This complaint is routed to the police in your area and is a useful record for your bank.</p>

    <h2>3. Inform your bank in writing</h2>
    <p>Block your cards, net banking and UPI, and report the unauthorised transactions to your bank through its official channels. Keep the complaint reference number and a copy of any email you send.</p>
    <h3>Why timing matters</h3>
    <p>Under the Reserve Bank of India's 2017 circular on customer protection in unauthorised electronic banking transactions, a customer has <strong>zero liability</strong> where the fraud results from a third-party breach (neither the bank's nor the customer's fault) and is reported to the bank within <strong>three working days</strong> of receiving the bank's communication. Reporting within four to seven working days can limit liability to a capped amount. If the loss is caused by the customer's own negligence, such as sharing an OTP or PIN, the customer may bear the loss until it is reported.</p>

    <blockquote>Report first, investigate later. Every hour of delay gives the money more time to move.</blockquote>

    <h2>4. Preserve the evidence</h2>
    <ul>
      <li>screenshots of messages, call logs, links, websites and payment confirmations;</li>
      <li>the bank statement showing the debits;</li>
      <li>phone numbers, email addresses, UPI IDs and account numbers used by the fraudster;</li>
      <li>do not delete chats or uninstall apps, even if they were used in the fraud.</li>
    </ul>

    <h2>5. Follow up with the police</h2>
    <p>Submit a written complaint at the cyber cell or police station along with copies of your evidence and the portal acknowledgement. Online fraud may attract offences under the Information Technology Act, 2000 and the Bharatiya Nyaya Sanhita, 2023.</p>

    <h2>If the bank does not resolve your complaint</h2>
    <p>If the bank rejects your complaint or does not reply within 30 days, you can approach the RBI Ombudsman under the Reserve Bank – Integrated Ombudsman Scheme, 2021 through the RBI's complaint management portal. In appropriate cases, civil, consumer or writ remedies may also be available, and legal assistance can help in getting frozen amounts released back to you.</p>
"""

ARTICLES["up-rera-complaint-guide"] = """
    <p class="lead">Few things are as stressful as paying for a home that is not delivered on time. The Real Estate (Regulation and Development) Act, 2016 (RERA) gives homebuyers in Uttar Pradesh a dedicated forum to enforce their rights against builders.</p>

    <h2>Your key rights as an allottee</h2>
    <ul>
      <li><strong>Refund with interest (Section 18):</strong> if the promoter fails to complete the project or hand over possession as per the agreement, you may withdraw and claim a refund of the amount paid, with interest.</li>
      <li><strong>Interest for delay:</strong> if you choose to stay in the project, you are entitled to interest for every month of delay until possession is handed over.</li>
      <li><strong>Information and documents (Section 19):</strong> you are entitled to know the stage-wise schedule of completion and to receive the necessary documents and plans on possession.</li>
      <li><strong>Structural defects:</strong> for five years from possession, the promoter is responsible for rectifying structural defects or defects in workmanship and quality.</li>
    </ul>

    <h2>Who decides what</h2>
    <p>Complaints are filed under Section 31 before the Uttar Pradesh Real Estate Regulatory Authority (U.P. RERA). In <em>Newtech Promoters and Developers v. State of U.P.</em> (2021), the Supreme Court clarified that the Authority can order refund with interest and interest for delay, while claims for <strong>compensation</strong> are decided by the <strong>Adjudicating Officer</strong> under Section 71.</p>

    <blockquote>Keep every receipt, letter and email from your builder. In RERA matters, the paper trail is the case.</blockquote>

    <h2>The complaint process in brief</h2>
    <ol>
      <li>Check that the project is registered with U.P. RERA and note its registration number.</li>
      <li>Gather your allotment letter, builder–buyer agreement, payment receipts, bank statements and all correspondence with the promoter.</li>
      <li>File the complaint online on the U.P. RERA portal with the prescribed fee, stating the reliefs you seek.</li>
      <li>Attend the hearings, where the promoter will be asked to respond.</li>
      <li>If the order is not complied with, apply for its execution.</li>
    </ol>

    <h2>Appeals</h2>
    <p>A person aggrieved by an order of the Authority or the Adjudicating Officer may appeal to the U.P. Real Estate Appellate Tribunal within 60 days, with a further appeal to the High Court on questions of law.</p>

    <h2>Before you file</h2>
    <p>Read the possession clause and the force majeure clause in your agreement carefully, and calculate how much you have paid and on what dates. A clear chronology and complete documents shorten proceedings and strengthen your claim for interest.</p>
"""


if __name__ == "__main__":
    (ROOT / "blog").mkdir(exist_ok=True)
    build_home()
    build_blog_index()
    for post in POSTS:
        build_post(post, ARTICLES[post["slug"]])
    print("built")
