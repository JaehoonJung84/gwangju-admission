# -*- coding: utf-8 -*-
"""학부 베트남어판 — 검수 메모 2차(유의사항·학과 쪽)."""
import io
import unicodedata as ud

REPS = {
 'vi_ug.py': [
  # ── 23쪽 머리글
  ("'캠퍼스 안내': 'Bản đồ khuôn viên trường',",
   "'캠퍼스 안내': 'Giới thiệu khuôn viên trường',"),
  # ── 29번 모집단위
  ("1. Thí sinh không được dự tuyển đồng thời từ hai ngành trở lên",
   "1. Thí sinh không được dự tuyển đồng thời từ hai đơn vị tuyển sinh trở lên"),
  # ── 30번 유의사항 4
  ("   '4. Nếu phát hiện hồ sơ xét tuyển có thiếu sót·gian dối·gian lận ở nội dung quan trọng thì hủy\\n'\n"
   "   '    trúng tuyển và nhập học bất kể trước hay sau nhập học; đang học mà phát hiện cũng bị hủy\\n'",
   "   '4. Nếu phát hiện hồ sơ xét tuyển có thiếu sót, khai man hoặc gian lận ở các nội dung trọng yếu\\n'\n"
   "   '    thì sẽ bị hủy kết quả trúng tuyển và hủy nhập học bất kể trước hay sau khi nhập học; kể cả khi\\n'\n"
   "   '    đang theo học, nếu phát hiện nhập học bằng phương thức gian lận thì sẽ bị hủy giấy phép nhập học\\n'"),
  # ── 31번 제4호
  ("5. Trường hợp bị hủy giấy phép nhập học theo mục 4",
   "5. Trường hợp bị hủy giấy phép nhập học theo khoản 4"),
  # ── 32번 등록 포기
  ("12. Nếu muốn từ bỏ nhập học, phải báo cho Phòng HTQT",
   "12. Nếu muốn từ bỏ đăng ký nhập học, phải báo cho Phòng HTQT"),
  # ── 33번 이중학적
  ("cấm hai học tịch, phải xóa học tịch", "cấm hai học tịch (học song song hai trường), phải xóa"),
  # ── 34번 영사확인
  ("17. Các thủ tục chứng thực như dịch công chứng·Apostille·chứng nhận lãnh sự xin liên hệ cơ quan cấp",
   "17. Các thủ tục chứng thực như dịch công chứng·Apostille·hợp pháp hóa lãnh sự xin liên hệ cơ quan cấp"),
  # ── 35번 학사 관련 규정
  ("21. Những điều không nêu trong thông báo này theo học quy của Nhà trường và",
   "21. Những điều không nêu trong thông báo này theo các quy định liên quan đến học vụ của Nhà trường và"),
 ],
 'vi_ug2.py': [
  # ── 44번 반려동물 머리말 (사진을 물지 않게 세 줄로 적어 둔다)
  ("'“Qua lý thuyết và thực hành toàn diện về làm đẹp·huấn luyện hành vi·chăm sóc sức khỏe·"
   "phúc lợi động vật, đào tạo nhân lực thực hành dẫn dắt ngành thú cưng toàn cầu”'",
   "'“Đào tạo nhân lực thực hành dẫn dắt ngành thú cưng toàn cầu\\n"
   "qua lý thuyết và thực hành toàn diện về làm đẹp, huấn luyện\\n"
   "hành vi, chăm sóc sức khỏe và phúc lợi động vật”'"),
  # ── 63번 뷰티미용 주요과목
  ("Chăm sóc da y học, Thực hành mỹ phẩm cơ bản và trang điểm",
   "Chăm sóc da y khoa, Thực hành sản xuất mỹ phẩm cơ bản, Thực hành sản xuất mỹ phẩm trang điểm"),
  # ── 64번 뷰티미용 자격증
  ("'Thợ làm đẹp (tổng hợp, da, trang điểm, nail),\\nThợ cắt tóc,",
   "'Chuyên viên Làm đẹp (Tổng hợp, Da, Trang điểm, Nail),\\nChuyên viên Cắt tóc,"),
 ],
}

for path, reps in REPS.items():
    s = io.open(path, encoding='utf-8').read()
    for a, b in reps:
        a, b = ud.normalize('NFC', a), ud.normalize('NFC', b)
        n = s.count(a)
        if n != 1:
            raise SystemExit('%s: %d x  %s' % (path, n, a[:90]))
        s = s.replace(a, b)
        print('%-12s ok  %s' % (path, a[:52]))
    io.open(path, 'w', encoding='utf-8').write(s)
print('written')
