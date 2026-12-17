---
layout: default
title: Videos
permalink: /videos/
description: Short films on how Longreach makes commitments, and the reasons behind them, computable.
---

<style>
  .lr-videos > h3 {border-top: 2px green solid; padding-top: 1em;}
  .lr-videos { --ink: #2f2f33; --grey: #6f6f76; --line: #d9dadf; --sage: #3f7a5b; }
  .lr-videos h2 { font-family: "Roboto Slab", Georgia, serif; font-weight: 500; color: var(--ink); margin: 2.2rem 0 0.4rem; }
  .lr-videos .lr-eyebrow { font-size: 0.78rem; letter-spacing: 0.2em; text-transform: uppercase; color: var(--grey); margin: 0 0 1.2rem; }
  .lr-videos .lr-grid { display: grid; gap: 8rem; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); margin-bottom: 1rem; }
  .lr-videos .lr-grid.lr-featured { grid-template-columns: repeat(auto-fill, minmax(380px, 1fr)); }
  .lr-videos .lr-card { display: flex; flex-direction: column; color: var(--ink); text-decoration: none; }
  .lr-videos .lr-thumb { position: relative; display: block; border: 1px solid var(--line); border-radius: 6px; overflow: hidden; background: #fbfbfa; }
  .lr-videos .lr-thumb img { display: block; width: 100%; height: auto; transition: transform 0.25s ease; }
  .lr-videos .lr-thumb::after { content: "▶"; position: absolute; right: 12px; bottom: 10px; width: 38px; height: 38px; border-radius: 50%;
    background: rgba(47, 47, 51, 0.82); color: #fff; font-size: 15px; line-height: 38px; text-align: center; padding-left: 3px; box-sizing: border-box; }
  .lr-videos .lr-card:hover .lr-thumb img, .lr-videos .lr-card:focus-visible .lr-thumb img { transform: scale(1.02); }
  .lr-videos .lr-card h3 { font-family: "Roboto Slab", Georgia, serif; font-weight: 500; font-size: 1.2rem; margin: 0.85rem 0 0.35rem; 
   padding: .8rem;
   border-radius: 4px;
   background-color: #DDDDDD;}
  .lr-videos .lr-card p { margin: 0 0 0.3rem; color: var(--grey); line-height: 1.45; }
  .lr-videos .lr-card p.lr-lead { color: var(--ink); }
  .lr-videos .lr-card .duration { font-size: .8rem }
</style>

## Learn more



<div class="lr-videos mt-5">

  <h3 class="mb-5">About Longreach</h3>

  <div class="lr-grid lr-featured mt-5 mb-5">
  {% assign featured_vids = site.data.videos |  where: "class", 'top' %}
  {% for video in featured_vids %}
  {% capture URL %}https://drive.google.com/file/d/{{ video.id }}/preview{% endcapture %}

	<a class="lr-card" href="{{ URL }}" target="video" rel="noopener">
		<span class="lr-thumb">
		   <img src="{{ video.thumb | prepend: '/assets/video_stills/' | relative_url }}" 
			    alt="{{ video.title }}" loading="lazy" width="1280" height="720"/>
		</span>
    <h3>{{ video.title }}</h3>
	<p class="duration">{{ video.duration }}</p>
    </a>
  {% endfor %}
</div>

<h3 class="mt-5">Use Cases</h3>
  <div class="lr-grid mt-5 mb-5">
  {% assign featured_vids = site.data.videos |  where: "class", 'usecase' %}
  {% for video in featured_vids %}
  {% capture URL %}https://drive.google.com/file/d/{{ video.id }}/preview{% endcapture %}

	<a class="lr-card" href="{{ URL }}" target="video" rel="noopener">
	   <span class="lr-thumb">
          <img src="{{ video.thumb | prepend: '/assets/video_stills/' | relative_url }}" 
               alt="{{ video.title }}" loading="lazy" width="1280" height="720"/>
	   </span>
    <h3>{{ video.title }}</h3>
    <p class="duration">{{ video.duration }}</p>
    </a>
  {% endfor %}
  </div>

