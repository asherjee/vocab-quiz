-- 크레딧 장부. 행은 지우지 않고(append-only) 취소는 voided=1 로 표시한다.
CREATE TABLE entries (
  id         INTEGER PRIMARY KEY AUTOINCREMENT,
  name       TEXT    NOT NULL,
  type       TEXT    NOT NULL,          -- earn|bonus|spend|adjust|studied|box_given|reopen|review_override
  date       TEXT    NOT NULL,          -- 서울 날짜 YYYY-MM-DD
  credits    INTEGER NOT NULL DEFAULT 0,
  session_id TEXT,
  voided     INTEGER NOT NULL DEFAULT 0,
  data       TEXT    NOT NULL,          -- 항목 전체 JSON (엔진이 읽는 형태)
  created_at TEXT    NOT NULL DEFAULT (datetime('now'))
);
CREATE INDEX entries_name_date ON entries(name, date);
-- 같은 시험 세션의 같은 종류 항목은 한 번만 (earn 과 bonus 는 같은 세션을 공유)
CREATE UNIQUE INDEX entries_session ON entries(session_id, type) WHERE session_id IS NOT NULL AND voided = 0;

-- 아이별 버전: 동시 제출 때 읽은 장부가 그대로인지 확인하는 낙관적 잠금
-- owner: 이번에 버전을 올린 요청의 1회용 토큰 (그 요청의 INSERT 만 통과시키기 위함)
CREATE TABLE versions (name TEXT PRIMARY KEY, v INTEGER NOT NULL DEFAULT 0, owner TEXT);
INSERT INTO versions(name, v) VALUES ('Joy', 0), ('Ian', 0);

-- 원본 제출 기록 (감사용, 공개 안 함)
CREATE TABLE submissions (
  id         INTEGER PRIMARY KEY AUTOINCREMENT,
  session_id TEXT,
  event      TEXT,
  body       TEXT NOT NULL,
  outcome    TEXT,
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

-- 매일 장부 스냅샷 (최근 60개 유지)
CREATE TABLE backups (
  day        TEXT PRIMARY KEY,
  body       TEXT NOT NULL,
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
