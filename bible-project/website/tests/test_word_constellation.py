"""Word constellation (design 2026-12-21, item 6): the "Words that
mean alike" section on the Hebrew and Greek word cards.

Follows the repo's fake-DB pattern: a dispatching fake stands in for
the corpus DB (bible()); interlinear_embeddings is a small fixture of
3-dim units whose cosine geometry is known by construction, and the
fake computes pgvector's <=> (cosine distance) the same way the
pass-1 fake does for the meta store.
"""
import os
import re
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

os.environ.setdefault(
    "BIBLEAPP_SESSION_SECRET",
    "word-constellation-test-secret-32-bytes")
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import app_v2 as mod


def vec(x, y, z):
    return f"[{x},{y},{z}]"


def U(lang, b, c, v, p, surface, gloss, emb):
    return dict(lang=lang, book_id=b, chapter=c, verse=v, position=p,
                surface=surface, gloss=gloss, emb=emb)


UNITS = [
    # the anchor form: Hebrew "God" at Gen 1:1 pos 2 + a 2nd occurrence
    U("he", 1, 1, 1, 2, "LHYM", "God", vec(1, 0, 0)),
    U("he", 1, 1, 2, 3, "LHYM", "God", vec(0.98, 0.02, 0)),
    # Greek "God": two units, one group; the John 1:1 unit is nearer
    U("gr", 43, 1, 1, 3, "θεός", "God", vec(0.95, 0.05, 0)),
    U("gr", 43, 1, 2, 1, "θεός", "God", vec(0.9, 0.1, 0)),
    # Ge'ez "God"
    U("gz", 93, 1, 1, 2, "አምላክ", "God", vec(0.92, 0.08, 0)),
    # farther forms
    U("gr", 40, 1, 1, 1, "λόγος", "word", vec(0.2, 0.9, 0.1)),
    U("he", 1, 1, 3, 1, "MLK", "king", vec(0, 1, 0)),
]
# a very common form: 60 occurrences, for the anchor-cap test
COMMON = [U("he", 1, 1, i, 1, "COMMON", "and", vec(1, 0, 0))
          for i in range(1, 61)]

WORDS_POINTED = {(2, 1, 1, 1): "BR"}        # fallback surface lookup
UNPOINTED_AT = {(1, 1, 1, 2): "LHYM"}       # words.unpointed at coord
DRESSES = {}                                # unpointed -> [pointed]
KEYMAP = {}                                 # pointed -> unpointed
WORD_IDS = {(1, 1, 3, 1): 9001}             # he neighbour card link
BRIDGE_STRONGS = {(43, 1, 1, 3): "G2316"}   # gr neighbour -> strongs
GNTS_LEMMA = {(40, 1, 1, 1): "λόγος"}        # gr neighbour -> lemma
BRIDGE_ANCHOR = {"G2316": dict(book_id=43, chapter=1, verse=1,
                               position=3)}
LEMMA_ANCHOR = {"θεός": dict(book_id=43, chapter=1, verse=1,
                            position=3)}
BOOKS = {1: "Genesis", 40: "Matthew", 43: "John", 93: "Meqabyan I"}


def parse_vec(text):
    return [float(x) for x in text.strip().lstrip("[").rstrip("]").split(",")]


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    na = sum(x * x for x in a) ** 0.5
    nb = sum(y * y for y in b) ** 0.5
    return dot / (na * nb) if na and nb else 0.0


class Cursor:
    def __init__(self, rows):
        self.rows = list(rows)

    def fetchone(self):
        return self.rows[0] if self.rows else None

    def fetchall(self):
        return list(self.rows)


class FakeCorpus:
    def __init__(self, units=None, unpointed_at=None, dresses=None,
                 keymap=None):
        self.units = UNITS if units is None else units
        self.unpointed_at = UNPOINTED_AT if unpointed_at is None \
            else unpointed_at
        self.dresses = DRESSES if dresses is None else dresses
        self.keymap = KEYMAP if keymap is None else keymap
        self.last_anchor_limit = None
        self.last_anchor_rows = None
        self.last_anchor_surfaces = None

    def execute(self, sql, params=()):
        q = " ".join(sql.lower().split())
        # ---- interlinear_embeddings
        if "from interlinear_embeddings" in q and "as dist" in q:
            query = parse_vec(params[0])
            limit = int(params[-1])
            scored = []
            for un in self.units:
                d = 1.0 - cosine(query, parse_vec(un["emb"]))
                scored.append((d, un))
            scored.sort(key=lambda t: t[0])
            return Cursor([dict(lang=un["lang"], surface=un["surface"],
                                gloss=un["gloss"], book_id=un["book_id"],
                                chapter=un["chapter"], verse=un["verse"],
                                position=un["position"], dist=d)
                           for d, un in scored[:limit]])
        if "select surface from interlinear_embeddings" in q:
            lang, b, c, v, p = params
            for un in self.units:
                if (un["lang"], un["book_id"], un["chapter"],
                        un["verse"], un["position"]) == (lang, b, c, v, p):
                    return Cursor([{"surface": un["surface"]}])
            return Cursor([])
        if "as emb from interlinear_embeddings" in q:
            lang, dresses, limit = (params[0], list(params[1]),
                                    int(params[2]))
            rows = [un for un in self.units
                    if un["lang"] == lang
                    and un["surface"] in dresses]
            rows.sort(key=lambda un: (un["book_id"], un["chapter"],
                                      un["verse"], un["position"]))
            self.last_anchor_limit = limit
            self.last_anchor_rows = len(rows[:limit])
            self.last_anchor_surfaces = dresses
            return Cursor([{"emb": un["emb"]} for un in rows[:limit]])
        if "select distinct surface from interlinear_embeddings" in q:
            seen = []
            for un in self.units:
                if un["lang"] == params[0] \
                        and un["surface"] not in seen:
                    seen.append(un["surface"])
            return Cursor([{"surface": s} for s in seen])
        # ---- anchor surface fallbacks + stem tables
        if "select w.unpointed as unpointed from words w" in q:
            s = self.unpointed_at.get(tuple(params))
            return Cursor([{"unpointed": s}] if s else [])
        if "select distinct pointed as surface, unpointed" in q:
            return Cursor([{"surface": s,
                            "unpointed": self.keymap.get(s, s)}
                           for s in params[0]])
        if "select distinct pointed as surface from words" in q:
            ds = self.dresses.get(params[0])
            if ds is None:
                ds = [params[0]] if any(
                    un["surface"] == params[0] for un in self.units) \
                    else []
            return Cursor([{"surface": s} for s in ds])
        if "select w.pointed as surface from words w" in q:
            s = WORDS_POINTED.get(tuple(params))
            return Cursor([{"surface": s}] if s else [])
        if "select w.surface as surface from gnts_words w" in q:
            return Cursor([])
        # ---- neighbour card links
        if "select w.word_id from words w" in q:
            wid = WORD_IDS.get(tuple(params))
            return Cursor([{"word_id": wid}] if wid else [])
        if "select rw.strongs as strongs" in q:
            s = BRIDGE_STRONGS.get(tuple(params))
            return Cursor([{"strongs": s}] if s else [])
        if "select gw.lemma_source as lemma" in q:
            lem = GNTS_LEMMA.get(tuple(params))
            return Cursor([{"lemma": lem}] if lem else [])
        # ---- gword anchors
        if "where rw.strongs=%s" in q:
            row = BRIDGE_ANCHOR.get(params[0])
            return Cursor([dict(row)] if row else [])
        if "as book_id" in q and "w.lemma_source=%s" in q:
            row = LEMMA_ANCHOR.get(params[0])
            return Cursor([dict(row)] if row else [])
        # ---- gword lemma-card occurrence list
        if "from gnts_words w" in q and "w.lemma_source=%s" in q:
            if params[0] == "θεός":
                return Cursor([{"book_id": 43, "chapter": 1, "verse": 1}])
            return Cursor([])
        # ---- Hebrew word-card queries
        if "from lexicon_ylt_context" in q:
            return Cursor([])
        if "from lexicon_found_verse" in q:
            return Cursor([])
        if "count(distinct vv.verse_id) as count" in q:
            return Cursor([{"count": 1}])
        if "from words w2 join verses vv" in q:
            return Cursor([{"book_id": 1, "chapter": 1, "verse": 1}])
        if "from books" in q:
            name = BOOKS.get(params[0])
            return Cursor([{"name_en": name}] if name else [])
        raise AssertionError("Unexpected corpus SQL: " + q)

    def commit(self):
        pass

    def rollback(self):
        pass


WORD_ROW = dict(word_id=5, word_pos=2, pointed="LHYM pointed",
                unpointed="LHYM", letters="L H Y M",
                prefix1_disp="", prefix2_disp="", prefix3_disp="",
                suffix1_disp="", suffix2_disp="",
                root_id=1, root_form_seq=1, root_vowel_seq=1,
                root_code="1.1.1", strongs="H430",
                strongs_source="fixture", morph="noun",
                book_id=1, chapter=1, verse=1)


class WordConstellationTests(unittest.TestCase):
    def setUp(self):
        self.corpus = FakeCorpus()
        self.patches = [
            patch.object(mod, "bible", return_value=self.corpus),
            patch.object(mod, "render",
                         side_effect=lambda title, body, trans=None: body),
            patch.object(mod, "current_translation", return_value=None),
        ]
        for p in self.patches:
            p.start()
        mod.app.config.update(TESTING=True)
        self.client = mod.app.test_client()

    def tearDown(self):
        for p in reversed(self.patches):
            p.stop()

    def ctx(self):
        return mod.app.test_request_context("/")

    # ------------------------------------------------ grouping (pure)
    def test_grouping_best_distance_and_top_cap(self):
        rows = []
        for i in range(15):  # 15 distinct groups, distances shuffled
            rows.append(dict(lang="gr", surface="form" + chr(97 + i),
                             gloss="g", book_id=40, chapter=1, verse=1,
                             position=1, dist=(15 - i) / 100.0))
        # a duplicate group with a worse distance must not displace
        # the better unit already recorded for it
        rows.append(dict(lang="gr", surface="formo", gloss="g",
                         book_id=41, chapter=9, verse=9, position=9,
                         dist=0.99))
        groups = mod._constellation_group(rows, "he", "LHYM")
        self.assertEqual(len(groups), mod.CONSTELLATION_TOP)
        dists = [g["dist"] for g in groups]
        self.assertEqual(dists, sorted(dists))
        best_formo = next(g for g in groups if g["surface"] == "formo")
        self.assertEqual(best_formo["book_id"], 40)  # the nearer unit

    def test_grouping_excludes_anchor_form_any_gloss(self):
        rows = [dict(lang="he", surface="LHYM", gloss="God",
                     book_id=1, chapter=1, verse=1, position=2,
                     dist=0.0),
                dict(lang="he", surface="LHYM", gloss="gods",
                     book_id=1, chapter=1, verse=2, position=3,
                     dist=0.01),
                dict(lang="gr", surface="θεός", gloss="God",
                     book_id=43, chapter=1, verse=1, position=3,
                     dist=0.02)]
        groups = mod._constellation_group(rows, "he", "LHYM")
        self.assertEqual([g["surface"] for g in groups], ["θεός"])

    # ------------------------------------------------ helper behaviour
    def test_constellation_ranked_grouped(self):
        with self.ctx():
            groups = mod.constellation("he", 1, 1, 1, 2)
        keys = [(g["lang"], g["surface"]) for g in groups]
        self.assertEqual(keys, [("gr", "θεός"), ("gz", "አምላክ"),
                                ("gr", "λόγος"), ("he", "MLK")])
        # the θεός group's best unit is the nearer John 1:1 one
        self.assertEqual((groups[0]["book_id"], groups[0]["verse"]),
                         (43, 1))

    def test_anchor_cap_is_fifty(self):
        corpus = FakeCorpus(UNITS + COMMON)
        with self.ctx(), patch.object(mod, "bible", return_value=corpus):
            got = mod._constellation_anchor("he", 1, 1, 1, 1)
        # the first COMMON unit sits at (1,1,1,1)
        self.assertIsNotNone(got)
        self.assertEqual(got[0], "COMMON")
        self.assertEqual(corpus.last_anchor_limit,
                         mod.CONSTELLATION_ANCHOR_CAP)
        self.assertEqual(mod.CONSTELLATION_ANCHOR_CAP, 50)
        self.assertEqual(corpus.last_anchor_rows, 50)

    def test_anchor_falls_back_to_app_table_surface(self):
        # (2,1,1,1) has no unit, but the words table shows BR there;
        # BR has no units either, so the anchor resolves to None —
        # the point is the fallback ran without error. A form WITH
        # units is covered by the LHYM tests.
        with self.ctx():
            self.assertIsNone(mod.constellation("he", 2, 1, 1, 1))

    def test_unitless_anchor_omits_silently(self):
        with self.ctx(), patch.object(mod, "CONSTELLATION_ENABLED", True):
            self.assertIsNone(mod.constellation("he", 9, 9, 9, 9))
            self.assertEqual(
                mod._constellation_section_html("he", 9, 9, 9, 9), "")

    # ------------------------------------------------ section rendering
    def test_section_flag_off_is_empty_and_touches_nothing(self):
        class Exploding:
            def execute(self, *a, **k):
                raise AssertionError("DB touched while flag off")
        with patch.object(mod, "bible", return_value=Exploding()):
            self.assertEqual(
                mod._constellation_section_html("he", 1, 1, 1, 2), "")

    def test_section_ranked_no_numbers_labelled(self):
        with self.ctx(), patch.object(mod, "CONSTELLATION_ENABLED", True):
            html_out = mod._constellation_section_html("he", 1, 1, 1, 2)
        self.assertIn("Words that mean alike", html_out)
        self.assertIn("neighbours by usage, not translation equivalents",
                      html_out)
        self.assertIn("θεοσ", html_out)  # stem form, not the dress
        self.assertIn("አምላክ", html_out)
        self.assertNotIn("LHYM", html_out)       # anchor form excluded
        self.assertNotIn("cosine", html_out.lower())
        self.assertIsNone(re.search(r"\d\.\d\d", html_out))
        # Greek is involved -> the drift footnote is present
        self.assertIn("Greek neighbours are approximate", html_out)

    def test_card_links(self):
        with self.ctx():
            he_link = mod._constellation_card_link(
                dict(lang="he", surface="MLK", book_id=1, chapter=1,
                     verse=3, position=1))
            gr_link = mod._constellation_card_link(
                dict(lang="gr", surface="θεός", book_id=43, chapter=1,
                     verse=1, position=3))
            gr_lemma_link = mod._constellation_card_link(
                dict(lang="gr", surface="λόγος", book_id=40, chapter=1,
                     verse=1, position=1))
            gz_link = mod._constellation_card_link(
                dict(lang="gz", surface="አምላክ", book_id=93, chapter=1,
                     verse=1, position=2))
        self.assertEqual(he_link, "/word/9001")
        self.assertEqual(gr_link, "/gword/G2316")
        self.assertTrue(gr_lemma_link.startswith("/gword/lemma:"))
        self.assertTrue(gz_link.startswith("/meqabyan/word/"))

    # ------------------------------------------------ stem grouping
    def test_hebrew_pointed_variants_collapse_modal_gloss(self):
        rows = [
            # the anchor stem אלהיכ is excluded by key
            dict(lang="he", surface="אֱלֹהֶיךָ", gloss="your God",
                 book_id=1, chapter=1, verse=1, position=2, dist=0.0),
            # one stem, three dresses; the best unit's gloss is the
            # minority one — the modal gloss must win
            dict(lang="he", surface="אֱלֹהִים", gloss="gods",
                 book_id=1, chapter=1, verse=1, position=3, dist=0.10),
            dict(lang="he", surface="אֱלֹהֵים", gloss="God",
                 book_id=1, chapter=1, verse=3, position=1, dist=0.20),
            dict(lang="he", surface="אֱלֹהִים׃", gloss="God",
                 book_id=1, chapter=1, verse=4, position=1, dist=0.30),
            # a second stem, nearer
            dict(lang="he", surface="מֶלֶךְ", gloss="king",
                 book_id=1, chapter=1, verse=5, position=1, dist=0.05),
        ]
        groups = mod._constellation_group(rows, "he", "אלהיכ")
        self.assertEqual([g["form"] for g in groups],
                         ["מלכ", "אלהימ"])
        elohim = groups[1]
        self.assertEqual(elohim["gloss"], "God")       # modal, 2 of 3
        self.assertEqual(elohim["surface"], "אֱלֹהִים")  # best unit
        self.assertEqual(elohim["dist"], 0.10)

    def test_greek_punctuation_variants_collapse(self):
        rows = [
            dict(lang="gr", surface="λόγος,", gloss="word",
                 book_id=43, chapter=1, verse=1, position=1, dist=0.40),
            dict(lang="gr", surface="λόγος.", gloss="word",
                 book_id=43, chapter=1, verse=2, position=1, dist=0.30),
            dict(lang="gr", surface="λόγος·", gloss="word",
                 book_id=43, chapter=1, verse=3, position=1, dist=0.20),
            dict(lang="gr", surface="Λόγος", gloss="speech",
                 book_id=43, chapter=1, verse=4, position=1, dist=0.10),
            # the anchor stem θεοσ is excluded by key
            dict(lang="gr", surface="θεός", gloss="God",
                 book_id=43, chapter=1, verse=1, position=3, dist=0.01),
        ]
        groups = mod._constellation_group(rows, "gr", "θεοσ")
        self.assertEqual(len(groups), 1)
        # casefold folds final sigma to σ, as in the bridge repair
        self.assertEqual(groups[0]["form"], "λογοσ")
        self.assertEqual(groups[0]["gloss"], "word")  # modal, 3 of 4

    def test_geez_paradigm_sorts_and_punctuation_collapses(self):
        rows = [
            dict(lang="gz", surface="ሀለወከ", gloss="you are",
                 book_id=93, chapter=5, verse=8, position=8, dist=0.02),
            dict(lang="gz", surface="ሀለወከ፡", gloss="you are",
                 book_id=93, chapter=5, verse=9, position=1, dist=0.03),
            dict(lang="gz", surface="ሀለወክሙ", gloss="you (pl.) are",
                 book_id=93, chapter=5, verse=10, position=1, dist=0.05),
            dict(lang="gz", surface="ሀለወ", gloss="is",
                 book_id=93, chapter=6, verse=1, position=1, dist=0.09),
        ]
        groups = mod._constellation_group(rows, "gz", "ሀሎከ")
        self.assertEqual([g["form"] for g in groups],
                         ["ሀለወከ", "ሀለወክሙ", "ሀለወ"])
        self.assertEqual(groups[0]["gloss"], "you are")

    def test_anchor_gathers_every_dress_of_the_stem(self):
        units = [
            U("he", 1, 1, 1, 2, "אֱלֹהֶיךָ", "your God", vec(1, 0, 0)),
            U("he", 1, 1, 2, 1, "אֱלֹהֵיךָ", "your God", vec(0, 1, 0)),
            U("he", 1, 1, 3, 1, "אלהיך", "your God", vec(0, 0, 1)),
            U("he", 1, 1, 4, 1, "מֶלֶךְ", "king", vec(0, 0, 1)),
        ]
        corpus = FakeCorpus(
            units,
            unpointed_at={(1, 1, 1, 2): "אלהיכ"},
            dresses={"אלהיכ": ["אֱלֹהֶיךָ", "אֱלֹהֵיךָ", "אלהיך"]})
        with self.ctx(), patch.object(mod, "bible", return_value=corpus):
            got = mod._constellation_anchor("he", 1, 1, 1, 2)
        self.assertIsNotNone(got)
        surface, key, mean = got
        self.assertEqual(surface, "אֱלֹהֶיךָ")
        self.assertEqual(key, "אלהיכ")
        self.assertEqual(set(corpus.last_anchor_surfaces),
                         {"אֱלֹהֶיךָ", "אֱלֹהֵיךָ", "אלהיך"})
        self.assertEqual(corpus.last_anchor_rows, 3)
        for x in mean:  # centroid of all three dresses, not one
            self.assertAlmostEqual(x, 1 / 3, places=6)

    def test_geez_helper_anchor_and_grouping(self):
        units = [
            U("gz", 93, 5, 8, 7, "ሀሎከ", "you are", vec(1, 0, 0)),
            U("gz", 93, 5, 8, 8, "ሀለወከ", "you are", vec(0.98, 0.02, 0)),
            U("gz", 93, 5, 9, 1, "ሀለወከ፡", "you are", vec(0.97, 0.03, 0)),
            U("gz", 93, 5, 10, 1, "ሀለወክሙ", "you (pl.) are",
              vec(0.9, 0.1, 0)),
            U("gz", 93, 6, 1, 1, "ሀለወ", "is", vec(0.8, 0.2, 0)),
        ]
        corpus = FakeCorpus(units)
        with self.ctx(), patch.object(mod, "bible", return_value=corpus):
            groups = mod.constellation("gz", 93, 5, 8, 7)
        self.assertEqual([g["form"] for g in groups],
                         ["ሀለወከ", "ሀለወክሙ", "ሀለወ"])

    # ------------------------------------------------ card integration
    def test_hebrew_card_flag_off_unchanged(self):
        with patch.object(mod, "word_with_lex", return_value=WORD_ROW), \
                patch.object(mod, "lex_renderings", return_value=({}, {})):
            resp = self.client.get("/word/5")
        body = resp.get_data(as_text=True)
        self.assertEqual(resp.status_code, 200)
        self.assertIn("Bibliomancy", body)
        self.assertNotIn("Words that mean alike", body)

    def test_hebrew_card_section_below_bibliomancy(self):
        with patch.object(mod, "word_with_lex", return_value=WORD_ROW), \
                patch.object(mod, "lex_renderings", return_value=({}, {})), \
                patch.object(mod, "CONSTELLATION_ENABLED", True):
            resp = self.client.get("/word/5")
        body = resp.get_data(as_text=True)
        self.assertEqual(resp.status_code, 200)
        self.assertLess(body.index("Bibliomancy"),
                        body.index("Words that mean alike"))
        self.assertIn("አምላክ", body)  # a Ge'ez neighbour reached the card

    def test_greek_lemma_card_section(self):
        with patch.object(mod, "_gnts_bridge_gloss", return_value={}), \
                patch.object(mod, "_greek_lemma_gloss", return_value={}), \
                patch.object(mod, "CONSTELLATION_ENABLED", True):
            resp = self.client.get("/gword/lemma:θεός")
        body = resp.get_data(as_text=True)
        self.assertEqual(resp.status_code, 200)
        self.assertIn("Words that mean alike", body)
        self.assertIn("LHYM", body)

    def test_greek_lemma_card_flag_off_unchanged(self):
        with patch.object(mod, "_gnts_bridge_gloss", return_value={}), \
                patch.object(mod, "_greek_lemma_gloss", return_value={}):
            resp = self.client.get("/gword/lemma:θεός")
        body = resp.get_data(as_text=True)
        self.assertEqual(resp.status_code, 200)
        self.assertNotIn("Words that mean alike", body)


if __name__ == "__main__":
    unittest.main()
