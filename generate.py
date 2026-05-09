import os

OUT = "/home/roofing-website"

# ── SHARED CSS (inline for standalone HTML files) ──────────────────────────
SHARED_CSS = open(f"{OUT}/shared.css").read()

SHARED_JS = """
  const revealEls = document.querySelectorAll('.reveal');
  const observer = new IntersectionObserver((entries) => {
    entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add('visible'); observer.unobserve(e.target); } });
  }, { threshold: 0.12 });
  revealEls.forEach(el => observer.observe(el));
  document.querySelector('.hamburger')?.addEventListener('click', () => {
    document.getElementById('mobileMenu').classList.toggle('open');
  });
  window.addEventListener('scroll', () => {
    const nav = document.querySelector('nav');
    if (nav) nav.style.boxShadow = window.scrollY > 50 ? '0 4px 32px rgba(0,0,0,0.15)' : '0 2px 20px rgba(0,0,0,0.10)';
  });
"""

def topbar():
    return """
<div class="topbar">
  <div class="topbar-inner">
    <div class="topbar-links">
      <a href="storm-damage.html">Storm Damage</a>
      <a href="contact.html">Financing Options</a>
      <a href="contact.html">Free Estimate</a>
    </div>
    <a href="tel:+17032817663" class="topbar-phone">📞 (703) 281-7663</a>
  </div>
</div>"""

def navbar(active=""):
    pages = [
        ("index.html", "Home"),
        ("about.html", "About Us"),
        ("services.html", "Services"),
        ("testimonials.html", "Testimonials"),
        ("storm-damage.html", "Storm Damage"),
        ("contact.html", "Contact Us"),
    ]
    links = ""
    for href, label in pages:
        cls = ' class="active"' if label == active else ''
        if label == "Services":
            links += f"""<li><a href="{href}"{cls}>Services</a>
              <div class="dropdown">
                <a href="services.html#roofing">Roof Installation &amp; Repair</a>
                <a href="services.html#windows">Windows</a>
                <a href="services.html#skylights">Skylight Installation</a>
                <a href="services.html#siding">Siding</a>
                <a href="services.html#gutters">Gutter Installation</a>
              </div></li>"""
        elif label == "Contact Us":
            links += f'<li><a href="{href}" class="nav-cta">Get A Quote</a></li>'
        else:
            links += f'<li><a href="{href}"{cls}>{label}</a></li>'
    mobile = "".join(f'<a href="{h}">{l}</a>' for h, l in pages)
    return f"""
<nav>
  <div class="nav-inner">
    <a href="index.html" class="logo">
      <div class="logo-icon"></div>
      <div class="logo-text">
        <span class="logo-name">Pinnacle Roofing</span>
        <span class="logo-sub">Residential &amp; Commercial</span>
      </div>
    </a>
    <ul class="nav-links">{links}</ul>
    <button class="hamburger" aria-label="Menu"><span></span><span></span><span></span></button>
  </div>
  <div class="mobile-menu" id="mobileMenu">{mobile}</div>
</nav>"""

def footer():
    return """
<footer>
  <div class="footer-inner">
    <div class="footer-grid">
      <div>
        <div class="footer-logo">
          <a href="index.html" class="logo">
            <div class="logo-icon"></div>
            <div class="logo-text">
              <span class="logo-name">Pinnacle Roofing</span>
              <span class="logo-sub">Residential &amp; Commercial</span>
            </div>
          </a>
        </div>
        <p class="footer-about">From start to finish, we maintain the highest standards of project management and workmanship. Proudly serving the greater Virginia area for over 20 years.</p>
        <div class="footer-social">
          <a href="#" title="Facebook">f</a>
          <a href="#" title="Instagram">in</a>
          <a href="#" title="LinkedIn">li</a>
          <a href="#" title="YouTube">yt</a>
        </div>
      </div>
      <div class="footer-col">
        <h5>Services</h5>
        <ul>
          <li><a href="services.html#roofing">Roof Installation</a></li>
          <li><a href="services.html#roofing">Roof Repair</a></li>
          <li><a href="services.html#windows">Windows</a></li>
          <li><a href="services.html#skylights">Skylights</a></li>
          <li><a href="services.html#siding">Siding</a></li>
          <li><a href="services.html#gutters">Gutters</a></li>
          <li><a href="storm-damage.html">Storm Damage</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h5>Company</h5>
        <ul>
          <li><a href="about.html">About Us</a></li>
          <li><a href="testimonials.html">Testimonials</a></li>
          <li><a href="storm-damage.html">Storm Damage</a></li>
          <li><a href="contact.html">Contact Us</a></li>
          <li><a href="contact.html">Financing</a></li>
          <li><a href="contact.html">Free Quote</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h5>Contact Us</h5>
        <div class="footer-contact">
          <div class="footer-contact-item"><span class="footer-contact-icon">📞</span><div><a href="tel:+17032817663">(703) 281-7663</a></div></div>
          <div class="footer-contact-item"><span class="footer-contact-icon">📧</span><div><a href="mailto:info@pinnacleroofing.com">info@pinnacleroofing.com</a></div></div>
          <div class="footer-contact-item"><span class="footer-contact-icon">📍</span><div>21635 Cascades Pkwy<br>Sterling, VA 20166</div></div>
          <div class="footer-contact-item"><span class="footer-contact-icon">🕐</span><div>Mon–Fri: 8am – 6pm<br>Sat: 9am – 3pm</div></div>
        </div>
      </div>
    </div>
  </div>
  <div class="footer-bottom">
    <span>©2025 Pinnacle Roofing, LLC. All rights reserved.</span>
    <span>Privacy Policy · Terms of Service</span>
  </div>
</footer>"""

def cta_strip(title="Ready for a New Roof?", desc="Get your free estimate today — no pressure, just honest answers from certified professionals.", btn="Get A Free Quote", href="contact.html"):
    return f"""
<div class="cta-strip">
  <h2>{title}</h2>
  <p>{desc}</p>
  <a href="{href}" class="btn">{btn} →</a>
</div>"""

def page(title, active, css_extra, body, js_extra=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} | Pinnacle Roofing</title>
<style>
{SHARED_CSS}
{css_extra}
</style>
</head>
<body>
{topbar()}
{navbar(active)}
{body}
{footer()}
<script>
{SHARED_JS}
{js_extra}
</script>
</body>
</html>"""

# ══════════════════════════════════════════════════════════════
# PAGE 1 — HOME (index.html)
# ══════════════════════════════════════════════════════════════
home_css = """
.hero { position: relative; min-height: 92vh; display: flex; align-items: center; overflow: hidden; background: var(--navy); }
.hero-bg { position: absolute; inset: 0; background: linear-gradient(105deg, rgba(15,25,35,0.93) 0%, rgba(15,25,35,0.65) 60%, rgba(15,25,35,0.35) 100%), url('https://images.unsplash.com/photo-1600585152220-90363fe7e115?w=1920&q=80') center/cover no-repeat; }
.hero-accent { position: absolute; bottom: 0; left: 0; right: 0; height: 6px; background: var(--red); }
.hero-badge { position: absolute; top: 40px; right: 80px; width: 110px; height: 110px; background: var(--red); border-radius: 50%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; color: var(--white); padding: 12px; box-shadow: 0 8px 32px rgba(183,33,37,0.5); animation: float 4s ease-in-out infinite; }
@keyframes float { 0%,100% { transform:translateY(0); } 50% { transform:translateY(-8px); } }
.hero-badge-num { font-family: var(--font-display); font-size: 2rem; font-weight: 800; line-height: 1; }
.hero-badge-text { font-size: 0.58rem; font-weight: 700; letter-spacing: 0.1em; text-transform: uppercase; opacity: 0.9; line-height: 1.3; }
.hero-content { position: relative; z-index: 2; max-width: 1240px; margin: 0 auto; padding: 100px 24px 80px; width: 100%; }
.hero-tag { display: inline-flex; align-items: center; gap: 10px; background: rgba(183,33,37,0.2); border: 1px solid rgba(183,33,37,0.5); border-radius: 2px; padding: 6px 14px; font-family: var(--font-cond); font-size: 0.78rem; font-weight: 700; letter-spacing: 0.15em; text-transform: uppercase; color: rgba(255,255,255,0.9); margin-bottom: 24px; }
.hero-tag::before { content: ''; width: 20px; height: 2px; background: var(--red); }
.hero h1 { font-family: var(--font-display); font-size: clamp(2.6rem, 6vw, 5rem); font-weight: 800; color: var(--white); line-height: 1.08; max-width: 680px; margin-bottom: 22px; letter-spacing: -0.02em; }
.hero h1 em { font-style: normal; color: var(--red-light); }
.hero-desc { font-size: 1.1rem; color: rgba(255,255,255,0.75); max-width: 520px; line-height: 1.7; margin-bottom: 40px; font-weight: 300; }
.hero-btns { display: flex; gap: 14px; flex-wrap: wrap; }
.hero-stats { display: flex; gap: 40px; margin-top: 60px; padding-top: 40px; border-top: 1px solid rgba(255,255,255,0.12); flex-wrap: wrap; }
.hero-stat-num { font-family: var(--font-display); font-size: 2.4rem; font-weight: 800; color: var(--white); line-height: 1; }
.hero-stat-num span { color: var(--red-light); }
.hero-stat-label { font-size: 0.78rem; font-weight: 600; letter-spacing: 0.12em; text-transform: uppercase; color: rgba(255,255,255,0.5); margin-top: 4px; }
.award-banner { background: var(--red); padding: 28px 24px; text-align: center; }
.award-banner-tag { font-family: var(--font-cond); font-size: 0.72rem; font-weight: 700; letter-spacing: 0.2em; text-transform: uppercase; color: rgba(255,255,255,0.7); margin-bottom: 6px; }
.award-banner-title { font-family: var(--font-display); font-size: 1.25rem; font-weight: 700; color: var(--white); }
.services-bg { background: var(--light); }
.services-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px,1fr)); gap: 24px; }
.service-card { background: var(--white); border-radius: 6px; overflow: hidden; box-shadow: 0 2px 16px rgba(0,0,0,0.07); transition: transform 0.3s, box-shadow 0.3s; text-decoration: none; color: inherit; display: flex; flex-direction: column; }
.service-card:hover { transform: translateY(-6px); box-shadow: 0 12px 40px rgba(0,0,0,0.12); }
.service-img-wrap { position: relative; height: 180px; overflow: hidden; }
.service-img { width: 100%; height: 100%; object-fit: cover; transition: transform 0.4s; }
.service-card:hover .service-img { transform: scale(1.06); }
.service-img-overlay { position: absolute; inset: 0; background: rgba(183,33,37,0.55); display: flex; align-items: center; justify-content: center; opacity: 0; transition: opacity 0.3s; }
.service-card:hover .service-img-overlay { opacity: 1; }
.service-img-overlay span { color: var(--white); font-family: var(--font-cond); font-size: 0.82rem; font-weight: 700; letter-spacing: 0.15em; text-transform: uppercase; border: 2px solid var(--white); padding: 7px 16px; border-radius: 2px; }
.service-body { padding: 22px; flex: 1; }
.service-icon { width: 40px; height: 40px; background: rgba(183,33,37,0.1); border-radius: 6px; display: flex; align-items: center; justify-content: center; margin-bottom: 12px; font-size: 1.15rem; }
.service-body h3 { font-family: var(--font-display); font-size: 1.1rem; font-weight: 700; color: var(--navy); margin-bottom: 8px; }
.service-body p { font-size: 0.86rem; color: var(--gray); line-height: 1.65; }
.service-foot { padding: 14px 22px; border-top: 1px solid var(--light); font-family: var(--font-cond); font-size: 0.8rem; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; color: var(--red); }
.why-section { background: var(--navy); position: relative; overflow: hidden; }
.why-section::before { content: ''; position: absolute; right: -100px; top: -100px; width: 500px; height: 500px; background: radial-gradient(circle, rgba(183,33,37,0.15) 0%, transparent 70%); pointer-events: none; }
.why-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 60px; align-items: center; }
.why-feat { display: flex; gap: 18px; align-items: flex-start; margin-bottom: 28px; }
.why-feat-icon { width: 50px; height: 50px; background: rgba(183,33,37,0.2); border: 1px solid rgba(183,33,37,0.4); border-radius: 6px; display: flex; align-items: center; justify-content: center; flex-shrink: 0; font-size: 1.3rem; }
.why-feat-body h4 { font-family: var(--font-cond); font-size: 1.05rem; font-weight: 700; letter-spacing: 0.04em; text-transform: uppercase; color: var(--white); margin-bottom: 6px; }
.why-feat-body p { font-size: 0.88rem; color: rgba(255,255,255,0.55); line-height: 1.65; }
.why-visual { position: relative; }
.why-visual img { width: 100%; height: 420px; object-fit: cover; border-radius: 8px; display: block; }
.why-visual-badge { position: absolute; bottom: 24px; left: 24px; background: var(--red); color: var(--white); padding: 16px 20px; border-radius: 6px; }
.why-visual-badge-num { font-family: var(--font-display); font-size: 2rem; font-weight: 800; line-height: 1; }
.why-visual-badge-label { font-size: 0.72rem; font-weight: 700; letter-spacing: 0.1em; text-transform: uppercase; opacity: 0.85; }
.brands-row { display: flex; justify-content: center; align-items: center; flex-wrap: wrap; gap: 12px 28px; }
.brand-pill { padding: 9px 20px; border: 1.5px solid #dde4ea; border-radius: 30px; font-family: var(--font-cond); font-size: 0.88rem; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; color: var(--slate); transition: all 0.2s; cursor: default; }
.brand-pill:hover { border-color: var(--red); color: var(--red); background: rgba(183,33,37,0.04); }
.testi-mini-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px,1fr)); gap: 24px; }
.testi-card { background: var(--white); border-radius: 6px; padding: 28px; box-shadow: 0 2px 16px rgba(0,0,0,0.06); border-bottom: 4px solid transparent; transition: border-color 0.3s, transform 0.3s; }
.testi-card:hover { border-color: var(--red); transform: translateY(-4px); }
.testi-quote { font-size: 3rem; color: var(--red); font-family: Georgia,serif; line-height: 0.8; margin-bottom: 14px; opacity: 0.3; }
.testi-stars { color: #f5a623; font-size: 0.9rem; letter-spacing: 2px; margin-bottom: 10px; }
.testi-text { font-size: 0.88rem; color: var(--slate); line-height: 1.75; font-style: italic; margin-bottom: 20px; font-weight: 300; }
.testi-author { display: flex; align-items: center; gap: 12px; }
.testi-avatar { width: 40px; height: 40px; border-radius: 50%; background: var(--red); display: flex; align-items: center; justify-content: center; color: var(--white); font-family: var(--font-display); font-size: 0.95rem; font-weight: 700; flex-shrink: 0; }
.testi-name { font-weight: 700; font-size: 0.86rem; color: var(--navy); }
.testi-role { font-size: 0.76rem; color: var(--gray); }
@media(max-width:1024px){ .why-grid{grid-template-columns:1fr;} .why-visual{display:none;} }
@media(max-width:768px){ .hero-badge{display:none;} .hero-stats{gap:24px;} }
"""

home_body = """
<section class="hero">
  <div class="hero-bg"></div>
  <div class="hero-accent"></div>
  <div class="hero-badge">
    <span class="hero-badge-num">20+</span>
    <span class="hero-badge-text">Years of Excellence</span>
  </div>
  <div class="hero-content">
    <div class="hero-tag">GAF Master Elite Contractor</div>
    <h1>Residential &amp; <em>Commercial</em> Roofing</h1>
    <p class="hero-desc">From start to finish, we maintain the highest standards of project management and workmanship. Trust your roof to the region's most certified professionals.</p>
    <div class="hero-btns">
      <a href="contact.html" class="btn btn-primary">Get A Free Quote →</a>
      <a href="services.html" class="btn btn-outline-light">Our Services</a>
    </div>
    <div class="hero-stats">
      <div class="hero-stat"><div class="hero-stat-num">5K<span>+</span></div><div class="hero-stat-label">Roofs Installed</div></div>
      <div class="hero-stat"><div class="hero-stat-num">20<span>+</span></div><div class="hero-stat-label">Years in Business</div></div>
      <div class="hero-stat"><div class="hero-stat-num">4.9<span>★</span></div><div class="hero-stat-label">Google Rating</div></div>
      <div class="hero-stat"><div class="hero-stat-num">100<span>%</span></div><div class="hero-stat-label">Satisfaction</div></div>
    </div>
  </div>
</section>

<div class="award-banner">
  <div style="max-width:900px;margin:0 auto;">
    <div class="award-banner-tag">Recognition</div>
    <div class="award-banner-title">GAF President's Club 3-Star Award Winner — A mark of exceptional quality earned by fewer than 2% of all roofers nationwide.</div>
  </div>
</div>

<section class="services-bg">
  <div class="section-inner">
    <div class="section-header" style="display:flex;justify-content:space-between;align-items:flex-end;flex-wrap:wrap;gap:16px;">
      <div><div class="section-tag">What We Do</div><h2 class="section-title">Our Services</h2></div>
      <a href="services.html" class="btn btn-outline-dark" style="font-size:0.82rem;padding:12px 24px;">View All →</a>
    </div>
    <div class="services-grid">
      <a href="services.html#roofing" class="service-card reveal">
        <div class="service-img-wrap"><img src="https://images.unsplash.com/photo-1632207691143-643e2a9a9361?w=600&q=80" alt="Roofing" class="service-img"><div class="service-img-overlay"><span>Learn More</span></div></div>
        <div class="service-body"><div class="service-icon">🏠</div><h3>Roofing</h3><p>Asphalt, cedar shake, flat, clay tile, copper, or metal — expert installs and repairs.</p></div>
        <div class="service-foot">Learn More →</div>
      </a>
      <a href="services.html#windows" class="service-card reveal reveal-d1">
        <div class="service-img-wrap"><img src="https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=600&q=80" alt="Windows" class="service-img"><div class="service-img-overlay"><span>Learn More</span></div></div>
        <div class="service-body"><div class="service-icon">🪟</div><h3>Windows</h3><p>Energy-efficient Provia windows installed with the same care we give every project.</p></div>
        <div class="service-foot">Learn More →</div>
      </a>
      <a href="services.html#skylights" class="service-card reveal reveal-d2">
        <div class="service-img-wrap"><img src="https://images.unsplash.com/photo-1600585154526-990dced4db0d?w=600&q=80" alt="Skylights" class="service-img"><div class="service-img-overlay"><span>Learn More</span></div></div>
        <div class="service-body"><div class="service-icon">☀️</div><h3>Skylights</h3><p>Velux skylight installation and repair — bringing natural light to any space.</p></div>
        <div class="service-foot">Learn More →</div>
      </a>
      <a href="services.html#siding" class="service-card reveal reveal-d3">
        <div class="service-img-wrap"><img src="https://images.unsplash.com/photo-1572120360610-d971b9d7767c?w=600&q=80" alt="Siding" class="service-img"><div class="service-img-overlay"><span>Learn More</span></div></div>
        <div class="service-body"><div class="service-icon">🏗️</div><h3>Siding</h3><p>Durable, beautiful siding that protects and enhances your home's exterior.</p></div>
        <div class="service-foot">Learn More →</div>
      </a>
      <a href="services.html#gutters" class="service-card reveal reveal-d4">
        <div class="service-img-wrap"><img src="https://images.unsplash.com/photo-1504307651254-35680f356dfd?w=600&q=80" alt="Gutters" class="service-img"><div class="service-img-overlay"><span>Learn More</span></div></div>
        <div class="service-body"><div class="service-icon">💧</div><h3>Gutters</h3><p>Custom gutter and downspout solutions with baked-on color finishes.</p></div>
        <div class="service-foot">Learn More →</div>
      </a>
    </div>
  </div>
</section>

<section class="why-section">
  <div class="section-inner">
    <div class="why-grid">
      <div>
        <div class="section-tag" style="color:rgba(255,255,255,0.4)">Why Choose Us</div>
        <h2 class="section-title" style="color:var(--white)">A Top-Tier Standard, Every Single Time</h2>
        <p class="section-desc" style="color:rgba(255,255,255,0.5)">Our certifications represent a commitment to excellence that shows in every project.</p>
        <div style="margin-top:36px">
          <div class="why-feat reveal"><div class="why-feat-icon">🏆</div><div class="why-feat-body"><h4>GAF Master Elite Certified</h4><p>Less than 2% of all roofers achieve this status. We're among the best in the region.</p></div></div>
          <div class="why-feat reveal reveal-d1"><div class="why-feat-icon">⚡</div><div class="why-feat-body"><h4>One-Day Installations</h4><p>Most residential roof replacements are completed within a single day.</p></div></div>
          <div class="why-feat reveal reveal-d2"><div class="why-feat-icon">🛡️</div><div class="why-feat-body"><h4>Industry-Leading Warranties</h4><p>GAF system installs come with the strongest warranties available.</p></div></div>
          <div class="why-feat reveal reveal-d3"><div class="why-feat-icon">🔍</div><div class="why-feat-body"><h4>Insurance Claim Experts</h4><p>We work directly with insurance companies to handle storm damage claims.</p></div></div>
        </div>
        <div style="margin-top:36px"><a href="about.html" class="btn btn-outline-light">Our Story →</a></div>
      </div>
      <div class="why-visual reveal">
        <img src="https://images.unsplash.com/photo-1591129841117-3adfd313e34f?w=700&q=80" alt="Roofing work">
        <div class="why-visual-badge"><div class="why-visual-badge-num">4.9★</div><div class="why-visual-badge-label">Google Rating</div></div>
      </div>
    </div>
  </div>
</section>

<section style="background:var(--white);padding:60px 24px;">
  <div class="brands-row" style="max-width:1240px;margin:0 auto;">
    <span class="brand-pill">GAF</span><span class="brand-pill">James Hardie</span><span class="brand-pill">Velux</span><span class="brand-pill">ProVia</span><span class="brand-pill">CertainTeed</span><span class="brand-pill">EcoStar</span><span class="brand-pill">Englert</span><span class="brand-pill">LeafBlaster</span><span class="brand-pill">GutterGlove</span>
  </div>
</section>

<section style="background:var(--light)">
  <div class="section-inner">
    <div class="section-header" style="text-align:center;display:flex;flex-direction:column;align-items:center;">
      <div class="section-tag" style="justify-content:center">Client Experiences</div>
      <h2 class="section-title">What Our Customers Are Saying</h2>
    </div>
    <div class="testi-mini-grid">
      <div class="testi-card reveal"><div class="testi-quote">"</div><div class="testi-stars">★★★★★</div><p class="testi-text">Excellent crew and near-zero footprint despite a huge roof replacement. Finished in a day — incredible. Highly recommend!</p><div class="testi-author"><div class="testi-avatar">C</div><div><div class="testi-name">Conrad V.</div><div class="testi-role">Verified Customer</div></div></div></div>
      <div class="testi-card reveal reveal-d1"><div class="testi-quote">"</div><div class="testi-stars">★★★★★</div><p class="testi-text">From the first estimate to the final walk-through, nothing but professional. Installation was fast and cleanup was spotless.</p><div class="testi-author"><div class="testi-avatar">A</div><div><div class="testi-name">Alex V.</div><div class="testi-role">Verified Customer</div></div></div></div>
      <div class="testi-card reveal reveal-d2"><div class="testi-quote">"</div><div class="testi-stars">★★★★★</div><p class="testi-text">Competitive pricing and a job well done in one day. A nasty storm came through and everything still functions perfectly.</p><div class="testi-author"><div class="testi-avatar">K</div><div><div class="testi-name">Karo S.</div><div class="testi-role">Verified Customer</div></div></div></div>
    </div>
    <div style="text-align:center;margin-top:36px"><a href="testimonials.html" class="btn btn-primary">Read All Reviews →</a></div>
  </div>
</section>
""" + cta_strip()

# ══════════════════════════════════════════════════════════════
# PAGE 2 — ABOUT US
# ══════════════════════════════════════════════════════════════
about_css = """
.about-grid { display:grid; grid-template-columns:1fr 1fr; gap:64px; align-items:center; }
.about-img-wrap { position:relative; }
.about-img-wrap img { width:100%; border-radius:8px; display:block; }
.about-cert-row { display:flex; gap:16px; margin-top:20px; flex-wrap:wrap; }
.about-cert { background:var(--light); border-radius:6px; padding:14px 18px; text-align:center; flex:1; min-width:120px; }
.about-cert-num { font-family:var(--font-display); font-size:1.6rem; font-weight:800; color:var(--red); line-height:1; }
.about-cert-label { font-size:0.72rem; font-weight:600; letter-spacing:0.1em; text-transform:uppercase; color:var(--gray); margin-top:4px; }
.team-grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(220px,1fr)); gap:24px; }
.team-card { background:var(--white); border-radius:8px; overflow:hidden; box-shadow:0 2px 16px rgba(0,0,0,0.07); text-align:center; transition:transform 0.3s; }
.team-card:hover { transform:translateY(-5px); }
.team-card img { width:100%; height:220px; object-fit:cover; }
.team-body { padding:20px; }
.team-name { font-family:var(--font-display); font-size:1.05rem; font-weight:700; color:var(--navy); }
.team-role { font-size:0.8rem; font-weight:600; letter-spacing:0.1em; text-transform:uppercase; color:var(--red); margin-top:4px; }
.values-grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(220px,1fr)); gap:24px; }
.value-card { background:var(--navy); border-radius:8px; padding:32px 24px; color:var(--white); }
.value-icon { font-size:2rem; margin-bottom:14px; }
.value-title { font-family:var(--font-cond); font-size:1.05rem; font-weight:700; letter-spacing:0.06em; text-transform:uppercase; margin-bottom:10px; }
.value-desc { font-size:0.88rem; color:rgba(255,255,255,0.55); line-height:1.7; font-weight:300; }
@media(max-width:768px){ .about-grid{grid-template-columns:1fr;} }
"""

about_body = """
<div class="page-hero">
  <div class="page-hero-bg" style="background-image:url('https://images.unsplash.com/photo-1504307651254-35680f356dfd?w=1600&q=80')"></div>
  <div class="page-hero-content">
    <div class="page-hero-tag">Our Story</div>
    <h1>About Pinnacle Roofing</h1>
    <p>Twenty years of trust, integrity, and exceptional craftsmanship — built one roof at a time.</p>
  </div>
  <div class="breadcrumb"><a href="index.html">Home</a> · <span>About Us</span></div>
</div>

<section>
  <div class="section-inner">
    <div class="about-grid">
      <div>
        <div class="section-tag">Who We Are</div>
        <h2 class="section-title">More Than Just a Roofing Company</h2>
        <p class="section-desc">Founded in 2004, Pinnacle Roofing has grown from a small family operation into one of Virginia's most trusted roofing contractors — without ever losing the personal touch that started it all.</p>
        <p style="font-size:0.95rem;color:var(--gray);line-height:1.8;margin-top:16px;font-weight:300;">We believe a great roof is more than shingles and nails. It's peace of mind. It's knowing that when the storm comes, your home is protected by people who care. That's why every project — big or small — receives the same level of attention, the same quality materials, and the same post-install follow-up.</p>
        <p style="font-size:0.95rem;color:var(--gray);line-height:1.8;margin-top:14px;font-weight:300;">As a GAF Master Elite contractor — a status held by fewer than 2% of roofers nationwide — we're held to the highest standards in the industry. And that's exactly where we want to be.</p>
        <div style="margin-top:32px"><a href="contact.html" class="btn btn-primary">Get A Free Quote →</a></div>
      </div>
      <div class="about-img-wrap reveal">
        <img src="https://images.unsplash.com/photo-1591129841117-3adfd313e34f?w=700&q=80" alt="Roofing team at work">
        <div class="about-cert-row">
          <div class="about-cert"><div class="about-cert-num">20+</div><div class="about-cert-label">Years Experience</div></div>
          <div class="about-cert"><div class="about-cert-num">5K+</div><div class="about-cert-label">Roofs Installed</div></div>
          <div class="about-cert"><div class="about-cert-num">4.9★</div><div class="about-cert-label">Google Rating</div></div>
          <div class="about-cert"><div class="about-cert-num">100%</div><div class="about-cert-label">Satisfaction</div></div>
        </div>
      </div>
    </div>
  </div>
</section>

<section style="background:var(--light)">
  <div class="section-inner">
    <div class="section-header" style="text-align:center;display:flex;flex-direction:column;align-items:center;">
      <div class="section-tag" style="justify-content:center">Our Core Values</div>
      <h2 class="section-title">What Drives Everything We Do</h2>
    </div>
    <div class="values-grid">
      <div class="value-card reveal"><div class="value-icon">🤝</div><div class="value-title">Integrity</div><div class="value-desc">We tell you what you need, not what costs the most. Honest assessments every single time.</div></div>
      <div class="value-card reveal reveal-d1"><div class="value-icon">⭐</div><div class="value-title">Excellence</div><div class="value-desc">We don't cut corners. GAF Master Elite certification means we're measured against the best.</div></div>
      <div class="value-card reveal reveal-d2"><div class="value-icon">🔒</div><div class="value-title">Reliability</div><div class="value-desc">Show up on time, finish on schedule, clean up completely. That's the Pinnacle promise.</div></div>
      <div class="value-card reveal reveal-d3"><div class="value-icon">💬</div><div class="value-title">Communication</div><div class="value-desc">You're never left wondering. We keep you informed from first estimate to final walkthrough.</div></div>
    </div>
  </div>
</section>

<section>
  <div class="section-inner">
    <div class="section-header" style="text-align:center;display:flex;flex-direction:column;align-items:center;">
      <div class="section-tag" style="justify-content:center">The Team</div>
      <h2 class="section-title">Meet Our Leadership</h2>
      <p class="section-desc" style="text-align:center;margin:14px auto 0;">Experienced professionals who take pride in protecting your home.</p>
    </div>
    <div class="team-grid">
      <div class="team-card reveal"><img src="https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400&q=80" alt="CEO"><div class="team-body"><div class="team-name">Michael Augustine</div><div class="team-role">Founder & CEO</div></div></div>
      <div class="team-card reveal reveal-d1"><img src="https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=400&q=80" alt="Operations"><div class="team-body"><div class="team-name">Ashley Rivera</div><div class="team-role">Operations Director</div></div></div>
      <div class="team-card reveal reveal-d2"><img src="https://images.unsplash.com/photo-1500648767791-00dcc994a43e?w=400&q=80" alt="Project Manager"><div class="team-body"><div class="team-name">Dakota Chen</div><div class="team-role">Project Manager</div></div></div>
      <div class="team-card reveal reveal-d3"><img src="https://images.unsplash.com/photo-1438761681033-6461ffad8d80?w=400&q=80" alt="Customer Relations"><div class="team-body"><div class="team-name">Sarah Mitchell</div><div class="team-role">Customer Relations</div></div></div>
    </div>
  </div>
</section>
""" + cta_strip("Ready to Work With the Best?", "Get a free, no-obligation estimate from our certified team.")

# ══════════════════════════════════════════════════════════════
# PAGE 3 — SERVICES
# ══════════════════════════════════════════════════════════════
services_css = """
.service-detail { display:grid; grid-template-columns:1fr 1fr; gap:64px; align-items:center; padding:80px 24px; }
.service-detail:nth-child(even) { background:var(--light); }
.service-detail:nth-child(even) .service-detail-img { order:-1; }
.service-detail-content .section-tag { margin-bottom:10px; }
.service-detail-content h2 { font-family:var(--font-display); font-size:clamp(1.7rem,3vw,2.4rem); font-weight:800; color:var(--navy); line-height:1.15; margin-bottom:16px; letter-spacing:-0.02em; }
.service-detail-content p { font-size:0.95rem; color:var(--gray); line-height:1.8; font-weight:300; margin-bottom:14px; }
.service-features { list-style:none; margin:20px 0 28px; display:flex; flex-direction:column; gap:10px; }
.service-features li { display:flex; align-items:center; gap:10px; font-size:0.9rem; color:var(--slate); font-weight:500; }
.service-features li::before { content:''; width:8px; height:8px; background:var(--red); border-radius:50%; flex-shrink:0; }
.service-detail-img img { width:100%; border-radius:8px; display:block; box-shadow:0 12px 48px rgba(0,0,0,0.12); }
@media(max-width:900px){ .service-detail{grid-template-columns:1fr;gap:32px;} .service-detail:nth-child(even) .service-detail-img{order:0;} }
"""

def service_block(id_, tag, title, img, desc, features, btn_href="#"):
    feats = "".join(f"<li>{f}</li>" for f in features)
    return f"""
<div class="service-detail" id="{id_}">
  <div class="service-detail-content">
    <div class="section-tag">{tag}</div>
    <h2>{title}</h2>
    <p>{desc}</p>
    <ul class="service-features">{feats}</ul>
    <a href="contact.html" class="btn btn-primary">Get A Free Quote →</a>
  </div>
  <div class="service-detail-img reveal">
    <img src="{img}" alt="{title}">
  </div>
</div>"""

services_body = """
<div class="page-hero">
  <div class="page-hero-bg" style="background-image:url('https://images.unsplash.com/photo-1632207691143-643e2a9a9361?w=1600&q=80')"></div>
  <div class="page-hero-content">
    <div class="page-hero-tag">Expertise</div>
    <h1>Our Services</h1>
    <p>Complete exterior solutions — from the ridge cap down to the gutters — handled by certified professionals.</p>
  </div>
  <div class="breadcrumb"><a href="index.html">Home</a> · <span>Services</span></div>
</div>
""" + service_block("roofing","Roofing","Roof Installation & Repair","https://images.unsplash.com/photo-1632207691143-643e2a9a9361?w=800&q=80",
  "From asphalt shingles to standing-seam metal, we install and repair every major roof type with precision and care. As GAF Master Elite contractors, our installs qualify for the strongest warranties in the industry.",
  ["Asphalt shingle installation & repair","Cedar shake & wood roofing","Metal, copper & standing-seam","Flat & low-slope roofing systems","Clay & slate tile roofing","Emergency storm damage repairs"]) + \
service_block("windows","Windows","Window Installation","https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=800&q=80",
  "We partner exclusively with Provia — one of the most respected window manufacturers in North America — because we believe in standing behind the products we install just as much as our workmanship.",
  ["Energy Star certified windows","Double & triple pane options","Custom sizes and shapes","Casement, double-hung, bay & bow","Professional installation & sealing","Lifetime limited warranty available"]) + \
service_block("skylights","Skylight Installation","Skylight Installation & Repair","https://images.unsplash.com/photo-1600585154526-990dced4db0d?w=800&q=80",
  "Velux is our preferred skylight vendor for a reason — unmatched quality, reliability, and a wide product line to match any home. Let us bring natural light and energy efficiency into your living spaces.",
  ["Fixed, vented & solar-powered skylights","Velux certified installer","Leak repair and re-sealing","Flashing replacement","Sun tunnel light tubes","Curb and deck-mount options"]) + \
service_block("siding","Siding","Siding Installation","https://images.unsplash.com/photo-1572120360610-d971b9d7767c?w=800&q=80",
  "Your siding is your home's first impression and first line of defense. We install James Hardie fiber cement, CertainTeed vinyl, and a range of premium siding products designed to last decades.",
  ["James Hardie fiber cement siding","CertainTeed vinyl siding","Cedar and composite options","Full tear-off and replacement","Partial replacement & repair","Trim and soffit/fascia work"]) + \
service_block("gutters","Gutter Installation","Gutter & Downspout Solutions","https://images.unsplash.com/photo-1504307651254-35680f356dfd?w=800&q=80",
  "A new roof deserves a complete water management system. We custom-fabricate seamless gutters on-site, available in multiple colors and profiles, and install gutter guard systems to keep maintenance minimal.",
  ["Seamless aluminum gutters","5\" and 6\" K-style profiles","Half-round and fascia gutters","Downspout extensions & redirects","LeafBlaster & GutterGlove guards","Color-matched baked-on finishes"]) + \
cta_strip("Not Sure What You Need?","Our team will assess your home and recommend the right solution — at no charge.")

# ══════════════════════════════════════════════════════════════
# PAGE 4 — TESTIMONIALS
# ══════════════════════════════════════════════════════════════
testi_css = """
.testi-full-grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(300px,1fr)); gap:28px; }
.testi-full-card { background:var(--white); border-radius:8px; padding:36px 32px; box-shadow:0 2px 20px rgba(0,0,0,0.07); border-left:4px solid var(--red); transition:transform 0.3s,box-shadow 0.3s; }
.testi-full-card:hover { transform:translateY(-5px); box-shadow:0 12px 40px rgba(0,0,0,0.12); }
.testi-big-quote { font-size:4rem; color:var(--red); font-family:Georgia,serif; line-height:0.7; margin-bottom:18px; opacity:0.25; }
.testi-full-stars { color:#f5a623; font-size:1rem; letter-spacing:3px; margin-bottom:14px; }
.testi-full-text { font-size:0.92rem; color:var(--slate); line-height:1.8; font-style:italic; font-weight:300; margin-bottom:24px; }
.testi-full-author { display:flex; align-items:center; gap:14px; }
.testi-full-avatar { width:48px; height:48px; border-radius:50%; background:var(--red); display:flex; align-items:center; justify-content:center; color:var(--white); font-family:var(--font-display); font-size:1.1rem; font-weight:700; flex-shrink:0; }
.testi-full-name { font-weight:700; font-size:0.92rem; color:var(--navy); }
.testi-full-role { font-size:0.78rem; color:var(--gray); }
.testi-full-service { font-size:0.75rem; font-weight:700; letter-spacing:0.1em; text-transform:uppercase; color:var(--red); margin-top:3px; }
.rating-strip { background:var(--navy); padding:60px 24px; }
.rating-inner { max-width:900px; margin:0 auto; display:grid; grid-template-columns:repeat(3,1fr); gap:32px; text-align:center; }
.rating-item-num { font-family:var(--font-display); font-size:3rem; font-weight:800; color:var(--white); line-height:1; }
.rating-item-num span { color:var(--red-light); }
.rating-item-label { font-family:var(--font-cond); font-size:0.78rem; font-weight:700; letter-spacing:0.15em; text-transform:uppercase; color:rgba(255,255,255,0.45); margin-top:8px; }
@media(max-width:600px){ .rating-inner{grid-template-columns:1fr;} }
"""

def testi_card(initial, name, role, service, text):
    return f"""
<div class="testi-full-card reveal">
  <div class="testi-big-quote">"</div>
  <div class="testi-full-stars">★★★★★</div>
  <p class="testi-full-text">{text}</p>
  <div class="testi-full-author">
    <div class="testi-full-avatar">{initial}</div>
    <div>
      <div class="testi-full-name">{name}</div>
      <div class="testi-full-role">{role}</div>
      <div class="testi-full-service">{service}</div>
    </div>
  </div>
</div>"""

testimonials_body = """
<div class="page-hero">
  <div class="page-hero-bg" style="background-image:url('https://images.unsplash.com/photo-1600585152220-90363fe7e115?w=1600&q=80')"></div>
  <div class="page-hero-content">
    <div class="page-hero-tag">Social Proof</div>
    <h1>What Our Customers Say</h1>
    <p>Real words from real homeowners who trusted Pinnacle Roofing with their most important investment.</p>
  </div>
  <div class="breadcrumb"><a href="index.html">Home</a> · <span>Testimonials</span></div>
</div>

<div class="rating-strip">
  <div class="rating-inner">
    <div><div class="rating-item-num">4.9<span>★</span></div><div class="rating-item-label">Google Rating</div></div>
    <div><div class="rating-item-num">500<span>+</span></div><div class="rating-item-label">5-Star Reviews</div></div>
    <div><div class="rating-item-num">98<span>%</span></div><div class="rating-item-label">Would Recommend</div></div>
  </div>
</div>

<section style="background:var(--light)">
  <div class="section-inner">
    <div class="section-header" style="text-align:center;display:flex;flex-direction:column;align-items:center;">
      <div class="section-tag" style="justify-content:center">Verified Reviews</div>
      <h2 class="section-title">Customer Testimonials</h2>
    </div>
    <div class="testi-full-grid">
""" + \
testi_card("C","Conrad V.","Verified Customer","Roof Replacement","Excellent crew and near-zero footprint despite a huge roof replacement. They finished in a day, which was incredible. Years later the roof still looks great. The recommended shingles were high-quality and fairly-priced. Highly recommend to anyone needing a new roof!") + \
testi_card("A","Alex V.","Verified Customer","New Roof Installation","From the first estimate to the final walk-through, they have been nothing but professional. Installation was fast and the crew did a fantastic job cleaning up all debris and nails. I would highly recommend Pinnacle Roofing to anyone in need of a new roof.") + \
testi_card("K","Karo S.","Verified Customer","Roof Replacement","Competitive pricing, responsive to questions, and a job well done in one day. A nasty storm came through and everything still looks and functions as required. Glad I went with this team!") + \
testi_card("J","Jared D.","Verified Customer","Insurance Claim & Roof","I want to personally thank Ashley, Dakota, and the whole team. Dakota worked with my insurance company, handled everything with professionalism. The job was completed in one day and Dakota followed up to make sure we were completely satisfied.") + \
testi_card("M","Maria T.","Verified Customer","Gutter Installation","Had gutters installed and guards added. The team was professional, quick, and thorough. They matched the color perfectly to our trim. No more clogged gutters — absolutely worth every penny.") + \
testi_card("R","Robert H.","Verified Customer","Storm Damage Repair","A tree fell on our roof during a major storm. Pinnacle had someone out within hours for an assessment and worked directly with our insurance adjuster. The whole process was stress-free and the repair is flawless.") + \
testi_card("S","Sandra L.","Verified Customer","Skylight Installation","Had a Velux skylight installed in our master bath. The crew was clean, fast, and professional. The skylight has transformed the room. We'll be calling them for our windows next.") + \
testi_card("D","David K.","Verified Customer","Window Replacement","Replaced 12 windows throughout the house. The Provia windows are beautiful and our heating bill dropped noticeably the first winter. The installation team was meticulous and left everything spotless.") + \
"""    </div>
  </div>
</section>
""" + cta_strip("Join Thousands of Happy Customers","Experience the Pinnacle difference for yourself — free estimates, no pressure.")

# ══════════════════════════════════════════════════════════════
# PAGE 5 — STORM DAMAGE
# ══════════════════════════════════════════════════════════════
storm_css = """
.storm-hero { position:relative; min-height:70vh; display:flex; align-items:center; background:var(--navy); overflow:hidden; }
.storm-hero-bg { position:absolute; inset:0; background:linear-gradient(105deg,rgba(15,25,35,0.92) 0%,rgba(15,25,35,0.6) 100%), url('https://images.unsplash.com/photo-1527482797697-8795b05a13fe?w=1920&q=80') center/cover no-repeat; }
.storm-hero-content { position:relative; z-index:2; max-width:1240px; margin:0 auto; padding:80px 24px; width:100%; }
.storm-hero h1 { font-family:var(--font-display); font-size:clamp(2.4rem,5.5vw,4.5rem); font-weight:800; color:var(--white); line-height:1.08; max-width:700px; margin-bottom:20px; letter-spacing:-0.02em; }
.storm-hero h1 em { font-style:normal; color:var(--red-light); }
.storm-hero p { font-size:1.1rem; color:rgba(255,255,255,0.7); max-width:520px; line-height:1.7; margin-bottom:36px; font-weight:300; }
.storm-phone { display:inline-flex; align-items:center; gap:12px; background:rgba(255,255,255,0.08); border:1px solid rgba(255,255,255,0.2); border-radius:50px; padding:12px 24px; color:var(--white); text-decoration:none; font-size:1.1rem; font-weight:700; margin-top:16px; transition:background 0.2s; }
.storm-phone:hover { background:rgba(255,255,255,0.15); }
.process-grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(220px,1fr)); gap:24px; counter-reset:step; }
.process-card { background:var(--white); border-radius:8px; padding:32px 24px; box-shadow:0 2px 16px rgba(0,0,0,0.07); position:relative; counter-increment:step; transition:transform 0.3s; }
.process-card:hover { transform:translateY(-5px); }
.process-card::before { content:counter(step,'0'counter(step)); font-family:var(--font-display); font-size:4rem; font-weight:800; color:rgba(183,33,37,0.08); position:absolute; top:16px; right:20px; line-height:1; }
.process-num { font-family:var(--font-cond); font-size:0.72rem; font-weight:700; letter-spacing:0.2em; text-transform:uppercase; color:var(--red); margin-bottom:10px; }
.process-icon { font-size:1.8rem; margin-bottom:12px; }
.process-title { font-family:var(--font-display); font-size:1.1rem; font-weight:700; color:var(--navy); margin-bottom:10px; }
.process-desc { font-size:0.88rem; color:var(--gray); line-height:1.7; font-weight:300; }
.damage-types { display:grid; grid-template-columns:repeat(auto-fit,minmax(260px,1fr)); gap:20px; }
.damage-card { display:flex; gap:16px; align-items:flex-start; background:var(--white); border-radius:6px; padding:24px; box-shadow:0 2px 12px rgba(0,0,0,0.06); border-left:3px solid var(--red); }
.damage-icon { font-size:1.6rem; flex-shrink:0; }
.damage-title { font-weight:700; font-size:0.95rem; color:var(--navy); margin-bottom:6px; }
.damage-desc { font-size:0.86rem; color:var(--gray); line-height:1.65; font-weight:300; }
.insurance-grid { display:grid; grid-template-columns:1fr 1fr; gap:64px; align-items:center; }
.insurance-steps { display:flex; flex-direction:column; gap:24px; margin-top:32px; }
.insurance-step { display:flex; gap:18px; }
.insurance-step-num { width:40px; height:40px; border-radius:50%; background:var(--red); color:var(--white); display:flex; align-items:center; justify-content:center; font-family:var(--font-display); font-size:1rem; font-weight:800; flex-shrink:0; }
.insurance-step-body h4 { font-weight:700; font-size:0.95rem; color:var(--navy); margin-bottom:6px; }
.insurance-step-body p { font-size:0.86rem; color:var(--gray); line-height:1.65; font-weight:300; }
@media(max-width:768px){ .insurance-grid{grid-template-columns:1fr;} }
"""

storm_body = """
<section class="storm-hero">
  <div class="storm-hero-bg"></div>
  <div class="storm-hero-content">
    <div class="section-tag" style="color:rgba(255,255,255,0.4)">Emergency Services</div>
    <h1>Storm Damaged Your <em>Roof?</em></h1>
    <p>Don't wait. Storm damage worsens fast and insurance claims have deadlines. We respond quickly, assess accurately, and restore your roof to full integrity.</p>
    <div style="display:flex;gap:14px;flex-wrap:wrap;">
      <a href="contact.html" class="btn btn-primary">Get Emergency Assessment →</a>
      <a href="tel:+17032817663" class="btn btn-outline-light">📞 Call Now: (703) 281-7663</a>
    </div>
    <a href="tel:+17032817663" class="storm-phone" style="margin-top:32px;display:inline-flex;">
      ⚡ 24/7 Emergency Line: (703) 281-7663
    </a>
  </div>
</section>

<section style="background:var(--light)">
  <div class="section-inner">
    <div class="section-header" style="text-align:center;display:flex;flex-direction:column;align-items:center;">
      <div class="section-tag" style="justify-content:center">Common Issues</div>
      <h2 class="section-title">Types of Storm Damage We Handle</h2>
      <p class="section-desc" style="text-align:center;margin:14px auto 0;">Our certified inspectors know exactly what to look for — and what your insurance adjuster will need to see.</p>
    </div>
    <div class="damage-types">
      <div class="damage-card reveal"><div class="damage-icon">💨</div><div><div class="damage-title">Wind Damage</div><div class="damage-desc">Missing, lifted, or curled shingles caused by high winds. Even small gaps can lead to major leaks and structural damage.</div></div></div>
      <div class="damage-card reveal reveal-d1"><div class="damage-icon">🌨️</div><div><div class="damage-title">Hail Damage</div><div class="damage-desc">Hail impacts bruise shingles and accelerate aging. This damage is often invisible to untrained eyes but critical for insurance claims.</div></div></div>
      <div class="damage-card reveal reveal-d2"><div class="damage-icon">🌳</div><div><div class="damage-title">Fallen Trees & Branches</div><div class="damage-desc">Impact damage from falling trees or limbs can puncture decking, break rafters, and compromise structural integrity.</div></div></div>
      <div class="damage-card reveal reveal-d3"><div class="damage-icon">💧</div><div><div class="damage-title">Water & Leak Damage</div><div class="damage-desc">Storm-driven rain can exploit any weakness in your roofing system, leading to interior water damage if not addressed quickly.</div></div></div>
      <div class="damage-card reveal"><div class="damage-icon">❄️</div><div><div class="damage-title">Ice Dams</div><div class="damage-desc">Ice dams form at roof edges during freeze-thaw cycles, forcing water under shingles and into your home's interior.</div></div></div>
      <div class="damage-card reveal reveal-d1"><div class="damage-icon">⚡</div><div><div class="damage-title">Lightning Strike</div><div class="damage-desc">Lightning can char and split roofing materials, and the resulting fires or structural damage need immediate professional assessment.</div></div></div>
    </div>
  </div>
</section>

<section>
  <div class="section-inner">
    <div class="section-header" style="text-align:center;display:flex;flex-direction:column;align-items:center;">
      <div class="section-tag" style="justify-content:center">Our Process</div>
      <h2 class="section-title">How We Handle Storm Damage Claims</h2>
      <p class="section-desc" style="text-align:center;margin:14px auto 0;">From first call to final inspection — we handle everything so you don't have to.</p>
    </div>
    <div class="process-grid">
      <div class="process-card reveal"><div class="process-num">Step 01</div><div class="process-icon">📞</div><div class="process-title">Emergency Call</div><div class="process-desc">Call our 24/7 emergency line. We'll get someone out to your property as quickly as possible to assess the situation.</div></div>
      <div class="process-card reveal reveal-d1"><div class="process-num">Step 02</div><div class="process-icon">🔍</div><div class="process-title">Detailed Inspection</div><div class="process-desc">Our certified inspector documents all damage with photos and measurements — exactly what your insurance company needs.</div></div>
      <div class="process-card reveal reveal-d2"><div class="process-num">Step 03</div><div class="process-icon">📋</div><div class="process-title">Insurance Filing</div><div class="process-desc">We work directly with your adjuster, providing a comprehensive damage report and helping you navigate the claims process.</div></div>
      <div class="process-card reveal reveal-d3"><div class="process-num">Step 04</div><div class="process-icon">🏠</div><div class="process-title">Expert Restoration</div><div class="process-desc">Once approved, our crew restores your roof to full integrity using the best materials, typically in a single day.</div></div>
    </div>
  </div>
</section>

<section style="background:var(--light)">
  <div class="section-inner">
    <div class="insurance-grid">
      <div>
        <div class="section-tag">Insurance Expertise</div>
        <h2 class="section-title">We're Your Insurance Advocate</h2>
        <p class="section-desc">Navigating an insurance claim after storm damage shouldn't add stress to an already difficult situation. That's why we handle it for you.</p>
        <div class="insurance-steps">
          <div class="insurance-step reveal"><div class="insurance-step-num">1</div><div class="insurance-step-body"><h4>Free Damage Assessment</h4><p>We inspect your roof at no charge and document every instance of damage for your claim.</p></div></div>
          <div class="insurance-step reveal reveal-d1"><div class="insurance-step-num">2</div><div class="insurance-step-body"><h4>Adjuster Meeting</h4><p>Our project manager meets with your insurance adjuster on-site to ensure nothing is missed.</p></div></div>
          <div class="insurance-step reveal reveal-d2"><div class="insurance-step-num">3</div><div class="insurance-step-body"><h4>Claim Management</h4><p>We handle all the paperwork and follow up with your insurance company until approval.</p></div></div>
          <div class="insurance-step reveal reveal-d3"><div class="insurance-step-num">4</div><div class="insurance-step-body"><h4>Seamless Repair</h4><p>After approval, we schedule and complete repairs quickly — minimizing your exposure to further damage.</p></div></div>
        </div>
      </div>
      <div class="reveal">
        <img src="https://images.unsplash.com/photo-1504307651254-35680f356dfd?w=700&q=80" alt="Insurance claim process" style="width:100%;border-radius:8px;box-shadow:0 12px 48px rgba(0,0,0,0.12);">
      </div>
    </div>
  </div>
</section>
""" + cta_strip("Storm Hit? Don't Wait.", "Every hour matters when your roof is compromised. Call us now for a free emergency assessment.", "Call (703) 281-7663 Now", "tel:+17032817663")

# ══════════════════════════════════════════════════════════════
# PAGE 6 — CONTACT
# ══════════════════════════════════════════════════════════════
contact_css = """
.contact-grid { display:grid; grid-template-columns:1fr 1.4fr; gap:64px; align-items:start; }
.contact-info { display:flex; flex-direction:column; gap:32px; }
.contact-info-card { background:var(--white); border-radius:8px; padding:28px; box-shadow:0 2px 16px rgba(0,0,0,0.07); }
.contact-info-card h4 { font-family:var(--font-cond); font-size:0.8rem; font-weight:700; letter-spacing:0.18em; text-transform:uppercase; color:var(--red); margin-bottom:16px; }
.contact-detail { display:flex; gap:12px; align-items:flex-start; margin-bottom:14px; font-size:0.9rem; color:var(--slate); line-height:1.5; }
.contact-detail:last-child { margin-bottom:0; }
.contact-detail-icon { color:var(--red); flex-shrink:0; margin-top:2px; }
.contact-detail a { color:var(--slate); text-decoration:none; }
.contact-detail a:hover { color:var(--red); }
.form-card { background:var(--white); border-radius:8px; padding:48px 40px; box-shadow:0 8px 40px rgba(0,0,0,0.1); }
.form-title { font-family:var(--font-display); font-size:1.6rem; font-weight:700; color:var(--navy); margin-bottom:6px; }
.form-subtitle { font-size:0.9rem; color:var(--gray); margin-bottom:28px; font-weight:300; }
.form-row { display:grid; grid-template-columns:1fr 1fr; gap:16px; }
.form-group { margin-bottom:18px; }
.form-group label { display:block; font-size:0.78rem; font-weight:700; letter-spacing:0.08em; text-transform:uppercase; color:var(--slate); margin-bottom:6px; }
.form-group input, .form-group select, .form-group textarea { width:100%; padding:12px 16px; border:1.5px solid #dde4ea; border-radius:4px; font-family:var(--font-body); font-size:0.9rem; color:var(--navy); background:var(--white); transition:border-color 0.2s; outline:none; }
.form-group input:focus, .form-group select:focus, .form-group textarea:focus { border-color:var(--red); }
.form-group textarea { resize:vertical; min-height:110px; }
.form-submit { width:100%; padding:16px; background:var(--red); color:var(--white); border:none; border-radius:4px; font-family:var(--font-cond); font-size:0.95rem; font-weight:700; letter-spacing:0.12em; text-transform:uppercase; cursor:pointer; transition:all 0.2s; margin-top:8px; }
.form-submit:hover { background:var(--red-dark); transform:translateY(-2px); box-shadow:0 6px 20px rgba(183,33,37,0.35); }
.map-placeholder { background:var(--light); border-radius:8px; height:220px; display:flex; align-items:center; justify-content:center; font-family:var(--font-cond); font-size:0.85rem; letter-spacing:0.1em; text-transform:uppercase; color:var(--gray); margin-top:24px; border:2px dashed #dde4ea; }
@media(max-width:900px){ .contact-grid{grid-template-columns:1fr;} .form-card{padding:32px 24px;} }
@media(max-width:600px){ .form-row{grid-template-columns:1fr;} }
"""

contact_body = """
<div class="page-hero">
  <div class="page-hero-bg" style="background-image:url('https://images.unsplash.com/photo-1560518883-ce09059eeffa?w=1600&q=80')"></div>
  <div class="page-hero-content">
    <div class="page-hero-tag">Reach Out</div>
    <h1>Contact Us</h1>
    <p>Get your free, no-obligation estimate. Our team typically responds within one business day.</p>
  </div>
  <div class="breadcrumb"><a href="index.html">Home</a> · <span>Contact Us</span></div>
</div>

<section style="background:var(--light)">
  <div class="section-inner">
    <div class="contact-grid">
      <div class="contact-info">
        <div class="contact-info-card">
          <h4>Sterling Office</h4>
          <div class="contact-detail"><span class="contact-detail-icon">📞</span><div><a href="tel:+17032817663">(703) 281-7663</a></div></div>
          <div class="contact-detail"><span class="contact-detail-icon">📠</span><div>(571) 313-8045</div></div>
          <div class="contact-detail"><span class="contact-detail-icon">📍</span><div>21635 Cascades Pkwy<br>Sterling, VA 20166</div></div>
          <div class="contact-detail"><span class="contact-detail-icon">📧</span><div><a href="mailto:sterling@pinnacleroofing.com">sterling@pinnacleroofing.com</a></div></div>
        </div>
        <div class="contact-info-card">
          <h4>Arlington Office</h4>
          <div class="contact-detail"><span class="contact-detail-icon">📞</span><div><a href="tel:+17032817663">(703) 281-7663</a></div></div>
          <div class="contact-detail"><span class="contact-detail-icon">📍</span><div>5267 Langston Blvd<br>Arlington, VA 22207</div></div>
          <div class="contact-detail"><span class="contact-detail-icon">📧</span><div><a href="mailto:arlington@pinnacleroofing.com">arlington@pinnacleroofing.com</a></div></div>
        </div>
        <div class="contact-info-card">
          <h4>Richmond Office</h4>
          <div class="contact-detail"><span class="contact-detail-icon">📞</span><div><a href="tel:+18045483836">(804) 548-3836</a></div></div>
          <div class="contact-detail"><span class="contact-detail-icon">📍</span><div>6800 Atmore Dr<br>Richmond, VA 23225</div></div>
          <div class="contact-detail"><span class="contact-detail-icon">📧</span><div><a href="mailto:richmond@pinnacleroofing.com">richmond@pinnacleroofing.com</a></div></div>
        </div>
        <div class="contact-info-card">
          <h4>Business Hours</h4>
          <div class="contact-detail"><span class="contact-detail-icon">🕐</span><div><strong>Mon – Fri:</strong> 8:00am – 6:00pm</div></div>
          <div class="contact-detail"><span class="contact-detail-icon">🕐</span><div><strong>Saturday:</strong> 9:00am – 3:00pm</div></div>
          <div class="contact-detail"><span class="contact-detail-icon">🚨</span><div><strong>Storm Emergency:</strong> 24/7</div></div>
        </div>
      </div>
      <div class="form-card reveal">
        <div class="form-title">Get A Free Quote!</div>
        <div class="form-subtitle">Fill out our form and we'll be in touch as soon as possible.</div>
        <div class="form-row">
          <div class="form-group"><label>First Name</label><input type="text" placeholder="John"></div>
          <div class="form-group"><label>Last Name</label><input type="text" placeholder="Smith"></div>
        </div>
        <div class="form-group"><label>Email Address</label><input type="email" placeholder="john@email.com"></div>
        <div class="form-group"><label>Phone Number</label><input type="tel" placeholder="(703) 555-0100"></div>
        <div class="form-group"><label>Property Address</label><input type="text" placeholder="123 Main Street"></div>
        <div class="form-row">
          <div class="form-group"><label>City</label><input type="text" placeholder="Sterling"></div>
          <div class="form-group"><label>State</label><input type="text" placeholder="VA"></div>
        </div>
        <div class="form-group">
          <label>Service Needed</label>
          <select>
            <option value="">Select a service...</option>
            <option>Roof Installation</option>
            <option>Roof Repair</option>
            <option>Windows</option>
            <option>Skylight Installation</option>
            <option>Siding</option>
            <option>Gutter Installation</option>
            <option>Storm Damage Assessment</option>
            <option>Insurance Claim Help</option>
          </select>
        </div>
        <div class="form-group">
          <label>How Did You Hear About Us?</label>
          <select>
            <option value="">Select...</option>
            <option>Google Search</option>
            <option>Friend / Family Referral</option>
            <option>Neighbor's Yard Sign</option>
            <option>Google Reviews</option>
            <option>Social Media</option>
            <option>Other</option>
          </select>
        </div>
        <div class="form-group"><label>Message / Additional Details</label><textarea placeholder="Tell us more about your project, timeline, or any questions you have..."></textarea></div>
        <button class="form-submit" id="submitBtn">Submit Request →</button>
      </div>
    </div>
  </div>
</section>
""" + cta_strip("Prefer to Call?","Our friendly team is ready to answer your questions and schedule a free assessment.","Call (703) 281-7663","tel:+17032817663")

contact_js = """
  document.getElementById('submitBtn')?.addEventListener('click', function() {
    this.textContent = '✓ Request Sent! We\\'ll be in touch soon.';
    this.style.background = '#2d8a4e';
    setTimeout(() => { this.textContent = 'Submit Request →'; this.style.background = ''; }, 4000);
  });
"""

# ══════════════════════════════════════════════════════════════
# WRITE ALL FILES
# ══════════════════════════════════════════════════════════════
pages = [
    ("index.html", "Pinnacle Roofing | Residential & Commercial Roofing", "Home", home_css, home_body, ""),
    ("about.html", "About Us", "About Us", about_css, about_body, ""),
    ("services.html", "Our Services", "Services", services_css, services_body, ""),
    ("testimonials.html", "Customer Testimonials", "Testimonials", testi_css, testimonials_body, ""),
    ("storm-damage.html", "Storm Damage Services", "Storm Damage", storm_css, storm_body, ""),
    ("contact.html", "Contact Us & Free Quote", "Contact Us", contact_css, contact_body, contact_js),
]

for filename, title, active, css_extra, body, js_extra in pages:
    html = page(title, active, css_extra, body, js_extra)
    with open(f"{OUT}/{filename}", "w") as f:
        f.write(html)
    print(f"✓ {filename}")

print("\nAll 6 pages generated!")
