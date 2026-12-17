# Research Knowledge Base – FP Program & Additive Slurry FP (HOGV)

> Quản lý bởi: **HOYA FP R&D – Tổng (Master)**. Cập nhật: 2026-12-17 (Round 0 – tiếp nhận tài liệu).
> Nguyên tắc: ưu tiên dữ liệu HOYA; không tạo số liệu; giữ đơn vị/điều kiện/nguồn; tách rõ **Fact (dữ liệu HOYA)** / **Hypothesis** / **New idea** / **External ref**. Không biến giả thuyết thành kết luận. Tài liệu gốc giữ nguyên.

## 1. Cấu trúc session

| Session | Vai trò | Branch | Phạm vi |
|---|---|---|---|
| **Tổng (Master)** | Research Project Manager: phân loại tài liệu, giao task, tổng hợp, duy trì KB này | `claude/optimistic-franklin-31hzij` | Toàn bộ |
| **Session 01 – FP Program Research** | Program FP/PP (weight, speed, Revo/Rota, sub step, multi-step) → Edge (DO/ExDO/ROR), FPSR, OD rough, OSA/scratch do program, capacity | `claude/session2-fp-program` *(tên branch lịch sử bị đảo)* | Nhóm 1 + Common |
| **Session 02 – Additive Slurry FP Research** | Chemistry slurry SiO2 FP (pH 2–4): additive, muối (SO4/NO3), dispersion, slurry life, filtration/ultrasonic | `claude/session1-additive` *(tên branch lịch sử bị đảo)* | Nhóm 2 + Common |

Quy tắc độc lập & trao đổi chéo:
1. Mỗi session con chỉ kết luận trong phạm vi của mình; khi phát hiện vấn đề thuộc phạm vi kia → ghi vào mục "Cross-topic request" trong báo cáo round, **Master** chuyển tiếp.
2. Không session nào sửa file của session khác hay tài liệu gốc (`docs/input/`, `docs/kb/Drive_*`).
3. Mỗi số liệu dẫn ra phải kèm mã tài liệu (D01…D19 hoặc file cụ thể) + slide/bảng.

## 2. Quy trình tiếp nhận tài liệu (Intake SOP)

1. **Nhận** (Drive link / upload) → ghi vào Inventory (mục 3) với mã Dxx, ngày, định dạng.
2. **Kiểm tra truy cập**: đọc được / đọc được nhưng không có text / không đọc được (.ppt, ảnh scan…) → báo người dùng **tên file cụ thể**, không giả định đã đọc.
3. **Trích xuất trung thực** vào `docs/kb/` (text, bảng, caption biểu đồ; ghi rõ phần chỉ là ảnh).
4. **Phân loại**: FP Program / Additive / Common. Tiêu chí: biến độc lập là thông số máy/program → FP Program; biến độc lập là thành phần/xử lý slurry → Additive; tài liệu ảnh hưởng cả hai (slurry life, circulation, chất lượng chung) → Common.
5. **Kiểm tra tương đương điều kiện**: item (H10-GD7S / HPG1), process (PP/RS-P vs FP/RS-F), factory (V1/V2, VA/VB), MC type (Hamai/Fuso), cỡ mẫu (MC, batch, pad life), thời điểm.
6. **Giao task** cho session con (send_message), kèm câu hỏi cụ thể.
7. **Tổng hợp round** (mục 5) → cập nhật bảng tracking (mục 4).

## 3. Document Inventory – Drive folder `1RSz11WmptKqVcoPPll4E0PDPfb_OHIcK` (19 file, không có thư mục con)

| Mã | File | Định dạng | Nội dung chính | Phân loại | Trạng thái |
|---|---|---|---|---|---|
| D01 | W12 – Optimize RS-P condition improve Ex Dub off (Adjust Sub step) | pptx | Sub step theo slurry life (HPG1 RS-P) – không cải thiện ExDO variation | FP Program | ✅ Đã đọc |
| D02 | W17 – PP up weight 650 kg (capacity 1.4M PJ) | pptx | 600→650 kg H10-GD7S, capacity vs ExDO | FP Program | ✅ |
| D03 | W19 – RS-P Ex Dub off (Speed–Revo–Rota) | pptx | Revo/Rota 4/4, 4/−2, 2/−4 | FP Program | ✅ |
| D04 | W20 – RS-P Revo/Rota | pptx | Lặp lại 4/4 – không rõ xu hướng | FP Program | ✅ |
| D05 | W49 – Optimize RS-P program edge (multi-step) | pptx | Main/sub step, multi-step HPG1 | FP Program | ✅ |
| D06 | W49 – PP H10 Zero sky-jump (sub step) | pptx | Định nghĩa ExDO, factor table, sub step slurry 1–5 | FP Program | ✅ |
| D07 | W23 – PP H10 VA up weight 650 kg | pptx | Capacity VA vs VB; cooling In→Out; 650 kg | FP Program | ✅ |
| D08 | W10 – Optimize speed to improve OD rough @FP – 5MC | pptx | Speed 15/8, 10/6; bảng điều kiện V1 vs V2 | FP Program | ✅ |
| D09 | W15 – Optimize speed condition 2 step | pptx | Program 2 step speed (simulation + test) | FP Program | ✅ |
| D10 | W51 – Optimize polishing speed 2 step condition | pptx | 2 step mass test: +1.9 B, SectorMax OD +11% | FP Program | ✅ |
| D11 | W25 – Optimize speed condition at FPVB | pptx | Giảm tốc đột ngột ở bước cuối → OSA/disk dính | FP Program | ✅ |
| D12 | W25 – 4M Optimize speed condition at FPVB | pptx | Bản 4M (tham chiếu HPG1) | FP Program | ✅ |
| D13 | W51 FP – Study effect of ultrasonic in slurry | pptx | Ultrasonic 3/6/9 – dispersion, Prate, AOI | Additive (slurry treatment) | ✅ |
| D14 | Patent NaNO3 & Na2SO4 (US 8,349,042 B2) | pdf | Asahi Glass – colloidal silica **pH ≥ 8** + muối điều chỉnh potential | Additive (external ref) | ✅ Đã xác minh bản gốc (Session 02, d351d55) – xem đính chính trong digest |
| D15 | W3 – replacing SO4 by NO3 | **ppt** | (chưa biết) | Additive (theo tên file – chưa xác nhận) | ❌ Không truy cập được |
| D16 | W42 – FP NaNO3 slurry 5MC | **ppt** | (chưa biết) | Additive (theo tên file – chưa xác nhận) | ❌ Không truy cập được |
| D17 | 181001 – 2nd test new slurry recipe FP | **ppt** | (chưa biết) | Additive (theo tên file – chưa xác nhận) | ❌ Không truy cập được |
| D18 | W40 FP – New circulation slurry concept (update 2MC) | pptx | Tuần hoàn liên tục qua filter 1 / 0.1 µm | **Common** | ✅ |
| D19 | New technology to up FP polishing rate | pptx | (connector trả về rỗng – có thể toàn ảnh) | Common (tạm) | ⚠️ Không có text |

| D20 | 20250701 HPG1 condition (15,11) – folder `1dBOiceLMrabQqmQv4tiBtmd6dBrjOlkI` | xlsx | **Điều kiện HPG1 chuẩn (Ref)** RS-F V1 Hamai: 650/170 kg, 2/−3, P7/P8, slurry recipe, filter, dressing | **Common** (Ref cho cả 2 session) | ✅ Đã đọc – có mâu thuẫn P7/P8 cần xác nhận |
| D21 | 20250605 HPG1 condition – cùng folder | xlsx | Repolish P3, bảng P-time theo pad life/loại | Common | ✅ Đã đọc |

Chi tiết trích xuất: [`docs/kb/Drive_1RSz_Document_Digest.md`](kb/Drive_1RSz_Document_Digest.md).
Tài liệu trước đó (vẫn hiệu lực): `docs/01_RS-F_Data_Review.md`, `docs/02_RS-F_ExDO_FPSR_Report_Review.md`, `docs/S1_Additive_SiO2_FP_Slurry.md`, `docs/input/RS-F_New_Polishing_program_v20.pptx`.

### Lưu ý tương đương điều kiện (để các session kiểm tra – chưa phải kết luận)
- D01–D07 là **PP/RS-P**, không phải FP; chỉ dùng làm tham chiếu cơ chế cho FP.
- Item khác nhau: HPG1 (D01, D03–D05, D12 tham chiếu) vs H10-GD7S (D02, D06–D11).
- Factory/line khác nhau: V1 vs V2 (D08), VA vs VB (D07, D11).
- Cỡ mẫu nhỏ: nhiều test 1 MC / 1 pad life / 2 batch (D01, D03, D04, D05, D07, D09, D13, D18).
- Đơn vị ultrasonic trong D13 không nhất quán (mV vs V).
- D14 là patent ngoài ở **pH kiềm** – khác pH 2–4 của HOYA FP.

## 4. Research Tracking Table

| Category | FP Program (Session 01) | Additive Slurry FP (Session 02) |
|---|---|---|
| Documents reviewed | Round 1 xong (`docs/S01_Round1_FP_Program.md` @ claude/session2-fp-program fa8078d, baseline Ref D20 + §8 Response to Session 02) | Round 1 xong (`docs/S02_Round1_Additive.md` @ claude/session1-additive 5411ba2): D13, D14 (chỉ OCR – bản gốc bị network chặn), D18, D20; D15–D17 chưa truy cập |
| Key findings | W19 vs W20 không lặp lại được (1 pad life/lần) → hiệu ứng Revo/Rota chưa xác định; 4/4 nguồn PP ủng hộ có sub step, thời lượng không nhất quán; D12 trùng kết quả D11 → không phải bằng chứng độc lập | (HOYA data, n nhỏ 1–2 MC, không thống kê) Ultrasonic mức 6 & circulation 0.1 µm: Prate +5–11%, AOI/OSA tốt hơn; hiệu ứng circulation giảm 8.6%→5.1% khi lên 2 MC |
| Technical issues | Mâu thuẫn W19 vs W20 (Revo/Rota 4/4); Ref HPG1 = D20; speed: pad life < 40 h 15/11, > 40 h 15/8 (người dùng xác nhận) | 3 file .ppt về NO3/recipe chưa đọc được; patent ở pH kiềm |
| Research gaps | *Chờ round 1* | D13 confounding nhiệt độ/bay hơi; đơn vị ultrasonic chưa rõ; chưa phân biệt silica aggregate vs BaSO4 (giả thuyết); patent pH ≥ 8 vs HOYA pH 2 |
| New research ideas | P1 offline: mediation qua SR, SectorMax OD theo pad life, side A/B removal; P2 tách A×B 2×2; P3 Revo/Rota, multi-step (đề xuất – chưa duyệt) | R1 phân tích filter cake/ICP/PSD theo slurry life; R2 ultrasonic có kiểm soát nhiệt độ; R3 SO4→NO3 (gate R1 + D15–17); R4 Si(OH)4 theo pH; R5 circulation × additive |
| Proposed experiments | Phase A offline: P1-1 (trên dữ liệu HPG1), P1-3; Phase C: P2-1 (HPG1, sau safe check) | Phase A: R1 lấy mẫu HPG1; Phase B: R2 lab, R3 lab (gate) |
| Priority | (Master đề xuất cho HPG1) P1-1 P1, P1-3 P1, P1-2 P2, P2-1 P2 | (Master đề xuất cho HPG1) R1 P1, R2 P1 (lab), R3 P2, R4 P3, R5 P3 |
| Research status | 🟢 Round 2 đã push (P1 W50 xong (`docs/S01_P1_Results_W50.md` @ 64b7847: 650→600 kg ExDO ns; slurry #20–30 +1.5 min ExDO giảm, ngược mô hình FPSR [Hypothesis]); Round 2 `docs/S01_Round2_HPG1.md` @ 62fb71b: §6 code 50 theo 3 tier pad life, PR_rel thực đo, t50 dùng P.rate; trước đó 2924602 "chỉ M code 50", thay 8cc627a) | 🟢 Round 2 xong (`docs/S02_Round2_HPG1.md` @ c0f7a43): protocol R1 (lọc offline theo life, tiêu chí BaSO4 ≥ 3/4), R2 lab (A0–A3 tách nhiệt vs dispersion), PR_rel theo bin từ P-time D20 [suy diễn] |

## 5. Mẫu tổng hợp cuối mỗi round
1. Executive Summary · 2. Key Technical Findings (Fact có nguồn) · 3. Research Ideas & Opportunities (gắn nhãn Data-backed / Hypothesis / New idea) · 4. Proposed Experimental Plan · 5. Cross-topic Opportunities · 6. Next Actions per session.

Mỗi research idea phải có: Title, Background, Mechanism, Hypothesis, Experimental design, Independent/Dependent variables, Expected results, Benefits, Risks, Priority.

## 6. Open items (cần người dùng)
1. Convert sang .pptx/Google Slides: **D15 W3 (SO4→NO3), D16 W42 (NaNO3 5MC), D17 181001 (new slurry recipe)**.
2. D19 "New technology to up FP polishing rate": gửi bản có text hoặc ảnh slide.
3. ~~Program Ref chuẩn?~~ → Người dùng chỉ định Ref HPG1 = D20/D21 (`docs/kb/HPG1_Ref_Condition.md`). Speed đã xác nhận: pad life < 40 h → 15/11, > 40 h → 15/8. Còn chờ: PC2508C-X3 vs PC2506C, pH 2 vs 2–4.
4. D12: xác nhận bảng nào là Current / New ở bước 8 (8/10 vs 4/8).
5. (Session 02, addendum §8 @ 385f0ba) Kết quả bảng Test 2 trong D20 ("GD7S + PC2508C-X3", 4 MC) và TDS của PC2508C-X3 / PC2506C. *Người dùng xác nhận (qua Session 02): HPG1 hiện dùng PC2508C-X3; quan hệ với PC2506C chưa rõ.*
6. "Circulator stop 10 s" + outlet 0.1 µm trong Ref D20: circulation D18 đã được áp dụng vào Ref chưa (nếu rồi, hiệu ứng D18 đã nằm trong baseline)?
7. Nhiệt độ inlet joban/slurry tank 17.0 °C ghi "VB": có áp dụng cho V1 không?

## 7. Thỏa thuận liên session (Round 1)
Nguồn: `docs/S02_Round1_Additive.md` §9 @ claude/session1-additive 3444d2c. Đây là đề xuất, Master ghi nhận; chưa phải kết luận.
- **Giao diện D18:**
  - Session 02 phụ trách cơ chế slurry: pha bị filter giữ lại, PSD, tương tác PC2508C-X3 với filter 0.04 µm.
  - Session 01 phụ trách hệ quả lên edge/FPSR, và bù time/weight để giữ FPSR.
  - Dòng dữ liệu: S02 cung cấp PR theo slurry life → S01 tính FPSR.
- **Covariate aging (đề xuất):**
  - Tier 0 (có sẵn): slurry #, removal tích lũy, pH trước refill, thời gian từ khi pha hoặc dừng tuần hoàn.
  - Tier 1: conductivity / LPC / turbidity / solid %.
  - Tier 2: ICP / SO4 / silica hòa tan / SEM-EDX.
  - Không dùng PR làm covariate cho chính PR.
  - Mô hình đề xuất: Y ~ Treatment + aging + pad_stratum (< 40 h / > 40 h) + Treatment×aging + (1|MC).
- **Mapping defect ↔ nguồn (mức bằng chứng):**

  | Defect | Nguồn nghi ngờ | Dữ liệu | Mức bằng chứng |
  |---|---|---|---|
  | OSA rubbing / dính joban | program | D11/D12 | nhiều line |
  | OSA scratch theo slurry life | slurry | D18 | 1–2 MC |
  | AOI map risky, NW/MW | slurry | D13/D18 | n nhỏ |
  | OD rough / SectorMax OD | program / pad | D08–D10 | slurry chỉ là association |

  Định nghĩa Z-channel: chờ Session 01.
- **HPG1 vs GD7S:**
  - Khác nhau về thành phần kính (GD7S chưa có dữ liệu thành phần), additive nền PC2508C-X3 (GD7S có hay không: chưa xác nhận), P-time và độ nhạy ExDO.
  - Kết quả lab chỉ dùng chung khi Ref giống nhau. Kết quả trên máy không chuyển giữa các item.
8. ~~Item mục tiêu?~~ → **HPG1** (người dùng chốt 2026-12-17). Tổng hợp Round 1: `docs/R1_Round1_Master_Synthesis.md`.
9. (Session 02 Round 2) ~~"Time mài gốc" gồm step nào?~~ → ~~Toàn bộ program~~ → **CHỈ M code 50** (người dùng đính chính 2026-12-17; Session 01 commit 2924602). Mốc 3.5/4.5/5.5 min ở `docs/02` §3.4 = **thời gian code 50** (người dùng xác nhận 2026-12-17). Còn mở: T_ref cho lab ultrasonic (17 °C tank "VB" hay 23.5 °C)? TDS PC2508C-X3 (có chứa sulfonate không → ảnh hưởng tiêu chí S trong EDX)? 10 thông số thiết bị ultrasonic D13 (W, kHz, kiểu, vị trí, chế độ, vật liệu, item…).
10. ~~"H10-GG597B" có phải GO597B (HPG1)?~~ → **Không** (người dùng 2026-12-17). Background HLAO của deck v20 **không** phải dữ liệu HPG1.
11. (Session 01 Round 2) Cần export **Sum HPG1.xlsm** (32 MB) sang CSV, có SR theo batch, để làm P1-1. Cần quy ước side A/B ↔ upper/lower khi đo Microxam để làm P1-3.

> **Cảnh báo dữ liệu (Session 01, Round 2):** sheet ExDO_V1 trong `Tendency ExDO.xlsx` ghi **2 dòng/disk (side A/B)**, còn V2 ghi 1 dòng/disk. Do đó N của V1 là số side-value, không phải số disk → các so sánh V1/V2 trong `docs/02_RS-F_ExDO_FPSR_Report_Review.md` §3.1 cần kiểm tra lại. Header "ExDO (um)" thực tế là nm.

## 8. Interface PR ↔ P-time (Round 2, HPG1; hai session thống nhất số học – tất cả là [Hypothesis])
- **Thời gian các step cố định trong D20:**
  - tổng 169 s (2:49 ≈ 2.82 min);
  - trong đó ở 650 kg là 130 s (2:10; step 04 + code 32).
- ⚠️ **Đính chính 2026-12-17:** "Time mài gốc" = chỉ M code 50 (không phải toàn bộ program). Dòng "code 50 = P-time − 2:49" và kịch bản A/C bên dưới dựa trên định nghĩa cũ → **superseded**, giữ lại để truy vết.
  - Code 50 (D20) = 6.5 / 6 / 6.5 / 7 / 7.5 / 8 min; tổng program = code 50 + 2:49; thời gian ở 650 kg = code 50 + 2:10.
  - Session 01 (2924602): PR_rel trên thời gian 650 kg = 0.94 / 1.00 / 0.94 / 0.89 / 0.84 / 0.80 [Hypothesis]. Session 02: PR_rel trên code 50 = 0.92 / 1 / 0.92 / 0.86 / 0.80 / 0.75 [Hypothesis].
  - Bảng code 50 hiện hành theo 3 tier pad life: `docs/kb/HPG1_Ref_Condition.md` §6 → phép bù phải tính lại theo từng tier.
- **PR_rel đo thực tế (raw `Sum_HPG1_V7.xlsm`, sheet P.rate, nhóm "1.Ref / a.Original", không push file raw):**
  - Đã kiểm tra trên các dòng mẫu: P.rate = FP SR / "Polishing time" (vd 1.1/8.633 = 0.1274). "Polishing time" ≈ bảng code 50 (4.55 ≈ 4.5 ở slurry 1) → P.rate là SR tổng chia thời gian code 50, nên không phải PR thuần của code 50.
  - Chuẩn hóa về bin 2–6 (bin 1 / 2–6 / 7–11 / 12–19 / 20–24 / 25–30): ≤20 h 1.15/1/0.88/0.83/0.78/0.74; 20–40 h 1.17/1/0.90/0.82/0.80/0.71; >40 h 1.22/1/0.93/0.87/0.83/0.74.
  - Giới hạn: 1 MC (2PL-254); 20260701–20261113; SR độ phân giải 0.1 µm; đếm theo slip (không theo batch); SR trung bình 0.85–0.96 µm (> target 0.8). Chưa kiểm định thống kê.
- *(Superseded)* **Code 50 theo bin slurry life:** 3:41 / 3:11 / 3:41 / 4:11 / 4:41 / 5:11. Cách tính = P-time D20 − 2:49.
- **PR_rel (mốc = bin slurry 2–6):** chỉ là ước lượng; mọi kịch bản đều giả định SR đạt target ở mọi bin, nhưng W37 cho thấy cuối life SR không đạt → suy giảm thật có thể lớn hơn.

  | Kịch bản | Giả định | PR_rel 6 bin |
  |---|---|---|
  | A | Removal của step cố định không đổi | 0.86 / 1.00 / 0.86 / 0.76 / 0.68 / 0.61 |
  | C | PR suy giảm đồng đều ở mọi step 650 kg (Session 01 dùng kịch bản này) | 0.91–0.92 / 1.00 / 0.91–0.92 / 0.84 / 0.78 / 0.73 |

  ⇒ Ở bin 25–30, PR giảm khoảng 27–39%.
- **Công thức bù:**
  - t50(bin) = [SR_target − R_fixed(bin)] / PR50(bin)
  - Tổng program = t50 + 2:49.
  - Các ràng buộc (HMS Wq, SectorMax OD theo pad stratum, SR trong cửa sổ ở mọi bin) áp lên tổng program.
- **Dữ liệu cần:**
  - SR theo batch;
  - removal của các step cố định ở đầu và cuối life (có thể nằm trong `Data Simulation Test.xlsx`, chưa đọc).

## 9. R6 – Slurry swap @#20 (Round 2, người dùng duyệt lên lịch 2026-12-17)
- Run Sheet: `docs/S02_R6_Run_Sheet.md` @ claude/session1-additive d60e415 (owner protocol S02; góp ý mô hình/program S01). Master synthesis: `docs/R2_Round2_Master_Synthesis.md` (d0c6372).
- Đã chốt (người dùng): D1-a (nhánh B đếm lại từ slurry #1, bảng code 50 Ref thường quy); 2PL-246/254/255/256 đang chạy Ref; Ref slurry #1 = 600 kg, code 50 −0.5 min.
- Estimand: "thay slurry theo quy trình thường quy" (slurry mới + bảng thời gian #1–10), không phải hiệu ứng thuần slurry.
- Thiết kế tối thiểu (đề xuất S02): 4 MC × 2 period, AB/BA, pad < 50 h (ưu tiên < 40 h), 4 disk/batch; tập chính B4–B10 vs #24–30 (112 disk/nhánh) → Δ phát hiện 3.6–4.5 nm (ICC_batch 0–0.2) [tính toán, giả định σ 9.48 nm từ W50 Ref].
- Còn chờ người dùng/PE Manager: MC/tuần; ngày chuyển P3 → Ref; M1/M2 (Δ, margin); k disk/batch; GR&R Microxam trước R6; bước rửa khi thay slurry.
