#!/usr/bin/env python3
"""Builds the static marketing site for renowiseiq.com into ../site.

Plain Python 3, no packages needed. Edit the page text below, then run:
    python3 website/build.py
and commit the changed files in site/. The host serves site/ as it is.
"""
import json
import os
from datetime import date
from html import escape

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site")
DOMAIN = "https://renowiseiq.com"
APP = "https://app.renowiseiq.com/"
EMAIL = "support@renowiseiq.com"
OPERATOR = "RenoWiseIQ, a sole trader business based in the UK"
UPDATED = date(2026, 12, 11)
UPDATED_TEXT = "11 December 2026"
SITE_TITLE = "RenoWiseIQ: renovation costs, quote checks and trusted contractors"

NAV = [
    ("/homeowners/", "Homeowners"),
    ("/contractors/", "Contractors"),
    ("/cost-guides/", "Cost guides"),
    ("/pricing/", "Pricing"),
    ("/faqs/", "FAQs"),
]

ICONS = {
    "calc": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="4" y="2" width="16" height="20" rx="2"/><path d="M8 6h8M8 11h2M14 11h2M8 15h2M14 15h2M8 19h2M14 19h2"/></svg>',
    "doc": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h7"/><path d="M14 2v6h6v4"/><circle cx="17" cy="17" r="3"/><path d="m21 21-1.8-1.8"/></svg>',
    "shield": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>',
    "chat": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>',
    "pound": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M17 7a4 4 0 0 0-8 0v10M6 13h8M6 19h12"/></svg>',
    "star": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="m12 2 3 7h7l-5.5 4.5 2 7.5L12 17l-6.5 4 2-7.5L2 9h7z"/></svg>',
    "pin": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 22s7-7 7-12a7 7 0 0 0-14 0c0 5 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/></svg>',
    "laptop": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="4" y="4" width="16" height="11" rx="1.5"/><path d="M2 19h20"/></svg>',
}


PHOTO_SIZES = {
    "london-terraces": (920, 608), "kitchen-island": (920, 608), "living-room-fireplace": (920, 608),
    "brick-house": (667, 368), "plans-laptop": (667, 368), "bathroom": (667, 368),
    "worktop-samples": (666, 368), "kitchen-diner": (666, 368), "plans-tablet": (667, 368),
    "living-room-garden": (666, 368),
}


def photo(name, alt, cls="photo", eager=False):
    w, h = PHOTO_SIZES[name]
    load = "eager" if eager else "lazy"
    return (f'<img class="{cls}" src="/assets/img/photos/{name}.webp" width="{w}" height="{h}" '
            f'alt="{escape(alt)}" loading="{load}" decoding="async">')


def split(name, alt, inner, flip=False):
    return f'<div class="split{" flip" if flip else ""}">{photo(name, alt)}<div>{inner}</div></div>'


def card(icon, title, text):
    return f'<div class="card"><div class="icon">{ICONS[icon]}</div><h3>{title}</h3><p>{text}</p></div>'


def app_band(title="Ready when you are", text="Free to use. Works in any browser on your phone, tablet or computer.", label="Open the app"):
    return f'''<div class="band"><div><h2>{title}</h2><p>{text}</p></div>
<a class="btn" href="{APP}">{label}</a></div>'''


def faq_html(items):
    return "\n".join(
        f"<details><summary>{escape(q)}</summary><div>{a}</div></details>" for q, a in items
    )


def faq_schema(items):
    import re
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a).strip()},
            }
            for q, a in items
        ],
    }


def gbp(n):
    return f"£{n:,}"


def rng(lo, hi):
    return f"{gbp(lo)} to {gbp(hi)}"


def price_table(rows, headers=("Type of job", "Budget", "Mid-range", "Premium")):
    head = "".join(f"<th scope=\"col\">{h}</th>" for h in headers)
    body = ""
    for r in rows:
        body += "<tr><th scope=\"row\">" + r[0] + "</th>" + "".join(
            f'<td class="num" data-label="{h}">{c}</td>' for h, c in zip(headers[1:], r[1:])
        ) + "</tr>"
    return f'<div class="table-wrap"><table class="stack"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'


ORG_SCHEMA = {
    "@context": "https://schema.org",
    "@type": "Organization",
    "name": "RenoWiseIQ",
    "url": DOMAIN + "/",
    "logo": DOMAIN + "/favicon.png",
    "email": EMAIL,
    "areaServed": "GB",
    "description": "Free renovation cost estimates, quote checks and checked contractors for UK homeowners.",
}

PAGES = []


def page(path, title, description, body, crumbs=None, schema=None, ptype="website", full_title=None):
    PAGES.append(dict(path=path, title=title, description=description, body=body,
                      crumbs=crumbs, schema=schema or [], ptype=ptype, full_title=full_title))


# ---------------------------------------------------------------- Home
page("/", "Home", "Free renovation cost estimates, quote checks and checked contractors for UK homeowners. Plan wisely, renovate confidently. Now piloting in London.",
     full_title=SITE_TITLE,
     schema=[ORG_SCHEMA, {"@context": "https://schema.org", "@type": "WebSite", "name": "RenoWiseIQ", "url": DOMAIN + "/"}],
     body=f'''
<section class="hero"><div class="wrap grid">
<div>
<p class="badge">Now piloting in London</p>
<h1>Know what your renovation should cost before you spend a penny</h1>
<p class="lead">RenoWiseIQ helps homeowners avoid costly renovation mistakes. Get a free cost estimate, check whether a quote looks fair, and find contractors whose checks you can see for yourself.</p>
<div class="cta-row"><a class="btn" href="{APP}">Get a free estimate</a><a class="btn ghost" href="/contractors/">I'm a contractor</a></div>
<p class="note">Free for homeowners. Works in your browser on phone, tablet or computer. No download needed.</p>
</div>
<img class="phone" src="/assets/img/app-home-phone.webp" width="390" height="615" alt="The RenoWiseIQ app home screen, with the RenoWiseIQ Advisor ready to price a home project">
</div></section>

<section class="section alt"><div class="wrap">
<h2>Three ways RenoWiseIQ helps</h2>
<div class="cards">
{card("calc", "Free cost estimate", "Tell the RenoWiseIQ Advisor about your project in plain words. You get a likely price range with the assumptions spelled out, so you know what is and isn't included.")}
{card("doc", "Quote check", "Already have a quote? Upload it for a price check and an assessment of scope gaps, exclusions and risks. Free during the London pilot.")}
{card("shield", "Checked contractors", "Ask for quotes from local tradespeople. Every listed contractor has passed an ID check, and you can see which other checks they hold and when they were done.")}
</div>
</div></section>

<section class="section"><div class="wrap">
<h2>How it works</h2>
<ol class="steps">
<li><strong>Describe your project</strong>A new kitchen, a bathroom, a few sockets or a leaking tap. No jargon needed.</li>
<li><strong>See a price range</strong>A free estimate with clear assumptions, so you start with a realistic budget.</li>
<li><strong>Get quotes</strong>Send one clear brief to checked contractors near you, sorted by distance.</li>
<li><strong>Choose with confidence</strong>Compare quotes, message contractors in the app, and track the job through to completion.</li>
</ol>
{app_band("Start with a free estimate", "It takes a couple of minutes and costs nothing.", "Open the app")}
</div></section>

<section class="section alt"><div class="wrap">
{split("london-terraces", "A row of brick terraced houses with front gardens in warm evening light", """<p class="badge">London pilot</p>
<h2>Starting in London</h2>
<p>We're piloting in London with four kinds of work: new kitchens, new bathrooms, general plumbing and general electrical work. Starting small lets us get every step right for homeowners and contractors before we grow.</p>
<p>You can get a free estimate for most home projects anywhere in the UK today.</p>
<p><a class="btn" href="/homeowners/">How it works for homeowners</a></p>""")}
</div></section>

<section class="section"><div class="wrap">
<h2>Popular cost guides</h2>
GUIDE_CARDS
</div></section>

<section class="section alt"><div class="wrap">
{split("plans-laptop", "Floor plans on a laptop and printed drawings on a wooden table", """<h2>Are you a contractor?</h2>
<p>Win work from homeowners who arrive with a clear brief and a realistic budget. Joining is free, founding contractors pay no fees during the pilot, and most companies are listed within minutes of their ID check.</p>
<p><a class="btn" href="/contractors/">See how it works for contractors</a></p>""", flip=True)}
</div></section>
''')

# ---------------------------------------------------------------- Homeowners
page("/homeowners/", "For homeowners", "Plan your renovation with a free cost estimate, check whether a quote is fair, and get quotes from checked contractors. Free for homeowners.",
     crumbs=[("For homeowners", None)],
     body=f'''
<section class="hero"><div class="wrap grid">
<div>
<h1>For homeowners: plan wisely, renovate confidently</h1>
<p class="lead">Most renovation regrets start before the work does: an unrealistic budget, a quote with gaps, or the wrong tradesperson. RenoWiseIQ helps you get those three things right.</p>
<div class="cta-row"><a class="btn" href="{APP}">Get a free estimate</a></div>
<p class="note">Free for homeowners. No card needed.</p>
</div>
<img class="phone" src="/assets/img/app-projects-phone.webp" width="390" height="600" alt="The My projects screen in the RenoWiseIQ app, showing two projects and their status">
</div></section>

<section class="section alt"><div class="wrap">
<h2>What you can do</h2>
<div class="cards">
{card("chat", "Talk it through", "The RenoWiseIQ Advisor asks a few simple questions about your home and your plans, then gives you a price range first and the detail after.")}
{card("calc", "Get a free estimate", "See a likely range for your job, what it assumes, and what it leaves out, such as moving rooms, structural work or design fees.")}
{card("doc", "Check a quote", "Upload a quote for a price check, free during the pilot. We'll tell you plainly whether we have enough evidence and where our figures come from.")}
{card("shield", "Find checked trades", "Request quotes from contractors near you. See each company's checks, ratings and how far away they are before you choose.")}
{card("pin", "Keep it in one place", "Your projects, quotes, messages and alerts sit together in your account, so nothing gets lost in texts and emails.")}
{card("star", "Rate the job", "When the job is done, you rate it. Ratings count how close the final bill was to the quote, not just how friendly the contractor was.")}
</div>
</div></section>

<section class="section"><div class="wrap">
{split("kitchen-diner", "A sage green kitchen diner with a wooden table and garden doors open", """<h2>Honest about our numbers</h2>
<p>Our estimates start from published UK price ranges. As people use RenoWiseIQ, we add prices from real quotes (anonymously) so the figures follow the local market. Every estimate tells you which kind of evidence it's based on.</p>""")}
</div></section>
<section class="section"><div class="wrap narrow">
<h2>Where we work</h2>
<p>We're piloting in <strong>London</strong> with four kinds of work: <strong>new kitchens</strong>, <strong>new bathrooms</strong>, <strong>general plumbing</strong> and <strong>general electrical work</strong>. You can get a free estimate for most home projects anywhere in the UK, and we'll add more areas and trades as the pilot grows.</p>
<h2>App or website?</h2>
<p>Both. RenoWiseIQ runs in any modern browser, so you can use it on a computer at home and carry on from your phone at the shop. Phone apps for iPhone and Android will follow.</p>
{app_band()}
</div></section>
''')

# ---------------------------------------------------------------- Contractors
page("/contractors/", "For contractors", "Win renovation work from homeowners with a clear brief and a realistic budget. Free to join, no lead fees, founding contractors pay nothing during the London pilot.",
     crumbs=[("For contractors", None)],
     body=f'''
<section class="hero"><div class="wrap grid">
<div>
<p class="badge">Founding contractors wanted in London</p>
<h1>For contractors: better briefs, fairer competition, no lead fees</h1>
<p class="lead">RenoWiseIQ sends you homeowners who already have a clear description of the job and a realistic idea of the cost. You don't pay to see jobs or to quote.</p>
<div class="cta-row"><a class="btn" href="{APP}">Join as a contractor</a><a class="btn ghost" href="/contractor-checks/">How checks work</a></div>
<p class="note">Choose "Contractor" when you sign in or create your account.</p>
</div>
{photo("plans-tablet", "A tablet showing a floor plan next to printed drawings and a notebook", "photo hero-photo", eager=True)}
</div></section>

<section class="section alt"><div class="wrap">
<h2>Why contractors join</h2>
<div class="cards">
{card("doc", "Clear briefs", "Homeowners describe the job with help from our Advisor, so you get the room, the scope and the budget up front, not a vague one-liner.")}
{card("pound", "No lead fees", "Seeing jobs and sending quotes is free. During the pilot, founding contractors pay no fees at all.")}
{card("pin", "Jobs near you, your way", "See every job by default with the distance from your registered address, or set a maximum travel distance.")}
{card("star", "A fair track record", "Ratings reward contractors who finish on time and on budget. Small firms and sole traders are judged on their work, not their size.")}
{card("chat", "Built-in messaging", "Talk to the homeowner, send revised quotes and agree changes in one place, with a record of what was agreed.")}
{card("laptop", "Office or van", "Use RenoWiseIQ on a desktop in the office, where bookings and quotes are easier to manage, or on your phone between jobs.")}
</div>
</div></section>

<section class="section"><div class="wrap">
<h2>Getting listed</h2>
<ol class="steps">
<li><strong>Create your account</strong>Sign up as a contractor and add your company details. You can fill most of them in from your website.</li>
<li><strong>Pass the ID check</strong>A quick photo ID and selfie check on your phone, run by our identity partner Didit.</li>
<li><strong>Get listed</strong>Once your ID and contact details pass, most companies are listed within minutes.</li>
<li><strong>Start quoting</strong>See jobs near you, send quotes and message homeowners in the app.</li>
</ol>
<div class="callout"><p><strong>Gas and electrical work:</strong> if you do gas work you'll need a Gas Safe registration number, and for notifiable electrical work a NICEIC or NAPIT number. We check these by hand against the public registers, usually within a working day.</p></div>
<p>Further checks, such as county court judgments, insurance and Companies House records, show as badges on your profile with the date they were done. They help you stand out, but you don't need them all to get started. <a href="/contractor-checks/">Read how checks work</a>.</p>
</div></section>

<section class="section alt"><div class="wrap narrow">
<h2>What it costs</h2>
<p>Joining, being listed, seeing jobs and quoting are free. During the London pilot, founding contractors pay nothing. After the pilot, the only fee is a success fee on jobs you win through RenoWiseIQ: 1% of the agreed job value (labour and materials, excluding VAT), with a £3 minimum and capped at £300 per job, and founding contractors keep that rate for 24 months. You'll get at least 30 days' notice and agree to it in the app first. <a href="/pricing/">See pricing</a>.</p>
<h2>Fair quoting</h2>
<p>Homeowners see the overall price you quote, and any changes you agree with them. Ratings weigh how close the final bill was to the quote, so contractors who quote honestly do well.</p>
{app_band("Become a founding contractor", "Free during the pilot. Listed within minutes for most trades.", "Join as a contractor")}
</div></section>
''')

# ---------------------------------------------------------------- Checks
page("/contractor-checks/", "How contractor checks work", "Every contractor on RenoWiseIQ passes an ID check. Gas and electrical trades need Gas Safe or NICEIC/NAPIT registration. See what each check means.",
     crumbs=[("How contractor checks work", None)],
     body=f'''
<article class="page"><div class="wrap narrow">
<h1>How contractor checks work</h1>
{photo("brick-house", "A red brick detached house with a front garden", "photo wide", eager=True)}
<p class="lead">We want homeowners to feel safe and contractors of every size to get a fair chance. So there is a short list of checks every contractor must pass, and a longer list of extra checks that show on their profile.</p>

<h2>Checks every listed contractor has passed</h2>
<div class="cards">
{card("shield", "Identity check", "The person signing up proves who they are with photo ID and a selfie, checked by our identity partner Didit.")}
{card("chat", "Contact details", "A confirmed email address, a UK phone number and a UK postcode for the business.")}
{card("star", "Gas Safe (gas work)", "Anyone offering gas work must give a Gas Safe registration number, which we check by hand against the Gas Safe Register.")}
{card("shield", "NICEIC or NAPIT (electrical)", "Anyone offering notifiable electrical work must give a NICEIC or NAPIT number, which we check by hand.")}
</div>

<h2>Extra checks shown as badges</h2>
<p>Some contractors have more checks on record. These appear in a "Checks" panel on their profile, each with the date it was done, for example:</p>
<p><span class="badge">County court judgments</span><span class="badge">Insolvency</span><span class="badge">Banned directors</span><span class="badge">Insurance</span><span class="badge">Companies House</span></p>
<p>Contractor cards give a short summary such as "Fully checked" or "ID checked + 3 of 5 checks". We don't turn checks into a percentage score, because a score reads like a measure of quality, and that would be unfair to sole traders who simply aren't a limited company.</p>
<p>Limited companies get free Companies House, insolvency and banned-director checks. For the county court judgments badge, the contractor buys their own search from the official register at TrustOnline and uploads the report, and we check it before showing the badge.</p>

<h2>Track record is separate</h2>
<p>Checks tell you who you're dealing with. Track record tells you how they work. Each contractor's profile shows their ratings from completed RenoWiseIQ jobs, including how the final cost compared with the quote and whether the job finished on time. <a href="/how-scores-work/">How scores work</a> explains it in full.</p>

<h2>How long it takes</h2>
<p>Most contractors are listed within minutes of passing the ID check. Gas and electrical contractors are usually listed within a working day, because we check their registration by hand.</p>

<div class="callout"><p>Checks reduce risk but can't remove it. Always agree the scope and price in writing, never pay large sums up front, and tell us at <a href="mailto:{EMAIL}">{EMAIL}</a> if anything doesn't feel right.</p></div>
{app_band("Find checked contractors", "Free for homeowners. See every contractor's checks before you choose.", "Open the app")}
</div></article>
''')

# ---------------------------------------------------------------- Pricing
page("/pricing/", "Pricing", "RenoWiseIQ is free for homeowners during the London pilot, and free for founding contractors. See what is free and what's planned.",
     crumbs=[("Pricing", None)],
     body=f'''
<article class="page"><div class="wrap narrow">
<h1>Pricing</h1>
<p class="lead">Simple and fair. During the London pilot, almost everything is free.</p>

<h2>For homeowners</h2>
<div class="table-wrap"><table><thead><tr><th scope="col">What you get</th><th scope="col">Price</th></tr></thead><tbody>
<tr><th scope="row">Free cost estimate with the RenoWiseIQ Advisor</th><td>Free</td></tr>
<tr><th scope="row">Quick price check on a quote</th><td>Free</td></tr>
<tr><th scope="row">Requesting quotes from checked contractors, messaging and project tracking</th><td>Free</td></tr>
<tr><th scope="row">Full quote assessment (scope gaps, exclusions, risks)</th><td>Free during the London pilot. Later, a small price per quote with cheaper bundles</td></tr>
</tbody></table></div>

<h2>For contractors</h2>
<div class="table-wrap"><table><thead><tr><th scope="col">What you get</th><th scope="col">Price</th></tr></thead><tbody>
<tr><th scope="row">Joining, ID check and listing</th><td>Free</td></tr>
<tr><th scope="row">Seeing jobs, sending quotes and messaging</th><td>Free, no lead fees</td></tr>
<tr><th scope="row">Quote helper for quotes to RenoWiseIQ homeowners</th><td>Free</td></tr>
<tr><th scope="row">Founding contractors during the London pilot</th><td>No fees at all</td></tr>
<tr><th scope="row">After the pilot</th><td>1% of the job value (ex VAT) on jobs you win through RenoWiseIQ, minimum £3, capped at £300 per job. Founding contractors keep this rate for 24 months</td></tr>
</tbody></table></div>
<p>Nobody is charged without agreeing to the price in the app first, and we give at least 30 days' notice before any fee starts or changes. Full details: <a href="/contractor-terms/">contractor terms</a> and <a href="/refunds/">cancellations and refunds</a>.</p>
{app_band()}
</div></article>
''')

# ---------------------------------------------------------------- FAQs
FAQS = [
    ("What is RenoWiseIQ?", "RenoWiseIQ helps UK homeowners avoid costly renovation mistakes. You can get a free cost estimate and request quotes from contractors whose checks you can see. You can also have a quote checked, free during the pilot."),
    ("Is RenoWiseIQ free for homeowners?", "Yes. The cost estimate, requesting quotes, messaging contractors and tracking your project are all free. Quote checks are free during the London pilot. Later, a quick price check stays free and a deeper assessment will cost a small price per quote."),
    ("Where does RenoWiseIQ work?", "We're piloting in London for new kitchens, new bathrooms, general plumbing and general electrical work. You can get a free estimate for most home projects anywhere in the UK."),
    ("Where do your price ranges come from?", "Our first ranges come from published UK cost guides, which we review and turn into ranges with clear assumptions. As people use RenoWiseIQ we add prices from real quotes, anonymously, so estimates follow the local market. Every estimate says which kind of evidence it is based on."),
    ("Is an estimate the same as a quote?", "No. An estimate is a guide to help you budget and judge quotes. Only a contractor who has seen the job can give you a quote."),
    ("How are contractors checked?", 'Every listed contractor has passed an ID check run by our partner Didit and a contact check. Gas work needs a Gas Safe number and notifiable electrical work a NICEIC or NAPIT number, which we check by hand. Extra checks show as dated badges. <a href="/contractor-checks/">Read more about checks</a>.'),
    ("Do I need to download an app?", "No. RenoWiseIQ works in any modern browser on a phone, tablet or computer. iPhone and Android apps will follow."),
    ("I'm a contractor. What does it cost?", "Joining, getting listed and quoting are free, and founding contractors pay no fees during the pilot. After the pilot the only fee is 1% of the job value (ex VAT) on jobs won through RenoWiseIQ, with a £3 minimum and capped at £300 per job, with at least 30 days' notice before it starts."),
    ("How quickly will my company be listed?", "Most companies are listed within minutes of passing the ID check. If you do gas or electrical work, we check your registration by hand, usually within a working day."),
    ("Can I use RenoWiseIQ on a computer at the office?", "Yes. The app works on a desktop browser as well as a phone, which many contractors find easier for managing quotes and bookings."),
    ("Who runs RenoWiseIQ and how do I get help?", f'RenoWiseIQ is a small UK business, registered with the Information Commissioner\'s Office (registration ZC326215). For help, email <a href="mailto:{EMAIL}">{EMAIL}</a>.'),
    ("How do you use my data?", 'We only use your data to run the service, and we never sell it. Our full privacy notice is in the app under Help and info. We are registered with the Information Commissioner\'s Office (registration ZC326215).'),
]
page("/faqs/", "FAQs", "Answers to common questions about RenoWiseIQ: free estimates, quote checks, contractor checks, pricing and where we work.",
     crumbs=[("FAQs", None)], schema=[faq_schema(FAQS)],
     body=f'''
<article class="page"><div class="wrap narrow">
<h1>Frequently asked questions</h1>
{faq_html(FAQS)}
<p style="margin-top:20px">Can't find your answer? Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
{app_band()}
</div></article>
''')

# ---------------------------------------------------------------- Cost guides
GUIDE_NOTE = '''<div class="callout"><p><strong>About these figures.</strong> They are UK-wide starter ranges based on published consumer cost guides (sources below), reviewed in December 2026. They include labour and materials{vat}. London prices are often higher than the UK average, so treat them as a starting point. For your own project, the free estimate in the app takes your details into account, and quotes from local contractors will give you the real price.</p></div>'''

GUIDES = []


def guide(slug, title, short, description, intro, sections, sources, faqs, vat_note=" and VAT", img=None):
    path = f"/cost-guides/{slug}/"
    GUIDES.append((path, short, description, img))
    schema = [{
        "@context": "https://schema.org", "@type": "Article", "headline": title,
        "description": description, "dateModified": UPDATED.isoformat(),
        "author": {"@type": "Organization", "name": "RenoWiseIQ"},
        "publisher": {"@type": "Organization", "name": "RenoWiseIQ", "logo": {"@type": "ImageObject", "url": DOMAIN + "/favicon.png"}},
        "image": DOMAIN + "/assets/img/share.png", "mainEntityOfPage": DOMAIN + path,
    }, faq_schema(faqs)]
    src = "".join(f'<li><a href="{u}" rel="nofollow noopener">{escape(n)}</a></li>' for n, u in sources)
    page(path, title, description, crumbs=[("Cost guides", "/cost-guides/"), (short, None)], schema=schema, ptype="article",
         body=f'''
<article class="page"><div class="wrap narrow">
<h1>{title}</h1>
<p class="meta">Updated {UPDATED_TEXT}</p>
<p class="lead">{intro}</p>
{photo(img[0], img[1], "photo wide", eager=True) if img else ""}
{sections}
{GUIDE_NOTE.format(vat=vat_note)}
<h2>Questions people ask</h2>
{faq_html(faqs)}
<h2>Sources</h2>
<ul class="note">{src}</ul>
{app_band("Get a free estimate for your own project", "Tell the Advisor about your home and your plans. Then get quotes from checked contractors.", "Get a free estimate")}
</div></article>
''')


guide("new-kitchen-cost-london", "How much does a new kitchen cost in London?", "New kitchen cost",
      "Typical 2026 price ranges for a kitchen refresh, a partial update and a full new kitchen, what's included, and how to avoid going over budget.",
      "A full new kitchen in a typical UK home usually costs between £5,250 and £35,000 fitted, depending mostly on the units, worktops and appliances you choose. Here's what each level of work typically costs.",
      f'''<h2>Typical costs</h2>
{price_table([
    ("Refresh (new doors or worktops, some appliances, keep most units)", rng(2500, 4500), rng(4000, 7000), rng(6500, 12000)),
    ("Partial update (some new units, worktops and appliances)", rng(4500, 7000), rng(7000, 11000), rng(12000, 20000)),
    ("Full new kitchen (strip out, new units, worktops, appliances, fitting)", rng(5250, 8000), rng(8500, 14000), rng(18000, 35000)),
])}
<p>These assume a typical UK kitchen kept in broadly the same layout. A full new kitchen includes removing the old one, fitting, plumbing and electrics updates and flooring.</p>
<h2>What usually costs extra</h2>
<ul><li>Moving the kitchen to another room, or moving the sink, hob or boiler a long way</li>
<li>Structural work, such as knocking through a wall (needs a structural engineer and building control)</li>
<li>New windows or doors, and underfloor heating</li>
<li>Skip hire, where charged separately, and kitchen design fees</li></ul>
<h2>How to keep your kitchen on budget</h2>
<ul><li><strong>Fix the layout early.</strong> Keeping the sink and cooker roughly where they are is the single biggest saving.</li>
<li><strong>Get like-for-like quotes.</strong> Ask every contractor to price the same brief, and check what each quote leaves out.</li>
<li><strong>Agree changes in writing.</strong> Most overruns come from changes agreed on the day. Record them with a price before the work is done.</li>
<li><strong>Keep a contingency.</strong> Set aside around 10 to 15 percent for surprises behind old units.</li></ul>''',
      [("Checkatrade, new kitchen cost guide (March 2026)", "https://www.checkatrade.com/blog/cost-guides/new-kitchen-cost/")],
      [("How long does a new kitchen take to fit?", "A straightforward full kitchen in the same layout usually takes one to three weeks of work on site, plus lead time for units and worktops."),
       ("Do I need building regulations approval for a new kitchen?", "Usually not for a like-for-like replacement. New electrical circuits must meet the wiring regulations and be certified, gas work must be done by a Gas Safe engineer, and structural changes need building control."),
       ("Are London kitchens more expensive?", "Often, yes. Labour, parking and waste removal tend to cost more in London, so expect quotes towards the upper end of each range or above it.")],
      img=("kitchen-island", "A sage green kitchen with a wooden island, stools and pendant lights"))

guide("new-bathroom-cost-london", "How much does a new bathroom cost in London?", "New bathroom cost",
      "Typical 2026 price ranges for a bathroom refresh, a new suite and a full bathroom refit, what's included and what usually costs extra.",
      "A full bathroom refit in a typical UK home usually costs between £5,500 and £18,000, including fitting. A refresh or a new suite in the same layout can cost less. Here's how it breaks down.",
      f'''<h2>Typical costs</h2>
{price_table([
    ("Refresh (new taps, sealant, some retiling, flooring, decoration)", rng(3000, 4500), rng(4000, 5500), rng(5500, 8000)),
    ("New suite or shower in the same layout, partial retiling", rng(4000, 5500), rng(5000, 7000), rng(8000, 12000)),
    ("Full refit (strip out, new suite, full tiling, plumbing and electrics updates)", rng(5500, 7000), rng(7000, 9500), rng(12000, 18000)),
])}
<p>These assume a typical UK bathroom of about 3.5 to 4.5 square metres, kept in broadly the same layout, including labour, materials and removing the old fittings.</p>
<h2>What usually costs extra</h2>
<ul><li>Moving the toilet or soil stack, or changing the room's layout</li>
<li>Structural work, new windows and underfloor heating</li>
<li>Specialist finishes such as microcement</li>
<li>Skip hire where charged separately, surveys and design fees</li></ul>
<h2>How to compare bathroom quotes</h2>
<ul><li>Check whether the quote includes supplying the suite and tiles, or only fitting them.</li>
<li>Look for removal and disposal of the old bathroom, making good, and decoration.</li>
<li>Ask how long the bathroom will be out of use, especially if it's your only one.</li>
<li>Electrical work in a bathroom must be certified. Ask who will do it and whether a certificate is included.</li></ul>''',
      [("Checkatrade, new bathroom cost guide (March 2026)", "https://www.checkatrade.com/blog/cost-guides/new-bathroom-cost/"),
       ("Homebuilding & Renovating, bathroom cost guide (November 2024)", "https://www.homebuilding.co.uk/")],
      [("How long does a bathroom refit take?", "Most full bathroom refits in the same layout take one to two weeks on site."),
       ("Is a shower room cheaper than a bathroom?", "Often a little, because there's no bath, but a walk-in shower with a wet-room floor can cost as much as a bath, or more."),
       ("Are London bathrooms more expensive?", "Usually. Labour and waste disposal cost more in London, so expect quotes towards the top of each range.")],
      img=("bathroom", "A cream bathroom with a wooden vanity, walk-in shower and toilet"))

guide("plumber-cost-london", "How much does a plumber cost in London?", "Plumber cost",
      "Typical 2026 prices for small plumbing jobs, radiator replacements and bigger plumbing upgrades, and what to ask before you book a plumber.",
      "Small plumbing jobs, such as replacing a tap or fixing a leak, usually cost between £150 and £1,000 for a visit, depending on how much there is to do. Bigger upgrades, such as replacing several radiators, typically cost £600 to £4,000.",
      f'''<h2>Typical costs</h2>
{price_table([
    ("Small jobs in one visit (tap, leak, radiator valve)", rng(150, 450), rng(200, 700), rng(300, 1000)),
    ("Bigger upgrades (e.g. replacing several radiators)", rng(600, 1500), rng(900, 2500), rng(1500, 4000)),
], headers=("Type of job", "Basic", "Typical", "Higher spec"))}
<p>For reference, published guides put a kitchen tap replacement at around £140 to £240, replacing a radiator at around £200 to £300, and a plumber's day rate at around £350.</p>
<h2>What usually costs extra</h2>
<ul><li>Emergency and out-of-hours call-outs</li>
<li>New appliances or radiators, if you're not supplying them</li>
<li>Making good walls and floors beyond small patches</li>
<li>Boilers and gas work, which need a Gas Safe registered engineer</li></ul>
<h2>Before you book</h2>
<ul><li>Group small jobs into one visit. Most plumbers charge for their time from arrival, so one longer visit costs less than several short ones.</li>
<li>Ask whether the price is fixed or by the hour, and whether parts and VAT are included.</li>
<li>For anything involving gas, check the engineer's Gas Safe registration. On RenoWiseIQ, contractors offering gas work must have it.</li></ul>''',
      [("Checkatrade, plumber cost guide (2026)", "https://www.checkatrade.com/blog/cost-guides/plumber-cost/")],
      [("How much does a plumber charge per hour in London?", "London plumbers often charge more than the UK average. Many quote a minimum call-out or half-day charge rather than a pure hourly rate, so ask how they charge before booking."),
       ("Can a plumber fit a boiler?", "Only if they are Gas Safe registered. Always check the registration number for any gas work.")],
      img=("worktop-samples", "Wood, stone and tile samples laid out on a kitchen worktop"))

guide("electrician-cost-london", "How much does an electrician cost in London?", "Electrician cost",
      "Typical 2026 prices for small electrical jobs, a new consumer unit and a full house rewire, and what certificates you should get.",
      "Small electrical jobs, such as adding a couple of sockets, usually cost £150 to £1,000. Bigger jobs, such as a new consumer unit with testing, typically cost £600 to £4,000, and a full rewire of a typical 3-bedroom house starts at around £4,450.",
      f'''<h2>Typical costs</h2>
{price_table([
    ("Small jobs in one visit (e.g. two or three extra sockets)", rng(150, 450), rng(200, 700), rng(300, 1000)),
    ("Bigger jobs (e.g. new consumer unit with testing and certificate)", rng(600, 1500), rng(900, 2500), rng(1500, 4000)),
    ("Full rewire, typical 3-bedroom house (excludes VAT)", rng(4450, 6000), rng(5500, 7000), rng(6500, 9500)),
], headers=("Type of job", "Basic", "Typical", "Higher spec"))}
<p>The full rewire figures come from a 2023 guide and exclude VAT, so current prices are likely to be higher. A rewire includes removing old wiring, new wiring and standard accessories, a new consumer unit, minor making good, testing and certification.</p>
<h2>What usually costs extra</h2>
<ul><li>Replastering and redecorating after a rewire</li>
<li>Lifting and refitting carpets and floorboards</li>
<li>Extra circuits, outdoor sockets, smart lighting and EV chargers</li>
<li>Emergency and out-of-hours call-outs</li></ul>
<h2>Certificates you should get</h2>
<p>Notifiable electrical work, such as a new consumer unit, a new circuit or work in a bathroom, must be certified under the building regulations. A registered electrician (for example with NICEIC or NAPIT) can self-certify the work and you should receive a certificate. On RenoWiseIQ, contractors offering notifiable electrical work must give their NICEIC or NAPIT number, which we check.</p>''',
      [("Checkatrade, plumbing and electrical cost guides (2026)", "https://www.checkatrade.com/blog/cost-guides/plumber-cost/"),
       ("Checkatrade, rewire cost guide (March 2023)", "https://www.checkatrade.com/blog/cost-guides/rewire-house-cost/")],
      [("How long does a full rewire take?", "A typical 3-bedroom house takes around one to two weeks, and it's disruptive, so many people plan it before redecorating."),
       ("Do I need an electrical certificate?", "For notifiable work, yes. Ask for an Electrical Installation Certificate or Minor Works Certificate, and keep it with your house documents.")],
      vat_note=" and, unless stated otherwise, VAT",
      img=("living-room-garden", "A living room with lamps, sofas and garden doors"))

page("/cost-guides/", "Cost guides", "Free renovation cost guides for UK homeowners: new kitchens, new bathrooms, plumbers and electricians, with typical 2026 price ranges.",
     crumbs=[("Cost guides", None)],
     body=f'''
<article class="page"><div class="wrap">
<h1>Renovation cost guides</h1>
<p class="lead">Typical 2026 prices for common home projects, with what's included and what usually costs extra. For a range that fits your own home, use the free estimate in the app.</p>
GUIDE_CARDS

{app_band("Get a free estimate for your own project", "Tell the Advisor about your home and your plans.", "Get a free estimate")}
</div></article>
''')

# ---------------------------------------------------------------- About
page("/about/", "About and contact", "Who runs RenoWiseIQ, why it exists and how to get in touch.",
     crumbs=[("About and contact", None)],
     body=f'''
<article class="page"><div class="wrap narrow">
<h1>About RenoWiseIQ</h1>
<p class="lead">RenoWiseIQ exists to help homeowners avoid expensive renovation mistakes, and to help good contractors win work fairly.</p>
{photo("living-room-fireplace", "A bright living room with a fireplace, sofas and tall sash windows", "photo wide", eager=True)}
<p>Renovating is one of the biggest things most people spend money on, yet it's hard to know what a job should cost, whether a quote is complete, or who to trust. RenoWiseIQ brings those answers together: realistic price ranges, plain-English quote checks (coming soon), and contractors whose checks and track record are out in the open.</p>
<p>We're starting with a pilot in London, focused on new kitchens, new bathrooms, general plumbing and general electrical work, so we can get the experience right for homeowners and contractors before we grow.</p>
<h2>Contact</h2>
<p>Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Company information</h2>
<p>{OPERATOR}. We are registered with the Information Commissioner's Office, registration number ZC326215.</p>
{app_band()}
</div></article>
''')

# ---------------------------------------------------------------- Website privacy
page("/privacy/", "Website privacy", "How this website handles your data: no cookies, only anonymous visitor counts. The full RenoWiseIQ privacy notice is in the app.",
     crumbs=[("Website privacy", None)],
     body=f'''
<article class="page"><div class="wrap narrow">
<h1>Website privacy</h1>
<p class="meta">Updated {UPDATED_TEXT}</p>
<p>This page covers renowiseiq.com, the information website you are reading now.</p>
<ul>
<li><strong>No cookies.</strong> This website does not set cookies and has no advertising trackers.</li>
<li><strong>Anonymous visitor counts.</strong> We use Umami, a cookieless analytics service, to count visits and see which pages are useful. It records the page, the referring website, browser, device type and country. It does not store your IP address, does not use cookies and does not follow you across other websites.</li>
<li><strong>No forms.</strong> This website does not ask for any personal information.</li>
<li><strong>Server logs.</strong> Like any website, our hosting provider may briefly keep standard technical logs (such as IP address and pages requested) to run and protect the service.</li>
<li><strong>Fonts and images</strong> are served from this website, not from third parties.</li>
</ul>
<p>When you use the RenoWiseIQ app at <a href="{APP}">app.renowiseiq.com</a>, our full privacy notice applies. You can read it in the app under Help and info, then Privacy notice.</p>
<p>The data controller is {OPERATOR}, registered with the Information Commissioner's Office (ZC326215). Questions: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div></article>
''')

# ---------------------------------------------------------------- How scores work
page("/how-scores-work/", "How contractor scores work", "How RenoWiseIQ works out a contractor's Track record score from homeowner reviews and facts the app records, and the rules that keep it fair.",
     crumbs=[("How scores work", None)],
     body=f'''
<article class="page"><div class="wrap narrow">
<h1>How contractor scores work</h1>
<p class="meta">Updated 16 December 2026</p>
<p>Every contractor builds a <strong>Track record</strong> score out of 5. It mixes what homeowners say with facts the app records, so a good score has to be earned on real jobs. Until a contractor has 3 reviewed jobs they show <strong>"New to RenoWiseIQ"</strong> instead of a score, so one early review cannot make or break them. New contractors appear in the list beside scored ones, with their checks shown.</p>

<h2>Only real jobs count</h2>
<p>Only a homeowner who booked a contractor through RenoWiseIQ, and whose job has finished, can leave a review. There is no time limit to leave one. Reviews of jobs done outside RenoWiseIQ are not accepted.</p>

<h2>What homeowners are asked</h2>
<ul>
<li><strong>Quality of work:</strong> how happy they are with the finished work.</li>
<li><strong>Price honesty:</strong> whether the final price matched the quote, with any extras explained and agreed first.</li>
<li><strong>Timekeeping:</strong> whether the contractor turned up and finished when they said.</li>
<li><strong>Communication:</strong> whether they kept the homeowner updated.</li>
<li><strong>Tidiness and care:</strong> whether they looked after the home and cleared up.</li>
<li><strong>Would you recommend them?</strong> Yes or no.</li>
</ul>
<p>Homeowners can add a written comment. We check comments before they appear, to remove personal details and abuse. Contractors can post one public reply to each review.</p>

<h2>What the app records</h2>
<ul>
<li><strong>Kept to quote:</strong> the final price compared with the quote plus any changes both sides agreed in the app.</li>
<li><strong>Finished on time:</strong> the finish date compared with the planned date. Delays the homeowner caused do not count.</li>
<li><strong>Jobs completed:</strong> jobs finished, compared with booked jobs the contractor dropped.</li>
<li><strong>Replies:</strong> how often the contractor answers a quote request within 2 working days.</li>
</ul>

<h2>How it adds up</h2>
<p>A little over half the score comes from what homeowners say, with quality of work counting most. The rest comes from what the app records, with keeping to the quote counting most. We publish this so contractors know exactly what earns a good score.</p>
<ul>
<li><strong>New contractors</strong> show "New to RenoWiseIQ" until they have 3 reviewed jobs, so one early review cannot make or break them.</li>
<li><strong>A few reviews are pulled towards the average.</strong> Two perfect jobs do not outrank forty very good ones.</li>
<li><strong>Recent work counts most.</strong> Jobs from the last 12 months count in full, jobs from 12 to 24 months ago count half, and older jobs drop out.</li>
<li>Cards show the score with the facts behind it, for example "4.6 from 23 jobs · 96% would recommend · kept to quote on 21 of 23".</li>
</ul>

<h2>Fair reviews on both sides</h2>
<p>Contractors also rate the homeowner on a clear brief, paying on time, access and communication. Homeowner ratings are only shown to contractors, never in public.</p>
<p>Neither side can see the other's review until both have been left, or 14 days have passed. Reviews can be changed for 14 days, until the other side's review is shown. If a job is in dispute, its reviews wait until the dispute is settled.</p>

<h2>Plays fair</h2>
<p>RenoWiseIQ is free for homeowners. Once fees start after the London pilot, contractors pay a small fee on jobs they win here; during the pilot founding contractors pay nothing. Taking a job away from RenoWiseIQ to avoid that fee breaks our rules. We look for warning signs, but we only act on clear evidence, and the contractor can always give their side first.</p>
<ul>
<li><strong>Phone numbers and email addresses</strong> are hidden in messages until a quote is accepted.</li>
<li><strong>First confirmed breach:</strong> a written warning, and the fee is still charged on the job.</li>
<li><strong>Second confirmed breach within 12 months:</strong> the profile shows "Plays fair: not met" for 6 months, the score drops by 1 star for that time, and the contractor cannot buy promoted placements.</li>
<li><strong>Third breach, or a serious one:</strong> the contractor is removed from RenoWiseIQ.</li>
</ul>

<h2>Closing jobs</h2>
<p>When a job's planned finish date is more than a month past, we ask the homeowner how it ended: finished (with the final price), did not go ahead, or still going (with a new date). Until they answer, they cannot ask for new quotes. Free estimates are always available. If the contractor disagrees, we look at it ourselves.</p>

<p>The full rules are in our <a href="/terms/">terms of use</a>. Questions: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div></article>
''')

# ---------------------------------------------------------------- Legal pages
TERMS_VERSION = "14 December 2026"

page("/terms/", "Terms of use", "The terms for using RenoWiseIQ as a homeowner or a contractor, in plain English.",
     crumbs=[("Terms of use", None)],
     body=f'''
<article class="page"><div class="wrap narrow">
<h1>Terms of use</h1>
<p class="meta">Version {TERMS_VERSION}</p>
<p>These terms apply when you use the RenoWiseIQ app at <a href="{APP}">app.renowiseiq.com</a> as a homeowner or a contractor. RenoWiseIQ is a sole trader business based in the UK (ICO registration ZC326215). Contact us at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<p>They are written in plain English on purpose. They work together with:</p>
<ul>
<li><a href="/contractor-terms/">Contractor terms</a> (for contractors only, including fees and how listings are ordered)</li>
<li><a href="/how-scores-work/">How scores work</a></li>
<li><a href="/review-policy/">Review policy</a></li>
<li><a href="/refunds/">Cancellations and refunds</a></li>
<li><a href="/complaints/">Complaints and disputes</a></li>
<li>The privacy notice in the app, under Help and info</li>
</ul>

<h2>1. What RenoWiseIQ does, and what it does not do</h2>
<p>RenoWiseIQ gives homeowners free cost estimates and quote checks, and introduces them to contractors. Contractors use it to find work, send quotes and build their reputation.</p>
<ul>
<li><strong>We introduce; we do not build.</strong> Any contract for building work is between the homeowner and the contractor. We are not a party to it, we do not carry out, supervise or inspect work, and we do not guarantee any contractor's work, prices or conduct.</li>
<li><strong>Checks are limited and dated.</strong> Each badge says exactly what was checked and when, for example an ID check, a Companies House check or a Gas Safe number. A badge is not a recommendation, and things can change after the date shown. Check that a contractor is right for your job before you hire them.</li>
<li><strong>Estimates and quote checks are guidance.</strong> They are based on published price ranges and on quotes shared through RenoWiseIQ, and they always say which. They are not a survey, a valuation, or legal, financial or professional advice.</li>
</ul>

<h2>2. Your account</h2>
<ul>
<li>You must be 18 or over and give accurate details.</li>
<li>An email address can be a homeowner account or a contractor account, not both.</li>
<li>Keep your sign-in details private. Tell us straight away if you think someone else has used your account.</li>
<li>You must accept these terms before using your account. If we make an important change, we will tell you and ask you to accept the new version.</li>
</ul>

<h2>3. Rules everyone must follow</h2>
<p>You must not:</p>
<ul>
<li>give false or misleading information in projects, quotes, messages, completion details or reviews;</li>
<li>threaten, harass, abuse or discriminate against anyone;</li>
<li>post fake reviews, review your own business, or offer or accept anything in return for a review;</li>
<li>arrange work found through RenoWiseIQ outside the app to avoid the contractor fee, or share contact details before a quote is accepted;</li>
<li>upload anything unlawful, harmful, or that you do not have the right to share, including other people's personal details;</li>
<li>try to get into accounts or data that are not yours, copy the service in bulk, or interfere with how it works;</li>
<li>open a new account after we have closed yours, or use someone else's account.</li>
</ul>

<h2>4. Homeowners</h2>
<ul>
<li>Using RenoWiseIQ is free for homeowners. If we ever offer a paid extra, you will see the price and accept it before paying anything.</li>
<li>When a job you agreed through RenoWiseIQ ends, please tell us how it ended. If the planned finish date is more than a month past and you have not told us, you cannot ask for new quotes until you do. Free estimates are always available.</li>
<li>Your reviews must describe your own experience of the job.</li>
</ul>

<h2>5. Contractors</h2>
<p>If you use RenoWiseIQ as a contractor, the <a href="/contractor-terms/">contractor terms</a> also apply. They cover listing, quotes, the success fee, promoted placements and what happens if we restrict your account.</p>

<h2>6. Reviews and scores</h2>
<p>Only finished jobs booked through RenoWiseIQ can be reviewed. We keep genuine reviews up, whether good or bad. What we remove, and how to complain about a review, is in the <a href="/review-policy/">review policy</a>. <a href="/how-scores-work/">How scores work</a> explains the Track record score and homeowner ratings.</p>

<h2>7. If you break these rules</h2>
<p>We act on clear evidence, not suspicion, and we normally ask for your side first. Depending on how serious it is, we may:</p>
<ul>
<li>send a written warning;</li>
<li>remove content that breaks these terms;</li>
<li>limit what you can do, for example asking for new quotes or being shown in search;</li>
<li>suspend your account while we look into it, if we need to protect other people;</li>
<li>close your account, and refuse a new one.</li>
</ul>
<p>We will tell you what we did and why, unless the law stops us or telling you would put someone at risk. You can ask us to look again by emailing <a href="mailto:{EMAIL}">{EMAIL}</a> within 30 days; someone who was not involved in the first decision will review it where we can. If we got it wrong, we will put things right. Contractors have extra notice rights in the contractor terms.</p>
<p>We never refuse or close an account because of who someone is, such as their age, disability, race, religion, sex, sexual orientation or other protected characteristic. We act only on what people do.</p>
<p>To stop people coming back after we have closed their account for serious or repeated breaches, we keep a short record (such as the email address, phone number and, for contractors, the ID check result). The privacy notice explains this and how long we keep it.</p>

<h2>8. Disputes between homeowners and contractors</h2>
<p>If you disagree about the work, whether a job finished, or the final price, start by talking to each other. If that does not work, our free <a href="/complaints/">help with disputes</a> can look at the messages, quotes and photos in the app and give a view. We cannot decide legal claims about the work itself: those stay between you and the other party, and we point you to the right next step.</p>

<h2>9. Our responsibility to you</h2>
<ul>
<li>We will provide our service with reasonable care and skill. If a paid service we provide is faulty, we will put it right or refund it, as set out in <a href="/refunds/">cancellations and refunds</a>.</li>
<li>We are not responsible for the work, goods, advice, prices or conduct of contractors or homeowners, or for losses caused by relying on an estimate or quote check instead of getting a quote, a survey or professional advice.</li>
<li>We are not responsible for losses we could not reasonably have foreseen, or for business losses suffered by homeowners.</li>
<li>Apart from the things below, our total responsibility to a homeowner is limited to the greater of £100 or what you paid us in the 12 months before the problem.</li>
<li>Nothing in these terms limits our responsibility for death or personal injury caused by our negligence, for fraud, or for anything else the law does not let us limit. Nothing affects your legal rights as a consumer.</li>
</ul>

<h2>10. The service itself</h2>
<p>We work hard to keep RenoWiseIQ available and accurate, but we may change, pause or stop parts of it, for example to fix problems or improve it. During the London pilot some features are new and may change quickly. If we stop a service you have paid for, we will refund the part you have not used.</p>

<h2>11. Your data</h2>
<p>How we use personal data is explained in the privacy notice in the app, under Help and info.</p>

<h2>12. Closing your account</h2>
<p>You can close your account at any time from Help and info. Fees already due must still be paid. Reviews you have left may stay, without your name, so that other people's scores stay fair.</p>

<h2>13. Changes and law</h2>
<p>We may update these terms. We will tell you about important changes before they apply, and ask you to accept them. These terms are governed by the law of England and Wales. If you live in Scotland or Northern Ireland, you can also bring a claim in your local courts.</p>

<h2>14. Business details</h2>
<p>RenoWiseIQ is a sole trader business based in the UK. Registered business address, for legal notices only: 10 Avondale, Truro Road, London, N22 8DP. For anything else, please email <a href="mailto:{EMAIL}">{EMAIL}</a>, which is the fastest way to reach us.</p>
</div></article>
''')

page("/contractor-terms/", "Contractor terms", "The extra terms for contractors on RenoWiseIQ: listing, quotes, the success fee, promoted placements and account decisions.",
     crumbs=[("Terms of use", "/terms/"), ("Contractor terms", None)],
     body=f'''
<article class="page"><div class="wrap narrow">
<h1>Contractor terms</h1>
<p class="meta">Version {TERMS_VERSION}</p>
<p>These terms apply to businesses using RenoWiseIQ as a contractor, together with the <a href="/terms/">terms of use</a>. RenoWiseIQ is a sole trader business based in the UK. You use RenoWiseIQ as a business, not as a consumer.</p>

<h2>1. Getting listed</h2>
<ul>
<li>To be listed you must pass an ID check (run by Didit) and confirm a business email, a UK phone number and a UK postcode.</li>
<li>Gas work needs Gas Safe registration. Notifiable electrical work needs registration with an approved scheme such as NICEIC or NAPIT. We check these before listing you for that work, usually within a working day.</li>
<li>Other checks, such as Companies House, insurance or a CCJ report you upload, are optional. Each shows as a badge with its date.</li>
<li>You must keep your details, registrations and insurance up to date, and tell us if anything changes.</li>
</ul>

<h2>2. How the contractor list is ordered</h2>
<p>Homeowners see contractors who do the trade they need. The main list is ordered by:</p>
<ol>
<li>distance between the homeowner's postcode and your business postcode (nearest first); then</li>
<li>your Track record score, explained in <a href="/how-scores-work/">How scores work</a>.</li>
</ol>
<p>Homeowners can change the order. <strong>Featured</strong> placements, when offered, appear in a separate row clearly labelled "Featured", with no more than 3 per trade and area. Paying for Featured never changes your score, your badges or your place in the main list. Only contractors in good standing (ID checked, "Plays fair" met, and a Track record of at least 4.0 or "New") can be Featured.</p>

<h2>3. Quotes</h2>
<ul>
<li>Quotes must be genuine and include the whole price of the job you are quoting for, with VAT shown clearly.</li>
<li>Changes to the price must be agreed with the homeowner in the app, so both sides have a record.</li>
<li>The quote helper is free for quotes you send to homeowners through RenoWiseIQ. If we offer it for quotes to your own customers outside RenoWiseIQ, the price will be shown before you buy.</li>
</ul>

<h2>4. The success fee</h2>
<ul>
<li>Joining, being listed, seeing jobs and quoting are free. During the London pilot, founding contractors pay no fees.</li>
<li>When fees start, the fee is charged only on jobs you win through RenoWiseIQ: <strong>1% of the agreed job value, with a £3 minimum and capped at £300 per job</strong>. The job value is the total price you and the homeowner agree for the whole job (labour and materials together), excluding VAT, plus any price changes you both agree in the app. This is our founding contractor rate; founding contractors keep it for 24 months from when fees start.</li>
<li>The fee is fixed when the homeowner accepts your quote. Agreed price changes in the app change it; nothing else does.</li>
<li><strong>When the fee becomes due.</strong> If you confirm the job is finished, the fee is due straight away at the price you confirm. If the homeowner confirms first, you have 7 days to confirm, or to tell us the job is not finished; after 7 days with no reply the fee is due at the homeowner's price. If nobody confirms, we treat the job as finished on the start date plus the duration you quoted (capped at 1.5 times what is typical for that kind of job) plus 14 days, and we remind you both 7 days before. You can extend a job up to twice, by up to 60 days. A dispute pauses the clock while we look at it. If the job is cancelled before work starts, no fee is due.</li>
<li>We send one statement a month. You will be asked to give us a payment method (card or Direct Debit) and agree we may collect fees from it.</li>
<li><strong>If a payment fails.</strong> We will tell you and retry over 7 days. After that, new quote requests are paused until the balance is paid; jobs you have already agreed carry on. If you cancel your card or Direct Debit while you owe us money, the pause starts at once. If the balance is still unpaid after 90 days, your account is removed. You can ask to be reinstated once you have paid what you owe; we decide each request and give our reasons. You can appeal through <a href="/complaints/">complaints</a>.</li>
<li><strong>Introductions:</strong> the fee is also due on work you agree with a homeowner you met through RenoWiseIQ within 12 months of the introduction, wherever that work is agreed.</li>
<li>We will give at least 30 days' notice before changing the fee or any other part of these terms. A change never applies to jobs already accepted. If you do not agree to a change, you can close your account before it applies.</li>
</ul>

<h2>5. Plays fair</h2>
<p>RenoWiseIQ is free for homeowners. Once fees start after the London pilot, contractors pay a small fee on jobs they win; during the pilot founding contractors pay nothing. Taking a job outside RenoWiseIQ to avoid the fee breaks these terms. The steps we take are set out in <a href="/how-scores-work/">How scores work</a>: a warning first, then "Plays fair: not met" for 6 months, then removal. We act only on clear evidence and ask for your side first.</p>

<h2>6. Restricting, suspending or closing your account</h2>
<ul>
<li>If we restrict or suspend your account or any of your listings, we will give you a written statement of the reasons when it takes effect.</li>
<li>If we decide to close your account, we will give you the reasons in writing <strong>at least 30 days before</strong> it closes, unless the law requires us to act sooner, there is an urgent risk to homeowners, or you have repeatedly broken these terms.</li>
<li>You can reply with the facts through our complaints process. If we got it wrong, we will reinstate you without delay.</li>
</ul>

<h2>7. Complaints</h2>
<p>Email <a href="mailto:{EMAIL}">{EMAIL}</a> with "Contractor complaint" in the subject. We will acknowledge it within 2 working days, and aim to give you our answer within 14 days. More detail is on <a href="/complaints/">complaints and disputes</a>.</p>

<h2>8. Our responsibility to you</h2>
<p>We provide the service with reasonable care and skill. We do not promise any number of leads or jobs. We are not responsible for loss of profit, business or opportunity. Our total responsibility to you in any 12 months is limited to the greater of £500 or the fees you paid us in that time. Nothing limits responsibility for death or personal injury caused by negligence, for fraud, or anything else the law does not let us limit.</p>

<h2>9. Your data and content</h2>
<p>You keep ownership of the photos, documents and text you upload. You let us show them on RenoWiseIQ to run the service. You can download a copy of your data from Help and info. When you close your account we remove your listing; finished-job records and reviews stay, as explained in the privacy notice.</p>
</div></article>
''')

page("/review-policy/", "Review policy", "How RenoWiseIQ keeps reviews genuine, what we remove, and how to complain about a review.",
     crumbs=[("Terms of use", "/terms/"), ("Review policy", None)],
     body=f'''
<article class="page"><div class="wrap narrow">
<h1>Review policy</h1>
<p class="meta">Version {TERMS_VERSION}</p>
<p>Reviews are only useful if people can trust them. This is how we keep them honest.</p>

<h2>Who can review</h2>
<ul>
<li>Only a homeowner who booked a contractor through RenoWiseIQ can review that contractor, and only for that job.</li>
<li>Contractors rate homeowners too. Those ratings are only shown to other contractors.</li>
<li>Neither side sees the other's review until both are in, or 14 days have passed.</li>
<li>Nobody can buy reviews, swap them, review their own business, or be paid for a review. We never pay for reviews or offer anything for a good one.</li>
</ul>

<h2>We keep genuine reviews, good or bad</h2>
<p>We do not hide, delay or reorder reviews because they are negative, and we never let contractors pay to remove them. A contractor can post one public reply to each review.</p>

<h2>What we remove</h2>
<p>We check written comments before they appear, and may remove or edit out parts that:</p>
<ul>
<li>are not about a genuine job through RenoWiseIQ, or are not the reviewer's own experience;</li>
<li>contain personal details such as phone numbers, addresses or other people's names;</li>
<li>are abusive, threatening, discriminatory or unlawful;</li>
<li>are about something unrelated to the job.</li>
</ul>
<p>If we remove a review, we tell the person who wrote it why.</p>

<h2>If a job is in dispute</h2>
<p>If the homeowner and contractor disagree about whether a job finished or its final price, reviews for that job wait until the dispute is settled.</p>

<h2>If you think a review is untrue or defamatory</h2>
<p>Email <a href="mailto:{EMAIL}">{EMAIL}</a> with "Review complaint" in the subject. Tell us:</p>
<ul>
<li>your name and email address;</li>
<li>which review it is, and which words you object to;</li>
<li>why you think they are untrue or harmful, including the facts as you see them.</li>
</ul>
<p>Within 2 working days we will pass your complaint to the reviewer (without your contact details unless you agree) and ask them to respond within 5 days. If they do not respond, or agree to remove it, we remove it. If they stand by it, we tell you and leave it up, and you can take it further with them directly. This follows the process the Defamation (Operators of Websites) Regulations 2013 set out for websites.</p>
</div></article>
''')

page("/refunds/", "Cancellations and refunds", "How cancellations and refunds work for RenoWiseIQ paid services.",
     crumbs=[("Terms of use", "/terms/"), ("Cancellations and refunds", None)],
     body=f'''
<article class="page"><div class="wrap narrow">
<h1>Cancellations and refunds</h1>
<p class="meta">Version {TERMS_VERSION}</p>
<p><strong>During the London pilot, everything is free.</strong> No one is charged. When paid services start, these rules apply, and you will always see the price and these rules before you pay.</p>

<h2>Quote check credits (homeowners)</h2>
<ul>
<li>You can cancel and get a full refund for unused credits within 14 days of buying them.</li>
<li>When you use a credit, the check starts straight away. We ask you to agree to that before you start, and once a check has started you cannot cancel that credit.</li>
<li>If a check is faulty, for example it misread your quote, we will run it again free or refund that credit.</li>
<li>Unused credits last 12 months from purchase.</li>
</ul>

<h2>Success fee (contractors)</h2>
<ul>
<li>No fee is due if a job is cancelled before work starts.</li>
<li>If you and the homeowner agree a lower price in the app, the fee goes down to match.</li>
<li>If you think a fee is wrong, tell us within 30 days of the statement and we will look at it.</li>
</ul>

<h2>Featured placements (contractors)</h2>
<p>You can cancel at any time. It stops at the end of the period you have paid for. We do not refund days already shown, unless Featured did not work because of a fault on our side.</p>

<h2>How to ask</h2>
<p>Email <a href="mailto:{EMAIL}">{EMAIL}</a> from your account's email address. Refunds go back to the card or method you paid with, normally within 14 days.</p>
</div></article>
''')

page("/complaints/", "Complaints and disputes", "How to complain to RenoWiseIQ, and how we help when a homeowner and contractor disagree.",
     crumbs=[("Terms of use", "/terms/"), ("Complaints and disputes", None)],
     body=f'''
<article class="page"><div class="wrap narrow">
<h1>Complaints and disputes</h1>
<p class="meta">Version {TERMS_VERSION}</p>
<p>You can write to us by email at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

<h2>Complaints about RenoWiseIQ</h2>
<p>Email <a href="mailto:{EMAIL}">{EMAIL}</a> with "Complaint" in the subject and tell us what happened and what you would like us to do. We will acknowledge it within 2 working days and aim to give you a full answer within 14 days. If we need longer, we will tell you why.</p>
<p>Complaints about a decision on your account (a warning, restriction, suspension or closure) are reviewed again, by someone who was not involved in the first decision where we can.</p>

<h2>When a homeowner and contractor disagree</h2>
<p>The building contract is between the homeowner and the contractor, so they are responsible for sorting out problems with the work. We can help:</p>
<ol>
<li><strong>Talk first.</strong> Use messages in the app, so there is a record.</li>
<li><strong>Ask us to help.</strong> Press "Report a problem" on the job, or email us. We will look at the quote, agreed changes, messages and photos, and give both sides our view. This is free and voluntary. It is not a legal decision.</li>
<li><strong>Take it further.</strong> If the contractor belongs to a trade body or scheme (for example Gas Safe, NICEIC, NAPIT or TrustMark), it may offer a complaints or dispute service. Citizens Advice can help homeowners with next steps, and claims up to £10,000 can go to the small claims court in England and Wales.</li>
</ol>
<p>While a job is in dispute, reviews for it wait, and we may pause any fee on it until it is settled.</p>

<h2>Reporting unsafe or illegal content</h2>
<p>If you see something on RenoWiseIQ that is illegal, unsafe or a scam, email us with "Report" in the subject and a link or description. We review reports as a priority and remove illegal content as soon as we know about it.</p>
</div></article>
''')

# ---------------------------------------------------------------- 404
page("/404.html", "Page not found", "This page could not be found.",
     body=f'''
<article class="page"><div class="wrap narrow">
<h1>Sorry, we can't find that page</h1>
<p>It may have moved. Try the <a href="/">home page</a> or the <a href="/cost-guides/">cost guides</a>, or go straight to the app.</p>
<p><a class="btn" href="{APP}">Open the app</a></p>
</div></article>
''')


# ================================================================ Render
def render(p):
    title = p["full_title"] or f'{p["title"]} | RenoWiseIQ'
    url = DOMAIN + (p["path"] if p["path"] != "/404.html" else "/")
    nav = "".join(
        f'<a href="{h}"{" aria-current=page" if p["path"].startswith(h) else ""}>{t}</a>' for h, t in NAV
    )
    crumbs = ""
    schema = list(p["schema"])
    if p["crumbs"]:
        parts = ['<a href="/">Home</a>']
        items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": DOMAIN + "/"}]
        for i, (name, href) in enumerate(p["crumbs"], start=2):
            parts.append(f'<a href="{href}">{escape(name)}</a>' if href else f'<span aria-current="page">{escape(name)}</span>')
            items.append({"@type": "ListItem", "position": i, "name": name, "item": DOMAIN + (href or p["path"])})
        crumbs = f'<nav class="crumbs wrap" aria-label="Breadcrumb">{" › ".join(parts)}</nav>'
        schema.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items})
    ld = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schema)
    robots = '<meta name="robots" content="noindex">' if p["path"] == "/404.html" else ""
    return f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(p["description"])}">
{robots}<link rel="canonical" href="{url}">
<meta name="theme-color" content="#242f19">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="icon" type="image/png" sizes="512x512" href="/favicon.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="{p["ptype"]}">
<meta property="og:site_name" content="RenoWiseIQ">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(p["description"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}/assets/img/share.png">
<meta property="og:locale" content="en_GB">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css">
<script defer src="https://cloud.umami.is/script.js" data-website-id="53c6aca5-b444-4759-bb88-d0c67ea6feda" data-domains="renowiseiq.com,www.renowiseiq.com"></script>
{ld}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap">
<a class="brand" href="/"><span class="word">RenoWiseIQ</span><span class="tag">Plan wisely. Renovate confidently.</span></a>
<button class="menu-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
<nav class="nav" id="site-nav" aria-label="Main">{nav}<a class="btn small" href="{APP}">Open the app</a></nav>
</div></header>
{crumbs}
<main id="main">
{p["body"]}
</main>
<footer class="site-footer"><div class="wrap">
<div class="cols">
<div><div class="word">RenoWiseIQ</div><p>Plan wisely. Renovate confidently.</p><p><a href="{APP}">Open the app</a></p></div>
<div><h2>Homeowners</h2><ul><li><a href="/homeowners/">How it works</a></li><li><a href="/cost-guides/">Cost guides</a></li><li><a href="/contractor-checks/">Contractor checks</a></li></ul></div>
<div><h2>Contractors</h2><ul><li><a href="/contractors/">Join as a contractor</a></li><li><a href="/pricing/">Pricing</a></li><li><a href="/faqs/">FAQs</a></li></ul></div>
<div><h2>RenoWiseIQ</h2><ul><li><a href="/about/">About and contact</a></li><li><a href="/how-scores-work/">How scores work</a></li><li><a href="/terms/">Terms of use</a></li><li><a href="/contractor-terms/">Contractor terms</a></li><li><a href="/review-policy/">Review policy</a></li><li><a href="/refunds/">Refunds</a></li><li><a href="/complaints/">Complaints</a></li><li><a href="/privacy/">Website privacy</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li></ul></div>
</div>
<p class="legal">© 2026 RenoWiseIQ. ICO registration ZC326215.</p>
</div></footer>
<script>
(function(){{var b=document.querySelector('.menu-toggle'),n=document.getElementById('site-nav');if(!b)return;b.addEventListener('click',function(){{var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o?'true':'false');}});}})();
</script>
</body>
</html>
'''


def guide_cards():
    out = []
    for path, short, desc, img in GUIDES:
        pic = photo(img[0], img[1], "card-photo") if img else ""
        out.append(f'<a class="card guide-card" href="{path}">{pic}<div class="card-body"><h3>{escape(short)}</h3><p>{escape(desc)}</p></div></a>')
    return '<div class="cards guides">' + "".join(out) + "</div>"


def main():
    for p in PAGES:
        p["body"] = p["body"].replace("GUIDE_CARDS", guide_cards())
    urls = []
    for p in PAGES:
        if p["path"].endswith(".html"):
            out = os.path.join(ROOT, p["path"].lstrip("/"))
        else:
            out = os.path.join(ROOT, p["path"].lstrip("/"), "index.html")
            urls.append(DOMAIN + p["path"])
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(render(p))
    sm = "".join(f"<url><loc>{u}</loc><lastmod>{UPDATED.isoformat()}</lastmod></url>" for u in urls)
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n')
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
    print(f"Built {len(PAGES)} pages into {os.path.normpath(ROOT)}")


if __name__ == "__main__":
    main()
