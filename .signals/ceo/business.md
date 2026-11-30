# CEO · business
## Brief
- problem: Apple Memories can't be scripted or given your own taste (ceo/business#personal-memories-own-taste)
- for whom: the user, with their own ~2 years of travel photos (ceo/business#personal-memories-own-taste)
- why this wins: editorial control (own styles, cuts, rules), built from existing tools (ceo/business#borrow-dont-reinvent)
- non-goals: music for now (ceo/business#no-music-v1) · any cloud service touching photos (ceo/business#photos-stay-local)

## Decisions

## personal-memories-own-taste
Make memory videos from the user's own Photos library with editorial control Apple doesn't offer (own styles, cuts, rules), run from scripts. Apple Memories / Apple Intelligence movies are the benchmark, not a dependency.
- why: Apple already does generic memories; the edge is taste + control
- not: generic slideshow maker (Apple does it) · wrapping Apple's memory movies (no public API)
- serves: — · code: all · by: agent · 2026-11-30

## borrow-dont-reinvent
Reuse existing tools and skills (osxphotos, Remotion + official skills, ideas from director skills); build only what's missing: picking a story from a personal library.
- why: user: "avoid reinventing the wheel"
- not: own photo-library reader · own renderer
- serves: — · code: all · by: dev · 2026-11-30

## no-music-v1
Videos are silent for now; music and beat sync are deferred.
- why: user: "skip music for now"
- revisit: Stories feel flat without sound
- serves: — · code: all · by: dev · 2026-11-30

## photos-stay-local
Photos and videos never leave the Mac to any hosting or editing service. Claude may view local previews to pick shots.
- why: personal library; no service needed
- not: cloud render/editing services
- serves: — · code: all · by: agent · 2026-11-30
