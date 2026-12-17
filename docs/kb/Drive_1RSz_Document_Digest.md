# Digest tài liệu – Drive folder 1RSz11WmptKqVcoPPll4E0PDPfb_OHIcK

> Mục đích: lưu **trích xuất trung thực** nội dung text/bảng của từng file (qua Google Drive connector) để các session con không có quyền Drive vẫn dùng được.
> Quy tắc: chỉ chép lại số liệu/kết luận **như báo cáo ghi**; không thêm số, không suy diễn. Biểu đồ dạng ảnh **không đọc được** → ghi rõ "chỉ có caption". Ký hiệu đánh giá trong báo cáo HOYA: O = Better, Δ = Comparable, ◊ = Acceptable, X = Worse.
> Tài liệu gốc **không bị chỉnh sửa**. Ngày trích xuất: 2026-12-17.

---

## Nhóm 1 – FP Program / Refer Test Program

### D01 · W12 – Optimize RS-P condition improve Ex Dub off (Adjust Sub step) · Mar/2026 · pptx
- Item HPG1, RS-P (PP). Background: điều kiện Normal pad type → Ex DO variation cao, nhiều NG USL.
- Simulation (1 MC, slurry 1→12): No sub step vs All sub step 2 min → không sub step thì ExDO variation xấu hơn ở mọi slurry life; cuối slurry life xấu hơn đầu.
- Test: Ref sub step 2 min (slurry 1→12) vs Test sub step theo slurry life: 1 min (slu 1–5), 2 min (6–9), 4 min (10–12); tổng sub step 2.0833 min/B; ước tính capacity −~0.15 B. Qty 1 MC.
- Kết quả: RS-P Ex DO **variation Test cao hơn Ref** (xấu ở đầu slurry life – nơi giảm còn 1 min; tốt hơn ở cuối). DO comparable. FP ExDO: Test variation tốt hơn ở slurry 10→12; FP ROR comparable. P-rate/time/SR: caption "↓3%, ↓10%, ↓5%" (biểu đồ ảnh – không rõ gắn với đại lượng nào).
- Kết luận báo cáo: "By adjust Sub step time, Ex Dub off variation not improve" → Stop test, tiếp tục nghiên cứu yếu tố khác.

### D02 · W17 – PP up weight 650 kg (capacity 1.4M PJ) · pptx  *(đã đọc trước – tóm tắt)*
- H10-GD7S, 600→650 kg (slurry 1–12; 600 kg cho 13–16), 21.3→23.1 kPa, speed 19/11, Revo/Rota 4/−4.
- Prate +5%, P-time −0.8 min, capacity +1.7 B (42.2 B/MC/day). PP ExDO Std/Cpk xấu hơn nhưng "Acceptable"; FP ExDO NG USL & LSL tăng, Cpk xấu hơn; Scuff 1P cao hơn ở pad 10–30 h và slurry 10–16. Áp dụng 100%.

### D03 · W19 – RS-P Ex Dub off (Speed–Revo–Rota) · pptx  *(đã đọc trước)*
- HPG1. Revo/Rota: Ref 4/−4 (speed 19/11); Test1 4/4; Test2 4/−2; Test3 2/−4 (speed 17/13); mỗi điều kiện 1 pad life.
- Lần test 1: 4/4 cải thiện ExDO variation và FP ExDO. Bảng factor: weight thấp & speed thấp cải thiện ExDO variation nhưng "Prate lower than 20%".

### D04 · W20 – RS-P Revo/Rota (lặp lại) · pptx  *(đã đọc trước)*
- Test lại 4/4: **không cải thiện**, comparable → "not clear tendency". Mâu thuẫn với W19 → cần xem xét n và biến thiên giữa các lần.

### D05 · W49 – Optimize RS-P program edge (multi-step) · pptx  *(đã đọc trước)*
- HPG1, program P10: bước 4 0:20 600 kg 19/11; bước 5 main (code 50) 600 kg; bước 6 0:10 264 kg 17/11; bước 7 2:00 264 kg 17/11; bước 8 0:15 100 kg 8/5; Revo/Rota 4/−4.
- Sim 1: main step dài hơn → ExDO ski-jump hơn. Sim 2: sub step cải thiện ski-jump rõ; tăng thời gian sub step không có xu hướng rõ.
- Multi-step (main+sub lặp): Test1 multi + optimize weight; Test2 multi + optimize speed; 1 MC, 15 B → PP & FP ski-jump tốt hơn; Prate −4~9%; P-time +1.3–1.5 min.

### D06 · W49 – PP H10 Zero sky-jump (sub step) · 4-Dec-2024 · pptx  *(đã đọc trước)*
- Định nghĩa ExDO: "Highest point of H1 or H2 along the defined base line radius (consider by absolute value)"; (+) roll-off, (−) ski-jump; spec −15/40 nm (Microxam). PP→FP ExDO chênh ~25 nm → yêu cầu PP ≥ −25 nm.
- Bảng factor (HOYA tổng hợp): slurry type, slurry life (mạnh), nồng độ, volume, pad CFH3608 tốt hơn NP359, nap thickness, weight/speed tăng → Std xấu, sub step time tốt, Rev/Rot không rõ, hot dressing, Fuso tốt hơn Hamai, FCD tốt hơn SUS, OD profile trước PP.
- Cơ chế (giả thuyết của báo cáo): slurry life đầu → pad mềm, áp lực mép cao → ski-jump.
- Test: sub step 4 min chỉ slurry 1 (Ref) vs 4 min & 6 min cho slurry 1–5 (nồng độ slurry 14.3%) → ExDO cải thiện, không có FP NG LSL; Prate −5~7%; capacity −2 B / −1.3 B.

### D07 · W23 – PP H10 VA: evaluate up polishing weight 650 kg (+ VA capacity) · Apr–Jun 2025 · pptx
- Bối cảnh: capacity H10-GD7S PPVA thấp hơn PPVB ~10% (~3.2 batch). PPVB: 650 kg (33% MC) 42.6 B; 600 kg (67%) 41.0 B; PPVA 600 kg 37.8 B.
- Phân rã: P-rate VA thấp hơn VB ~8% (cùng 600 kg), P-time +1.3 min; tổng PP time/batch 19.29 (VB) vs 20.51 (VA) → ảnh hưởng 1.8 B; Stop MC 18.35 vs 70.45 min/MC/day → ảnh hưởng 1.6 B.
- Action 1 (cooling In→Out + full contact 24 °C cho VA): Prate +8~9%, P-time −1.1~1.2 min, capacity +1.8 B (lần 1) / +2.7 B (5 MC, W22); Parallel +7~8%, thickness diff in disk +8~17% ("acceptable"); Edge DO/ExDO Δ.
- Action 3 (W23, 1 MC, 1 pad life): 600→650 kg (21.3→23.1 kPa), speed 19/11, Revo/Rota 4/−4 → Prate +5%, P-time −0.6 min, capacity ~+1 B. **ExDO sau PP: Std xấu hơn, roll-off cao ở cuối slurry life (cùng xu hướng VB)**; DO std xấu hơn; DO/ExDO sau FP std xấu hơn → "Acceptable".
- Next action báo cáo: tăng volume; tiếp tục optimize 650 kg để xác nhận OD edge.

### D08 · W10 – Optimize speed condition to improve OD rough defect @FP – 5MC · 26-Feb-2025 · pptx
- Vấn đề: OD rough (HMS/SectorMax OD) ~6.8% out of control; tương ứng "OD cluster" khách hàng phản hồi; chủ yếu Top side.
- Bảng factor: pad life (tăng từ 60 h), slurry life (tăng từ slurry 10 khi pad >60 h), Fuso tốt hơn Hamai, Line 2&3 xấu hơn; carrier/dresser/môi trường: no tendency.
- So sánh điều kiện FP H10 V1 vs V2 (bảng đầy đủ): V1 speed Up/Low 11/15, Rev/Rot 2/−3, 650 kg, slurry flow 1.6±0.2 L/min, pad hole Ø6×24, cooling IN-OUT, FPSR sorting 0.9 µm; V2 speed 8/15, slurry 2±0.2 L/min, pad hole Ø6×40, cooling OUT-IN, FPSR sorting 0.8 µm / skip 1.1 µm; joban full contact 22 vs 24 °C; dressing normal pad 100 kg (V1) vs 60/80/100 kg (V2).
- Test: Ref 15/11 6.5 min; Test1 15/8 7 min; Test2 10/6 7.5 min; 2 MC. Kết quả: SR Δ, **Prate X (~−8.15%)**, HMS OD / SectorMax OD **O** (cải thiện 13.7/11.5/3.7% HMS; 17.4/21.7/17.8% SectorMax theo MC232/233/249); các tham số khác Δ (DO/ExDO Δ).
- Bảng hướng cải thiện: speed (cải thiện); weight 650→330 kg (no tendency); up SR, polishing 2 steps (stop–polish) (no tendency); dressing blocky+irregular (no tendency).
- Cơ chế (giả thuyết báo cáo): rung ∝ m·ω²·r, cao nhất ở disk OUT; nap pad không đều ở OD khi pad life >50 h.

### D09 · W15 – Optimize speed condition 2 step · Apr-2025 · pptx
- Action đã áp dụng mass: 15/8 (6.5 min) cho pad life >40 h (15/11 6 min cho 0–40 h) → NG ~5.4% → 0%, capacity −1 B/MC/day (vs −3 B nếu áp toàn pad life). SectorMax OD giảm ~27%.
- Ý tưởng: program 2 step (high→low speed). Simulation 1 MC, pad life >70 h, 2 batch/điều kiện: Step1 15/11 2 min + Step2 15/8 4 min; hoặc 15/11 4 min + 15/8 2 min. Không thấy OD rough ở mọi test; SR của 25–30% P-time low speed comparable Ref; 75% low speed SR thấp hơn ~7%. SectorMax OD có xu hướng tăng khi giảm thời gian low speed.
- Kết quả (Test 4+2 min): Prate Δ so với Ref (tốt hơn "new condition" 8.77%), SectorMax OD O (25.39/22.08/24.14/20.06%), DO/ExDO Δ.
- Kế hoạch: 1 pad life → 5 MC → 1 line → apply 30% → 4M.

### D10 · W51 – Optimize polishing speed 2 step condition · Jun-2025 · pptx
- Mass test 2 step (P-time 6.5 min) vs Ref 1 step (7 min): SR +4.52%, Prate +13.91% (pad life >40 h), capacity +1.9 B/MC/day; **HMS OD +10.26%, SectorMax OD +11.06% (cao hơn Ref – "acceptable")**; DO/ExDO, ROR Δ; pad life comparable.
- Kết luận: là back-up action khi cần capacity.

### D11 · W25 – Optimize speed condition at FPVB · Jun-2025 · pptx
- Vấn đề: OSA defect (scratch/rubbing) cao; tỷ lệ disk dính joban trên sau polishing (pad life >40 h) 6% → 24%.
- Cơ chế (giả thuyết báo cáo): giảm tốc đột ngột → ma sát cục bộ → scratch/rubbing; màng slurry mỏng → sức căng bề mặt → disk dính joban trên.
- Program FP hiện tại (bảng đầy đủ): bước 1 0:10 100 kg 0/0 Revo/Rota 2/−3; bước 2 0:10 100 kg 15/8; bước 3 0:10 650 kg 15/8; bước 4 code 50 650 kg 15/8; bước 5 code 32 2:00 650 kg 15/8; **bước 6 0:10 170 kg Low 4 / Up 8** (giảm đột ngột 15→4); bước 7 0:10 100 kg 4/5; ... Test: bước 6 → 8/10.
- Kết quả: disk dính joban 24% → 14%; OSA defect: giảm ~80% (Line 1), ~75% (Line 2), ~55% (Line 4); Prate/SR Δ; **DO/ExDO Δ**; AOI yield/SS0 Δ (Line 1/2/4 tổng kiểm 117k–371k pcs).

### D12 · W25 – 4M: Optimize speed condition at FPVB · Jun-2025 · pptx
- GD7S tham chiếu điều kiện HPG1 (OSA tốt hơn). Bảng so sánh: Hamai, full contact 22 °C, polishing temp 26 °C, 650 kg, slurry 1.6 L/min, cooling IN→OUT; P-time GD7S ~6.5 min vs HPG1 ~7.02 min; khác ở speed bước cuối.
- Program 4M (bảng đầy đủ): bước 7 code 09 0:10 170 kg 15/8; bước 8 code 11 0:04 100 kg (Current 8/10 → New 4/8). *(Lưu ý: bảng "Current/Optimize" trong text không ghi rõ cột nào là Ref – cần xác nhận với người dùng.)*
- Kết quả & số OSA/AOI: giống D11 (cùng biểu đồ).

---

## Nhóm 2 – Additive Slurry FP

### D13 · W51 FP – Study the effect of ultrasonic in slurry · 18-Dec-2024 · pptx
- Vấn đề: AOI map risky (whole/half surface; micro pit sâu ~6.3 nm, rộng ~0.57 µm; tiny scratch) tăng theo slurry life & pad life.
- Giả thuyết báo cáo: hard particle từ aggregation/sedimentation; particle size tăng theo slurry life và thời gian lưu. Slide phụ: Si(OH)4 từ phôi đánh bóng kết hợp trong môi trường acid → hạt lớn kẹt lỗ pad.
- Test 1 MC: ultrasonic cavitation 3 / 6 / 9 mV (bảng nhiệt độ ghi 3V/6V/9V – **đơn vị không nhất quán trong báo cáo**). Nhiệt độ slurry 25/25/27/31 °C; 9 → slurry dry.
- Kết quả: pH/viscosity/conductivity Δ; particle size nhỏ hơn, phân tán tốt hơn (Test 2,3); Prate +8.75% / +10.95%, SR +5.7% / +9.09% (Test 2/3); SS0 O (Test 2); AOI map risky O (Test 2), X (Test 3); khác Δ.
- Đề xuất báo cáo: Test 2 (6) chạy big test.

### D14 · Patent NaNO3 & Na2SO4 · pdf · US 8,349,042 B2 (Asahi Glass, Miyatani, 8-Jan-2013)
- **Text OCR bị xáo trộn nặng**; dưới đây chỉ là các điểm đọc được tương đối chắc – cần đối chiếu bản gốc (Google Patents: US8349042B2).
- Claim 1 (đọc được): polishing slurry gồm colloidal silica cỡ hạt trung bình ≥ 40 nm, nước, và "potential adjusting component"; **pH ≥ 8 (kiềm)**; potential bề mặt kính khi tiếp xúc slurry ≤ −90 mV (đọc được từ claims). Thành phần điều chỉnh potential gồm muối (NaNO3, Na2SO4…) và/hoặc acid + polyether polyamine (tỷ lệ mol 0.6–1.4).
- Ví dụ (đọc được, cần xác minh): NaNO3 0.1 mol/L → rate 0.102 µm/min; Na2SO4 → 0.088 µm/min; không muối (Comp. 1) → 0.072 µm/min.
- **Khác biệt điều kiện quan trọng:** patent ở **pH kiềm ≥ 8**, còn slurry FP HOYA chạy acid pH 2–4 (theo docs/01) → **không được chuyển kết quả sang HOYA khi chưa test**.

> **Đính chính D14 (2026-12-17, Session 02 đã đối chiếu bản gốc Google Patents; `docs/S02_Round1_Additive.md` §3 @ d351d55):**
> - Tên: "Polishing liquid and polishing method". Asahi Glass, inventor K. Miyatani, priority JP 2008-10-01, cấp 2013-01-08.
> - **NaNO3/Na2SO4 không nằm trong claim được cấp.**
>   - 8 claim bảo hộ polyether polyamine / polyalkylene polyamine + acid (HCl / H2SO4 / HNO3 / HNO2 / amidosulfuric), tỷ lệ mol acid/polymer 0.6–1.4, pH ≥ 8.
>   - Muối chỉ xuất hiện trong mô tả và ví dụ (0.01–0.4 mol/L).
> - Claim 6: ζ của glass là "−90 mV or more". Digest OCR ghi "≤ −90 mV" là **sai**.
> - Ví dụ: pH 9.1–9.9; glass silicate Na/K/Mg **không có Ba**; pad FAM12B; 12 kPa; n = 1 mỗi điều kiện.
>   - Rate: NaNO3 0.1 M 0.102 µm/min; Na2SO4 0.1 M 0.088; không muối 0.072 (ST-XL 50 nm 12%).
>   - Với hạt 30 nm, NaNO3 làm rate **giảm**.
> - Phần Summary mô tả vấn đề: silica acid + glass chứa kiềm thổ → elution → coagulation/gel. Patent không có data cho phần này.

### D15 · W3 – replacing SO4 by NO3 · **.ppt – KHÔNG TRUY CẬP ĐƯỢC** (unsupported mime type)
### D16 · W42 – FP NaNO3 slurry 5MC · **.ppt – KHÔNG TRUY CẬP ĐƯỢC**
### D17 · 181001 – 2nd test new slurry recipe FP · **.ppt – KHÔNG TRUY CẬP ĐƯỢC**
> Cần người dùng convert sang .pptx hoặc Google Slides (hoặc upload trực tiếp vào chat). **Chưa đọc – không được suy diễn nội dung từ tên file.**

---

## Nhóm 3 – Common (gửi cả 2 session)

### D18 · W40 FP – New circulation slurry concept (update 2MC) · Sep-2024 · pptx
- Vấn đề: OSA defect & AOI map risky tăng theo slurry life (bảng % AOI map risky whole/half surface theo slurry 1–30 × pad life 0–100 h, ví dụ whole surface nhóm pad 80–100 h: 0.69% (slu 1) → 11.57% (slu 30)).
- Giả thuyết: sau mỗi batch pump tắt, slurry không lọc → lắng/kết tụ (lab: particle size & phân bố tăng sau 0/10/20 min không tuần hoàn; pH/visc/cond Δ).
- Test 1 MC: Ref (không tuần hoàn liên tục) / Test 1 tuần hoàn qua filter 1 µm / Test 2 qua filter 0.1 µm.
- Kết quả: particle size nhỏ & ổn định hơn (cả 2); Test 2: Prate +8.6%, SR +8.7%, AOI map risky O, OSA O; Test 1: Prate +2.2%, SR +1.1%, OSA O; DO/ExDO Δ. Update 2 MC (Test 2): Prate +5.1%, SR +5.8%, AOI map risky O, OSA O, nanowaviness O.
- Slide phụ: pad life comparison Ref N=3680 vs Test N=126 (chỉ có caption); cost estimate (ảnh).

### D19 · New technology to up FP polishing rate · pptx · **ĐỌC ĐƯỢC FILE NHƯNG KHÔNG CÓ TEXT**
- Connector trả về nội dung rỗng (có thể slide toàn ảnh). **Chưa nắm được nội dung** – cần người dùng xác nhận/gửi lại bản có text hoặc ảnh slide.
