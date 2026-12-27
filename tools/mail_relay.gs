// 크레딧 하루 요약 메일 중계 (Google Apps Script 웹앱)
// 월요일 아침(주간 요약)이나 관리 페이지에서 보내기를 누르면 Worker 가 {secret, subject, html, text} 를 POST 하고, 아래 주소로 메일을 보낸다.
// 받는 사람은 여기서만 정한다 (Worker 는 받는 사람을 바꿀 수 없다).
//
// 설치: script.google.com → 새 프로젝트 → 이 코드 붙여넣기 → SECRET·TO 채우기
//   → 배포 > 새 배포 > 유형 "웹 앱", 실행: 나, 액세스: 모든 사용자 → 웹 앱 URL 복사
//   → cd worker && npx wrangler secret put MAIL_HOOK_URL (와 --env admin) 에 URL 저장

const SECRET = "__SECRET__";
const TO = ["parent1@example.com", "parent2@example.com"];

function doPost(e) {
  let body;
  try { body = JSON.parse(e.postData.contents); } catch (err) { return out({ ok: false, error: "bad json" }); }
  if (!body || body.secret !== SECRET) return out({ ok: false, error: "forbidden" });
  const subject = String(body.subject || "크레딧 요약").slice(0, 200);
  MailApp.sendEmail({ to: TO.join(","), subject: subject, body: String(body.text || ""), htmlBody: String(body.html || ""), name: "크레딧 알림" });
  return out({ ok: true });
}

function out(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
