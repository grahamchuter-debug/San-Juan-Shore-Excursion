#!/usr/bin/env python3
"""Generate San Juan Shore Excursion static site files."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent.parent
DOMAIN = "https://sanjuanshoreexcursion.com"
SITE = "San Juan Shore Excursion"
DATE = "2026-06-05"
FONTS = (
    "https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;700"
    "&family=Source+Sans+3:wght@400;500;600;700&display=swap"
)
HERO_GRADIENT = (
    "linear-gradient(135deg, rgba(37, 99, 235, 0.75) 0%, "
    "rgba(249, 115, 22, 0.65) 50%, rgba(30, 58, 138, 0.55) 100%)"
)
ACCENT = "text-pr-300"

HOME_HERO = "images/hero-san-juan.png"
HOME_HERO_ALT = (
    "Colorful cobblestone street lined with pastel colonial buildings in Old San Juan Puerto Rico"
)
PORT_IMG = "images/san-juan-cruise-port.png"
PORT_ALT = (
    "San Juan cruise port piers with Puerto Rican flag on terminal and Old San Juan skyline "
    "across turquoise harbor water"
)
HISTORICAL_IMG = "images/historical-old-san-juan-tour.png"
HISTORICAL_ALT = (
    "Castillo San Felipe del Morro fortress and lighthouse on grassy esplanade "
    "under blue sky in Old San Juan Puerto Rico"
)
YUNQUE_IMG = "images/el-yunque-rainforest.png"
YUNQUE_ALT = (
    "La Coca Falls waterfall in El Yunque National Forest rainforest near San Juan Puerto Rico"
)
SNORKEL_IMG = "images/snorkel-adventure.png"
SNORKEL_ALT = (
    "Snorkelling over a coral reef with blue tang fish in clear turquoise water "
    "near San Juan Puerto Rico"
)
SEA_TREK_IMG = "images/sea-trek.png"
SEA_TREK_ALT = (
    "Underwater view during a Sea Trek excursion in clear turquoise Caribbean water "
    "with sunlight near San Juan Puerto Rico"
)
SCUBA_IMG = "images/discover-scuba.png"
SCUBA_ALT = "Discover scuba diving introductory lesson for cruise passengers in San Juan"
OLD_NEW_IMG = "images/old-and-new-san-juan-tour.png"
OLD_NEW_ALT = "Old and New San Juan sightseeing tour combining colonial streets and modern districts"
BEST_IMG = "images/best-san-juan-excursions.png"
BEST_ALT = "Best San Juan shore excursions for cruise passengers including Old San Juan and El Yunque"
ONE_DAY_IMG = "images/one-day-san-juan.png"
ONE_DAY_ALT = "One day itinerary exploring Old San Juan from a cruise ship port call"
JEWISH_IMG = "images/san-juan-jewish-tour.png"
JEWISH_ALT = "Jewish heritage walking tour sites in Old San Juan Puerto Rico"
PRIVATE_IMG = "images/private-san-juan-tours.png"
PRIVATE_ALT = "Private San Juan shore excursion with custom Old San Juan itinerary"
WALKING_IMG = "images/old-san-juan-walking.png"
WALKING_ALT = "Walking tour through colorful streets and fort walls of Old San Juan"
INTRO_IMG = "images/san-juan-intro.png"
INTRO_ALT = (
    "San Juan cruise port overview with El Morro fortress colorful Old San Juan "
    "streets and El Yunque rainforest excursions"
)

SHIP_ICON = (
    '<svg fill="none" viewBox="0 0 24 24" stroke="currentColor" aria-hidden="true">'
    '<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" '
    'd="M3 17h18M5 17l2-8h10l2 8M9 9l1-4h4l1 4"/></svg>'
)

PLACEHOLDER_PNG = (
    b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01"
    b"\x00\x00\x00\x01\x08\x06\x00\x00\x00\x1f\x15\xc4\x89"
    b"\x00\x00\x00\nIDATx\x9cc\x00\x01\x00\x00\x05\x00\x01\r\n"
    b"\xdb\x00\x00\x00\x00IEND\xaeB`\x82"
)

ALL_IMAGES = [
    HOME_HERO, PORT_IMG, HISTORICAL_IMG, YUNQUE_IMG, SNORKEL_IMG,
    SEA_TREK_IMG, SCUBA_IMG, OLD_NEW_IMG, BEST_IMG, ONE_DAY_IMG,
    JEWISH_IMG, PRIVATE_IMG, WALKING_IMG, INTRO_IMG,
]

SITEMAP_PAGES = [
    ("", "1.0", "weekly"),
    ("best-san-juan-shore-excursions.html", "0.9", "monthly"),
    ("san-juan-port-guide.html", "0.8", "monthly"),
    ("one-day-in-san-juan-from-a-cruise-ship.html", "0.8", "monthly"),
    ("old-san-juan-walking-guide.html", "0.8", "monthly"),
    ("is-san-juan-walkable-from-a-cruise-ship.html", "0.8", "monthly"),
    ("old-san-juan-vs-new-san-juan.html", "0.8", "monthly"),
    ("old-and-new-san-juan-tour.html", "0.9", "monthly"),
    ("historical-old-san-juan-tour.html", "0.9", "monthly"),
    ("el-yunque-rainforest-waterfall-hike.html", "0.9", "monthly"),
    ("snorkel-adventure.html", "0.8", "monthly"),
    ("sea-trek.html", "0.8", "monthly"),
    ("discover-scuba.html", "0.8", "monthly"),
    ("san-juan-jewish-tour.html", "0.8", "monthly"),
    ("private-old-and-new-san-juan.html", "0.8", "monthly"),
    ("private-walking-tour-old-san-juan.html", "0.8", "monthly"),
    ("private-post-cruise-old-and-new-san-juan-tour.html", "0.8", "monthly"),
]


def write(path: str, content: str) -> None:
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    print(f"  wrote {path}")


def page_shell(
    *,
    title: str,
    description: str,
    keywords: str,
    canonical_path: str,
    data_page: str,
    hero: str,
    content: str,
    preload: str = HOME_HERO,
    schema: dict | None = None,
    trust: bool = True,
) -> str:
    canon = f"{DOMAIN}/" if not canonical_path else f"{DOMAIN}/{canonical_path}"
    schema_block = ""
    if schema:
        schema_block = (
            f'  <script type="application/ld+json">\n'
            f"{json.dumps(schema, indent=2)}\n"
            f"  </script>\n"
        )
    trust_attr = '\n  data-trust-strip="partials/trust-strip.html"' if trust else ""
    content_file = content if content.startswith("content/") else f"content/{content}"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />

  <title>{title}</title>
  <meta name="description" content="{description}" />
  <meta name="keywords" content="{keywords}" />
  <link rel="canonical" href="{canon}" />
  <link rel="preload" as="image" href="{preload}" fetchpriority="high" />

  <meta property="og:type" content="website" />
  <meta property="og:url" content="{canon}" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{description}" />
  <meta property="og:image" content="{DOMAIN}/{preload}" />
  <meta property="og:site_name" content="{SITE}" />
  <meta name="twitter:card" content="summary_large_image" />

{schema_block}
  <script src="https://cdn.tailwindcss.com"></script>
  <script src="js/tailwind-config.js"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="{FONTS}" rel="stylesheet" />
  <link rel="stylesheet" href="css/site.css" />
</head>
<body
  class="bg-white text-gray-800 antialiased"
  data-page="{data_page}"
  data-base=""
  data-hero="{hero}"
  data-content="{content_file}"{trust_attr}
>

  <div id="site-nav"></div>
  <div id="page-hero"></div>
  <div id="page-trust-strip"></div>
  <main id="page-content"></main>
  <div id="site-footer"></div>

  <script src="js/site.js"></script>
</body>
</html>
"""


def cruise_snapshot(
    *,
    time_in_port: str,
    best_for: str,
    activity_level: str,
    family: str,
    return_ship: str,
    popular: str,
) -> str:
    return f"""<aside class="cruise-snapshot mb-10 px-4 sm:px-0" aria-label="Cruise passenger snapshot">
  <h3 class="font-display font-bold text-lg text-gray-900 mb-4">Cruise Passenger Snapshot</h3>
  <dl class="cruise-snapshot__grid">
    <div class="cruise-snapshot__item"><dt>Typical Time In Port</dt><dd>{time_in_port}</dd></div>
    <div class="cruise-snapshot__item"><dt>Best For</dt><dd>{best_for}</dd></div>
    <div class="cruise-snapshot__item"><dt>Activity Level</dt><dd>{activity_level}</dd></div>
    <div class="cruise-snapshot__item"><dt>Family Friendly</dt><dd>{family}</dd></div>
    <div class="cruise-snapshot__item"><dt>Return To Ship Friendly</dt><dd>{return_ship}</dd></div>
    <div class="cruise-snapshot__item"><dt>Popular Excursion Types</dt><dd>{popular}</dd></div>
  </dl>
</aside>"""


def return_to_ship_badge() -> str:
    return (
        f'<span class="return-to-ship-badge" role="status">'
        f"{SHIP_ICON}Return To Ship On Time</span>"
    )


def tour_highlights(title: str, subtitle: str, cards: list[tuple]) -> str:
    items = []
    for img, alt, h3, p in cards:
        items.append(
            f"""<div class="bg-white rounded-3xl overflow-hidden shadow-md border border-pr-100 flex flex-col">
      <div class="card-media h-40">
        <img src="{img}" alt="{alt}" width="400" height="240" loading="lazy" decoding="async" />
      </div>
      <div class="p-5">
        <h3 class="font-display font-semibold text-gray-900 mb-2">{h3}</h3>
        <p class="text-sm text-gray-600 leading-relaxed">{p}</p>
      </div>
    </div>"""
        )
    return f"""<section class="py-14 bg-amber-50"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
  <div class="text-center mb-10">
    <h2 class="text-2xl sm:text-3xl font-display font-bold text-gray-900 mb-3">{title}</h2>
    <p class="text-gray-600 text-sm max-w-2xl mx-auto">{subtitle}</p>
  </div>
  <div class="grid sm:grid-cols-2 lg:grid-cols-3 gap-6">{"".join(items)}</div>
</div></section>"""


def _hero_wave() -> str:
    return (
        '<div class="absolute bottom-0 left-0 right-0">'
        '<svg viewBox="0 0 1440 48" xmlns="http://www.w3.org/2000/svg" '
        'preserveAspectRatio="none" class="site-hero__wave" aria-hidden="true">'
        '<path d="M0 24 C360 48 1080 0 1440 24 L1440 48 L0 48 Z" fill="white"/>'
        "</svg></div>"
    )


def _hero_inner(
    eyebrow: str,
    title: str,
    lead: str,
    image: str,
    aria: str,
    breadcrumb: str = "",
    cta: tuple[str, str] | None = None,
    tags: list[str] | None = None,
) -> str:
    bc = ""
    if breadcrumb:
        bc = f"""<nav class="site-hero__breadcrumb flex items-center gap-2 mb-4 text-xs text-white/60" aria-label="Breadcrumb">
        <a href="index.html" class="hover:text-white transition-colors">Home</a>
        <svg class="w-3 h-3" fill="none" viewBox="0 0 24 24" stroke="currentColor" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>
        <span class="text-white/80">{breadcrumb}</span>
      </nav>"""
    cta_html = ""
    if cta:
        cta_html = (
            f'<a href="{cta[0]}" class="btn-ocean inline-flex items-center justify-center gap-2 '
            f'text-white font-semibold px-7 py-3 rounded-full text-sm shadow-xl">{cta[1]}</a>'
        )
    tags_html = ""
    if tags:
        tags_html = (
            '<div class="site-hero__tags flex flex-wrap gap-2 mt-5 pt-4 border-t border-white/20">'
            + "".join(
                f'<span class="inline-flex items-center bg-white/10 border border-white/25 '
                f'rounded-full px-3.5 py-1.5 text-xs font-semibold text-white">{t}</span>'
                for t in tags
            )
            + "</div>"
        )
    return f"""<section class="site-hero">
  <div class="absolute inset-0 hero-bg-custom" style="background-image: {HERO_GRADIENT}, url('{image}');" role="img" aria-label="{aria}"></div>
  <div class="site-hero__inner max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="max-w-3xl">
      {bc}
      <div class="site-hero__eyebrow inline-flex items-center gap-2 bg-white/15 backdrop-blur-sm border border-white/30 rounded-full px-4 py-1.5 mb-3">
        <span class="w-2 h-2 rounded-full bg-pr-400 animate-pulse"></span>
        <span class="text-white/90 text-xs font-semibold tracking-widest uppercase">{eyebrow}</span>
      </div>
      <h1 class="site-hero__title text-4xl sm:text-5xl lg:text-[3.25rem] font-display font-bold text-white leading-tight mb-3">{title}</h1>
      <p class="site-hero__lead text-base sm:text-lg text-white/85 font-light leading-relaxed mb-5 max-w-2xl">{lead}</p>
      <div class="site-hero__actions flex flex-col sm:flex-row gap-3">{cta_html}</div>
      {tags_html}
    </div>
  </div>
  {_hero_wave()}
</section>"""


def _internal_links() -> str:
    return """<nav class="mt-10 pt-8 border-t border-gray-100" aria-label="Related San Juan guides">
  <p class="text-sm font-semibold text-gray-900 mb-3">Plan your port day</p>
  <div class="flex flex-wrap gap-3 text-sm">
    <a href="san-juan-port-guide.html" class="text-ocean-600 hover:text-ocean-800 font-medium">Port Guide</a>
    <span class="text-gray-300">·</span>
    <a href="best-san-juan-shore-excursions.html" class="text-ocean-600 hover:text-ocean-800 font-medium">Best Excursions</a>
    <span class="text-gray-300">·</span>
    <a href="one-day-in-san-juan-from-a-cruise-ship.html" class="text-ocean-600 hover:text-ocean-800 font-medium">One Day Itinerary</a>
    <span class="text-gray-300">·</span>
    <a href="old-san-juan-walking-guide.html" class="text-ocean-600 hover:text-ocean-800 font-medium">Walking Guide</a>
    <span class="text-gray-300">·</span>
    <a href="old-and-new-san-juan-tour.html" class="text-ocean-600 hover:text-ocean-800 font-medium">Old &amp; New Tour</a>
    <span class="text-gray-300">·</span>
    <a href="el-yunque-rainforest-waterfall-hike.html" class="text-ocean-600 hover:text-ocean-800 font-medium">El Yunque</a>
    <span class="text-gray-300">·</span>
    <a href="snorkel-adventure.html" class="text-ocean-600 hover:text-ocean-800 font-medium">Snorkelling</a>
    <span class="text-gray-300">·</span>
    <a href="is-san-juan-walkable-from-a-cruise-ship.html" class="text-ocean-600 hover:text-ocean-800 font-medium">Walkable From Port</a>
  </div>
</nav>"""


def _comparison_section() -> str:
    rows = [
        ("Old &amp; New San Juan", "3–4 hrs", "Colonial forts &amp; city highlights", "Low to moderate", "old-and-new-san-juan-tour.html"),
        ("Historical Old San Juan", "2–3 hrs", "El Morro &amp; cobblestone streets", "Low — walking", "historical-old-san-juan-tour.html"),
        ("El Yunque Rainforest", "5–6 hrs", "Waterfall hike &amp; tropical forest", "Moderate to high", "el-yunque-rainforest-waterfall-hike.html"),
        ("Snorkel Adventure", "3–4 hrs", "Reef &amp; Caribbean marine life", "Moderate — swim", "snorkel-adventure.html"),
        ("Sea Trek", "2–3 hrs", "Underwater helmet walk", "Low to moderate", "sea-trek.html"),
        ("Discover Scuba", "3–4 hrs", "Introductory dive for beginners", "Moderate", "discover-scuba.html"),
        ("Jewish Heritage Tour", "2–3 hrs", "Synagogue &amp; Old San Juan history", "Low — walking", "san-juan-jewish-tour.html"),
        ("Private Tours", "4–6 hrs", "Custom pacing for your group", "Varies", "private-old-and-new-san-juan.html"),
    ]
    body = ""
    for name, dur, best, activity, link in rows:
        body += f"""<tr class="border-b border-pr-50 hover:bg-sand-50/80">
      <td class="py-4 pr-4 font-semibold text-gray-900"><a href="{link}" class="text-ocean-600 hover:text-ocean-800">{name}</a></td>
      <td class="py-4 px-3 text-gray-600">{dur}</td>
      <td class="py-4 px-3 text-gray-600">{best}</td>
      <td class="py-4 px-3 text-gray-600">{activity}</td>
      <td class="py-4 pl-3"><a href="{link}" class="text-pr-600 font-medium text-xs whitespace-nowrap">Guide →</a></td>
    </tr>"""
    return f"""<section class="py-16 bg-sand-50"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
  <h2 class="text-3xl sm:text-4xl font-display font-bold text-gray-900 text-center mb-4">Which San Juan Excursion Is Right for Me?</h2>
  <p class="text-center text-gray-600 text-sm max-w-2xl mx-auto mb-10">Match your San Juan port day to Old San Juan walking tours, El Yunque rainforest hikes, snorkelling, Sea Trek and private options — all timed for typical 8–10 hour cruise calls.</p>
  <div class="overflow-x-auto rounded-3xl border border-pr-100 shadow-sm">
    <table class="w-full text-sm text-left min-w-[720px]">
      <thead class="bg-ocean-800 text-white">
        <tr>
          <th class="py-4 px-4 font-semibold rounded-tl-3xl">Excursion</th>
          <th class="py-4 px-3 font-semibold">Duration</th>
          <th class="py-4 px-3 font-semibold">Best For</th>
          <th class="py-4 px-3 font-semibold">Activity Level</th>
          <th class="py-4 px-4 font-semibold rounded-tr-3xl">Details</th>
        </tr>
      </thead>
      <tbody class="bg-white">{body}</tbody>
    </table>
  </div>
</div></section>"""


def _card_grid(cards: list[tuple]) -> str:
    items = []
    for img, alt, title, desc, link, label in cards:
        items.append(f"""<div class="card-hover bg-white rounded-3xl overflow-hidden shadow-md border border-pr-50 flex flex-col">
      <div class="card-media h-44 relative overflow-hidden">
        <img src="{img}" alt="{alt}" width="600" height="352" loading="lazy" decoding="async" />
      </div>
      <div class="p-6 flex flex-col flex-1">
        <h3 class="text-lg font-display font-semibold text-gray-900 mb-2">{title}</h3>
        <p class="text-sm text-gray-500 leading-relaxed flex-1">{desc}</p>
        <a href="{link}" class="mt-5 btn-ocean inline-flex items-center justify-center text-white text-xs font-semibold px-5 py-2.5 rounded-full">{label}</a>
      </div>
    </div>""")
    return '<div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-6">' + "".join(items) + "</div>"


def _snapshot_default(**overrides: str) -> str:
    defaults = dict(
        time_in_port="8–10 hours (typical)",
        best_for="Old San Juan, El Yunque, snorkelling, walking tours",
        activity_level="Varies — see comparison",
        family="Excellent with age-appropriate picks",
        return_ship="Operators usually allow 60–90 min buffer",
        popular="Old San Juan tours, El Yunque, snorkel, Sea Trek",
    )
    defaults.update(overrides)
    return cruise_snapshot(**defaults)


def _content_tour_page(
    intro: str,
    bullets: list[str],
    highlights_cards: list[tuple],
    snapshot_kwargs: dict,
    img: str,
    alt: str,
    show_return_badge: bool = True,
    highlights_title: str = "Tour Highlights",
    highlights_subtitle: str = "What to expect on this San Juan shore excursion.",
) -> str:
    bl = "".join(
        f'<li class="flex gap-2 text-sm text-gray-600"><span class="text-ocean-500">✓</span>{b}</li>'
        for b in bullets
    )
    badge = f'<div class="mb-4">{return_to_ship_badge()}</div>' if show_return_badge else ""
    snap = _snapshot_default(**snapshot_kwargs)
    highlights = tour_highlights(highlights_title, highlights_subtitle, highlights_cards)
    return f"""<section class="pt-8 pb-4 bg-white"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8"><div class="grid lg:grid-cols-2 gap-12 items-start">
      <div>
        {badge}
        <p class="text-gray-600 leading-relaxed mb-6">{intro}</p>
        <ul class="space-y-3 mb-6">{bl}</ul>
      </div>
      <div class="card-media rounded-3xl overflow-hidden aspect-[4/3] shadow-lg">
        <img src="{img}" alt="{alt}" width="600" height="450" loading="lazy" decoding="async" />
      </div>
    </div></div></section>
    {highlights}
    <section class="pb-8 bg-white"><div class="max-w-7xl mx-auto px-4">{snap}</div></section>
    <section class="pb-16 bg-white"><div class="max-w-3xl mx-auto px-4">{_internal_links()}</div></section>"""


def _hero_home() -> str:
    return f"""  <section class="site-hero">
    <div class="absolute inset-0 hero-bg" style="background-image: {HERO_GRADIENT}, url('{HOME_HERO}');" role="img" aria-label="{HOME_HERO_ALT}"></div>
    <div class="site-hero__inner max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="max-w-3xl">
        <div class="site-hero__eyebrow inline-flex items-center gap-2 bg-white/15 backdrop-blur-sm border border-white/30 rounded-full px-4 py-1.5 mb-3">
          <span class="w-2 h-2 rounded-full bg-pr-400 animate-pulse"></span>
          <span class="text-white/90 text-xs font-semibold tracking-widest uppercase">San Juan · Puerto Rico</span>
        </div>
        <h1 class="site-hero__title text-4xl sm:text-5xl lg:text-[3.25rem] font-display font-bold text-white leading-tight mb-3">
          San Juan Shore<br/><span class="{ACCENT}">Excursions</span><br/>from the Cruise Port
        </h1>
        <p class="site-hero__lead text-base sm:text-lg text-white/85 font-light leading-relaxed mb-5 max-w-2xl">
          Old San Juan walking tours, El Yunque rainforest hikes, snorkelling, Sea Trek and private excursions — the experiences cruise passengers book most in San Juan, Puerto Rico.
        </p>
        <div class="site-hero__actions flex flex-col sm:flex-row gap-3">
          <a href="best-san-juan-shore-excursions.html" class="btn-primary inline-flex items-center justify-center gap-2 text-white font-semibold px-7 py-3 rounded-full text-sm shadow-xl">Compare Excursions</a>
          <a href="old-and-new-san-juan-tour.html" class="btn-outline inline-flex items-center justify-center gap-2 text-white font-semibold px-7 py-3 rounded-full text-sm">Old San Juan Tours</a>
        </div>
        <div class="site-hero__tags flex flex-wrap gap-2 mt-5 pt-4 border-t border-white/20">
          <span class="inline-flex items-center bg-white/10 border border-white/25 rounded-full px-3.5 py-1.5 text-xs font-semibold text-white">El Morro</span>
          <span class="inline-flex items-center bg-white/10 border border-white/25 rounded-full px-3.5 py-1.5 text-xs font-semibold text-white">Old San Juan</span>
          <span class="inline-flex items-center bg-white/10 border border-white/25 rounded-full px-3.5 py-1.5 text-xs font-semibold text-white">El Yunque</span>
          <span class="inline-flex items-center bg-white/10 border border-white/25 rounded-full px-3.5 py-1.5 text-xs font-semibold text-white">Cruise Passengers</span>
          <span class="inline-flex items-center bg-white/10 border border-white/25 rounded-full px-3.5 py-1.5 text-xs font-semibold text-white">USD Currency</span>
        </div>
      </div>
    </div>
    {_hero_wave()}
  </section>"""


def _home_faq_section() -> str:
    return """<section class="py-16 bg-white"><div class="max-w-3xl mx-auto px-4">
  <h2 class="text-3xl font-display font-bold text-gray-900 text-center mb-8">San Juan Shore Excursions FAQ</h2>
  <div class="space-y-4">
    <details class="faq-item rounded-2xl border border-pr-100 p-5"><summary class="font-semibold text-gray-900 cursor-pointer">How long do cruise ships stay in San Juan?</summary>
      <p class="mt-4 text-sm text-gray-500">Most San Juan port calls are 8 to 10 hours. An Old San Juan walking tour plus lunch fits comfortably; El Yunque needs a dedicated half-day with return buffer.</p></details>
    <details class="faq-item rounded-2xl border border-pr-100 p-5"><summary class="font-semibold text-gray-900 cursor-pointer">Can I walk to Old San Juan from the cruise port?</summary>
      <p class="mt-4 text-sm text-gray-500">From some Old San Juan piers it is a 10–20 minute walk to the colonial district. Ships at Pan American Pier typically need a 10–15 minute taxi to reach the city walls.</p></details>
    <details class="faq-item rounded-2xl border border-pr-100 p-5"><summary class="font-semibold text-gray-900 cursor-pointer">What currency is used in San Juan?</summary>
      <p class="mt-4 text-sm text-gray-500">Puerto Rico is a US territory — <strong>US dollars (USD)</strong> are used everywhere. No currency exchange is needed for cruise passengers.</p></details>
    <details class="faq-item rounded-2xl border border-pr-100 p-5"><summary class="font-semibold text-gray-900 cursor-pointer">El Yunque or Old San Juan for a port day?</summary>
      <p class="mt-4 text-sm text-gray-500">Old San Juan suits shorter calls and first-time visitors; El Yunque is a 45–60 minute drive and needs a half-day tour. Many guests choose one major excursion rather than both.</p></details>
    <details class="faq-item rounded-2xl border border-pr-100 p-5"><summary class="font-semibold text-gray-900 cursor-pointer">Ship excursion or book independently in San Juan?</summary>
      <p class="mt-4 text-sm text-gray-500">Ship tours guarantee the vessel waits if the operator is late. Reputable San Juan operators plan returns with buffer — confirm policies and read reviews before booking ashore.</p></details>
  </div>
</div></section>"""


def _faq_schema() -> dict:
    qa = [
        ("How long do cruise ships stay in San Juan?", "Most San Juan port calls are 8 to 10 hours."),
        ("Can I walk to Old San Juan from the cruise port?", "From some piers yes — 10–20 minutes; Pan American Pier usually needs a taxi."),
        ("What currency is used in San Juan?", "US dollars — Puerto Rico is a US territory."),
        ("El Yunque or Old San Juan for a port day?", "Old San Juan for shorter calls; El Yunque needs a half-day tour."),
        ("Ship excursion or book independently in San Juan?", "Ship tours guarantee wait-if-late; reputable locals plan buffer returns."),
    ]
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in qa
        ],
    }


def _home_schema() -> dict:
    return {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebSite",
                "name": SITE,
                "url": f"{DOMAIN}/",
                "description": "Planning guide for San Juan cruise shore excursions from Puerto Rico cruise port",
            },
            {
                "@type": "LocalBusiness",
                "name": SITE,
                "url": f"{DOMAIN}/",
                "description": "Cruise passenger planning guide for San Juan, Puerto Rico shore excursions",
                "address": {
                    "@type": "PostalAddress",
                    "addressLocality": "San Juan",
                    "addressRegion": "PR",
                    "addressCountry": "US",
                },
                "areaServed": {
                    "@type": "City",
                    "name": "San Juan",
                    "containedInPlace": {
                        "@type": "AdministrativeArea",
                        "name": "Puerto Rico",
                    },
                },
            },
            _faq_schema(),
        ],
    }


def _tourist_trip_schema(name: str, description: str) -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "TouristTrip",
        "name": name,
        "description": description,
        "touristType": "Cruise passengers",
        "provider": {"@type": "Organization", "name": SITE, "url": DOMAIN},
    }


def _content_home() -> str:
    featured = _card_grid([
        (OLD_NEW_IMG, OLD_NEW_ALT, "Old &amp; New San Juan", "Colonial forts, colorful streets and modern districts in one guided loop.", "old-and-new-san-juan-tour.html", "View Tour"),
        (YUNQUE_IMG, YUNQUE_ALT, "El Yunque Rainforest", "Tropical waterfall hike in the only US National Forest rainforest.", "el-yunque-rainforest-waterfall-hike.html", "El Yunque"),
        (SNORKEL_IMG, SNORKEL_ALT, "Snorkel Adventure", "Clear Caribbean reef sites with gear and guides from the port.", "snorkel-adventure.html", "Snorkelling"),
        (HISTORICAL_IMG, HISTORICAL_ALT, "Historical Old San Juan", "El Morro, Castillo San Cristóbal and cobblestone walking routes.", "historical-old-san-juan-tour.html", "History Tour"),
    ])
    best_cards = _card_grid([
        (OLD_NEW_IMG, OLD_NEW_ALT, "Old &amp; New San Juan Tour", "Top pick for first-time cruise guests — forts, plazas and city highlights.", "old-and-new-san-juan-tour.html", "Book Guide"),
        (YUNQUE_IMG, YUNQUE_ALT, "El Yunque Hike", "Rainforest waterfall trail for adventure seekers on longer port days.", "el-yunque-rainforest-waterfall-hike.html", "Rainforest"),
        (SEA_TREK_IMG, SEA_TREK_ALT, "Sea Trek", "Walk underwater with a helmet — no dive certification required.", "sea-trek.html", "Sea Trek"),
        (PRIVATE_IMG, PRIVATE_ALT, "Private Tours", "Custom Old San Juan routes at your group's pace.", "private-old-and-new-san-juan.html", "Private"),
    ])
    snap = _snapshot_default()
    return f"""<section class="pt-8 pb-8 bg-white"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
  <div class="text-center mb-10">
    <div class="section-label mx-auto">Best Excursions</div>
    <h2 class="text-3xl sm:text-4xl font-display font-bold text-gray-900 mb-4">Best San Juan Shore Excursions</h2>
    <p class="text-gray-600 text-sm max-w-2xl mx-auto">Ranked for cruise schedules — Old San Juan history, El Yunque rainforest, water adventures and private options.</p>
  </div>
  {best_cards}
  <p class="text-center mt-8"><a href="best-san-juan-shore-excursions.html" class="text-ocean-600 font-semibold text-sm">See full comparison →</a></p>
</div></section>
<section class="pt-4 pb-8 bg-white"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8"><div class="grid lg:grid-cols-2 gap-12 items-center">
  <div>
    <div class="inline-flex items-center gap-2 text-ocean-600 text-xs font-semibold tracking-widest uppercase mb-3"><div class="w-8 h-px bg-ocean-400"></div>San Juan Cruise Port</div>
    <h2 class="text-3xl sm:text-4xl font-display font-bold text-gray-900 mb-5">Why Cruise Guests<br/><span class="text-ocean-600">Choose San Juan</span></h2>
    <p class="text-gray-600 leading-relaxed mb-5">San Juan pairs walkable colonial history with rainforest adventure — El Morro, colorful cobblestone streets, El Yunque hikes and Caribbean water tours fit a typical <strong>8–10 hour</strong> port call. USD is used throughout Puerto Rico.</p>
    <a href="san-juan-port-guide.html" class="btn-ocean inline-flex items-center gap-2 text-white font-semibold px-7 py-3.5 rounded-full text-sm shadow-lg">Port Guide</a>
  </div>
  <div class="info-image rounded-3xl aspect-[4/3] shadow-2xl overflow-hidden">
    <img src="{INTRO_IMG}" alt="{INTRO_ALT}" width="800" height="600" loading="lazy" decoding="async" />
  </div>
</div></div></section>
<section class="py-16 bg-amber-50"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
  <div class="text-center mb-12"><h2 class="text-3xl font-display font-bold text-gray-900">Featured Excursions</h2>
  <p class="text-gray-600 text-sm mt-3 max-w-xl mx-auto">Most-booked shore excursions for San Juan cruise passengers.</p></div>
  {featured}
</div></section>
<section class="pb-8 bg-white"><div class="max-w-7xl mx-auto px-4">{snap}</div></section>
<section class="py-16 bg-sand-50"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
  <h2 class="text-3xl font-display font-bold text-gray-900 text-center mb-10">Top Things To Do in San Juan</h2>
  <div class="grid sm:grid-cols-2 lg:grid-cols-3 gap-6 text-sm">
    <div class="bg-white rounded-3xl p-6 border border-pr-100"><h3 class="font-display font-bold text-lg mb-2">El Morro &amp; San Cristóbal</h3><p class="text-gray-600">UNESCO-listed forts guarding San Juan Bay — essential stops on any Old San Juan walking tour.</p></div>
    <div class="bg-white rounded-3xl p-6 border border-pr-100"><h3 class="font-display font-bold text-lg mb-2">Colorful Old San Juan Streets</h3><p class="text-gray-600">Blue cobblestones, pastel facades and plazas — walkable from several cruise piers in 10–20 minutes.</p></div>
    <div class="bg-white rounded-3xl p-6 border border-pr-100"><h3 class="font-display font-bold text-lg mb-2">El Yunque Rainforest</h3><p class="text-gray-600">45–60 minute drive to the only tropical rainforest in the US National Forest system.</p></div>
    <div class="bg-white rounded-3xl p-6 border border-pr-100"><h3 class="font-display font-bold text-lg mb-2">Snorkel &amp; Sea Trek</h3><p class="text-gray-600">Reef snorkelling and underwater helmet walks along the Puerto Rico coast near San Juan.</p></div>
    <div class="bg-white rounded-3xl p-6 border border-pr-100"><h3 class="font-display font-bold text-lg mb-2">Jewish Heritage Sites</h3><p class="text-gray-600">One of the oldest Jewish communities in the Americas — synagogue and historic quarter tours.</p></div>
    <div class="bg-white rounded-3xl p-6 border border-pr-100"><h3 class="font-display font-bold text-lg mb-2">Private Custom Tours</h3><p class="text-gray-600">Private vans for groups wanting flexible Old San Juan pacing and post-cruise extensions.</p></div>
  </div>
</div></section>
<section class="py-16 bg-white"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8"><div class="grid lg:grid-cols-2 gap-12 items-center">
  <div class="card-media rounded-3xl overflow-hidden aspect-[4/3] shadow-lg">
    <img src="{WALKING_IMG}" alt="{WALKING_ALT}" width="600" height="450" loading="lazy" decoding="async" />
  </div>
  <div>
    <h2 class="text-3xl font-display font-bold text-gray-900 mb-4">About Old San Juan</h2>
    <p class="text-gray-600 leading-relaxed mb-4">Old San Juan is a walled colonial city founded in 1521 — El Morro and Castillo San Cristóbal defended the Caribbean for centuries. Today cruise passengers stroll cobblestone streets, visit cathedrals and cafés, and photograph pastel buildings within minutes of several piers.</p>
    <p class="text-gray-600 leading-relaxed mb-5">Ships at Pan American Pier need a short taxi; guests at Old San Juan piers can often walk directly into the historic quarter. Our <a href="old-san-juan-walking-guide.html" class="text-ocean-600 font-medium">walking guide</a> maps the best self-guided and guided routes.</p>
    <a href="historical-old-san-juan-tour.html" class="text-ocean-600 font-semibold text-sm">Historical walking tours →</a>
  </div>
</div></div></section>
{_comparison_section()}
{_home_faq_section()}
<section class="py-16 cta-gradient"><div class="max-w-3xl mx-auto px-4 text-center">
  <h2 class="text-3xl font-display font-bold text-white mb-4">Plan Your San Juan Port Day</h2>
  <p class="text-white/85 text-sm mb-6">Compare excursions, read the port guide and build your itinerary before you dock.</p>
  <div class="flex flex-col sm:flex-row gap-4 justify-center">
    <a href="best-san-juan-shore-excursions.html" class="btn-primary inline-flex items-center justify-center text-white font-semibold px-8 py-4 rounded-full">Compare Excursions</a>
    <a href="san-juan-port-guide.html" class="btn-outline inline-flex items-center justify-center text-white font-semibold px-8 py-4 rounded-full">Port Guide</a>
  </div>
</div></section>"""


def _content_best() -> str:
    snap = _snapshot_default(best_for="Comparing all excursion types", popular="See comparison table below")
    rankings = """<section class="py-12 bg-white"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
  <h2 class="text-2xl font-display font-bold text-center mb-8">Excursions by Traveler Type</h2>
  <div class="grid sm:grid-cols-2 lg:grid-cols-3 gap-6 text-sm">
    <div class="bg-sand-50 rounded-3xl p-6 border border-pr-100"><h3 class="font-display font-bold text-lg mb-2">Families</h3><p class="text-gray-600 mb-3">Old &amp; New San Juan tour, Sea Trek and gentle snorkel trips suit mixed ages.</p><a href="old-and-new-san-juan-tour.html" class="text-ocean-600 font-semibold">Old &amp; New Tour →</a></div>
    <div class="bg-sand-50 rounded-3xl p-6 border border-pr-100"><h3 class="font-display font-bold text-lg mb-2">Couples</h3><p class="text-gray-600 mb-3">Historical walking tour, private Old San Juan and sunset harbour strolls.</p><a href="private-walking-tour-old-san-juan.html" class="text-ocean-600 font-semibold">Private Walking →</a></div>
    <div class="bg-sand-50 rounded-3xl p-6 border border-pr-100"><h3 class="font-display font-bold text-lg mb-2">First Timers</h3><p class="text-gray-600 mb-3">Old &amp; New San Juan covers El Morro, plazas and city highlights in one trip.</p><a href="old-and-new-san-juan-tour.html" class="text-ocean-600 font-semibold">First-Timer Pick →</a></div>
    <div class="bg-ocean-50 rounded-3xl p-6 border border-ocean-100"><h3 class="font-display font-bold text-lg mb-2">Adventure</h3><p class="text-gray-600 mb-3">El Yunque waterfall hike, discover scuba and snorkel reef excursions.</p><a href="el-yunque-rainforest-waterfall-hike.html" class="text-ocean-600 font-semibold">El Yunque →</a></div>
    <div class="bg-ocean-50 rounded-3xl p-6 border border-ocean-100"><h3 class="font-display font-bold text-lg mb-2">History Buffs</h3><p class="text-gray-600 mb-3">Historical Old San Juan, Jewish heritage tour and fort-focused walks.</p><a href="historical-old-san-juan-tour.html" class="text-ocean-600 font-semibold">History Tour →</a></div>
    <div class="bg-ocean-50 rounded-3xl p-6 border border-ocean-100"><h3 class="font-display font-bold text-lg mb-2">Water Lovers</h3><p class="text-gray-600 mb-3">Snorkel adventure, Sea Trek helmet walk and introductory scuba dives.</p><a href="snorkel-adventure.html" class="text-ocean-600 font-semibold">Water Tours →</a></div>
  </div>
</div></section>"""
    cards = _card_grid([
        (OLD_NEW_IMG, OLD_NEW_ALT, "Old &amp; New San Juan", "Colonial forts and modern districts in one cruise-timed loop.", "old-and-new-san-juan-tour.html", "View Tour"),
        (YUNQUE_IMG, YUNQUE_ALT, "El Yunque", "Rainforest waterfall hike 45–60 minutes from the port.", "el-yunque-rainforest-waterfall-hike.html", "Rainforest"),
        (SNORKEL_IMG, SNORKEL_ALT, "Snorkel Adventure", "Reef sites with gear and expert guides.", "snorkel-adventure.html", "Snorkel"),
        (PRIVATE_IMG, PRIVATE_ALT, "Private Tours", "Custom pacing for families and groups.", "private-old-and-new-san-juan.html", "Private"),
    ])
    return f"""<section class="pt-8 pb-4 bg-white"><div class="max-w-3xl mx-auto px-4 text-center">
  <h2 class="text-3xl font-display font-bold text-gray-900 mb-4">Best San Juan Shore Excursions</h2>
  <p class="text-gray-600 leading-relaxed text-sm">Operators meet at <strong>San Juan cruise terminals</strong> — Pan American Pier and Old San Juan piers — and plan returns with buffer before all aboard.</p>
</div></section>
<section class="pb-8 bg-white"><div class="max-w-7xl mx-auto px-4">{snap}</div></section>
{_comparison_section()}
{rankings}
<section class="py-16 bg-white"><div class="max-w-7xl mx-auto px-4">
  <h2 class="text-2xl font-display font-bold text-center mb-8">Excursion Guides</h2>
  {cards}
  <div class="mt-12 max-w-3xl mx-auto">{_internal_links()}</div>
</div></section>"""


def _content_port() -> str:
    snap = _snapshot_default(
        activity_level="Low at terminal; moderate on tours",
        popular="Walk-on port, taxis, tour pickups",
    )
    return f"""<section class="pt-8 pb-4 bg-white"><div class="max-w-3xl mx-auto px-4 text-center">
  <p class="text-gray-600 leading-relaxed text-sm">Ships dock at <strong>San Juan Cruise Port</strong> — Pan American Pier and Old San Juan piers — with colonial history, rainforest tours and water adventures on a typical <strong>8–10 hour</strong> call.</p>
</div></section>
<section class="pb-8 bg-white"><div class="max-w-7xl mx-auto px-4">{snap}</div></section>
<section class="py-12 bg-sand-50"><div class="max-w-7xl mx-auto px-4">
  <h2 class="text-2xl font-display font-bold text-center mb-8">Where Ships Arrive</h2>
  <div class="info-image rounded-3xl aspect-[21/9] shadow-xl overflow-hidden mb-8 max-w-5xl mx-auto">
    <img src="{PORT_IMG}" alt="{PORT_ALT}" width="1200" height="514" loading="lazy" decoding="async" />
  </div>
  <div class="grid lg:grid-cols-2 gap-6 text-sm">
    <div class="bg-white rounded-3xl p-6 border border-pr-100"><h3 class="font-display font-bold text-lg mb-2">Pan American Pier</h3><p class="text-gray-600">Larger ships dock here across the harbour from Old San Juan. Taxis and organised transfers reach the city walls in about 10–15 minutes.</p></div>
    <div class="bg-white rounded-3xl p-6 border border-pr-100"><h3 class="font-display font-bold text-lg mb-2">Old San Juan Piers</h3><p class="text-gray-600">Smaller ships berth closer to the colonial quarter — a 10–20 minute walk to El Morro, plazas and cobblestone streets.</p></div>
  </div>
</div></section>
<section class="py-12 bg-white"><div class="max-w-7xl mx-auto px-4">
  <h2 class="text-2xl font-display font-bold text-center mb-8">Walking to Old San Juan</h2>
  <p class="text-gray-600 text-sm text-center max-w-2xl mx-auto mb-8">From Old San Juan piers you can often walk directly into the walled city. From Pan American Pier, take a taxi or book a tour with port pickup. See our <a href="is-san-juan-walkable-from-a-cruise-ship.html" class="text-ocean-600 font-medium">walkability guide</a> for pier-by-pier details.</p>
  <div class="grid sm:grid-cols-3 gap-6 text-sm">
    <div class="bg-sand-50 rounded-2xl p-6"><strong class="text-gray-900">Currency</strong><p class="mt-2 text-gray-600">Puerto Rico uses <strong>US dollars (USD)</strong>. No exchange needed — credit cards widely accepted.</p></div>
    <div class="bg-ocean-50 rounded-2xl p-6"><strong class="text-gray-900">Safety</strong><p class="mt-2 text-gray-600">Old San Juan is heavily touristed and patrolled. Use normal city awareness; stick to lit streets at night.</p></div>
    <div class="bg-sand-50 rounded-2xl p-6"><strong class="text-gray-900">Weather</strong><p class="mt-2 text-gray-600">Tropical year-round — pack sun protection and light rain gear for El Yunque hikes.</p></div>
    <div class="bg-ocean-50 rounded-2xl p-6"><strong class="text-gray-900">WiFi</strong><p class="mt-2 text-gray-600">US carriers work as domestic roaming. Cafés and hotels in Old San Juan offer guest WiFi.</p></div>
    <div class="bg-sand-50 rounded-2xl p-6"><strong class="text-gray-900">Taxis</strong><p class="mt-2 text-gray-600">Official taxis at the pier — agree on fare or use meter before departing.</p></div>
    <div class="bg-ocean-50 rounded-2xl p-6"><strong class="text-gray-900">Near Port</strong><p class="mt-2 text-gray-600">Old San Juan forts, plazas, cafés and souvenir shops — El Yunque is 45–60 minutes by road.</p></div>
  </div>
  <p class="text-center mt-8"><a href="one-day-in-san-juan-from-a-cruise-ship.html" class="text-ocean-600 font-semibold text-sm">One-day itinerary →</a></p>
  <div class="mt-10 max-w-3xl mx-auto">{_internal_links()}</div>
</div></section>"""


def _content_one_day() -> str:
    snap = _snapshot_default(best_for="Old San Juan morning + El Yunque or snorkel afternoon")
    return f"""<section class="pt-8 pb-4 bg-white"><div class="max-w-3xl mx-auto px-4 text-center">
  <p class="text-gray-600 text-sm">Sample timeline for an <strong>8–10 hour</strong> San Juan call. Adjust for your ship's actual times.</p>
</div></section>
<section class="pb-8 bg-white"><div class="max-w-7xl mx-auto px-4">{snap}</div></section>
<section class="py-12 bg-sand-50"><div class="max-w-3xl mx-auto px-4">
  <h2 class="text-2xl font-display font-bold text-center mb-8">Classic San Juan Port Day</h2>
  <ol class="space-y-4 text-sm">
    <li class="flex gap-4 bg-white rounded-2xl p-5 border border-pr-100"><span class="font-bold text-ocean-600 shrink-0">08:00</span><div><strong>Depart pier</strong><p class="text-gray-600 mt-1">Walk to Old San Juan or meet your Old &amp; New tour pickup — morning light is best for fort photos.</p></div></li>
    <li class="flex gap-4 bg-white rounded-2xl p-5 border border-pr-100"><span class="font-bold text-ocean-600 shrink-0">09:30</span><div><strong>El Morro &amp; colonial streets</strong><p class="text-gray-600 mt-1">Explore forts, plazas and colorful cobblestone lanes on a guided or self-guided walk.</p></div></li>
    <li class="flex gap-4 bg-white rounded-2xl p-5 border border-pr-100"><span class="font-bold text-ocean-600 shrink-0">12:00</span><div><strong>Lunch in Old San Juan</strong><p class="text-gray-600 mt-1">Puerto Rican cuisine at a plaza café — mofongo, empanadillas and fresh juice.</p></div></li>
    <li class="flex gap-4 bg-white rounded-2xl p-5 border border-pr-100"><span class="font-bold text-ocean-600 shrink-0">13:30</span><div><strong>Afternoon excursion</strong><p class="text-gray-600 mt-1">Snorkel, Sea Trek or continue exploring cathedrals and shops if you skipped a morning tour.</p></div></li>
    <li class="flex gap-4 bg-white rounded-2xl p-5 border border-pr-100"><span class="font-bold text-ocean-600 shrink-0">16:00</span><div><strong>Return toward ship</strong><p class="text-gray-600 mt-1">Taxi back to Pan American Pier or walk to Old San Juan berth — allow margin before all aboard.</p></div></li>
  </ol>
  <div class="mt-8 bg-white rounded-2xl p-6 border border-pr-100">
    <h3 class="font-display font-bold text-lg mb-3">Suggested Excursions</h3>
    <ul class="space-y-2 text-sm text-gray-600">
      <li><a href="old-and-new-san-juan-tour.html" class="text-ocean-600 font-medium">Old &amp; New San Juan Tour</a> — best single excursion for first-timers</li>
      <li><a href="el-yunque-rainforest-waterfall-hike.html" class="text-ocean-600 font-medium">El Yunque Rainforest</a> — dedicate the full port day</li>
      <li><a href="historical-old-san-juan-tour.html" class="text-ocean-600 font-medium">Historical Walking Tour</a> — fort-focused half-day</li>
    </ul>
  </div>
  <div class="mt-10">{_internal_links()}</div>
</div></section>"""


def _content_walking_guide() -> str:
    snap = _snapshot_default(best_for="Self-guided and guided Old San Juan walks", popular="Fort routes, plaza strolls")
    return f"""<section class="pt-8 pb-4 bg-white"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8"><div class="grid lg:grid-cols-2 gap-12 items-start">
  <div>
    <p class="text-gray-600 leading-relaxed mb-6">Old San Juan's compact grid rewards walkers — El Morro at the northwest tip, Castillo San Cristóbal to the east, and colorful Calle San Sebastián and Calle Fortaleza linking plazas in between.</p>
    <ul class="space-y-3 mb-6">
      <li class="flex gap-2 text-sm text-gray-600"><span class="text-ocean-500">✓</span><strong>El Morro</strong> — allow 60–90 minutes for ramparts and ocean views.</li>
      <li class="flex gap-2 text-sm text-gray-600"><span class="text-ocean-500">✓</span><strong>Paseo de la Princesa</strong> — waterfront promenade near the cruise piers.</li>
      <li class="flex gap-2 text-sm text-gray-600"><span class="text-ocean-500">✓</span><strong>Catedral de San Juan</strong> — second-oldest cathedral in the Americas.</li>
      <li class="flex gap-2 text-sm text-gray-600"><span class="text-ocean-500">✓</span>Wear comfortable shoes — blue cobblestones are uneven.</li>
    </ul>
    <a href="historical-old-san-juan-tour.html" class="text-ocean-600 font-semibold text-sm">Guided historical tours →</a>
  </div>
  <div class="card-media rounded-3xl overflow-hidden aspect-[4/3] shadow-lg">
    <img src="{WALKING_IMG}" alt="{WALKING_ALT}" width="600" height="450" loading="lazy" decoding="async" />
  </div>
</div></div></section>
<section class="pb-8 bg-white"><div class="max-w-7xl mx-auto px-4">{snap}</div></section>
<section class="pb-16 bg-white"><div class="max-w-3xl mx-auto px-4">{_internal_links()}</div></section>"""


def _content_walkable() -> str:
    snap = _snapshot_default(
        best_for="Deciding walk vs taxi from your pier",
        activity_level="Low — walking on paved streets",
    )
    return f"""<section class="pt-8 pb-4 bg-white"><div class="max-w-3xl mx-auto px-4">
  <p class="text-gray-600 leading-relaxed text-sm mb-6">Whether San Juan is walkable from your cruise ship depends on <strong>which pier</strong> you use. Old San Juan piers place you minutes from the city walls; Pan American Pier requires a taxi or tour transfer.</p>
  <div class="space-y-4 text-sm">
    <div class="bg-sand-50 rounded-2xl p-5 border border-pr-100"><h3 class="font-display font-bold mb-2">Old San Juan Piers — Walkable</h3><p class="text-gray-600">10–20 minute walk to El Morro, plazas and main shopping streets. Ideal for self-guided mornings before an afternoon excursion.</p></div>
    <div class="bg-ocean-50 rounded-2xl p-5 border border-ocean-100"><h3 class="font-display font-bold mb-2">Pan American Pier — Taxi Recommended</h3><p class="text-gray-600">Across the harbour from the walled city. Official taxis reach Old San Juan in roughly 10–15 minutes. Most organised tours include pickup here.</p></div>
    <div class="bg-sand-50 rounded-2xl p-5 border border-pr-100"><h3 class="font-display font-bold mb-2">El Yunque — Not Walkable</h3><p class="text-gray-600">The rainforest is 45–60 minutes by road. Book a dedicated <a href="el-yunque-rainforest-waterfall-hike.html" class="text-ocean-600 font-medium">El Yunque tour</a> with cruise-timed return.</p></div>
  </div>
</div></section>
<section class="pb-8 bg-white"><div class="max-w-7xl mx-auto px-4">{snap}</div></section>
<section class="pb-16 bg-white"><div class="max-w-3xl mx-auto px-4">{_internal_links()}</div></section>"""


def _content_old_vs_new() -> str:
    snap = _snapshot_default(best_for="Understanding San Juan districts", popular="Old San Juan tours, city drives")
    return f"""<section class="pt-8 pb-4 bg-white"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8"><div class="grid lg:grid-cols-2 gap-12 items-start">
  <div>
    <h2 class="text-2xl font-display font-bold text-gray-900 mb-4">Old San Juan</h2>
    <p class="text-gray-600 leading-relaxed mb-4">The walled colonial city — forts, cathedrals, cobblestones and pastel buildings. This is where cruise passengers spend most port time. Walkable from several piers or a short taxi ride.</p>
    <h2 class="text-2xl font-display font-bold text-gray-900 mb-4 mt-8">New San Juan</h2>
    <p class="text-gray-600 leading-relaxed mb-4">Modern districts including Condado, Miramar and Santurce — beaches, art, dining and business areas east and south of the old city. The <a href="old-and-new-san-juan-tour.html" class="text-ocean-600 font-medium">Old &amp; New tour</a> connects both in one excursion.</p>
    <a href="old-and-new-san-juan-tour.html" class="btn-ocean inline-flex items-center text-white font-semibold px-6 py-3 rounded-full text-sm">Old &amp; New Tour</a>
  </div>
  <div class="card-media rounded-3xl overflow-hidden aspect-[4/3] shadow-lg">
    <img src="{OLD_NEW_IMG}" alt="{OLD_NEW_ALT}" width="600" height="450" loading="lazy" decoding="async" />
  </div>
</div></div></section>
<section class="pb-8 bg-white"><div class="max-w-7xl mx-auto px-4">{snap}</div></section>
<section class="pb-16 bg-white"><div class="max-w-3xl mx-auto px-4">{_internal_links()}</div></section>"""


def _content_old_new() -> str:
    return _content_tour_page(
        "The Old &amp; New San Juan tour covers colonial forts, colorful cobblestone streets and modern Puerto Rican districts in one cruise-timed loop. Guides explain 500 years of history from El Morro ramparts to contemporary city highlights.",
        [
            "3–4 hour format fits standard 8–10 hour port calls.",
            "Covers El Morro or city walls plus New San Juan districts.",
            "Port pickup from Pan American Pier and Old San Juan piers.",
            "Ideal first excursion for cruise passengers new to Puerto Rico.",
        ],
        [
            (HISTORICAL_IMG, HISTORICAL_ALT, "Colonial Forts", "El Morro and city walls guarding San Juan Bay since the 16th century."),
            (WALKING_IMG, WALKING_ALT, "Cobblestone Streets", "Pastel buildings and blue-stone lanes through the walled city."),
            (OLD_NEW_IMG, OLD_NEW_ALT, "Modern Districts", "Condado and city highlights beyond the colonial quarter."),
        ],
        dict(
            best_for="First-time visitors and history lovers",
            activity_level="Low to moderate — van and walking",
            popular="Old &amp; New combo drives, fort tours",
        ),
        OLD_NEW_IMG,
        OLD_NEW_ALT,
    )


def _content_historical() -> str:
    return _content_tour_page(
        "Walk in the footsteps of conquistadors on a historical Old San Juan tour — El Morro, Castillo San Cristóbal, cathedral squares and centuries-old architecture with expert commentary timed for your ship's schedule.",
        [
            "Focused on UNESCO-listed fortifications and colonial landmarks.",
            "2–3 hours of guided walking with rest stops in shaded plazas.",
            "Less driving than the Old &amp; New combo — more time on foot.",
            "Pairs well with a relaxed lunch in Old San Juan afterward.",
        ],
        [
            (HISTORICAL_IMG, HISTORICAL_ALT, "Castillo San Felipe del Morro", "Iconic fortress with Atlantic views and cannon batteries."),
            (WALKING_IMG, WALKING_ALT, "Castillo San Cristóbal", "Largest fort built by Spain in the Americas."),
            (PORT_IMG, PORT_ALT, "Plazas &amp; Cathedrals", "Catedral de San Juan and historic squares en route."),
        ],
        dict(
            best_for="History enthusiasts and walking fans",
            activity_level="Low to moderate — mostly walking",
            popular="Fort tours, colonial walking routes",
        ),
        HISTORICAL_IMG,
        HISTORICAL_ALT,
    )


def _content_yunque() -> str:
    return _content_tour_page(
        "El Yunque is the only tropical rainforest in the US National Forest system — a 45–60 minute drive from San Juan cruise port to waterfall trails, lush canopy and endemic wildlife. Full-day tours include transport and cruise-timed returns.",
        [
            "Allow 5–6 hours including drive time from the port.",
            "Wear hiking shoes and bring rain gear — showers are frequent.",
            "Moderate trail sections — check fitness requirements when booking.",
            "Not combinable with a full Old San Juan tour on short port days.",
        ],
        [
            (YUNQUE_IMG, YUNQUE_ALT, "La Mina Falls", "Popular waterfall trail through tropical forest."),
            (YUNQUE_IMG, YUNQUE_ALT, "Canopy Views", "Observation towers and ridge lookouts above the treeline."),
            (YUNQUE_IMG, YUNQUE_ALT, "Wildlife &amp; Flora", "Coquí frogs, ferns and orchids along marked paths."),
        ],
        dict(
            best_for="Nature lovers and active travelers",
            activity_level="Moderate to high — hiking",
            family="Good for older children; check age limits",
            popular="Waterfall hikes, rainforest drives",
        ),
        YUNQUE_IMG,
        YUNQUE_ALT,
        highlights_title="Rainforest Highlights",
        highlights_subtitle="What to expect on your El Yunque shore excursion from San Juan.",
    )


def _content_snorkel() -> str:
    return _content_tour_page(
        "Snorkel adventures along the Puerto Rico coast reveal coral patches, tropical fish and clear Caribbean water. Tours supply masks, fins and safety briefings; half-day trips fit most 8–10 hour San Juan port schedules.",
        [
            "3–4 hour trips with boat transport and gear included.",
            "Beginners welcome — guides assist in calm bay conditions.",
            "Use reef-safe sunscreen or a rash guard.",
            "Morning departures leave afternoon time in Old San Juan.",
        ],
        [
            (SNORKEL_IMG, SNORKEL_ALT, "Reef Sites", "Shallow reefs suited to cruise-day snorkelling."),
            (SNORKEL_IMG, SNORKEL_ALT, "Marine Life", "Tropical fish, rays and occasional sea turtles."),
            (SEA_TREK_IMG, SEA_TREK_ALT, "Combine With Sea Trek", "Pair snorkel with helmet walk on longer port days."),
        ],
        dict(
            best_for="Swimmers and marine-life watchers",
            activity_level="Moderate — boat and snorkelling",
            popular="Reef snorkel, bay snorkel trips",
        ),
        SNORKEL_IMG,
        SNORKEL_ALT,
        highlights_title="Snorkel Highlights",
        highlights_subtitle="Underwater experiences on San Juan water tours.",
    )


def _content_sea_trek() -> str:
    return _content_tour_page(
        "Sea Trek lets you walk on the sea floor wearing a weighted helmet — breathe normally while guides lead you past fish and coral without scuba certification. A unique San Juan shore excursion for guests who want underwater views without learning to dive.",
        [
            "No dive licence required — suitable for non-swimmers with briefing.",
            "2–3 hour excursions fit alongside an Old San Juan morning.",
            "Helmet walk at controlled depth with guide supervision.",
            "Leave afternoon free for colonial sightseeing if desired.",
        ],
        [
            (SEA_TREK_IMG, SEA_TREK_ALT, "Helmet Walk", "Dry-head breathing system for easy underwater strolling."),
            (SNORKEL_IMG, SNORKEL_ALT, "Marine Encounters", "Fish and reef formations at a relaxed pace."),
            (SEA_TREK_IMG, SEA_TREK_ALT, "Family Friendly", "Popular with mixed-age groups and first-timers."),
        ],
        dict(
            best_for="Non-divers wanting underwater views",
            activity_level="Low to moderate",
            family="Excellent — check minimum age with operator",
            popular="Sea Trek helmet walks, bay adventures",
        ),
        SEA_TREK_IMG,
        SEA_TREK_ALT,
    )


def _content_scuba() -> str:
    return _content_tour_page(
        "Discover scuba programs introduce cruise passengers to breathing underwater in a controlled environment — pool or shallow bay session with certified instructors. No prior experience needed; a stepping stone toward full certification.",
        [
            "Introductory dives under direct instructor supervision.",
            "Medical questionnaire required — disclose conditions honestly.",
            "3–4 hour format including briefing and equipment fitting.",
            "Not ideal to combine with El Yunque on the same port day.",
        ],
        [
            (SCUBA_IMG, SCUBA_ALT, "Pool Introduction", "Skills practice before open-water segment."),
            (SCUBA_IMG, SCUBA_ALT, "Shallow Bay Dive", "Controlled depth with one-on-one instructor support."),
            (SNORKEL_IMG, SNORKEL_ALT, "Upgrade Path", "Continue to certified courses on future visits."),
        ],
        dict(
            best_for="Adventurous first-time divers",
            activity_level="Moderate — physical activity underwater",
            popular="Discover scuba, resort courses",
        ),
        SCUBA_IMG,
        SCUBA_ALT,
    )


def _content_jewish() -> str:
    return _content_tour_page(
        "San Juan's Jewish heritage tour explores one of the oldest Jewish communities in the Americas — synagogue visits, historic quarter stories and the intersection of Spanish colonial and Jewish history in Old San Juan.",
        [
            "2–3 hour walking tour through Old San Juan landmarks.",
            "Synagogue and cultural sites with knowledgeable guides.",
            "Complements general historical tours with focused narrative.",
            "Modest dress may be requested at religious sites.",
        ],
        [
            (JEWISH_IMG, JEWISH_ALT, "Synagogue Visit", "One of the Western Hemisphere's oldest congregations."),
            (WALKING_IMG, WALKING_ALT, "Historic Quarter", "Colonial streets where Jewish merchants settled."),
            (HISTORICAL_IMG, HISTORICAL_ALT, "Cultural Context", "Spanish, American and Jewish layers of island history."),
        ],
        dict(
            best_for="Heritage travelers and cultural explorers",
            activity_level="Low — walking",
            popular="Jewish walking tours, heritage routes",
        ),
        JEWISH_IMG,
        JEWISH_ALT,
        highlights_title="Heritage Highlights",
        highlights_subtitle="Key sites on the San Juan Jewish heritage tour.",
    )


def _content_private_old_new() -> str:
    return _content_tour_page(
        "Private Old &amp; New San Juan tours let your group set the pace — extra time at El Morro, a Condado photo stop or a longer lunch break without a shared coach schedule. Drivers serving cruise guests understand all-aboard deadlines.",
        [
            "Custom route for families, couples or small groups.",
            "Split cost across passengers to rival per-person coach pricing.",
            "Flexible pickup from Pan American Pier or Old San Juan piers.",
            "Confirm return time in writing before payment.",
        ],
        [
            (PRIVATE_IMG, PRIVATE_ALT, "Your Schedule", "Pause for photos, coffee or shopping as you choose."),
            (OLD_NEW_IMG, OLD_NEW_ALT, "Old &amp; New Coverage", "Colonial forts plus modern San Juan districts."),
            (HISTORICAL_IMG, HISTORICAL_ALT, "Expert Guides", "Private guides available on many bookings."),
        ],
        dict(
            best_for="Groups wanting custom pacing",
            activity_level="Low to moderate — varies by itinerary",
            popular="Private SUVs, custom city tours",
        ),
        PRIVATE_IMG,
        PRIVATE_ALT,
    )


def _content_private_walking() -> str:
    return _content_tour_page(
        "A private walking tour of Old San Juan offers intimate access to forts, plazas and hidden lanes at your group's speed — ideal for couples, photographers and guests who prefer exploring on foot without a large tour bus.",
        [
            "2–3 hours focused entirely within the walled city.",
            "Adjust route for mobility needs and photo interests.",
            "Morning slots avoid afternoon heat on ramparts.",
            "Guide tips on lunch spots before return to ship.",
        ],
        [
            (WALKING_IMG, WALKING_ALT, "Fort Ramparts", "Private pacing at El Morro and city walls."),
            (HISTORICAL_IMG, HISTORICAL_ALT, "Hidden Corners", "Lanes and courtyards away from main crowds."),
            (PRIVATE_IMG, PRIVATE_ALT, "Personalised Route", "Cathedral, plazas or shopping — your choice."),
        ],
        dict(
            best_for="Couples and small groups on foot",
            activity_level="Low to moderate — walking",
            popular="Private walking guides, fort tours",
        ),
        PRIVATE_IMG,
        PRIVATE_ALT,
        highlights_title="Walking Tour Highlights",
        highlights_subtitle="What a private Old San Juan walk can include.",
    )


def _content_private_post_cruise() -> str:
    return _content_tour_page(
        "Post-cruise private Old &amp; New San Juan tours extend your Puerto Rico stay after disembarkation — luggage-friendly pickups, hotel drop-off and a full colonial-to-modern city loop without ship deadline pressure.",
        [
            "Designed for guests ending their cruise in San Juan.",
            "Hotel or airport transfer options — confirm when booking.",
            "Full-day pacing without all-aboard time constraints.",
            "Ideal for overnight stays before a flight home.",
        ],
        [
            (PRIVATE_IMG, PRIVATE_ALT, "Post-Cruise Pickup", "Meet at pier with bags — no rush back to ship."),
            (OLD_NEW_IMG, OLD_NEW_ALT, "Extended Itinerary", "More time at forts, lunch and modern districts."),
            (PORT_IMG, PORT_ALT, "Transfer Options", "Drop at hotel, airport or San Juan lodging."),
        ],
        dict(
            best_for="Guests disembarking in San Juan",
            activity_level="Low to moderate",
            return_ship="N/A — post-cruise extension",
            popular="Post-cruise private tours, city transfers",
        ),
        PRIVATE_IMG,
        PRIVATE_ALT,
        show_return_badge=False,
        highlights_title="Post-Cruise Highlights",
        highlights_subtitle="Explore San Juan at leisure after your cruise ends.",
    )


def main() -> None:
    print("Building San Juan Shore Excursion site…")

    write(
        "partials/nav.html",
        f"""<nav class="fixed top-0 left-0 right-0 z-50 bg-white/90 border-b border-pr-100 shadow-sm">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="flex items-center justify-between h-12">
      <a href="index.html" class="flex items-center gap-2">
        <div class="w-7 h-7 rounded-full btn-ocean flex items-center justify-center">
          <svg class="w-4 h-4 text-white" fill="currentColor" viewBox="0 0 24 24" aria-hidden="true">
            <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-1 14H9V8h2v8zm4 0h-2V8h2v8z"/>
          </svg>
        </div>
        <span class="font-display font-semibold text-ocean-800 text-base leading-tight">San Juan<br/><span class="text-[10px] font-body font-normal text-pr-600 tracking-widest uppercase">Shore Excursion</span></span>
      </a>
      <div class="hidden lg:flex items-center gap-5 text-sm font-medium">
        <a href="index.html" data-nav="home" class="text-gray-600 hover:text-ocean-600 transition-colors">Home</a>
        <a href="best-san-juan-shore-excursions.html" data-nav="excursions" class="text-gray-600 hover:text-ocean-600 transition-colors">Excursions</a>
        <a href="old-and-new-san-juan-tour.html" data-nav="old-san-juan" class="text-gray-600 hover:text-ocean-600 transition-colors">Old San Juan Tours</a>
        <a href="el-yunque-rainforest-waterfall-hike.html" data-nav="yunque" class="text-gray-600 hover:text-ocean-600 transition-colors">El Yunque</a>
        <a href="snorkel-adventure.html" data-nav="water" class="text-gray-600 hover:text-ocean-600 transition-colors">Water Tours</a>
        <a href="san-juan-port-guide.html" data-nav="port" class="text-gray-600 hover:text-ocean-600 transition-colors">Port Guide</a>
      </div>
      <a href="best-san-juan-shore-excursions.html" class="hidden md:inline-flex items-center gap-2 btn-ocean text-white text-sm font-semibold px-4 py-2 rounded-full shadow-md">
        Compare Tours
      </a>
      <button type="button" class="lg:hidden p-2 rounded-lg text-gray-600 hover:bg-sand-50" aria-label="Open menu">
        <svg class="w-6 h-6" fill="none" viewBox="0 0 24 24" stroke="currentColor" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"/></svg>
      </button>
    </div>
  </div>
</nav>
""",
    )

    write(
        "partials/footer.html",
        f"""  <footer class="bg-gray-900 text-gray-400 py-14">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-10 mb-12">
        <div class="sm:col-span-2 lg:col-span-1">
          <a href="index.html" class="font-display font-semibold text-white text-lg">{SITE}</a>
          <p class="mt-3 text-sm leading-relaxed">Planning guide for cruise visitors to San Juan, Puerto Rico. Not affiliated with any cruise line.</p>
        </div>
        <div>
          <h3 class="text-white text-sm font-semibold uppercase tracking-wider mb-4">Excursions</h3>
          <ul class="space-y-2 text-sm">
            <li><a href="old-and-new-san-juan-tour.html" class="hover:text-white transition-colors">Old &amp; New San Juan</a></li>
            <li><a href="historical-old-san-juan-tour.html" class="hover:text-white transition-colors">Historical Old San Juan</a></li>
            <li><a href="el-yunque-rainforest-waterfall-hike.html" class="hover:text-white transition-colors">El Yunque Rainforest</a></li>
            <li><a href="snorkel-adventure.html" class="hover:text-white transition-colors">Snorkel Adventure</a></li>
            <li><a href="sea-trek.html" class="hover:text-white transition-colors">Sea Trek</a></li>
            <li><a href="discover-scuba.html" class="hover:text-white transition-colors">Discover Scuba</a></li>
            <li><a href="san-juan-jewish-tour.html" class="hover:text-white transition-colors">Jewish Heritage Tour</a></li>
            <li><a href="private-old-and-new-san-juan.html" class="hover:text-white transition-colors">Private Old &amp; New</a></li>
            <li><a href="private-walking-tour-old-san-juan.html" class="hover:text-white transition-colors">Private Walking Tour</a></li>
            <li><a href="private-post-cruise-old-and-new-san-juan-tour.html" class="hover:text-white transition-colors">Post-Cruise Private Tour</a></li>
          </ul>
        </div>
        <div>
          <h3 class="text-white text-sm font-semibold uppercase tracking-wider mb-4">Guides</h3>
          <ul class="space-y-2 text-sm">
            <li><a href="best-san-juan-shore-excursions.html" class="hover:text-white transition-colors">Best Excursions</a></li>
            <li><a href="san-juan-port-guide.html" class="hover:text-white transition-colors">Port Guide</a></li>
            <li><a href="one-day-in-san-juan-from-a-cruise-ship.html" class="hover:text-white transition-colors">One Day in San Juan</a></li>
            <li><a href="old-san-juan-walking-guide.html" class="hover:text-white transition-colors">Walking Guide</a></li>
            <li><a href="is-san-juan-walkable-from-a-cruise-ship.html" class="hover:text-white transition-colors">Walkable From Port</a></li>
            <li><a href="old-san-juan-vs-new-san-juan.html" class="hover:text-white transition-colors">Old vs New San Juan</a></li>
          </ul>
        </div>
      </div>
      <div class="border-t border-gray-800 pt-8 text-xs text-center sm:text-left">
        <p>&copy; 2026 {SITE}. Verify times and prices with operators before booking.</p>
      </div>
    </div>
  </footer>
""",
    )

    write(
        "partials/trust-strip.html",
        f"""<section class="trust-strip" aria-label="San Juan shore excursion highlights">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <ul class="trust-strip__list">
      <li class="trust-strip__item"><span class="trust-strip__check" aria-hidden="true">✔</span> Old San Juan</li>
      <li class="trust-strip__item"><span class="trust-strip__check" aria-hidden="true">✔</span> El Yunque</li>
      <li class="trust-strip__item"><span class="trust-strip__check" aria-hidden="true">✔</span> Snorkel &amp; Sea Trek</li>
      <li class="trust-strip__item"><span class="trust-strip__check" aria-hidden="true">✔</span> Cruise-Friendly Returns</li>
    </ul>
  </div>
</section>
""",
    )

    heroes = {
        "hero-home.html": _hero_home(),
        "hero-excursions.html": _hero_inner(
            "San Juan · Puerto Rico",
            f"Best San Juan<br/><span class=\"{ACCENT}\">Shore Excursions</span>",
            "Compare Old San Juan tours, El Yunque rainforest hikes, snorkelling, Sea Trek, discover scuba and private options for your ship schedule.",
            BEST_IMG, BEST_ALT, breadcrumb="Best Excursions",
        ),
        "hero-port-guide.html": _hero_inner(
            "Cruise Passenger Guide",
            f"San Juan<br/><span class=\"{ACCENT}\">Cruise Port Guide</span>",
            "Pan American Pier, Old San Juan piers, taxis, USD currency, walkability and how to plan shore time in Puerto Rico.",
            PORT_IMG, PORT_ALT, breadcrumb="Port Guide",
            cta=("best-san-juan-shore-excursions.html", "View Shore Excursions →"),
            tags=["🚢 Cruise Port", "🏛️ Old San Juan", "💵 USD", "🌴 El Yunque"],
        ),
        "hero-one-day.html": _hero_inner(
            "Port Day Timeline",
            f"One Day in<br/><span class=\"{ACCENT}\">San Juan</span>",
            "Hour-by-hour plan from gangway to departure — Old San Juan, lunch and afternoon excursions with return buffer.",
            ONE_DAY_IMG, ONE_DAY_ALT, breadcrumb="One Day in San Juan",
        ),
        "hero-walking-guide.html": _hero_inner(
            "Old San Juan · Walking",
            f"Old San Juan<br/><span class=\"{ACCENT}\">Walking Guide</span>",
            "Self-guided and guided routes through forts, plazas and colorful cobblestone streets from the cruise port.",
            WALKING_IMG, WALKING_ALT, breadcrumb="Walking Guide",
        ),
        "hero-walkable.html": _hero_inner(
            "Cruise Port Access",
            f"Is San Juan<br/><span class=\"{ACCENT}\">Walkable</span> From a Cruise Ship?",
            "Pier-by-pier guide — when you can walk to Old San Juan and when a taxi or tour pickup is best.",
            PORT_IMG, PORT_ALT, breadcrumb="Walkable From Port",
        ),
        "hero-old-vs-new.html": _hero_inner(
            "City Districts",
            f"Old San Juan<br/><span class=\"{ACCENT}\">vs New San Juan</span>",
            "Colonial walled city versus modern Condado and business districts — what cruise passengers should know.",
            OLD_NEW_IMG, OLD_NEW_ALT, breadcrumb="Old vs New",
        ),
        "hero-old-new.html": _hero_inner(
            "Sightseeing · Puerto Rico",
            f"Old &amp; New<br/><span class=\"{ACCENT}\">San Juan Tour</span>",
            "Colonial forts, colorful streets and modern city highlights in one cruise-timed shore excursion.",
            OLD_NEW_IMG, OLD_NEW_ALT, breadcrumb="Old & New Tour",
        ),
        "hero-historical.html": _hero_inner(
            "Colonial History",
            f"Historical<br/><span class=\"{ACCENT}\">Old San Juan Tour</span>",
            "El Morro, Castillo San Cristóbal and centuries of Spanish colonial heritage on a guided walk.",
            HISTORICAL_IMG, HISTORICAL_ALT, breadcrumb="Historical Tour",
        ),
        "hero-yunque.html": _hero_inner(
            "Rainforest · Puerto Rico",
            f"El Yunque<br/><span class=\"{ACCENT}\">Rainforest Hike</span>",
            "Waterfall trails and tropical canopy 45–60 minutes from San Juan cruise port.",
            YUNQUE_IMG, YUNQUE_ALT, breadcrumb="El Yunque",
        ),
        "hero-snorkel.html": _hero_inner(
            "Caribbean Water",
            f"Snorkel<br/><span class=\"{ACCENT}\">Adventure</span>",
            "Reef snorkelling with gear and guides — clear Caribbean water on a cruise-friendly half-day trip.",
            SNORKEL_IMG, SNORKEL_ALT, breadcrumb="Snorkel Adventure",
        ),
        "hero-sea-trek.html": _hero_inner(
            "Underwater Walk",
            f"Sea Trek<br/><span class=\"{ACCENT}\">Excursion</span>",
            "Walk on the sea floor with a helmet — no scuba certification required for cruise passengers.",
            SEA_TREK_IMG, SEA_TREK_ALT, breadcrumb="Sea Trek",
        ),
        "hero-scuba.html": _hero_inner(
            "Introductory Dive",
            f"Discover<br/><span class=\"{ACCENT}\">Scuba</span>",
            "First-time scuba experience with certified instructors — shallow bay or pool introduction.",
            SCUBA_IMG, SCUBA_ALT, breadcrumb="Discover Scuba",
        ),
        "hero-jewish.html": _hero_inner(
            "Heritage · Old San Juan",
            f"San Juan<br/><span class=\"{ACCENT}\">Jewish Tour</span>",
            "Explore one of the oldest Jewish communities in the Americas within the colonial quarter.",
            JEWISH_IMG, JEWISH_ALT, breadcrumb="Jewish Heritage Tour",
        ),
        "hero-private-old-new.html": _hero_inner(
            "Custom Shore Trips",
            f"Private Old &amp;<br/><span class=\"{ACCENT}\">New San Juan</span>",
            "Private vans at your group's pace — colonial forts, modern districts and flexible stops.",
            PRIVATE_IMG, PRIVATE_ALT, breadcrumb="Private Old & New",
        ),
        "hero-private-walking.html": _hero_inner(
            "Private Walking",
            f"Private Walking<br/><span class=\"{ACCENT}\">Tour Old San Juan</span>",
            "Intimate fort and plaza routes for couples, families and photographers on foot.",
            WALKING_IMG, WALKING_ALT, breadcrumb="Private Walking Tour",
        ),
        "hero-private-post-cruise.html": _hero_inner(
            "Post-Cruise Extension",
            f"Post-Cruise<br/><span class=\"{ACCENT}\">Private Tour</span>",
            "Continue exploring San Juan after disembarkation — hotel transfers and unhurried city touring.",
            PRIVATE_IMG, PRIVATE_ALT, breadcrumb="Post-Cruise Tour",
        ),
    }
    for name, html in heroes.items():
        write(f"partials/{name}", html)

    contents = {
        "home.html": _content_home(),
        "best-san-juan-shore-excursions.html": _content_best(),
        "san-juan-port-guide.html": _content_port(),
        "one-day-in-san-juan-from-a-cruise-ship.html": _content_one_day(),
        "old-san-juan-walking-guide.html": _content_walking_guide(),
        "is-san-juan-walkable-from-a-cruise-ship.html": _content_walkable(),
        "old-san-juan-vs-new-san-juan.html": _content_old_vs_new(),
        "old-and-new-san-juan-tour.html": _content_old_new(),
        "historical-old-san-juan-tour.html": _content_historical(),
        "el-yunque-rainforest-waterfall-hike.html": _content_yunque(),
        "snorkel-adventure.html": _content_snorkel(),
        "sea-trek.html": _content_sea_trek(),
        "discover-scuba.html": _content_scuba(),
        "san-juan-jewish-tour.html": _content_jewish(),
        "private-old-and-new-san-juan.html": _content_private_old_new(),
        "private-walking-tour-old-san-juan.html": _content_private_walking(),
        "private-post-cruise-old-and-new-san-juan-tour.html": _content_private_post_cruise(),
    }
    for name, html in contents.items():
        write(f"content/{name}", html)

    pages = [
        dict(
            file="index.html",
            title=f"{SITE} | Old San Juan, El Yunque &amp; Water Tours from Cruise Port",
            description="Plan San Juan shore excursions for cruise passengers — Old San Juan walking tours, El Yunque rainforest, snorkelling, Sea Trek and private trips from Puerto Rico cruise port.",
            keywords="San Juan shore excursions, San Juan cruise excursions, Old San Juan tour, El Yunque cruise excursion, San Juan cruise port tours",
            path="",
            data_page="home",
            hero="partials/hero-home.html",
            content="home.html",
            schema=_home_schema(),
        ),
        dict(
            file="best-san-juan-shore-excursions.html",
            title="Best San Juan Shore Excursions | Compare Puerto Rico Cruise Tours",
            description="Compare the best San Juan shore excursions — Old San Juan, El Yunque, snorkelling, Sea Trek, discover scuba and private options with cruise timing.",
            keywords="best San Juan shore excursions, San Juan cruise port tours, compare San Juan excursions, Puerto Rico shore trips",
            path="best-san-juan-shore-excursions.html",
            data_page="excursions",
            hero="partials/hero-excursions.html",
            content="best-san-juan-shore-excursions.html",
            preload=BEST_IMG,
            schema={"@context": "https://schema.org", "@type": "WebPage", "name": "Best San Juan Shore Excursions", "url": f"{DOMAIN}/best-san-juan-shore-excursions.html"},
        ),
        dict(
            file="san-juan-port-guide.html",
            title="San Juan Cruise Port Guide | Puerto Rico for Cruise Passengers",
            description="San Juan cruise port guide — Pan American Pier, Old San Juan piers, taxis, USD currency, walkability, safety and top shore excursions.",
            keywords="San Juan cruise port guide, San Juan port day, cruise passenger guide San Juan, Old San Juan from cruise ship",
            path="san-juan-port-guide.html",
            data_page="port",
            hero="partials/hero-port-guide.html",
            content="san-juan-port-guide.html",
            preload=PORT_IMG,
            schema={"@context": "https://schema.org", "@type": "Article", "headline": "San Juan Cruise Port Guide", "url": f"{DOMAIN}/san-juan-port-guide.html"},
        ),
        dict(
            file="one-day-in-san-juan-from-a-cruise-ship.html",
            title="One Day in San Juan from a Cruise Ship | Port Itinerary",
            description="How to spend one day in San Juan on a cruise stop — Old San Juan morning, lunch and afternoon excursions with return-to-ship buffer.",
            keywords="one day in San Juan cruise, San Juan port day itinerary, cruise stop San Juan planning",
            path="one-day-in-san-juan-from-a-cruise-ship.html",
            data_page="port",
            hero="partials/hero-one-day.html",
            content="one-day-in-san-juan-from-a-cruise-ship.html",
            preload=ONE_DAY_IMG,
        ),
        dict(
            file="old-san-juan-walking-guide.html",
            title="Old San Juan Walking Guide | Cruise Port Walking Routes",
            description="Old San Juan walking guide for cruise passengers — El Morro, plazas, cobblestone streets and self-guided routes from the port.",
            keywords="Old San Juan walking guide, walk Old San Juan cruise, El Morro walking tour cruise",
            path="old-san-juan-walking-guide.html",
            data_page="old-san-juan",
            hero="partials/hero-walking-guide.html",
            content="old-san-juan-walking-guide.html",
            preload=WALKING_IMG,
        ),
        dict(
            file="is-san-juan-walkable-from-a-cruise-ship.html",
            title="Is San Juan Walkable From a Cruise Ship? | Pier-by-Pier Guide",
            description="Is San Juan walkable from your cruise ship? Pan American Pier vs Old San Juan piers — when to walk and when to take a taxi.",
            keywords="San Juan walkable cruise ship, walk to Old San Juan from cruise port, Pan American Pier taxi",
            path="is-san-juan-walkable-from-a-cruise-ship.html",
            data_page="port",
            hero="partials/hero-walkable.html",
            content="is-san-juan-walkable-from-a-cruise-ship.html",
            preload=PORT_IMG,
        ),
        dict(
            file="old-san-juan-vs-new-san-juan.html",
            title="Old San Juan vs New San Juan | Cruise Passenger Guide",
            description="Old San Juan vs New San Juan — colonial walled city versus modern districts for cruise passengers planning a port day.",
            keywords="Old San Juan vs New San Juan, San Juan districts cruise, Condado vs Old San Juan",
            path="old-san-juan-vs-new-san-juan.html",
            data_page="old-san-juan",
            hero="partials/hero-old-vs-new.html",
            content="old-san-juan-vs-new-san-juan.html",
            preload=OLD_NEW_IMG,
        ),
        dict(
            file="old-and-new-san-juan-tour.html",
            title="Old &amp; New San Juan Tour | San Juan Cruise Shore Excursion",
            description="Old and New San Juan tour for cruise passengers — colonial forts, colorful streets and modern districts with cruise-friendly returns.",
            keywords="Old and New San Juan tour, San Juan shore excursion, Old San Juan cruise tour",
            path="old-and-new-san-juan-tour.html",
            data_page="old-san-juan",
            hero="partials/hero-old-new.html",
            content="old-and-new-san-juan-tour.html",
            preload=OLD_NEW_IMG,
            schema=_tourist_trip_schema("Old & New San Juan Tour", "Colonial forts and modern San Juan districts for cruise passengers."),
        ),
        dict(
            file="historical-old-san-juan-tour.html",
            title="Historical Old San Juan Tour | El Morro Cruise Excursion",
            description="Historical Old San Juan walking tour — El Morro, Castillo San Cristóbal and colonial landmarks for cruise guests.",
            keywords="historical Old San Juan tour, El Morro cruise excursion, Old San Juan walking tour",
            path="historical-old-san-juan-tour.html",
            data_page="old-san-juan",
            hero="partials/hero-historical.html",
            content="historical-old-san-juan-tour.html",
            preload=HISTORICAL_IMG,
            schema=_tourist_trip_schema("Historical Old San Juan Tour", "Guided walk through El Morro and colonial Old San Juan."),
        ),
        dict(
            file="el-yunque-rainforest-waterfall-hike.html",
            title="El Yunque Rainforest Waterfall Hike | San Juan Cruise Excursion",
            description="El Yunque rainforest waterfall hike from San Juan cruise port — tropical trails 45–60 minutes from the pier with cruise-timed returns.",
            keywords="El Yunque cruise excursion, El Yunque from San Juan port, rainforest hike Puerto Rico cruise",
            path="el-yunque-rainforest-waterfall-hike.html",
            data_page="yunque",
            hero="partials/hero-yunque.html",
            content="el-yunque-rainforest-waterfall-hike.html",
            preload=YUNQUE_IMG,
            schema=_tourist_trip_schema("El Yunque Rainforest Waterfall Hike", "Rainforest waterfall trail excursion from San Juan cruise port."),
        ),
        dict(
            file="snorkel-adventure.html",
            title="Snorkel Adventure | San Juan Cruise Shore Excursion",
            description="Snorkel adventure excursions from San Juan — reef sites, tropical fish and clear Caribbean water with gear and guides.",
            keywords="San Juan snorkel excursion, snorkel adventure cruise port, Puerto Rico snorkel tour",
            path="snorkel-adventure.html",
            data_page="water",
            hero="partials/hero-snorkel.html",
            content="snorkel-adventure.html",
            preload=SNORKEL_IMG,
            schema=_tourist_trip_schema("Snorkel Adventure", "Reef snorkelling shore excursion from San Juan cruise port."),
        ),
        dict(
            file="sea-trek.html",
            title="Sea Trek Excursion | San Juan Cruise Port Water Tour",
            description="Sea Trek underwater helmet walk from San Juan — no scuba certification required, cruise-friendly timing.",
            keywords="Sea Trek San Juan, underwater walk cruise excursion, San Juan water tour",
            path="sea-trek.html",
            data_page="water",
            hero="partials/hero-sea-trek.html",
            content="sea-trek.html",
            preload=SEA_TREK_IMG,
            schema=_tourist_trip_schema("Sea Trek", "Underwater helmet walk excursion for San Juan cruise passengers."),
        ),
        dict(
            file="discover-scuba.html",
            title="Discover Scuba | Introductory Dive San Juan Cruise Excursion",
            description="Discover scuba introductory dives for cruise passengers in San Juan — certified instructors, no prior experience needed.",
            keywords="discover scuba San Juan, introductory dive cruise port, San Juan scuba excursion",
            path="discover-scuba.html",
            data_page="water",
            hero="partials/hero-scuba.html",
            content="discover-scuba.html",
            preload=SCUBA_IMG,
            schema=_tourist_trip_schema("Discover Scuba", "Introductory scuba experience for San Juan cruise guests."),
        ),
        dict(
            file="san-juan-jewish-tour.html",
            title="San Juan Jewish Tour | Heritage Walking Excursion",
            description="San Juan Jewish heritage tour — synagogue, historic quarter and colonial Jewish history for cruise passengers.",
            keywords="San Juan Jewish tour, Jewish heritage Old San Juan, synagogue tour cruise",
            path="san-juan-jewish-tour.html",
            data_page="old-san-juan",
            hero="partials/hero-jewish.html",
            content="san-juan-jewish-tour.html",
            preload=JEWISH_IMG,
            schema=_tourist_trip_schema("San Juan Jewish Tour", "Jewish heritage walking tour in Old San Juan."),
        ),
        dict(
            file="private-old-and-new-san-juan.html",
            title="Private Old &amp; New San Juan Tour | Custom Cruise Excursion",
            description="Private Old and New San Juan tours for cruise groups — custom pacing, port pickup and flexible colonial-to-modern routes.",
            keywords="private San Juan tour cruise, private Old San Juan excursion, custom San Juan shore trip",
            path="private-old-and-new-san-juan.html",
            data_page="private",
            hero="partials/hero-private-old-new.html",
            content="private-old-and-new-san-juan.html",
            preload=PRIVATE_IMG,
            schema=_tourist_trip_schema("Private Old & New San Juan Tour", "Private custom tour of Old and New San Juan."),
        ),
        dict(
            file="private-walking-tour-old-san-juan.html",
            title="Private Walking Tour Old San Juan | Cruise Shore Excursion",
            description="Private walking tour of Old San Juan for cruise passengers — forts, plazas and lanes at your group's pace.",
            keywords="private walking tour Old San Juan, private Old San Juan cruise tour",
            path="private-walking-tour-old-san-juan.html",
            data_page="private",
            hero="partials/hero-private-walking.html",
            content="private-walking-tour-old-san-juan.html",
            preload=WALKING_IMG,
            schema=_tourist_trip_schema("Private Walking Tour Old San Juan", "Private guided walk through Old San Juan."),
        ),
        dict(
            file="private-post-cruise-old-and-new-san-juan-tour.html",
            title="Post-Cruise Private Old &amp; New San Juan Tour",
            description="Post-cruise private Old and New San Juan tour after disembarkation — hotel transfers and unhurried city sightseeing.",
            keywords="post cruise San Juan tour, private tour after cruise San Juan, disembark San Juan excursion",
            path="private-post-cruise-old-and-new-san-juan-tour.html",
            data_page="private",
            hero="partials/hero-private-post-cruise.html",
            content="private-post-cruise-old-and-new-san-juan-tour.html",
            preload=PRIVATE_IMG,
            schema=_tourist_trip_schema("Post-Cruise Private Old & New San Juan Tour", "Private tour after cruise disembarkation in San Juan."),
        ),
    ]

    for p in pages:
        write(
            p["file"],
            page_shell(
                title=p["title"],
                description=p["description"],
                keywords=p["keywords"],
                canonical_path=p["path"],
                data_page=p["data_page"],
                hero=p["hero"],
                content=p["content"],
                preload=p.get("preload", HOME_HERO),
                schema=p.get("schema"),
            ),
        )

    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")

    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc, priority, freq in SITEMAP_PAGES:
        url = f"{DOMAIN}/{loc}" if loc else f"{DOMAIN}/"
        lines += [
            "  <url>",
            f"    <loc>{url}</loc>",
            f"    <lastmod>{DATE}</lastmod>",
            f"    <changefreq>{freq}</changefreq>",
            f"    <priority>{priority}</priority>",
            "  </url>",
        ]
    lines.append("</urlset>")
    write("sitemap.xml", "\n".join(lines) + "\n")

    write(
        "package.json",
        """{
  "name": "san-juan-shore-excursion",
  "private": true,
  "scripts": {
    "build": "python3 scripts/build-san-juan-site.py",
    "images": "python3 scripts/fetch-san-juan-images.py",
    "deploy": "wrangler deploy",
    "preview": "python3 -m http.server 8904"
  },
  "devDependencies": {
    "wrangler": "^4.94.0"
  }
}
""",
    )

    write(
        "wrangler.jsonc",
        """{
  "$schema": "node_modules/wrangler/config-schema.json",
  "name": "san-juan-shore-excursion",
  "compatibility_date": "2026-06-05",
  "observability": { "enabled": true },
  "assets": { "directory": "." },
  "routes": [
    {
      "pattern": "sanjuanshoreexcursion.com",
      "custom_domain": true
    }
  ]
}
""",
    )

    write(
        "deploy.sh",
        f"""#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"

if [[ ! -f node_modules/.bin/wrangler ]]; then
  npm install
fi

echo "Deploying {SITE} to Cloudflare..."
npx wrangler deploy

echo "Done. Check {DOMAIN}/ shortly."
""",
    )

    (ROOT / "deploy.sh").chmod(0o755)

    images_dir = ROOT / "images"
    images_dir.mkdir(exist_ok=True)
    for img in ALL_IMAGES:
        p = ROOT / img
        if p.exists() and p.stat().st_size > 5000:
            continue
        p.write_bytes(PLACEHOLDER_PNG)

    print("Done.")


if __name__ == "__main__":
    main()
