---
layout: home
seo_title: "MNCardboard (Minnesota Cardboard): Trading Card Collection App"
description: "MNCardboard (Minnesota Cardboard, mncb) scans, sorts, prices and sells your trading cards: Magic: The Gathering, Pokémon, One Piece, Yu-Gi-Oh! and more. For Windows, macOS and Linux, with Android and iPhone on the way."
---

<section class="home-hero">
  <div class="home-hero-text">
    <p class="home-hero-kicker">Free for Magic, Pokémon, One Piece and Yu-Gi-Oh!</p>
    <h1 class="home-hero-title">Every card you own, <span>scanned, sorted and priced for you.</span></h1>
    <p class="home-hero-about">Minnesota Cardboard (<strong>MNCardboard</strong>, or <strong>mncb</strong> for short)
    figures out every card, keeps track of it, tells you what it's worth, and
    can even sell it for you, the way <em>you</em> want it done. Scan them,
    snap them, pick them from the list, or import them.</p>
    <p class="home-hero-note">Already have your collection in another app?
    Bring it with you. Windows, Mac and Linux, plus an early
    <a href="{{ '/working-build/' | relative_url }}">Android test</a>
    (iPhone later).</p>
    {%- assign discord = site.socials | where: "name", "Discord" | first %}
    <p class="home-hero-buttons">
      <a class="button" href="{{ '/try/' | relative_url }}">Try it free</a>
      <a class="button button-quiet" href="{{ '/features/' | relative_url }}">See what it does</a>
      <a class="button button-quiet" href="{{ discord.url }}">Join the Discord</a>
    </p>
  </div>
  <div class="home-hero-stack" aria-hidden="true">
    {%- for game in site.data.supported_games %}
    <span class="home-hero-card"><span>{{ game.short | default: game.name }}</span></span>
    {%- endfor %}
  </div>
</section>

{% if site.demo_clip and site.demo_clip != "" %}
<section class="home-section home-demo">
<h2>See it work</h2>

<video class="home-demo-clip" src="{{ site.demo_clip | relative_url }}"
  {%- if site.demo_poster and site.demo_poster != "" %} poster="{{ site.demo_poster | relative_url }}"{% endif %}
  autoplay muted loop playsinline controls preload="metadata">
  <a href="{{ site.demo_clip | relative_url }}">Watch the clip</a>
</video>
</section>
{% endif %}

<section class="home-section" id="how-it-works">
<h2>How it works</h2>

<ol class="home-steps">
  <li><strong>Add</strong> Put a stack in your scanner, take a picture,
  search the list of every card and click yours, or import the pictures or
  collection you already have. They all work.</li>
  <li><strong>Check</strong> mncb shows you every card it found. If it's not
  sure about one, it shows you the closest matches and asks.</li>
  <li><strong>Done!</strong> Your cards are saved, sorted and priced. mncb even
  tells you which binder or box each one goes in.</li>
</ol>
</section>

<section class="home-section">
<h2>Who it's for</h2>

<ul class="home-cards">
  <li><strong>Collectors</strong> See every card you own (and what it's all
  worth) without digging through boxes.</li>
  <li><strong>Players</strong> Keep your decks and binders straight, with a
  card in a deck <em>and</em> a binder counted once. Deck building (counts,
  legality, what you're missing) <span class="home-planned">planned</span></li>
  <li><strong>Sellers</strong> Price everything with one rule, export lists for
  any store, and track every sale. Listing once and taking it down everywhere
  when it sells <span class="home-planned">planned</span></li>
</ul>

<p class="home-more-link"><a href="{{ '/features/' | relative_url }}">Everything it does</a>
(setups, selling, and every card and mncb word explained)</p>
</section>

<section class="home-section">
<h2>Card games</h2>

<ul class="home-games-list">
  {%- for game in site.data.supported_games %}
  <li>{{ game.name }}</li>
  {%- endfor %}
</ul>

<p class="home-note">More games later.</p>
</section>

<section class="home-section home-status">
<h2>Where it's at</h2>


{% if site.data.release %}
<p><strong>mncb {{ site.data.release.version }}</strong> is out for Windows, Mac
and Linux: <a href="{{ '/try/' | relative_url }}">download it here</a>. It's
still growing fast (the <a href="{{ '/roadmap/' | relative_url }}">roadmap</a>
has what's next), and what's new is always on the
<a href="{{ '/news/' | relative_url }}">News page</a>.</p>
{% else %}
<p>mncb is still being built. You can try an early test version on Windows,
Mac or Linux on the <a href="{{ '/try/' | relative_url }}">Try it page</a>
(it's not finished, lots will change!). What's new is always on the
<a href="{{ '/news/' | relative_url }}">News page</a>.</p>
{% endif %}

<p><strong>On Android?</strong> There's an early test of the phone app in the
<a href="{{ '/working-build/' | relative_url }}">working build</a>. It's
rough (it works, but it doesn't look great yet), and it isn't on Google Play
yet, so Android asks before installing it. <strong>iPhone</strong> comes
later.</p>

<p>Want the very newest? The <a href="{{ '/working-build/' | relative_url }}">working
build</a> is the latest code that builds and passes its tests, made every
time something changes (it's not a release, so expect bugs).</p>

<p>Questions, or want to show off your collection? Come say hi in
<a href="{{ discord.url }}">the Discord</a>.</p>

<p>Something wrong, or got an idea? <a href="{{ site.report_url }}">Tell me
here</a>, or email <a href="mailto:qa@mncardboard.com">qa@mncardboard.com</a>.
Everything that's been reported, and what I'm working on, is on the
<a href="{{ site.board_url }}">project board</a>.</p>
</section>
