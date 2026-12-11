# Source files

`index.html` in the top folder is built from these pieces. Edit them here, then rebuild.

| File | What's in it |
|---|---|
| `page.html` | The page itself: layout, styles, map drawing, timeline, pop-up city pictures, cards, family tree and the "Who are we today?" bars. It has two placeholders: `/*DATA*/` and `__LAND__`. |
| `data.js` | All the history: map views, colour families, rivers, every arrow, kingdom, city, battle, trade route, art find, DNA find and language label (`ITEMS`), the family tree (`TREE`) and the guided stories (`STORIES`). |
| `land.json` | Coastline shapes, made from Natural Earth (public domain) at two levels of detail. |
| `build.py` | Puts the three together into `../index.html`. |

To rebuild:

```
python source/build.py
```

Each item in `ITEMS` has a kind `k`: `m` people moving, `r` kingdom, `s` city or site, `e` war or turning point, `t` trade route, `a` art, `g` ancient DNA find, `d` DNA trail, `l` language label. Dates are years, negative for BC (`a` start, `b` end). Each card has `s` (story), `w` (why), `ok` (fairly certain) and `db` (still debated).

City pictures are drawn in `page.html` (search for `/* city pictures */`); each city id is matched to a drawing and a caption there.
