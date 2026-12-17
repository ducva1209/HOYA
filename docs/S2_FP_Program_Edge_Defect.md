# SESSION 2 — OPTIMIZE FP POLISHING PROGRAM → EDGE QUALITY & SCRATCH-TYPE DEFECT

> HOGV – PE Polishing | Phần 0 (Scope, Framework, Missing info) | Dec-2026
> Trạng thái: **chưa phân tích chi tiết** — chờ yêu cầu chi tiết của Session 2.
> Input đã đọc: `docs/input/RS-F_New_Polishing_program_v20.pptx` (25 slide, không có speaker notes), `02_RS-F_ExDO_FPSR_Report_Review.md`, `01_RS-F_Data_Review.md`, `B_FP_Program_Edge_Quality.md`, `00_Executive_Summary_and_Actions.md`, `S1_Additive_SiO2_FP_Slurry.md` (§0).

**Ký hiệu phân loại mọi nhận định**
| Ký hiệu | Ý nghĩa |
|---|---|
| **[CF]** | CONFIRMED FINDING: số liệu/quan sát có trong tài liệu HOYA đã đọc, hoặc kiến thức đã thiết lập. *CF xác nhận rằng quan sát tồn tại; CF không xác nhận quan hệ nhân quả.* |
| **[SH]** | SCIENTIFICALLY SUPPORTED HYPOTHESIS: có cơ sở cơ chế/tài liệu, chưa kiểm chứng tại HOYA FP |
| **[EV]** | EXPERIMENTAL VALIDATION REQUIRED: chưa đủ bằng chứng, cần dữ liệu/thí nghiệm |

Viết tắt nguồn: **DK#** = slide # của deck v20; **02**, **01**, **B**, **00**, **S1** = các file trong `docs/`.

---

## 1. Xác nhận phạm vi Session 2

> **Cập nhật 2026-12-17 (người dùng chốt):**
> - Item mục tiêu của Session 2 = **HPG1**.
> - Ref program = **D20** `20250701 HPG1 condition (15,11).xlsx`: RS-F V1 Hamai; 650 kg main → M32 650 kg 2:00 → M09 170 kg → code 11 100 kg 8/10; Revo/Rota 2/−3; speed 15/11 khi pad < 40 h, 15/8 khi pad > 40 h. Trích xuất: `docs/kb/HPG1_Ref_Condition.md` (branch Master).
> - Deck v20 / Cond 1–4 là dữ liệu **H10-GD7S tại HLAO** (Ref riêng R1 = 550 kg, 4/15) → chỉ dùng làm bằng chứng tham khảo khác item.
> - Các mục M1, M2 ở §3.1 đã được trả lời theo hướng này. Chi tiết: `S01_Round1_FP_Program.md` §0.

### 1.1 Chủ đề và mục tiêu
| Hạng mục | Nội dung | Nguồn / mức |
|---|---|---|
| Chủ đề | Tối ưu **FP polishing program** tại RS-F để cải thiện **edge quality** (ExDO, Dub off, edge profile) và **scratch-type defect** | Yêu cầu Session 2 |
| Vấn đề edge (HLAO) | Ex Dub off NG 21.5% (USL 40 / LSL −15 nm), Std 18.1 nm, N = 2,692; H10-GG597B, 16–30/11. NG ở cả hai phía: roll-off (> USL) và ski-jump (< LSL) | DK2 **[CF]** |
| Vấn đề defect (HLAO) | OSA Z-channel (scratch) NG 1.7–9.4%/ngày, phần lớn 4–7%/ngày, chủ yếu shallow scratch 1 & 2. OSA defect 0.6–5.0%/ngày, phần lớn 1–3.5%, chủ yếu whole surface, scratch 1. Uneven bị loại khỏi Z-channel | DK3 **[CF]** (đọc từ trend chart CSCL) |
| Điểm xuất phát | **Cond 4** (đang chạy 3 MC 2PL-1801/1802/1803 từ 05-Nov) = A (sub step 450 kg × 2 min) + B (smooth end step) + Revo/Rota 2/−3 + polishing time −1 min | DK8–DK10 **[CF]** |
| Kết quả hiện có | Cond 4 vs Ref (3 MC, H10-GD7S): ExDO Std 21.03 → 17.64, NG 21.3% → 13.5%; Dub off Std 7.50 → 6.29; OSA defect ~1.1% → 0% (check qty nhỏ hơn); Z-channel ~4.9% → ~2.9%; capacity 72.3 → 74.3 B/MC/day | DK11–DK19 **[CF]** cho quan sát; **[EV]** cho nhân quả (xem 1.4) |

### 1.2 Biến trong phạm vi (program factors)
Theo yêu cầu Session 2 và fishbone DK4:

| Nhóm | Biến | Vai trò trong Session 2 |
|---|---|---|
| Program | Pressure/Weight theo step (main, sub step, end step) | Factor |
| Program | Polishing time (main; phần biến thiên theo slurry life; time từng step) | Factor |
| Program | Speed Lower/Upper theo step | Factor |
| Program | Revo/Rota (Koten/Jiten) | Factor |
| Program | Sub step (có/không, weight, time) | Factor |
| Program | End step (profile weight & speed step-down) | Factor |
| Output trung gian | **FPSR** = FP Stock Removal (µm), target 0.80, cửa sổ thực nghiệm 0.70–0.85 | **Biến trung gian (mediator)**, không phải nút điều chỉnh trực tiếp — FPSR = PR(slurry life, pad life, weight, speed…) × time **[CF định nghĩa – 02 §2.1]** |
| Covariate / block | Pad life, slurry life, machine (MC), carrier, dressing, plate temperature, incoming (PP) edge shape, item | Không tối ưu trực tiếp; phải ghi nhận và kiểm soát để tránh confounding |

### 1.3 Ngoài phạm vi / bị khóa
| Hạng mục | Quy tắc | Ghi chú |
|---|---|---|
| **Slurry** | **Khóa**: không đổi additive, abrasive, buffer, pH, filter | Ranh giới với Session 1 (S1 §0.1) |
| Slurry life management (refresh @#15, 4.5 L) | **Cần user chốt**: đây là quản lý slurry, không phải additive. Đề xuất mặc định: **ngoài phạm vi** S2, chỉ dùng slurry life làm covariate/block | 02 §3.8 (đã test 1 MC) |
| Pad type / dresser type / carrier thickness | Ngoài phạm vi thay đổi; là covariate. Carrier outer 0.45T (Uneven) đang test riêng trên 6 MC | DK22 **[CF]** |
| Dressing condition | Ngoài phạm vi thay đổi trong S2 (đang là đòn bẩy vận hành cho "NG Flatness, Ex Dub off"); ghi nhận làm covariate | 01 §2.4 **[CF]** |
| Uneven | Loại khỏi Z-channel theo cách làm của deck; xử lý ở dự án carrier 0.45T | DK11, DK14 |
| Mức thông số mới | **Không đề xuất** mức chưa từng chạy hoặc chưa có safe limits (xem §1.5) | Quy tắc bắt buộc |

### 1.4 Ranh giới bằng chứng của kết quả Cond 4 (quan trọng cho mọi phân tích sau)
| # | Nhận định | Mức |
|---|---|---|
| 1 | A và B áp dụng **đồng thời** trong Cond 1–4 → hiệu ứng riêng **chưa tách được** (deck tự ghi nhận) | DK5 **[CF]** |
| 2 | Cond 4 vs Ref là so sánh **trước/sau theo thời gian** (Ref 01–19/10, Cond 4 05–29/11), không ngẫu nhiên, không có MC đối chứng chạy song song → nhiễu bởi pad/slurry lot, incoming, Man/MC (2.39 → 2.01 → 2.35), mùa | DK19, DK21 **[CF]** về thiết kế; nhân quả **[EV]** |
| 3 | Cond 4 đổi **đồng thời** 6 yếu tố so với Ref: speed main 15/8 → 15/9; sub step; profile weight 550 → 450/300; end-step speed 4/15 → 10/4, 8/10, 4/5; CR time 2 → 1 min; polishing time −1 min | DK8–DK9 **[CF]** |
| 4 | SR giảm 0.902 → 0.865 µm. Theo 02 §3.4, trong vùng 600–650 kg **ExDO đi theo FPSR** (n nhỏ). ⇒ Một phần cải thiện ExDO của Cond 4 **có thể** đến từ giảm SR, chứ không chỉ từ "edge repair" của sub step | Số liệu **[CF]**; cơ chế mediation **[SH]** → **[EV]** |
| 5 | Cơ chế "sub step làm edge pressure ≈ surface, re-polish edge đều" và "end step giảm dần → không đổi friction đột ngột → ít scratch" là **giả thuyết** (deck ghi "Mechanism = hypothesis") | DK6–DK7 → **[SH]** |
| 6 | Cỡ mẫu: ExDO Ref N = 1,295 vs Cond 4 N = 408; OSA defect của Cond 4 có check qty nhỏ hơn → cần xác nhận ở 1 line | DK12, DK14 **[CF]** |
| 7 | Bằng chứng lịch sử cho A (GG597B-L1P, report V1 PE 4-Dec-2024: ExDO NG 43.82% → 10.49%) và cho B (HOGV1 2025, OSA defect thấp hơn ở 3 line) là test khác item/line/thời gian | DK6–DK7 **[CF]** quan sát; khả năng chuyển giao **[EV]** |

### 1.5 Inventory các mức **đã chạy** (căn cứ duy nhất cho mọi đề xuất sau này)
> "Đã chạy" = đã dùng trong sản xuất hoặc test và có báo cáo. Đây **không phải** safe limit của máy; safe limit phải do maintenance/maker xác nhận. Bảng này chỉ liệt kê, không đề xuất.

| Biến | Mức đã chạy | Phạm vi áp dụng / nguồn |
|---|---|---|
| Weight main | 650 kg | H10 Ref & Cond 1–4 (DK8); 01 §2.2 |
| Weight main (slurry #1) | 600 kg | HPG1, 10 MC roll-out (02 §3.6) |
| Weight theo item | 360–650 kg | Item khác (01 §2.2) |
| Weight sau main | 550 kg (Ref: 0:03 + 2:00); 450 kg × 2:00 (sub step); 300 kg × 1:00 | DK9 |
| Weight end step | 170 kg; 100 kg; 60 kg | 01 §2.2; DK9 |
| Speed L/U main | 15/11; 15/9; 15/8 | 01 §2.2; DK8 |
| Speed end step | 4/15 (Ref deck); 10/4, 8/10, 4/5 (Cond 4); 8/11, 4/8 (file condition 13.Aug.2026) | DK9; 01 §2.2 |
| Revo/Rota | 2/−3 (mọi item); 3/−3 (Cond 1–3, đi kèm PR −13.1%) | 01 §2.2; DK8, DK10 |
| Polishing time | Cond 4: 4:30 (slu 1–10) → 7:00 (slu 36–40); Ref: 5:30 → 8:00; HPG1 slurry #1: 3.5–5.5 min | DK9; 02 §3.4 |
| CR time | 2 min; 1 min | DK8 |
| Ghi nhận rủi ro đã biết | Speed change → **OD Rough defect** (mức speed cụ thể chưa rõ); time ngắn (3.5 min) → **HMS Wq xấu**; FPSR < 0.70 → ski-jump, HMS/SectorMax/OD rough xấu | 02 §3.4–3.5 **[CF]** |

---

## 2. Research Framework Session 2

### 2.1 Khung 8 bước (đồng bộ với S1)
| Bước | Câu hỏi chính | Đầu ra | Phụ thuộc |
|---|---|---|---|
| **1. Problem** | Edge (ExDO/Dub off) và scratch (Z-channel, OSA defect) NG phân bố thế nào theo MC, pad life, slurry life, side A/B, item? Phần nào là variation giữa MC/pad, phần nào trong batch? | Baseline định lượng HLAO + Cond 4; variance components | Data per-batch, định nghĩa đo |
| **2. Mechanism** | Program tác động edge qua đường nào: (i) **lượng removal (FPSR)**, (ii) **phân bố áp suất cạnh** (pad sinking, sub step), (iii) **phân bố vận tốc** (speed, Revo/Rota)? Scratch sinh ra ở step nào (transient end step, step weight cao, speed)? | Sơ đồ nhân quả có phân loại [CF]/[SH]/[EV] | B §B1, 02 §4 |
| **3. Evidence** | Dữ liệu HOYA đã có (Cond 1–4, W37/4M, history test GG597B-L1P, HOGV1 2025) + tài liệu DSP/edge roll-off | Bảng evidence có đánh giá thiết kế test (trước/sau, n, confounding) | DK, 02, B |
| **4. Hypothesis** | Tách các giả thuyết đang gộp: **H-A** sub step → edge; **H-B** smooth end step → scratch; **H-SR** cải thiện ExDO qua giảm FPSR; **H-RR** Revo/Rota/speed → PR & phân bố; **H-PL** tương tác với pad/slurry life | Danh sách giả thuyết kiểm định được, mỗi giả thuyết có response và test phân biệt | Bước 2–3 |
| **5. Experiment** | Thiết kế tách A/B (và tách SR khỏi "shape") **chỉ với mức đã chạy** (§1.5); có MC đối chứng song song; block theo pad/slurry life | Test plan + cỡ mẫu (từ σ thực tế và Gage R&R) | Bước 4, safe limits |
| **6. Evaluation** | Mixed model `Y ~ condition + SR + slurry_life + pad_life + (1|MC)`; binomial GLMM cho NG/defect rate; TOST/non-inferiority cho constraint; phân tích side A/B | Hiệu ứng có CI; phân biệt hiệu ứng trực tiếp và qua SR | Bước 5 |
| **7. Optimization** | Cân bằng edge × defect × FPSR window × surface (HMS Wq, MW/NW, SectorMax) × capacity | Operating window / desirability; schedule theo slurry life | Bước 6 |
| **8. Implementation** | Mở rộng Cond 4 (hoặc biến thể) 3 MC → 1 line → all; SPC, 4M change | Kế hoạch roll-out có gate | Bước 7 |

### 2.2 Response (output) và constraint
| Nhóm | Biến | Spec / ghi chú | Vai trò |
|---|---|---|---|
| Edge | **ExDO** side A/B (nm, Microxam) | USL 40 / LSL −15; NG hai phía | **Primary** |
| Edge | **Dub off** (nm) | Deck dùng spec 18 / −15 (DK6) | Primary |
| Edge | Edge profile / ROR | Định nghĩa & đơn vị ROR chưa có | Secondary |
| Defect | **OSA Z-channel (scratch)** NG % (Uneven loại riêng) | — | **Primary** |
| Defect | OSA defect NG %, OSA count, NRD | — | Primary / secondary |
| Constraint | **FPSR** (SR) | Cửa sổ 0.70–0.85 µm (xác lập trên HPG1 — khả năng áp dụng cho GD7S/GG597B **[EV]**) | Constraint + mediator |
| Constraint | PR (µm/min) | — | Constraint |
| Constraint | MW (USL 1.6 µm), NW (USL 0.9 nm), HMS Wq (USL 0.6 Å), SectorMax (USL 1.0) | DK16–17 | Non-inferiority |
| Constraint | AOI yield, SS0, DFA, Ra/Rq | SS0 giảm 79.28 → 76.47% → cần theo dõi (DK18) | Non-inferiority |
| Constraint | Capacity (B/MC/day), cycle/batch | Phải loại ảnh hưởng Man/MC khỏi so sánh (DK21) | Non-inferiority |

### 2.3 Mô hình làm việc (để kiểm định, không phải kết luận)
```
Program (weight, time, speed, Revo/Rota, sub step, end step)
   ├─(1) qua PR × time ─────────────► FPSR ──────────► ExDO / Dub off      [CF quan sát ExDO–FPSR, 02; SH cơ chế]
   ├─(2) phân bố áp suất cạnh (pad sinking, sub step) ──► edge profile      [SH – B §B1.2, DK6]
   ├─(3) phân bố vận tốc (speed ratio, Revo/Rota) ───► profile, Up/Down     [SH – B §B1.3]
   └─(4) transient lực/friction ở step change ────────► scratch / OSA        [SH – DK7]
Covariate: slurry life (PR giảm), pad life, MC, carrier, dressing, plate temp, incoming PP edge
```
Câu hỏi phân biệt then chốt **[EV]**: sau khi điều chỉnh theo FPSR, sub step còn hiệu ứng riêng lên ExDO hay không (đường 2 vs đường 1).

### 2.4 Trình tự đề xuất (gate-based, chưa gán ngày)
| Phase | Nội dung | Cần máy? | Gate |
|---|---|---|---|
| S2-0 | Chốt định nghĩa đo (ExDO, Dub off, ROR, Z-channel, OSA, SR), program Ref chính thức, safe limits | Không | Glossary + Ref program được xác nhận |
| S2-1 | Gage R&R ExDO/Dub off; phân tích data per-batch Ref vs Cond 4 (mixed model, mediation qua SR) | Không | %GRR chấp nhận được; ước lượng σ, variance components |
| S2-2 | Theo dõi expand Cond 4 lên 1 line **có MC đối chứng Ref song song** (đang trong kế hoạch W51–W52) | Chỉ lấy mẫu | Kết quả Cond 4 lặp lại được với n lớn |
| S2-3 | Test tách A/B (và tách SR) bằng các mức trong §1.5 | Có | Hiệu ứng riêng A, B có CI |
| S2-4 | Tối ưu đa mục tiêu + schedule theo slurry life | Có | Desirability; non-inferiority constraint |
| S2-5 | Validation đa MC/pad life → 4M change, SPC | Có | Cpk ExDO tiến tới target |

---

## 3. Thông tin còn thiếu

### 3.1 Mâu thuẫn / điểm chưa nhất quán giữa các nguồn (cần user chốt trước khi phân tích)
| # | Điểm | Nguồn A | Nguồn B |
|---|---|---|---|
| M1 | **Program Ref của H10 hiện hành** | DK9: sau main 550 kg (0:03 + 2:00) 15/8; end 100 kg 4/15 | 01 §2.2 (13.Aug.2026 H10 GD7S): M32 2:00 **650 kg** 15/11 (15/8); M09 **170 kg 8/11** (4/8); 100 kg **4/5** |
| M2 | Item | DK2–3 background: **H10-GG597B**; history test GG597B-L1P | DK11–19 kết quả: **H10-GD7S**; 02: **HPG1** (W37) — quan hệ item/material/glass type? |
| M3 | Polishing rate Ref | DK11: 0.197 µm/min | DK24 (appendix): 0.134 µm/min — hai cách tính khác nhau? |
| M4 | Speed end step Cond 4 | DK5, DK9: 15/9 → **10/4** → 8/10 → 4/5 | DK8 bảng: 15/9 → 8/10 → 4/5 (thiếu 10/4) |
| M5 | Speed main pad > 40 h | 01: header 15/11 cho cả hai, step P4–P6 ghi U = 8 | Resume 2025: 15/8 — Cond 4 dùng 15/9 cho mọi pad life? |
| M6 | Roll-out 600 kg slurry #1 (W37/4M) có đang chạy trên 3 MC test / HLAO không? | 02 §3.6 | DK8 ghi 650 kg cho mọi điều kiện |
| M7 | Cửa sổ FPSR 0.70–0.85 (HPG1) vs SR Cond 4 = 0.865 µm (GD7S) | 02 §3.5 | DK15 — cửa sổ có áp dụng cho GD7S/GG597B? |
| M8 | ExDO theo pad life | 02: ExDO **tăng** theo pad life (HPG1) | DK12: Cond 4 ExDO **flat** theo pad life |

### 3.2 Danh sách dữ liệu cần cung cấp (ưu tiên)
| Ưu tiên | Thông tin | Dùng cho |
|---|---|---|
| **P1** | Program **đầy đủ từng step** (M code, time, kg, L/U rpm, Revo/Rota) của Ref và Cond 1–4 đúng như đang chạy trên 2PL-1801/1802/1803; giải quyết M1, M4, M5 | Mọi phân tích |
| **P1** | Định nghĩa đo: recipe Microxam ExDO/Dub off (bán kính tham chiếu, fit, side A/B, vị trí đo), ROR (đơn vị), cách tính SR/FPSR | Response, Gage R&R |
| **P1** | Định nghĩa & phân loại **OSA defect, OSA Z-channel, scratch 1/2, shallow scratch**, Uneven; máy đo, sampling, check qty theo ngày/điều kiện | Response defect |
| **P1** | **Data per-batch/per-disk** Ref & Cond 1–4 (file W49 Minitab/raw): MC, ngày, batch, pad life, slurry life, SR, PR, ExDO A/B, Dub off, OSA/Z-channel, MW/NW/HMS/SectorMax, AOI | Mixed model, mediation SR |
| **P1** | **Safe limits** máy (weight, rpm, Revo/Rota, gia tốc chuyển step) từ maintenance/maker | Giới hạn test |
| **P1** | Xác nhận phạm vi: slurry refresh (@#15) và weight 600 kg slurry #1 có nằm trong S2 không (M6) | Scope |
| P2 | Báo cáo gốc history test: V1 PE 4-Dec-2024 (sub step, GG597B-L1P) và HOGV1 2025 (smooth end step): thiết kế, n, MC, thời gian | Đánh giá evidence A, B |
| P2 | Máy: maker/model (HAMAI?), cấu hình gear, kích thước platen/carrier/lỗ, số disk/batch, chiều quay upper/lower, định nghĩa Revo/Rota | Kinematics, áp suất danh nghĩa |
| P2 | Ý nghĩa **CR time** và các M code (08, 03, 00, 50, 32, 09, 13…) | Diễn giải program |
| P2 | Data HLAO các MC không test cùng giai đoạn (đối chứng song song) | Tách hiệu ứng thời gian |
| P2 | Incoming PP edge shape (ExDO/Dub off sau PP) theo batch | Covariate (DK6 đề cập "PP edge shape") |
| P2 | Pad (SH02N…): độ dày, hardness, compressibility; dressing log; plate temperature; carrier life | Covariate |
| P3 | Dữ liệu friction/torque/load cell theo step (nếu máy ghi) | Kiểm chứng giả thuyết transient end step (H-B) |
| P3 | Kế hoạch expand 1 line W51–W52: MC nào, có MC Ref song song không | Thiết kế S2-2 |

---

## 4. Trạng thái
- Phần 0 hoàn tất: phạm vi, framework, danh sách thiếu.
- **Chưa** phân tích chi tiết, **chưa** đề xuất test condition.
- Chờ yêu cầu chi tiết Session 2 và phản hồi cho §3.1 (M1–M8) và các mục P1 ở §3.2.
