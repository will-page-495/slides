import re, hashlib
# The 3 CTAs (decided 25 Nov 2026). Each promises something the site has.
CTAS=["See live flight prices","Find the cheapest flight dates","Check flights + book this trip"]
def pick_cta(city,couples=False):
    c=CTAS[int(hashlib.md5(city.encode()).hexdigest(),16)%3]
    return 'Check flights + book for two' if (couples and c=='Check flights + book this trip') else c
def m(x): return '£{:,.0f}'.format(float(x))
def land_pp(price):
    """Per-person budget shown on slides: checked hotel price pp + estimated daily spend x (nights+1). Excludes flights."""
    n=int(price['nights']); return float(price['hotel_pp'])+float(price['daily'])*(n+1)
def blocks_from_custom(custom, BLUE=(0,172,255), price=None, couples=False):
    """NEW 1 Dec 2026: slides show land costs only (hotel + food/activities), clearly labelled excl. flights, and send people to the site for live flight prices + the full deal.
    custom = the calendar doc's slide text. price = checked price row (data/prices.json) or None.
    With a price (4 Dec 2026): Budget/Where to stay/Fly to lines are replaced by ONE budget line (hotel + food pp, excl. flights) + Stay: hotel name.
    Without one: the old estimate is kept but labelled 'est.' so it is never shown as a checked price."""
    L=[x for x in custom.split('\n') if x.strip()!='']
    head,tag=L[0],L[1]; rest=L[2:]
    city=re.sub(r'^\W+','',head).split(',')[0].strip()
    out=[dict(text=head,size=42),dict(text=tag,size=34)]
    # 4 Dec 2026 (evening): Will wants the ORIGINAL layout back (the Mykonos slide that got 8.5k views):
    # Budget / Things to do / Where to stay / Fly to / Tip / "Unlock the full guide @ www.TripFlux.co".
    # Only the numbers change: Budget = checked hotel pp + estimated food, flights excluded and labelled.
    if price:
        n=int(price['nights']); nt='night' if n==1 else 'nights'
        budget=f"Budget: {m(land_pp(price))} pp for {n} {nt} (excl. flights)"
    i=0
    while i<len(rest):
        ln=rest[i]
        if ln.startswith('Budget'):
            if price: out.append(dict(text=budget,size=34))
            else:
                ln=re.sub(r'^Budget:?\s*','Budget: ',ln); ln=re.sub(r'\b1 nights\b','1 night',ln)
                out.append(dict(text=ln+' (est., flights extra)',size=34))
        elif ln.startswith('Things to do'):
            items=[]; i+=1
            while i<len(rest) and rest[i].lstrip().startswith('•'): items.append(rest[i].strip()); i+=1
            out.append(dict(text='Things to do:\n'+'\n'.join(items),size=34)); continue
        elif ln.startswith('Where to stay'):
            out.append(dict(text='Where to stay:\n'+(price['hotel'] if price else ln.split(':',1)[1].strip()),size=34))
        elif '@' in ln and 'TripFlux' in ln:
            out.append(dict(text='Unlock the full guide @\nwww.TripFlux.co\n(link in bio)',size=34,bg=BLUE,fg=(255,255,255),maxw=450))
        else: out.append(dict(text=ln,size=34))
        i+=1
    return out
