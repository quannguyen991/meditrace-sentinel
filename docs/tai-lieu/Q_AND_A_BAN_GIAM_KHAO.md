# BỘ CÂU HỎI & TRẢ LỜI PHẢN BIỆN BAN GIÁM KHẢO (THEO TỪNG MỨC ĐỘ)
## DỰ ÁN: MEDITRACE SENTINEL — AMBIENT CLINICAL INTELLIGENCE

> **Cách trả lời chuẩn trước Ban Giám khảo (3 bước ngắn gọn):**  
> **(1) Khẳng định trực diện** $\rightarrow$ **(2) Giải thích cơ chế dễ hiểu (gắn đúng mô-đun thật)** $\rightarrow$ **(3) Đưa số liệu thực nghiệm đã kiểm chứng (nêu thẳng cả giới hạn còn lại).**

---

## TÓM TẮT CẤU TRÚC DỰ ÁN TRONG 30 GIÂY

> **Một câu tóm tắt:** *AI chỉ đọc hiểu và nhặt ý (`b1`) — Chương trình kiểm từng dòng bằng luật (`b2`–`b7`) — Bác sĩ kiểm tra và bấm ký quyết định.*

```text
🎤 Âm thanh / Văn bản (src/audio/ + b0)
   └─ Gỡ băng tại chỗ (PhoWhisper) + Gán vai nói + Hiểu phương ngữ nhưng giữ nguyên câu gốc
🤖 Bước 1 - b1 (CHỖ DUY NHẤT DÙNG AI: Qwen3-4B QLoRA 4-bit)
   └─ Tách hội thoại thành từng mệnh đề nhỏ (PhatBieu) kẹp số lượt [T_i] & câu trích nguyên văn
⚙️ Bước 2–4 - b2, b3, b4 (Thuật toán xác định)
   └─ Tách "người kể ≠ bệnh nhân", xử lý đính chính (FSM), khóa 7 cổng K1–K7 + quét ngược chống sót
🛡️ Bước 5–6 - b5, b6, src/canh_bao/, src/cong_cu_lam_sang/
   └─ Sạch → Thân bản nháp | Nghi ngờ / Dị ứng / Thuốc nguy hiểm → Mục "Cần xác nhận"
   └─ Gợi ý tối đa 3 câu hỏi lại + Tra 158 hoạt chất, DDI, tiền kiểm BHYT TT 26/2025
✍️ Web & Phê duyệt 2 tầng (web/may-chu/ + web/src/)
   └─ Bác sĩ duyệt, bấm "Nghe lại" đoạn băng gốc → Ký sổ WORM (SHA-256 + HMAC) → Mở khóa xuất HIS/BHYT/QR
```

* **6 gói chạy trực tiếp:** `src/audio/` (Tai nghe), `src/duong_ong/` (Dây chuyền `b0`–`b7`), `src/canh_bao/` (Người soát lỗi: 13 nhóm, 56 mã), `src/cong_cu_lam_sang/` (158 hoạt chất, DDI, 9 thang điểm, BHYT, FHIR), `src/he_thong/` (HTTP `:8765`, che PII/log, WORM), `web/` (React 19 + Node/Express + SQLite).
* **3 gói hậu trường:** `src/bo_du_lieu/` (657 khuôn ca bệnh), `src/huan_luyen/` (SFT/DPO/QLoRA), `src/do_luong/` (chấm SER, F1, lặp câu, kiểm ngoài khuôn).

---

# PHẦN 1: MỨC ĐỘ DỄ (TỔNG QUAN & GIÁ TRỊ THỰC TIỄN)

### Câu 1: MediTrace Sentinel giải quyết vấn đề gì lớn nhất trong bệnh viện?
* **Trả lời:**
  * **Vấn đề:** Bác sĩ ngoại trú khám đông ca mỗi ngày, vừa phải hỏi bệnh vừa phải gõ bệnh án điện tử (EMR/HIS), dễ mệt mỏi (burnout), giảm giao tiếp mắt với người bệnh và dễ ghi sót tiền sử hoặc dị ứng.
  * **Giải pháp:** MediTrace đóng vai trò **trợ lý dựng bản nháp bệnh án theo nguồn thoại**: lắng nghe hội thoại, gỡ băng tại chỗ, dựng sẵn bản nháp SOAP kèm câu trích nguyên văn và gom riêng các mục rủi ro vào hàng đợi *"Cần xác nhận"*. Bác sĩ không cần gõ lại từ đầu, chỉ kiểm tra nhanh các điểm có cờ cảnh báo rồi bấm ký và copy từng khối sang HIS cũ (`HisSmartCopyPopover.tsx`).

### Câu 2: Tại sao không dùng luôn ChatGPT, Claude hay Gemini cho nhanh và rẻ?
* **Trả lời:** Có 3 lý do sống còn:
  1. **Pháp lý & Bảo mật (Nghị định 13/2023/NĐ-CP & Luật KBCB 2023):** Không được phép gửi tên tuổi, SĐT, CCCD, bệnh tật của bệnh nhân lên máy chủ đám mây. MediTrace chạy lõi **tại chỗ** (`PhoWhisper` + `Qwen3-4B` + `SQLite`); cổng AI bên ngoài (**AIBOX**) mặc định **TẮT ở cả 2 lớp** (quản trị + bác sĩ), và nếu bật cũng phải đi qua bộ lọc che định danh (`422` nếu còn sót).
  2. **Ảo giác AI:** Chatbot tổng quát dễ bịa con số hoặc trộn bệnh của người nhà thành của bệnh nhân. MediTrace dùng **7 cổng K1–K7** (`src/duong_ong/b4_kiem_can_cu.py`) đối chiếu ngược từng chữ với lời thoại gốc.
  3. **Kiểm chứng nhanh:** Chatbot trả một đoạn văn xuôi dài khó dò. MediTrace hỗ trợ **Click-to-Verify**: bấm vào dòng nào là thấy dây nối trỏ về đúng lượt thoại `[T_i]` và bấm **Nghe lại** đúng đoạn băng gốc.

### Câu 3: Kiến trúc tổng thể của MediTrace gồm những thành phần công nghệ nào?
* **Trả lời:** Hệ thống đi theo kiến trúc **Neuro-Symbolic 5 tầng** kết hợp Web Full-Stack nội bộ:
  * **Tầng 0 (`src/audio/` + `b0`):** `PhoWhisper` + tách người nói + trie gợi ý `65+` âm vị thuốc G2P (`contextual_trie_600.py`, chỉ gợi ý) + chuẩn hóa phương ngữ có khóa bảo vệ ngữ cảnh (`b0_chuan_hoa_phuong_ngu.py`).
  * **Tầng 1 (`b1_cau_truc_menh_de.py`):** **Qwen3-4B QLoRA 4-bit** là khâu **duy nhất** dùng LLM để bóc từng mệnh đề `PhatBieu`.
  * **Tầng 2–5 (`src/duong_ong/`, `src/canh_bao/`, `src/cong_cu_lam_sang/`):** 100% Python xác định (gom chủ thể, FSM đính chính, `K1–K7`, Chính sách C/D, 13 nhóm/56 mã cảnh báo, Dược thư 158 hoạt chất, DDI, tiền kiểm BHYT TT 26/2025).
  * **Web & Lưu trữ (`web/` + `src/he_thong/`):** Node/Express BFF + SQLite WAL + hàng đợi nền `202 Accepted` + sổ ký WORM SHA-256 + HMAC + React 19 UI.

### Câu 4: Tại sao lại chọn mô hình Qwen3-4B mà không chọn mô hình lớn hơn (8B, 70B)?
* **Trả lời:**
  1. **Phù hợp phần cứng phòng khám:** Máy trạm phòng khám phổ thông thường chỉ có GPU **6GB–8GB VRAM** (như RTX 3050/3060). Mô hình lớn đòi hỏi VRAM và chi phí đầu tư quá cao, trong khi **Qwen3-4B QLoRA 4-bit** chạy vừa trên GPU 8GB tại chỗ.
  2. **Giải bài toán tốc độ trung thực bằng hàng đợi nền:** Trên RTX 3060 ở PyTorch mặc định, một ca đầy đủ mất khoảng **~3,5 phút/ca** (nhóm không nói quá thành 30–45 giây). Thay vì bắt bác sĩ đứng chờ, hệ thống đẩy xử lý qua **hàng đợi nền `202 Accepted`** (`web/may-chu/hang-doi.ts`) để bác sĩ khám ca tiếp theo với **0 giây đứng chờ màn hình**; hướng tối ưu tiếp theo là dùng `vLLM / llama.cpp + XGrammar`.
  3. **Hiệu quả QLoRA:** Trên 30 ca phát triển độc lập (304 mệnh đề), adapter Qwen3-4B giảm tỷ lệ bỏ sót từ **43,1%** xuống **11,5%** (khoảng tin cậy 95%: 8,4%–15,6%) với **0/30 ca lỗi JSON**.

### Câu 5: Dự án sử dụng những bộ dữ liệu nào? Có dữ liệu bệnh nhân thật không?
* **Trả lời:**
  * **Tuyên bố minh bạch:** **Chưa từng đưa hồ sơ bệnh nhân thật vào công cụ AI nào.** Khi phát triển dùng bộ dữ liệu mô phỏng tự sinh (`657` khuôn ca bệnh, `5.000` hội thoại v2) kết hợp **7 bộ dữ liệu tiếng Việt công khai hợp lệ** trong `data/ngoai/`:
    * **5 bộ đo lường độc lập (`tools/do_da_nguon_doc_lap.py`):** `ViDia2Std` (phương ngữ 63 tỉnh), `ViHealthQA` (hỏi đáp sức khỏe), `ViMedAQA` (hỏi đáp y khoa), `ViMQ` (câu hỏi ý định y khoa có nhãn), `PhoNER_COVID19` (đo che định danh).
    * **2 bộ giọng nói & thực thể y tế:** `VNMed_Speech` (`2.887` đoạn audio 8kHz, giấy phép mở `CC BY 4.0`, trích từ bài giảng/tư vấn công khai) và `VietMed-NER` (`18` loại thực thể).
  * Hiện các bộ ngoài giữ tách biệt để đo khách quan; riêng `VNMed_Speech` mới dùng thử nghiệm LoRA `PhoWhisper-small` (`90687ad`, chưa thay vào bản chạy chính).

### Câu 6: Dự án kiểm thử tự động trên quy mô bao nhiêu?
* **Trả lời:** Tính đến sau đợt gia cố `28/11/2026` ([`docs/minh-bach/TRA_LOI_DE_CAI_TIEN_1.md`](file:///d:/Claude/meditrace-ma-nguon/docs/minh-bach/TRA_LOI_DE_CAI_TIEN_1.md)):
  * **Kiểm thử phần mềm:** **2.106 bài test Python passed** (28 skip theo môi trường phần cứng) và **214/214 bài kiểm thử Web/TypeScript passed**, đóng gói `npm run build` và `tsc --noEmit` sạch lỗi.
  * **Kiểm thử dữ liệu & an toàn:** `657` khuôn bệnh chia `515/72/70`, `5.000` hội thoại v2, `300` ca thử thách dev (Chính sách D), `240` ca giữ kín `thach_thuc_v2` và `10` ca bệnh hiếm ngoài khuôn.

---

# PHẦN 2: MỨC ĐỘ TRUNG BÌNH (CƠ CHẾ LÕI & NGHIỆP VỤ BỆNH VIỆN)

### Câu 7: Tại sao Bước 1 phải chia câu nói ra thành từng mệnh đề (`PhatBieu`) và chỉ dùng AI ở Bước 1?
* **Trả lời:**
  * **Tại sao phải tách mệnh đề `PhatBieu`:** Một câu nói tự nhiên của bệnh nhân Việt thường trộn nhiều người, nhiều mốc thời gian và lời tự sửa (vd: *"Hôm qua tôi tưởng đau dạ dày, sáng nay siêu âm ra sỏi mật; còn mẹ tôi dị ứng penicillin"*). Nếu gộp cả đoạn văn, không thể gán rạch ròi `chu_the_id`, `phu_dinh`, `tinh_huong` (thực tế vs giả định) cho từng ý.
  * **Tại sao chỉ dùng AI ở Bước 1 (`b1`) còn Bước 2–5 dùng luật:** AI giỏi hiểu ngôn ngữ tự do nhưng dễ bịa và kém nhất quán logic. Tách phần kiểm tra thành luật xác định giúp minh bạch 100%, sai ở bước nào sửa đúng mô-đun đó mà không phải train lại AI.

### Câu 8: Cơ chế 7 cổng khóa căn cứ `K1–K7` ở Bước 4 hoạt động cụ thể ra sao?
* **Trả lời:** Hàm [`khoa_mot()`](file:///d:/Claude/meditrace-ma-nguon/src/duong_ong/b4_kiem_can_cu.py#L441-L572) đối chiếu ngược từng mệnh đề với chính lời thoại gốc qua 7 chốt:
  * **K1 (Nguồn nguyên văn):** Dò chuỗi con `trich_dan` trong lượt thoại `[T_i]`. Không có $\rightarrow$ chặn ngay (`trich_khong_co`).
  * **K2 (Khớp nội dung):** So từ khóa lâm sàng cốt lõi sau chuẩn hóa phương ngữ (`noi_dung_khong_khop`, `phuong_ngu_can_hoi`).
  * **K3 (Khớp chủ thể):** Kiểm tra đại từ/từ chỉ người quanh câu trích để chặn lỗi gán lời người nhà tự xưng (*"bản thân tôi dị ứng..."*) cho bệnh nhân (`chu_the_nguoi_ke`).
  * **K4 (Mức khẳng định & giả định):** Chặn câu điều kiện (*"nếu mai sốt..."* $\rightarrow$ `dieu_kien`), câu đính chính ngầm (`dinh_chinh_ngam`), và câu chỉ nghi ngờ bị nâng thành chắc chắn (`vuot_muc_nghi`).
  * **K5 (Mốc thời gian):** Mốc thời gian gắn cho bệnh sử phải có căn cứ trong lượt dẫn.
  * **K6 (Liều & chi tiết thuốc):** Quy đổi chữ số Việt (*"nửa viên"* $\rightarrow$ `0.5 viên`, *"2,5"* $\rightarrow$ `2.5`) và khớp theo **ranh giới số** để `5 mg` không khớp nhầm `25 mg` hay `2.5 mg`.
  * **K7 (Bị thay thế / mâu thuẫn):** Chặn thông tin đã bị câu sau đính chính (`bị thay thế`, kéo tỷ lệ sót tin cũ trên bộ tự sửa từ **11,48% xuống 0,80%**).
  * Ngoài ra `khoa_ca()` còn chạy `doan_chua_ghi()` và `cap_hoi_dap_chua_ghi()` để quét ngược phát hiện ý thuốc/dị ứng hoặc câu đáp ngắn $\le 6$ chữ bị AI bỏ sót.

### Câu 9: Người Việt hay nuốt chủ ngữ, xưng hô gia đình (*"mẹ tui"*, *"cháu nó"*) và nói tiếng địa phương — hệ thống xử lý thế nào?
* **Trả lời:** Gồm 4 lớp phối hợp:
  1. **Tách `nguoi_noi` vs `chu_the_id` (`b2_gom_nguoi_thuc_the.py`):** Phân biệt người kể với người bị bệnh (*"Mẹ tui bị tiểu đường"* $\rightarrow$ tách sang tiền sử gia đình, không gán vào bệnh nhân).
  2. **Bù chủ ngữ tỉnh lược (`b2_bu_chu_ngu_tinh_luoc.py`):** Câu cụt (*"Ho cả đêm qua"*) được `BoGiaiQuyetProDrop` bù chủ thể dựa trên vai người nói và lượt trước đó.
  3. **Chuẩn hóa phương ngữ kèm khóa bảo vệ ngữ cảnh (`b0_chuan_hoa_phuong_ngu.py`):** Giữ song song bản gốc (để trích dẫn) và bản chuẩn hóa; **cấm đổi bừa** các từ đồng âm y khoa (*tê tay*, *tứ chi*, *đau răng*, *bả vai*, *bờ mi*, *vô kinh*, *cấy ghép*); *"nóng hâm hấp"* gắn mức `cần hỏi` chứ không tự đổi thành *"sốt"*. Trên `ViDia2Std/test.csv` (1.603 câu), đạt **27,8%** đúng chuẩn xác / **37,0%** tổng độ phủ, kéo WER giảm từ **30,1% xuống 22,0%**.
  4. **Gợi ý âm vị thuốc G2P (`contextual_trie_600.py`):** Hỗ trợ `65+` ánh xạ thuốc dân gian (*"a móc"*, *"ô mê"*) chỉ bật gợi ý khi nằm trong ngữ cảnh thuốc.

### Câu 10: Bắt bác sĩ duyệt lại từng dòng có làm mất thêm thời gian không?
* **Trả lời:**
  * **Nguyên tắc giao diện:** Không bắt bác sĩ đọc lại từ đầu đến cuối; màn hình chia rõ **Thân bản nháp** (ý đã qua K1–K7, hỗ trợ *Giữ nhanh*) và **Mục "Cần bác sĩ xác nhận"** (chỉ gom điểm nghi ngờ, dị ứng, thuốc nguy hiểm để xử lý bằng phím tắt `J / K / Enter / Space` và bấm *Nghe lại* đúng đoạn băng gốc).
  * **Trung thực khoa học:** Nhóm **chưa công bố con số *"tiết kiệm X phút/ca"*** vì chưa thực hiện thử nghiệm bấm giờ trực tiếp trên bác sĩ lâm sàng ngoài đời thực.

### Câu 11: Nếu phần mềm gợi ý sai dẫn đến sự cố y khoa thì ai chịu trách nhiệm? Sổ ký duyệt có chống sửa lén không?
* **Trả lời:**
  * **Pháp lý:** Bác sĩ khám chữa bệnh là người chịu trách nhiệm chuyên môn cuối cùng; MediTrace là **công cụ hỗ trợ soạn thảo bản nháp có căn cứ**, không tự kê đơn hay thay thế quyết định bác sĩ.
  * **Bảo vệ bác sĩ & chống sửa lén (`web/may-chu/worm.ts`):** Mọi dòng đều truy vết được về câu nói gốc; sổ ký duyệt WORM nối chuỗi băm **SHA-256 + HMAC-SHA256** (dùng khóa bí mật nằm ngoài thư mục dữ liệu) kèm tệp neo `.anchor.json` và bản chụp `ban_ky_duyet` giúp phát hiện mọi hành vi sửa/xóa lén dưới SQLite (đây là sổ kiểm toán kỹ thuật nội bộ, chưa thay chữ ký số CA theo Luật Giao dịch điện tử).

### Câu 12: Ngoài bóc tách bệnh án SOAP, dự án có tính năng gì phục vụ thực tế tại bệnh viện Việt Nam?
* **Trả lời:** Tích hợp trọn bộ công cụ lâm sàng (`src/cong_cu_lam_sang/` & `web/`):
  * **Dược lý lâm sàng (`158` hoạt chất):** Kiểm tra tương tác thuốc (**DDI**), trùng nhóm **ATC** (như 2 NSAID hoặc 2 Statin), dị ứng chéo, vượt liều trần và hiệu chỉnh liều suy thận/thai kỳ.
  * **Tiền kiểm BHYT & TT 26/2025 (`BhytPrecheckModal.tsx`):** Rà 13 quy tắc cận lâm sàng tránh xuất toán BHYT, kiểm tra cân nặng trẻ em khi kê đơn nhi khoa, xuất gói **XML1–XML5**.
  * **Liên thông & Sử dụng ngay:** **Chép HIS** theo từng khối (`HisSmartCopyPopover.tsx`) dùng ngay trên HIS cũ; **SBAR** bàn giao ca; **Cam đoan PTTT**; **Đi buồng nội trú**; xuất **HL7 FHIR R4 / LIS**; và **Tờ dặn dò kèm mã QR** cho bệnh nhân.

---

# PHẦN 3: MỨC ĐỘ KHÓ (CHUYÊN SÂU KỸ THUẬT, ĐO LƯỜNG & BẢO MẬT)

### Câu 13: Tại sao không viết prompt bảo ChatGPT (hoặc LLM nội bộ) *"chỉ trích nguyên văn, ghi kèm số lượt thoại, không được bịa"* cho gọn?
* **Trả lời:**
  * **Prompt chỉ là lời dặn xác suất, không phải ràng buộc thực thi:** LLM sinh từng token theo xác suất nên dù dặn kỹ vẫn có thể tự diễn giải lại câu cho mượt (*paraphrase*), gắn nhầm lượt thoại hoặc đổi `5 mg` thành `25 mg` mà chính nó không biết.
  * **AI không thể tự làm giám khảo cho chính mình:** MediTrace tách hẳn **khâu đọc hiểu (AI ở `b1`)** khỏi **khâu kiểm chứng (`K1–K7` + `doan_chua_ghi` ở `b4`)**. Mọi mệnh đề AI đưa ra đều bị code Python độc lập đối soát lại từng ký tự trên hội thoại gốc; sai ở đâu chặn ở đó.

### Câu 14: Có sự đánh đổi giữa "bỏ sót" và "báo nhầm" — MediTrace giải quyết thế nào?
* **Trả lời:** Áp dụng **Định tuyến bất đối xứng theo độ rủi ro** ([`b5_xep_cho_cong_rui_ro.py`](file:///d:/Claude/meditrace-ma-nguon/src/duong_ong/b5_xep_cho_cong_rui_ro.py)):
  * Thông tin nhẹ trượt kiểm tra $\rightarrow$ loại khỏi thân bản nháp sạch.
  * Thông tin nguy cấp (**dị ứng**, **thuốc khoảng điều trị hẹp `thuoc_nti`**, **lẫn chủ thể**, **thiếu/sai liều**) $\rightarrow$ **không bao giờ xóa ngầm**, giữ nguyên sang mục **`CẦN XÁC NHẬN`** kèm cờ đỏ/vàng và khóa ký duyệt cho tới khi bác sĩ xử lý.
  * **Kết quả đo được:**
    * Cấy lỗi đăng ký trước (`cay-loi.md`): độ nhạy 16 lỗi cơ bản đạt **`0,871`** trên 400 ca điều chỉnh và giữ nguyên **`0,871`** trên **240 ca giữ kín `thach_thuc_v2`** (`xoa_di_ung = 97,2%`, `doi_chu_the = 94,6%`).
    * Nâng cấp Chính sách C $\rightarrow$ **Chính sách D** trên 4 bộ thử thách phát triển (`300` ca, `2.789` phát biểu): lỗi nguy hiểm lọt vào thân giảm từ **45,9% (`101/220`) xuống `11,8%` (`26/220`)** — tức **chặn được `88,2%`** lỗi nguy hiểm bộ chấm gắn nhãn, với chặn thừa tăng từ `8,0%` lên **`10,0%`**. *(Số liệu đo trên tập phát triển đã dùng viết luật, được công bố rõ phạm vi để không gây hiểu nhầm).*

### Câu 15: Tại sao điểm ROUGE phổ biến lại vô dụng trong đánh giá bệnh án? Dự án dùng thước đo nào thay thế?
* **Trả lời:**
  * Trên thực nghiệm 400 ca, khi cố ý hoán đổi 2 chữ *"bệnh nhân"* và *"người nhà"* (lỗi lâm sàng nghiêm trọng), **ROUGE-1 vẫn đạt `1.0000`** vì ROUGE chỉ đếm trùng lặp từ vựng mà mù về chủ thể và phủ định.
  * Dự án thay bằng **Entity Slot Error Rate (SER)**, **Attribution F1**, tỷ lệ sót đính chính (K7 giảm từ **11,48% xuống 0,80%**), và **CHWER** (sai số có trọng số nguy hại lâm sàng).

### Câu 16: Dữ liệu tự sinh có bị "học vẹt" không? Làm sao chứng minh tính độc lập?
* **Trả lời:** Kiểm soát qua 4 lớp độc lập:
  1. **Mở rộng & giảm lặp:** Tăng từ 200 lên **657 khuôn ca bệnh (21 hệ cơ quan)**, ngữ cảnh hóa câu hỏi bác sĩ (`bien_the_cau.py`). Trên 5.000 ca v2, câu duy nhất tăng **+127%** (`45.835` câu), lặp mọi câu giảm `76,92%` $\rightarrow$ **`47,37%`** (câu $\ge 8$ từ: `42,19%`), MTLD `93,0` $\rightarrow$ **`145,4`**, `100%` trích dẫn (`52.634/52.634`) là chuỗi con nguyên văn.
  2. **Chia tách theo khuôn không rò rỉ:** **515 khuôn Train / 72 Dev / 70 Test** (giao tên khuôn `= 0`), Jaccard từ khóa triệu chứng Train–Test trung bình chỉ **`5,87%`** (`p95 = 11,72%`).
  3. **Ngoài khuôn:** Thử trên **10 kịch bản bệnh hiếm ngoài kho 657 khuôn** (`kiem_nghiem_ngoai_khuon.py`): `52/52` đúng chủ thể & trích dẫn, `10/10` bắt đính chính (kiểm các tầng luật trên mệnh đề chuẩn).
  4. **Đo trên 5 bộ dữ liệu công khai ngoài nguồn:** `ViDia2Std`, `ViHealthQA`, `ViMedAQA`, `ViMQ` (200 câu AI đạt `96,0%` JSON hợp lệ, `88,2%` phủ thực thể, phát hiện lỗi `QUESTION_AS_FACT` nên không lấy nhãn máy ViMQ vào train), và `PhoNER_COVID19`.

### Câu 17: Hệ thống xử lý lỗi dây chuyền (Cascading Errors) từ khâu nghe âm thanh đến xuất bệnh án như thế nào?
* **Trả lời:** Chặn theo tầng từ đầu vào tới đầu ra:
  * **Bước 0:** Mặc định `speaker_role = "unknown"`, **chặn cứng dựng bản nháp (`HTTP 409 asr_review_pending`)** nếu còn lượt chưa xác nhận vai nói; tô sáng vùng mờ ASR (`asrHighlight.ts`).
  * **Bước 1–3:** Ép JSON `PhatBieu`, tách `nguoi_noi` vs `chu_the_id`, máy trạng thái xử lý đính chính và mâu thuẫn.
  * **Bước 4–5:** Khóa `K1–K7` + lớp cảnh báo `13` nhóm / `56` mã lỗi cách ly rủi ro sang `Cần xác nhận` + rà Dược thư `158` hoạt chất / DDI / TT 26/2025.

### Câu 18: Làm sao chứng minh đội làm chủ công nghệ (không phụ thuộc AI viết code mù) và bảo vệ dữ liệu sức khỏe (Đề cải tiến 1, 28/11/2026)?
* **Trả lời:** Đã triển khai đồng bộ và kiểm chứng bằng test tự động:
  1. **Minh bạch quá trình dùng AI & tự sửa:** Ghi rõ **13 quyết định thiết kế** (`so-quyet-dinh-thiet-ke.md`), bảng **14 lần đội phát hiện/bác bỏ/sửa đầu ra AI** (`ai-ho-tro-va-doi-tu-sua.md`, như sửa `2fc4eba`, `e9a1866`, `b4b3633`), và hook `.githooks/commit-msg` chặn mọi commit thiếu trailer `Cong-cu-AI:`.
  2. **Không đưa dữ liệu nhận dạng vào dịch vụ / log trái phép:**
     * Mọi `fetch` mạng khai báo tập trung tại `web/may-chu/loi-ra-mang.ts` (có test quét chặn `fetch` lén); AIBOX mặc định TẮT ở 2 lớp; ô tìm PubMed lọc từ khóa có tên/SĐT (`locTuKhoaCoDanhTinh`).
     * Hai bộ che PII (TS & Python) kiểm trên `PhoNER_COVID19`: tăng từ **7,5% / 0,8%** (trước vá) lên **94,0% / 93,8%** trên đủ `3.000` câu test (và `1,2%` $\rightarrow$ **`91,5%`** trên 1.000 câu đầu), che nhầm `ViMedAQA` chỉ `0,7%–1,3%`.
     * Che log trước khi cắt ngắn (`che-log.ts`, `che_log.py`); tự xóa audio quá hạn `30/30/7` ngày (`storage.py`); xóa `localStorage` khi đăng xuất/`401`; gỡ Google Fonts khỏi `web/index.html`.
  3. **Khóa phê duyệt 2 tầng trước khi dùng hồ sơ:** Khóa **12 nút xuất trên giao diện** và **6 API máy chủ** qua bản chụp `ban_ky_duyet` (`409/422`) cho tới khi bác sĩ duyệt hết mục treo và bấm ký WORM; sửa 1 chữ sau ký tự động khóa lại.

---

# PHẦN 4: CÂU HỎI "BẮT BẺ CHÍ MẠNG" (STRESS-TEST THỰC CHIẾN)

### Câu 19: *"Bệnh nhân đọc sai tên thuốc hoặc ASR nghe nhầm ('a móc', 'ô mê'), phần mềm có tự điền thành 'Amoxicillin' vào đơn không?"*
* **🎯 Phản biện:** **Tuyệt đối KHÔNG** (*Zero Silent Normalization*). Sai một chữ giữa Amoxicillin đơn chất và Augmentin phối hợp có thể gây sốc phản vệ hoặc sai phác đồ. `contextual_trie_600.py` chỉ bật gợi ý khi đúng ngữ cảnh thuốc và đẩy thẳng sang mục **`CẦN XÁC NHẬN`**. Bác sĩ bấm vào thẻ cảnh báo để nghe lại đúng đoạn băng gốc (`Click-to-Verify`) rồi tự tay xác nhận hoặc sửa lại.

### Câu 20: *"Nếu phòng khám ồn, bệnh nhân nói lí nhí, ASR nghe sai be bét thì phần mềm có tạo bệnh án rác không?"*
* **🎯 Phản biện:** Không như chatbot hay bịa cho mượt câu chữ, khi ASR vỡ chữ hoặc mất căn cứ, bộ phát hiện bất thường ASR cùng cổng K1–K2 tại `b4_kiem_can_cu.py` sẽ chặn mệnh đề thiếu căn cứ và đẩy sang trạng thái chờ bác sĩ kiểm tra, thà để bác sĩ điền tay chứ không bịa thông số lâm sàng vào thân bệnh án sạch.

### Câu 21: *"Đang khám dở hoặc mất điện / tắt máy ngang thì dữ liệu ca khám có mất không?"*
* **🎯 Phản biện:** Backend BFF (`web/may-chu/csdl.ts`) lưu liên tục trên **SQLite WAL tại chỗ** kèm hàng đợi nền `hang-doi.ts` (không bỏ việc khi máy chủ khởi động lại). Khi mở lại, ca khám giữ nguyên trạng thái *Chờ duyệt* và toàn bộ tiến trình đã xử lý.

### Câu 22: *"Hệ thống còn những giới hạn nào chưa làm được? Nói thẳng để Ban Giám khảo đánh giá."*
* **🎯 Phản biện trung thực:** Nhóm công khai rõ 5 giới hạn hiện tại:
  1. **Chưa thử nghiệm thực tế trên bác sĩ & bệnh nhân thật** (chưa đo bấm giờ tiết kiệm thời gian hay tỷ lệ bác sĩ duyệt ẩu).
  2. **Bộ che PII trên `PhoNER_COVID19` test đạt `94,0%` / `93,8%`** (chưa chạm ngưỡng 95% vì còn tên 1 tiếng đứng trơ như *"Nhung", "Oanh"* — nhóm không vá đuổi theo tập test, đưa vào lộ trình NER ngữ cảnh).
  3. **Ngân sách cảnh báo & bỏ sót tầng trích:** Khi ép giới hạn số cảnh báo hiển thị trên ca sạch (`3,87` so với mục tiêu $\le 2$, độ nhạy hiển thị `0,80` so với `0,85`), vẫn cần tinh chỉnh thêm; adapter LoRA `PhoWhisper-small` trên `VNMed_Speech` (`WER ViMedCSS 0,3165` $\rightarrow$ `0,2610`) mới là thực nghiệm chưa thay vào bản chính.
  4. **Trình duyệt & thao tác hệ điều hành:** Không chặn được bôi đen `Ctrl+C` hay `Ctrl+P` (bản in chưa ký tự đóng dấu *"BẢN NHÁP — CHƯA KÝ DUYỆT"*); `localStorage` xóa khi đăng xuất nhưng chưa mã hóa nếu đóng tab ngang không đăng xuất.
  5. **Thời gian suy luận PyTorch mặc định (~3,5 phút/ca trên RTX 3060):** Đã giải quyết luồng khám bằng hàng đợi nền `202 Accepted` (0 giây đứng chờ), tiếp tục tối ưu sang `vLLM / llama.cpp`.

---

> **Thông điệp chốt ngắn gọn nhất:**  
> *"MediTrace Sentinel không trình diễn một chatbot viết bệnh án cho hay. Đây là kiến trúc đặt an toàn người bệnh lên trước: dùng AI đúng một chỗ để tách từng mệnh đề có căn cứ nguyên văn, khóa ảo giác bằng 7 cổng K1–K7, bảo vệ dữ liệu sức khỏe bằng khóa phê duyệt 2 tầng + WORM, và minh bạch cả kết quả đo lẫn giới hạn còn lại để thầy thuốc luôn nắm quyền quyết định cuối cùng."*
