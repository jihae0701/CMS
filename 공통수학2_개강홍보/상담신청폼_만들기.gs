/**
 * 평촌 CMS 클라이매쓰 · 예비고1 공통수학2 수강 상담 신청 구글폼 자동 생성
 *
 * 사용 방법
 * 1. 학원 구글 계정으로 https://script.google.com 접속 → [새 프로젝트]
 * 2. 기본 코드를 모두 지우고 이 파일 내용을 붙여넣기 → 저장(Ctrl+S)
 * 3. 위쪽 함수 선택이 createForm 인지 확인 → [실행]
 * 4. 권한 요청 창이 뜨면 학원 계정 선택 → [고급] → [(프로젝트 이름)(으)로 이동] → [허용]
 * 5. 아래 [실행 로그]에 나오는 "신청 링크"를 복사해 문자에 붙여넣기
 *    (폼과 응답 시트는 구글 드라이브 '내 드라이브'에 생성됩니다)
 */

const FORM_TITLE = '평촌 CMS 고등부 클라이매쓰 예비고1 공통수학2 수강 상담 신청';

const FORM_DESCRIPTION = [
  '공통수학1 다음 단계, 이제 공통수학2를 시작할 때입니다.',
  '안녕하세요. 평촌 CMS 고등부의 새로운 진화 클라이매쓰입니다.',
  '고1 내신은 공통수학1·2로 치러집니다. 클라이매쓰 예비고1 공통수학2 과정이 12월 15일(화)부터 새롭게 시작됩니다.',
  '공통수학1을 마친 학생은 물론, 아직 공통수학1 전인 학생도 상담 후 학습 수준에 맞는 반을 안내해 드립니다.',
  '대상: 현재 중학교 3학년 학생 · 2027학년도 고등학교 입학 예정',
  '개강: 2026년 12월 15일(화)',
  '수업: 매주 화·목 17:30~21:50',
  '교재: CLIMATH(C) 공통수학 + 워크북',
  '신청서를 작성해 주시면 담당 선생님이 확인 후 연락드립니다.',
  '문의: 031-386-5151',
].join('\n');

const PRIVACY_TEXT = [
  '(주)크레버스는 본 설문과 관련하여 아래와 같은 개인정보항목을 수집하고 있으며 경우에 따라 마케팅에 활용될 수 있습니다.',
  '수집항목 : 자녀이름, 재학 중인 학교, 보호자 휴대전화번호',
  '수집목적 : 수강 상담 예약 관리와 학습상담 진행',
  '보관기간 : 상담 종료 후 1년 내 폐기',
  '※  수집과 사용에 동의하지 않을 수 있으며, 동의하지 않는 경우 개별 확인이 불가능하여 본 설문을 통한 신청을 이용할 수 없습니다.',
].join('\n');

function createForm() {
  const form = FormApp.create(FORM_TITLE);
  form
    .setDescription(FORM_DESCRIPTION)
    .setCollectEmail(false)
    .setAllowResponseEdits(false)
    .setConfirmationMessage('신청이 완료되었습니다.\n담당 선생님이 확인 후 연락드리겠습니다.\n문의: 031-386-5151');

  form.addTextItem().setTitle('학생 이름을 작성해주세요.').setRequired(true);
  form.addTextItem().setTitle('현재 다니고 있는 학교를 작성해주세요.').setRequired(true);
  form.addTextItem().setTitle('1지망으로 지원한 고등학교를 작성해주세요.').setRequired(true);

  form.addMultipleChoiceItem()
    .setTitle('현재 수학 진도를 선택해주세요.')
    .setChoiceValues(['공통수학1 시작 전', '공통수학1 진행 중', '공통수학1 완료', '공통수학2 진행 중 이상'])
    .setRequired(true);

  form.addMultipleChoiceItem()
    .setTitle('희망하시는 상담 방법을 선택해주세요.')
    .setChoiceValues(['전화 상담', '방문 상담'])
    .setRequired(true);

  const phoneRule = FormApp.createTextValidation()
    .setHelpText('휴대전화번호를 정확히 입력해주세요. 예: 010-1234-5678')
    .requireTextMatchesPattern('^01[0-9]-?[0-9]{3,4}-?[0-9]{4}$')
    .build();
  form.addTextItem()
    .setTitle('학부모님 연락처를 작성해주세요.')
    .setHelpText('예: 010-1234-5678')
    .setValidation(phoneRule)
    .setRequired(true);

  form.addParagraphTextItem().setTitle('궁금하신 점이 있으면 자유롭게 작성해주세요.');

  form.addSectionHeaderItem()
    .setTitle('※  개인정보 수집 및 마케팅 사용 동의')
    .setHelpText(PRIVACY_TEXT);
  form.addMultipleChoiceItem()
    .setTitle('※ 개인정보 수집 및 마케팅 사용 동의')
    .setChoiceValues(['동의'])
    .setRequired(true);

  // 응답이 자동으로 쌓이는 구글 시트
  const sheet = SpreadsheetApp.create('[응답] 예비고1 공통수학2 수강 상담 신청');
  form.setDestination(FormApp.DestinationType.SPREADSHEET, sheet.getId());

  // 응답 받기 켜기 (게시 기능이 없는 계정이면 건너뜀)
  try { form.setPublished(true); } catch (e) {}
  form.setAcceptingResponses(true);

  const url = form.getPublishedUrl();
  let shortUrl = url;
  try { shortUrl = form.shortenFormUrl(url); } catch (e) {}

  Logger.log('신청 링크 (문자에 넣을 주소): ' + shortUrl);
  Logger.log('폼 수정 화면: ' + form.getEditUrl());
  Logger.log('응답 시트: ' + sheet.getUrl());
}
