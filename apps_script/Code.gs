/**
 * @OnlyCurrentDoc
 *
 * 단어시험 결과 수신 웹 앱. 이 스프레드시트만 읽고 씁니다.
 * 배포: 웹 앱, 실행할 사용자 = 나, 액세스할 수 있는 사용자 = 모든 사용자.
 * 사이트는 text/plain JSON 으로 POST 합니다(프리플라이트 없음).
 *
 * 허용 회차·단어는 사이트의 results-config.json 을 읽어 캐시합니다.
 * 새 회차는 사이트만 올리면 되고, 이 스크립트를 다시 배포할 필요는 없습니다.
 * 아래 CONFIG 는 그 파일을 못 가져올 때만 쓰는 예비 목록입니다.
 */

var CONFIG = {
  "names": [
    "Joy",
    "Ian"
  ],
  "reviewLabel": "오늘의 복습",
  "kids": {
    "Joy": {
      "rounds": {
        "DAY 33": 30,
        "DAY 34": 30
      },
      "words": [
        "mayor",
        "official",
        "policy",
        "minister",
        "election",
        "government",
        "union",
        "republic",
        "council",
        "candidate",
        "committee",
        "appeal",
        "unify",
        "declare",
        "deed",
        "oppose",
        "authority",
        "insist",
        "civil",
        "result in",
        "democracy",
        "permit",
        "approve",
        "assume",
        "convince",
        "command",
        "conservative",
        "postpone",
        "be known as",
        "make a decision",
        "law",
        "trial",
        "murder",
        "obey",
        "commit",
        "apologize",
        "guilty",
        "innocent",
        "clue",
        "illegal",
        "accuse",
        "evidence",
        "witness",
        "victim",
        "jury",
        "robbery",
        "prevent",
        "suspect",
        "sentence",
        "stand for",
        "identify",
        "violate",
        "sue",
        "deceive",
        "confess",
        "restrict",
        "regulate",
        "forbid",
        "sooner or later",
        "look up"
      ]
    },
    "Ian": {
      "rounds": {
        "Unit 14": 25,
        "Unit 15": 25
      },
      "words": [
        "kit",
        "truth",
        "western",
        "mood",
        "historic",
        "gravity",
        "whisker",
        "forgive",
        "sum",
        "gain",
        "quit",
        "household",
        "cast",
        "popularity",
        "customer",
        "fearless",
        "celebrity",
        "plumber",
        "spring",
        "tide",
        "architecture",
        "various",
        "mean",
        "pride",
        "especially",
        "attack",
        "smooth",
        "flesh",
        "vehicle",
        "countless",
        "brief",
        "hunger",
        "agree",
        "homeland",
        "stand",
        "elementary",
        "activity",
        "protect",
        "interest",
        "engine",
        "memory",
        "instead",
        "handy",
        "flatten",
        "nation",
        "hidden",
        "depress",
        "grade",
        "grassy",
        "university"
      ]
    }
  },
  "maxAttempts": 20,
  "dateWindowMs": 86400000,
  "futureGraceMs": 600000
};

var COL = {
  received_at: 1,
  name: 2,
  round: 3,
  first_score: 4,
  total: 5,
  attempts: 6,
  date: 7,
  finished_at: 8,
  session_id: 9,
  event: 10,
  wrong_words_first: 11,
  status: 12
};

/* PORTABLE_START */
function bareWord_(value) {
  return String(value || "").trim().replace(/\s*\(선택\)\s*$/g, "").trim();
}

function parseWrongWords_(value) {
  if (value == null) return [];
  var raw = Array.isArray(value) ? value.map(String) : String(value).split(/[,\n;]/);
  var out = [];
  var seen = {};
  for (var i = 0; i < raw.length; i++) {
    var w = bareWord_(raw[i]);
    if (!w) continue;
    if (w === "없음" || w === "-" || w.toLowerCase() === "none") continue;
    if (seen[w]) continue;
    seen[w] = true;
    out.push(w);
  }
  return out;
}

function parseSeoulMs_(stamp) {
  var m = String(stamp || "").trim().match(
    /^(\d{4})-(\d{2})-(\d{2})(?:[ T](\d{2}):(\d{2})(?::(\d{2}))?)?$/
  );
  if (!m) return null;
  var h = m[4] != null ? Number(m[4]) : 0;
  var min = m[5] != null ? Number(m[5]) : 0;
  var sec = m[6] != null ? Number(m[6]) : 0;
  return Date.UTC(Number(m[1]), Number(m[2]) - 1, Number(m[3]), h, min, sec) - 9 * 60 * 60 * 1000;
}

function parseIntScore_(value, fallbackTotal) {
  if (value == null || value === "") return { ok: false };
  var s = String(value).trim();
  var m = s.match(/^(\d+)\s*\/\s*(\d+)$/);
  if (m) {
    return { ok: true, score: Number(m[1]), total: Number(m[2]) };
  }
  if (!/^\d+$/.test(s)) return { ok: false };
  return { ok: true, score: Number(s), total: fallbackTotal };
}

function isSessionId_(value) {
  var s = String(value || "").trim();
  if (/^[0-9a-f]{8}-[0-9a-f]{4}-[1-8][0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i.test(s)) {
    return true;
  }
  if (/^s-[0-9a-f]+-[0-9a-f]+$/i.test(s) && s.length >= 8 && s.length <= 80) {
    return true;
  }
  return false;
}

function allowedRoundsFor_(config, name) {
  var kid = config.kids[name] || { rounds: {} };
  var labels = Object.keys(kid.rounds);
  labels.push(config.reviewLabel);
  return labels;
}

function knownWordsFor_(config, name) {
  var kid = config.kids[name];
  return (kid && kid.words) ? kid.words : [];
}

function normalizeEvent_(value) {
  var ev = String(value || "").trim().toLowerCase();
  if (ev === "first") return "first";
  if (ev === "done" || ev === "finish" || ev === "완료") return "done";
  return "";
}

function validatePayload(data, config, nowMs) {
  var out = { ok: false, error: "invalid", normalized: null };
  if (!data || typeof data !== "object" || Array.isArray(data)) return out;
  var name = String(data.name || "").trim();
  if (config.names.indexOf(name) === -1) return out;

  var ev = normalizeEvent_(data.event);
  if (!ev) return out;

  var round = String(data.round || "").trim();
  if (round.replace(/\s+/g, "") === "오늘의복습") round = config.reviewLabel;
  var allowed = allowedRoundsFor_(config, name);
  if (allowed.indexOf(round) === -1) return out;

  var totalRaw = data.total;
  var total = (totalRaw != null && String(totalRaw).trim() !== "")
    ? Number(String(totalRaw).trim())
    : NaN;
  var parsed = parseIntScore_(data.first_score, total);
  if (!parsed.ok) return out;
  var score = parsed.score;
  if (!Number.isInteger(total) || total <= 0) {
    total = parsed.total;
  }
  if (!Number.isInteger(total) || !Number.isInteger(score)) return out;
  if (String(data.first_score).indexOf("/") >= 0 && parsed.total !== total) return out;
  if (score < 0 || total <= 0 || score > total) return out;

  var kid = config.kids[name];
  if (round === config.reviewLabel) {
    var maxWords = (kid && kid.words) ? kid.words.length : 0;
    if (total < 1 || total > maxWords) return out;
  } else {
    var expectedTotal = kid && kid.rounds ? kid.rounds[round] : null;
    if (expectedTotal !== total) return out;
  }

  var attemptsRaw = data.attempts == null || data.attempts === "" ? 1 : Number(data.attempts);
  if (!Number.isInteger(attemptsRaw) || attemptsRaw < 1 || attemptsRaw > (config.maxAttempts || 20)) {
    return out;
  }

  var sessionId = String(data.session_id || "").trim();
  if (!isSessionId_(sessionId)) return out;

  var dateMs = parseSeoulMs_(data.date);
  if (dateMs == null) return out;
  nowMs = nowMs == null ? Date.now() : nowMs;
  if (dateMs < nowMs - config.dateWindowMs || dateMs > nowMs + config.futureGraceMs) return out;

  var finishedAt = String(data.finished_at || "").trim();
  if (finishedAt) {
    var finMs = parseSeoulMs_(finishedAt);
    if (finMs == null) return out;
    if (finMs < nowMs - config.dateWindowMs || finMs > nowMs + config.futureGraceMs) return out;
  }

  var wrongs = parseWrongWords_(data.wrong_words_first);
  if (wrongs.length > total) return out;
  var known = knownWordsFor_(config, name);
  var knownSet = {};
  for (var i = 0; i < known.length; i++) knownSet[known[i]] = true;
  for (var j = 0; j < wrongs.length; j++) {
    if (!knownSet[wrongs[j]]) return out;
  }

  out.ok = true;
  out.error = "";
  out.normalized = {
    name: name,
    round: round,
    first_score: score,
    total: total,
    attempts: attemptsRaw,
    date: String(data.date).trim(),
    finished_at: finishedAt,
    session_id: sessionId,
    event: ev,
    wrong_words_first: wrongs.length ? wrongs.join(", ") : "없음"
  };
  return out;
}
/* PORTABLE_END */

/* CONFIG_LOADER_START */
var RESULTS_CONFIG_URL = "https://asherjee.github.io/vocab-quiz/results-config.json";
var CONFIG_CACHE_KEY = "resultsConfig";
var CONFIG_CACHE_SECONDS = 600;

function isUsableConfig_(cfg) {
  if (!cfg || typeof cfg !== "object" || Array.isArray(cfg)) return false;
  if (!Array.isArray(cfg.names) || cfg.names.length < 1) return false;
  if (!cfg.reviewLabel || typeof cfg.reviewLabel !== "string") return false;
  if (!cfg.kids || typeof cfg.kids !== "object" || Array.isArray(cfg.kids)) return false;
  for (var i = 0; i < cfg.names.length; i++) {
    var kid = cfg.kids[cfg.names[i]];
    if (!kid || typeof kid !== "object" || Array.isArray(kid)) return false;
    if (!kid.rounds || typeof kid.rounds !== "object" || Array.isArray(kid.rounds)) return false;
    if (!Array.isArray(kid.words)) return false;
  }
  if (cfg.maxAttempts == null) cfg.maxAttempts = CONFIG.maxAttempts || 20;
  if (cfg.dateWindowMs == null) cfg.dateWindowMs = CONFIG.dateWindowMs;
  if (cfg.futureGraceMs == null) cfg.futureGraceMs = CONFIG.futureGraceMs;
  return true;
}

function getConfig_() {
  var cache = null;
  try {
    cache = CacheService.getScriptCache();
  } catch (err) {
    cache = null;
  }
  if (cache) {
    try {
      var hit = cache.get(CONFIG_CACHE_KEY);
      if (hit) {
        var cached = JSON.parse(hit);
        if (isUsableConfig_(cached)) return cached;
      }
    } catch (err2) {}
  }
  try {
    var resp = UrlFetchApp.fetch(RESULTS_CONFIG_URL, {
      muteHttpExceptions: true,
      followRedirects: true
    });
    if (resp.getResponseCode() === 200) {
      var remote = JSON.parse(resp.getContentText());
      if (isUsableConfig_(remote)) {
        if (cache) {
          try {
            cache.put(CONFIG_CACHE_KEY, JSON.stringify(remote), CONFIG_CACHE_SECONDS);
          } catch (err3) {}
        }
        return remote;
      }
    }
  } catch (err4) {}
  return CONFIG;
}
/* CONFIG_LOADER_END */

function jsonOut_(obj) {
  return ContentService
    .createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.TEXT);
}

function findDuplicateRow_(sheet, sessionId, ev) {
  var last = sheet.getLastRow();
  if (last < 2) return false;
  var values = sheet.getRange(2, COL.session_id, last - 1, 2).getValues();
  for (var i = 0; i < values.length; i++) {
    if (String(values[i][0]) === sessionId && String(values[i][1]) === ev) return true;
  }
  return false;
}

function doPost(e) {
  var lock = LockService.getDocumentLock();
  lock.waitLock(15000);
  try {
    var raw = (e && e.postData && e.postData.contents) || "";
    var data;
    try {
      data = JSON.parse(raw);
    } catch (err) {
      return jsonOut_({ ok: false, error: "invalid" });
    }
    var result = validatePayload(data, getConfig_(), Date.now());
    if (!result.ok) {
      return jsonOut_({ ok: false, error: "invalid" });
    }
    var ss = SpreadsheetApp.getActiveSpreadsheet();
    var sheet = ss.getSheetByName("단어시험 결과 기록") || ss.getSheets()[0];
    var row = result.normalized;
    if (findDuplicateRow_(sheet, row.session_id, row.event)) {
      return jsonOut_({ ok: true, status: "duplicate" });
    }
    var received = Utilities.formatDate(new Date(), "Asia/Seoul", "yyyy-MM-dd HH:mm:ss");
    sheet.appendRow([
      received,
      row.name,
      row.round,
      row.first_score,
      row.total,
      row.attempts,
      row.date,
      row.finished_at,
      row.session_id,
      row.event,
      row.wrong_words_first,
      "new"
    ]);
    return jsonOut_({ ok: true, status: "ok" });
  } catch (err) {
    return jsonOut_({ ok: false, error: "error" });
  } finally {
    try { lock.releaseLock(); } catch (e2) {}
  }
}
