# R&D FP — Executive Summary, Implementation Plan & Actions

**Đề tài:** A. Study Additive Slurry FP · B. Optimize FP Program → Edge Quality
**Bộ tài liệu:**
- `00_Executive_Summary_and_Actions.md` (file này) — Executive Summary, Practical Implementation Plan, Management Report Outline, Top 5 Actions, dữ liệu cần cung cấp, trình tự triển khai, rủi ro, tài liệu tham khảo
- [`A_Additive_Slurry_FP.md`](A_Additive_Slurry_FP.md) — Topic A Technical Review (A0–A6)
- [`B_FP_Program_Edge_Quality.md`](B_FP_Program_Edge_Quality.md) — Topic B Technical Review (B0–B7)

**Ký hiệu bằng chứng:** **[K]** kiến thức khoa học đã xác lập · **[L]** có bằng chứng tài liệu/patent [R#] · **[H]** giả thuyết kỹ thuật cần kiểm chứng · **[E]** đề xuất cần xác nhận bằng thí nghiệm.

> **Phạm vi trung thực:** Tài liệu không chứa dữ liệu thí nghiệm của HOYA, không giả định điều kiện sản xuất HOYA, không đưa giá trị thông số test cụ thể. Mọi giá trị cần được xác định từ dữ liệu bạn cung cấp (mục C) và từ pre-test.

---

## 1. EXECUTIVE SUMMARY

### Phát hiện khoa học quan trọng
1. **Biến quyết định của Topic A là loại abrasive FP (CeO2 hay colloidal SiO2).** SHMP và PAA hấp phụ mạnh lên CeO2 nhưng yếu lên SiO2 ở pH trung tính–kiềm [K]. Nếu FP dùng colloidal SiO2, cơ sở để kỳ vọng cải thiện dispersion từ hai phụ gia này yếu hơn nhiều.
2. **Trade-off trung tâm "dispersion ↔ polishing rate":** với ceria, removal glass dựa trên phản ứng bề mặt Ce–O–Si ("chemical tooth") [L R1, R2]. Phụ gia hấp phụ lên ceria để tạo dispersion (phosphate, carboxylate) có thể **che chắn chính các site này** và tạo lực đẩy tĩnh điện hạt–glass → **dispersion tốt hơn nhưng RR có thể giảm** [H, phù hợp với dữ liệu CMP R5, R7]. ⇒ Mục tiêu là "dispersion đủ ở dose tối thiểu", không phải tối đa.
3. **H2O2 không có cơ chế trực tiếp cho glass FP:** glass silicate không có "đích oxy hóa"; tác động duy nhất là thay đổi redox bề mặt ceria — tài liệu còn mâu thuẫn về hướng tác động [L R5, R6]; H2O2 lại không bền trong slurry ceria [K]. ⇒ ưu tiên thấp nhất.
4. **Edge formation trong DSP = contact mechanics (pad sinking, tập trung ứng suất cạnh) × kinematics (phân bố vận tốc tương đối)** [K][L R12, R13]. Quan hệ pressure–dub-off **không đơn điệu** [L R13] → cần DOE, không thể suy ra từ lý thuyết.
5. **Kinematics:** khi tốc độ tự quay của carrier bằng tốc độ platen, vận tốc tương đối đồng đều trên carrier [K]; trong DSP không thể thỏa cho cả hai platen → mặt trên/dưới có thể khác profile. Tỷ số tốc độ có thể tác động **hình dạng** removal [H]. Tuy nhiên báo cáo nội bộ ghi nhận đổi speed gây OD rough [D].
7. **Cập nhật từ báo cáo nội bộ RS-F** (chi tiết: [`02_RS-F_ExDO_FPSR_Report_Review.md`](02_RS-F_ExDO_FPSR_Report_Review.md)):
   - **FPSR = FP Stock Removal (µm)**, target 0.80, cửa sổ 0.70–0.85 µm cho ExDO 15–25 nm [D].
   - **ExDO** = Ex OD Dub-off (nm, Microxam, spec −15…40). ExDO giảm theo slurry life (giảm nhanh sau slurry #20) và tăng theo pad life. Slurry là factor chính [D].
   - Giảm weight slurry #1 từ 650 → 600 kg: ExDO Cpk 0.52 → 0.63, NG USL 7.13% → 4.93%, SR −6~8% [D], vẫn xa target Cpk 1.33.
   - Giảm weight nhưng bù time giữ SR: ExDO không đổi ⇒ **FPSR là driver chính** [D, n nhỏ → cần lặp lại].
   - Cơ chế đề xuất: Ba/Ca/Mg từ glass HPG1 tạo kết tủa (BaSO4) làm clogging pad, khiến PR giảm theo slurry life [H].
6. **Pressure, time, speed đều thay đổi lượng removal** → phải tách hiệu ứng "lượng" và "hình dạng" (DO chuẩn hóa theo removal hoặc giữ removal target cố định).

### Hướng nghiên cứu tiềm năng
- A: Dose-response của SHMP và Actos (sau khi có TDS) theo cơ sở **mg active/g abrasive**, có REF-pH và REF-IS để tách hiệu ứng pH/ionic strength.
- B: Historical data mining (mixed model) → screening DOE 2^(4−1) Res IV có center points và blocking → RSM 2–3 factor → validation đa máy/đa pad life.
- B: Mixed model ExDO ~ FPSR + slurry life + pad life + (1|MC) trên dữ liệu per-batch sẵn có; giữ FPSR trong 0.70–0.85 µm theo slurry life (weight/time schedule, slurry refresh).
- B: Mô hình kinematics tỷ số tốc độ (offline) — ưu tiên thấp hơn vì speed gây OD rough.

### Rủi ro kỹ thuật chính
- Phụ gia làm giảm RR → mất capacity; tạo defect/residue mới; flocculation do Ca2+ hoặc overdose; thủy phân SHMP theo slurry life.
- Kết luận sai từ correlation lịch sử (reverse causality, confounding pad life/machine).
- Sai số đo ExDO/DO lớn hơn hiệu ứng cần phát hiện (chưa có MSA).
- Thay đổi speed/weight vượt giới hạn cơ khí, gây vỡ disk/carrier; giảm FPSR < 0.70 µm gây ski-jump và surface xấu [D].

### Đề xuất ưu tiên
1. Xác nhận abrasive FP + dispersant có sẵn trong slurry + định nghĩa DO/ExDO/FPSR (không tốn chi phí, chặn rủi ro định hướng sai).
2. MSA cho ExDO/DO song song với historical data analysis.
3. Lab screening SHMP + Actos (H2O2 chỉ lab, chỉ khi abrasive là CeO2).
4. Screening DOE FP program sau khi có current condition và safe limits.

---

## 2–3. TECHNICAL REVIEW
- **Topic A** (Scientific background, mechanisms, literature, comparison matrix, lab screening matrix, evaluation methodology, polishing test plan, recommendation): xem [`A_Additive_Slurry_FP.md`](A_Additive_Slurry_FP.md).
- **Topic B** (Polishing mechanisms, parameter effects, FPSR, historical data, DOE, quality evaluation, optimization): xem [`B_FP_Program_Edge_Quality.md`](B_FP_Program_Edge_Quality.md).

---

## 4. PRACTICAL IMPLEMENTATION PLAN

### Topic A
| # | Task | Objective | Required input | Method | Expected output | Priority | Dependency |
|---|---|---|---|---|---|---|---|
| A-1 | Thu thập thông tin slurry FP hiện hành | Biết abrasive, dispersant có sẵn, pH, solid content | TDS/SDS slurry, spec, hỏi supplier | Review tài liệu | Baseline chemistry sheet | **P1** | — |
| A-2 | Thu thập TDS/SDS/CoA Actos, SHMP, H2O2 | Xác định active, Mw, ionic form, tạp chất | Tài liệu supplier | Review + checklist A1.2-9 | Bảng thông tin phụ gia; quyết định go/no-go từng phụ gia | **P1** | — |
| A-3 | Kiểm tra năng lực đo | Biết có PSD, zeta, viscometer, GPC/FTIR không | Danh sách thiết bị lab | Khảo sát | Measurement plan (in-house/outsource) | P1 | — |
| A-4 | MSA/repeatability đo PSD & sedimentation | Biết σ_measurement | Slurry REF | Đo lặp 3 mẫu × 3 lần | σ để tính cỡ mẫu | P1 | A-3 |
| A-5 | Dose titration (pre-screen) | Tìm D_sat | A-1, A-2, A-4 | Dãy dose log; zeta/D90/η | D_sat cho từng phụ gia | P2 | A-4 |
| A-6 | Lab screening chính | So sánh phụ gia vs REF/REF-pH/REF-IS | D_sat | Thiết kế A3, đo theo thời gian 7 ngày | Bảng dữ liệu + ANOVA/Dunnett | P2 | A-5 |
| A-7 | Đánh giá & chọn 1–2 ứng viên | Ra quyết định | A-6 | Scoring matrix A4.5 | Ứng viên + dose | P2 | A-6 |
| A-8 | Machine pilot | Xác nhận an toàn | A-7, phê duyệt sản xuất | 1 batch giám sát | Go/No-go cho A-B-A | P3 | A-7 |
| A-9 | A-B-A machine test | Đánh giá polishing performance | A-8 | Thiết kế A5 | RR, roughness, edge, defect, variation | P3 | A-8 |
| A-10 | Slurry life test | Đánh giá suy giảm phụ gia | A-9 | Theo dõi slurry tuần hoàn | Khuyến nghị dosing/replenish | P3 | A-9 |

### Topic B
| # | Task | Objective | Required input | Method | Expected output | Priority | Dependency |
|---|---|---|---|---|---|---|---|
| B-1 | Chốt recipe đo ExDO/Dub off/ROR (Microxam) và cách tính FP stock removal | FPSR = FP Stock Removal (µm), ExDO = Ex OD Dub-off (nm) đã xác định từ báo cáo; còn thiếu định nghĩa hình học | Recipe Microxam, QC flow | Hỏi QA/QC | Glossary chính thức | **P1** | — |
| B-2 | MSA (Gage R&R) ExDO/DO | Biết khả năng phân biệt | Thiết bị đo, mẫu | Crossed Gage R&R | %GRR, ndc; σ_measurement | **P1** | B-1 |
| B-3 | Thu thập current condition & safe limits | Biết vùng thử nghiệm cho phép | Program hiện hành, maker spec | Review + maintenance | Bảng giới hạn an toàn | **P1** | — |
| B-4 | Historical data analysis | Sinh giả thuyết, ước lượng σ | Dữ liệu mục C | B4 (cleaning, mixed model) | Danh sách factor nghi ngờ, σ_batch, variance components | P1 | B-1 |
| B-5 | Mô hình kinematics **tỷ số tốc độ** (không phải FPSR) | Dự đoán ảnh hưởng speed ratio lên phân bố vận tốc Up/Down | Kích thước & tốc độ máy (B3.1) | Mô phỏng quỹ đạo, v_rel | Đường cong removal dự đoán | P3 (speed gây OD rough [D]) | B-1, B-3 |
| B-6 | OFAT safety check | Xác nhận level an toàn | B-3 | Run đơn lẻ ở mức cực | Xác nhận level DOE | P2 | B-3 |
| B-7 | Screening DOE | Factor quan trọng | B-2, B-4, B-6 | 2^(4−1) Res IV + center, blocking | Pareto of effects | P2 | B-6 |
| B-8 | Optimization DOE (RSM) | Operating window | B-7 | FCCD/BBD | Response surface, desirability | P3 | B-7 |
| B-9 | Validation đa máy/đa pad life/đa giai đoạn | Robustness | B-8 | B7.3 | Cpk, control chart | P3 | B-8 |
| B-10 | Change control & SOP | Chuẩn hóa | B-9 | 4M change | Program mới + SOP | P4 | B-9 |

---

## 5. MANAGEMENT REPORT OUTLINE (cho Production Engineering Manager)

| Mục | Nội dung chính (mỗi mục 1 slide/trang) |
|---|---|
| **1. Background** | Vấn đề hiện tại (dữ liệu thực: DO/ExDO trend, NG rate, variation giữa máy; slurry stability issue nếu có). Tác động kinh tế (yield, capacity, chi phí slurry). |
| **2. Objective** | A: đánh giá phụ gia cải thiện stability/defect mà không giảm RR quá δ. B: xác định operating window cải thiện ExDO/DO, giảm variation, giữ capacity. Chỉ tiêu định lượng (do quản lý chốt). |
| **3. Technical Hypothesis** | A: H-A1 phụ gia hấp phụ trên ceria cải thiện dispersion; H-A2 tồn tại cửa sổ dose trước khi RR giảm; H-A3 H2O2 không có lợi ích cơ chế. B: H-B1 DO chi phối bởi pad sinking × pressure; H-B2 FPSR/speed ratio thay đổi phân bố vận tốc cạnh; H-B3 có interaction với pad life. Mỗi giả thuyết ghi rõ mức bằng chứng [K/L/H]. |
| **4. Test Method** | A: lab screening (A3) → A-B-A machine test (A5). B: historical analysis → MSA → screening DOE → RSM → validation. Sơ đồ timeline, tài nguyên (máy, giờ máy, lot). |
| **5. Evaluation Criteria** | A: tiêu chí lab (A4.5) + Go/No-Go (A5.3). B: Cpk, NG rate, variance components, non-inferiority RR/capacity (B6–B7). |
| **6. Expected Outcome** | Deliverables (không phải kết quả giả định): quyết định go/no-go phụ gia; operating window + mô hình; đánh giá trade-off quality–capacity. |
| **7. Risk & Mitigation** | Bảng rủi ro (mục E). |
| **8. Next Action** | Top 5 actions mỗi topic; yêu cầu hỗ trợ (dữ liệu, giờ máy, đo outsource, phê duyệt test). |

> Có thể dựng deck theo format báo cáo PE nội bộ (skill `hoya-pe-report`) khi đã có dữ liệu thực.

---

## A. TOP 5 IMMEDIATE ACTIONS — TOPIC A
> Cập nhật sau khi đọc dữ liệu RS-F (01, 02). Slurry RS-F gần như chắc chắn là colloidal SiO2 (SIH-18PH / DGS-G0901) ở pH 2–4, có citric/Na3PO4 buffer, Na2SO4, chỉnh pH bằng H2SO4 [D/H]. Vấn đề thực tế đang là **PR/SR giảm theo slurry life** dẫn tới ski-jump cuối đời slurry. Cơ chế nghi ngờ là Ba/Ca/Mg từ glass HPG1 tạo kết tủa và gây pad clogging [H]. Vì vậy Topic A được định hướng lại: **phụ gia để giữ slurry ổn định theo slurry life**, chứ không chỉ để dispersion.

| # | Action | Mục đích / quyết định đầu ra | Cần gì | Mức bằng chứng hiện tại |
|---|---|---|---|---|
| A1 | **Thu TDS/SDS/CoA** của SIH-18PH, DGS-G0901, PC2506C (đang dùng cho H10-N105Z), Actos; lấy **kết quả đánh giá citric acid mới** tại RS-F | Xác nhận abrasive, dispersant/stabilizer có sẵn, pH vận hành. Quyết định vai trò phụ gia cần tìm: dispersant hay anti-scale/sequestrant | Supplier, Purchasing, file Judgment citric acid | [H] abrasive = SiO2 → cần [D] |
| A2 | **Đặc trưng hóa slurry aging trên dây chuyền** (chỉ lấy mẫu, không đổi điều kiện) tại nhiều mốc slurry life trải đều 1 → 30. Đo pH, conductivity, PSD (D50/D90/tail), solid %, ICP (Ba, Ca, Mg, Al, Na…), SO4²⁻, filterability; ghép với PR/SR và ExDO của cùng batch | Kiểm chứng: thay đổi nào của slurry đi cùng điểm gãy ở slurry #20. Tạo baseline định lượng cho Topic A | Lab nội bộ hoặc outsource ICP | [D] xu hướng ExDO/SR; [E] tính chất slurry |
| A3 | **Bằng chứng pad clogging:** đọc `15. SEM&EDX.xlsx`; SEM/EDX pad ở đầu và cuối đời slurry, so sánh HPG1 với GD7S | Xác nhận hoặc bác bỏ giả thuyết BaSO4 "stuck pore" trước khi chọn phụ gia | SEM/EDX | [H] |
| A4 | **MSA cho phép đo slurry** (repeatability của PSD, pH, conductivity, ICP, turbidity) trên slurry REF | Biết σ_measurement để xác định cỡ mẫu và hiệu ứng tối thiểu phát hiện được trong lab screening | Thiết bị lab | [K] phương pháp |
| A5 | **Thiết kế lab screening có điều kiện** (chỉ chạy khi A1–A3 cho thấy cơ chế ion/kết tủa): ứng viên citric (ref), SHMP, Actos, PC2506C; nền = slurry thực ở pH/buffer hiện hành và filtrate slurry đã dùng. Liều dựa trên **D_sat (mg/g abrasive)** và **tỷ lệ mol so với ion đo ở A2**, không đặt nồng độ tùy ý. Response: turbidity, PSD, pH drift, filterability, độ ổn định theo thời gian. **H2O2 không đưa vào screening** vì không có cơ chế với SiO2/glass; chỉ kiểm tra H2O2 tồn dư từ carrier ngâm H2O2 [K/H] | Chọn 1–2 ứng viên cho test máy kiểu A-B-A | Kết quả A1–A4 | [K] PAA ở pH 2–4 phần lớn proton hóa → hiệu quả có thể thấp; [E] |

## B. TOP 5 IMMEDIATE ACTIONS — TOPIC B
| # | Action | Mục đích / quyết định đầu ra | Cần gì | Mức bằng chứng hiện tại |
|---|---|---|---|---|
| B1 | **Chốt định nghĩa đo + Gage R&R:** lấy recipe Microxam của ExDO/Dub off/ROR (bán kính tham chiếu, fit, đơn vị) và cách tính stock removal (FPSR). Chạy Gage R&R cho ExDO | Biết bao nhiêu phần của Std quá trình 9–12 nm đến từ phép đo. Nếu %GRR cao thì cải thiện đo trước khi làm DOE | QA/QC, Microxam #208/#209 | [D] FPSR = FP stock removal (µm), ExDO = Ex OD Dub-off (nm) |
| B2 | **Phân tích dữ liệu per-batch sẵn có** (`Sum HPG1.xlsm`, `Tendency ExDO.xlsx`, `Data 1 line ExDO giam weight.xlsx`): mixed model `ExDO ~ SR + slurry_life + pad_life + weight + (1\|MC)`; mediation slurry life → SR → ExDO; segmented regression quanh slurry #20; tolerance interval cho từng bin FPSR | Định lượng ExDO–FPSR; kiểm chứng cửa sổ 0.70–0.85 µm; tách hiệu ứng MC/pad | Data thô, không cần giờ máy | [D] xu hướng; [E] định lượng |
| B3 | **Lặp test "600 kg + time bù để SR = Ref"** trên ≥ 3 MC × ≥ 1 pad life, ghép cặp MC/thời gian với Ref; đánh giá ExDO bằng **TOST/non-inferiority**. Chỉ dùng các mức đã chạy an toàn (600–650 kg, 4.5–5.5 min) | Nếu tương đương: FPSR là biến điều khiển chính, pressure không cần tối ưu riêng | 3 MC, chất lượng theo QC flow của Ins | [D] 1 MC → cần lặp lại |
| B4 | **Theo dõi roll-out 600 kg ở slurry #1:** SPC ExDO (side A/B), Cpk theo bin slurry life/pad life; kiểm tra **Ra/Rq** so với spec (W37 ghi Test cao hơn Ref); chốt một con số SR giảm (6.6% hay 7.6%) | Xác nhận lợi ích Cpk 0.52 → 0.63 ở quy mô lớn, không phát sinh rủi ro mới | Data sản xuất | [D] |
| B5 | **Phase 2 – ski-jump cuối đời slurry:** mở rộng slurry refresh (4.5 L, refresh @#15) từ 1 MC lên ≥ 3 MC. Song song kiểm tra bảng bù time theo slurry life hiện hành có giữ FPSR trong 0.70–0.85 µm hay không | Chọn giải pháp giữ FPSR ổn định theo slurry life: refresh slurry hoặc schedule weight/time | Kết nối A2 (slurry aging) | [D] 1 MC |

## C. DANH SÁCH DỮ LIỆU BẠN CẦN CUNG CẤP

**Topic A — Slurry & phụ gia**
- Slurry FP: loại abrasive, supplier/grade, solid content, D50/D90 nominal, pH, dispersant/additive có sẵn, độ pha loãng thực tế, slurry life policy (thay mới/tuần hoàn/bổ sung).
- TDS/SDS/CoA: Actos, SHMP (grade, purity), H2O2 (nồng độ, stabilizer).
- Lý do kỹ thuật ban đầu để chọn 3 phụ gia này (vấn đề đang muốn giải quyết: sedimentation trong tank? scratch? RR không ổn định?).
- Dữ liệu sự cố liên quan slurry: sedimentation trong tank/đường ống, filter clogging, scratch/defect trend.
- Chất lượng nước DI/nước bù (conductivity, Ca/Mg nếu có).
- Danh sách thiết bị đo lab.
- Spec chấp nhận: RR, roughness, defect, viscosity giới hạn hệ cấp slurry.
- Quy định EHS về phosphate/oxidizer trong nước thải.

**Topic B — FP program & edge**
- Định nghĩa & phương pháp đo DO, ExDO, edge profile; thiết bị đo; spec.
- Machine: maker/model, số máy, cấu hình gear, kích thước (B3.1).
- Recipe Microxam ExDO/Dub off; phương pháp đo stock removal (FPSR); số liệu đứng sau cửa sổ FPSR 0.70–0.85 µm; kết quả SEM/EDX và ion theo slurry life (xem 02 §6).
- Program hiện hành (theo step): pressure/weight, time, tốc độ các trục, FPSR; lịch sử thay đổi program.
- Pad: loại, độ dày, hardness/compressibility, pad life policy, dressing method & frequency.
- Carrier: vật liệu, độ dày, carrier life.
- Historical data (mục B4): date, machine ID/type, product, pressure, time, speed, FPSR, pad life, slurry life, carrier life, dressing history, stock removal (input); ExDO, DO, edge profile, NG rate, capacity (output); incoming edge/shape từ công đoạn trước nếu có.
- Safe limits thiết bị, giới hạn production (giờ máy cho test, số lot có thể dùng), mục tiêu capacity.

## D. ĐỀ XUẤT TRÌNH TỰ TRIỂN KHAI

Mỗi phase có **gate**: chỉ chuyển phase khi tiêu chí gate đạt. Không gán ngày cụ thể vì chưa có kế hoạch nguồn lực và lịch máy.

| Phase | Nội dung | Topic A | Topic B | Cần máy? | Gate để sang phase sau |
|---|---|---|---|---|---|
| **0. Definition & data** | Thu tài liệu, định nghĩa, dữ liệu sẵn có | A1 (TDS/SDS, kết quả citric) | B1 (recipe Microxam, cách tính SR) | Không | Có định nghĩa ExDO/SR chính thức; xác nhận abrasive và thành phần slurry |
| **1. Measurement & offline analysis** | MSA, phân tích lịch sử, bằng chứng cơ chế | A3 (SEM/EDX), A4 (MSA slurry) | B1 (Gage R&R), B2 (mixed model, cửa sổ FPSR) | Không | %GRR ExDO chấp nhận được; có mô hình ExDO–FPSR; xác định cơ chế slurry aging là ưu tiên hay không |
| **2. Production monitoring (sampling only)** | Lấy mẫu trên dây chuyền, không đổi điều kiện | A2 (slurry aging theo slurry life) | B4 (theo dõi roll-out 600 kg) | Chỉ lấy mẫu | Xác định yếu tố slurry đi cùng điểm gãy #20; lợi ích 600 kg ổn định |
| **3. Lab screening** | Thử phụ gia trong lab | A5 (nếu Phase 1–2 xác nhận cơ chế ion/kết tủa) | — | Không | ≥ 1 ứng viên cải thiện ổn định slurry rõ hơn σ_measurement, không có rủi ro defect/residue trong lab |
| **4. Machine tests** | Test trên MC, **không chạy test A và B trên cùng MC cùng lúc** | Test A-B-A phụ gia, khóa program | B3 (TOST 600 kg + time bù), B5 (slurry refresh ≥ 3 MC) | Có | Đạt tiêu chí Go/No-Go (ExDO, SR/PR, HMS Wq, defect, Ra/Rq) |
| **5. Optimization & validation** | Chọn giải pháp giữ FPSR theo slurry life; nếu cả A và B đạt thì chạy factorial nhỏ (additive × program) | Kết hợp | Schedule weight/time hoặc refresh | Có | Cpk ExDO tiến tới 1.33; validation đa MC, đa pad life |
| **6. Release** | 4M change, cập nhật QC flow, SPC | — | — | — | Roll-out theo bậc 10% → 20% → 50% → 100% (như kế hoạch 4M hiện có) |

**Nguyên tắc:**
1. Topic B đi trước vì đã có dữ liệu và roll-out đang chạy. Topic A bắt đầu song song ở Phase 0–2 vì không tốn giờ máy.
2. Phụ gia không thay đổi program; program không thay đổi slurry khi screening, để tránh confounding.
3. Mọi mức test đều lấy từ điều kiện đã chạy an toàn hoặc từ D_sat/ion đo được; mức mới cần safe limits từ maintenance/maker.

## E. CÁC RỦI RO KỸ THUẬT CẦN KIỂM SOÁT

| # | Rủi ro | Topic | Cơ chế | Kiểm soát |
|---|---|---|---|---|
| 1 | RR giảm → mất capacity | A | Site blocking, đẩy tĩnh điện, viscosity | Dose tối thiểu quanh D_sat; non-inferiority test |
| 2 | Flocculation / scratch | A | Overdose, Ca2+, bridging (PAA Mw cao), thủy phân SHMP | REF-IS, kiểm tra nước, PSD theo thời gian, D90/D99 |
| 3 | Hard cake trong tank/đường ống | A | Dispersion tốt → sediment đặc | Redispersion test; kiểm tra tank agitation |
| 4 | Residue/defect sau cleaning | A | Phosphate/polymer hấp phụ trên glass | Đánh giá cleaning downstream trong A5 |
| 5 | Không bền hóa học | A | SHMP thủy phân; H2O2 phân hủy (gas) | Stock pha mới, slurry life test, residual H2O2 |
| 6 | EHS | A | Phosphate trong nước thải; H2O2 oxidizer | Xác nhận EHS trước test máy |
| 7 | Kết luận sai từ dữ liệu lịch sử | B | Reverse causality, confounding | Chỉ dùng để sinh giả thuyết; DOE để xác nhận |
| 8 | Sai số đo che lấp hiệu ứng | B | %GRR cao | MSA trước DOE |
| 9 | Hư hỏng máy/vỡ disk/carrier | B | Speed/FPSR/pressure ngoài giới hạn | Safe limits + OFAT safety check |
| 10 | Kết quả không chuyển giao giữa máy/pad life | B | Machine-specific, pad aging | Blocking; validation V2–V3 |
| 11 | Cải thiện DO nhưng removal không đủ | B | Giảm time/pressure | Theo dõi removal tối thiểu & defect từ công đoạn trước |
| 12 | Confounding A × B | A+B | Thay đổi đồng thời | Trình tự D |

---

## TÀI LIỆU THAM KHẢO

> Các DOI/đường dẫn dưới đây đã được tra cứu qua web search trong quá trình soạn; những mục ghi "cần xác minh" là thông tin chưa xác nhận đầy đủ (DOI suy ra từ URL, hoặc chưa đọc full text). **Khuyến nghị đọc full text trước khi trích dẫn trong báo cáo chính thức.**

| # | Tài liệu | DOI / Link | Ghi chú |
|---|---|---|---|
| R1 | L.M. Cook, "Chemical processes in glass polishing", J. Non-Cryst. Solids 120 (1990) 152–171 | 10.1016/0022-3093(90)90200-6 | Mô hình chemical tooth |
| R2 | T. Hoshino, Y. Kurata, Y. Terasaki, K. Susa, "Mechanism of polishing of SiO2 films by CeO2 particles", J. Non-Cryst. Solids 283 (2001) 129–136 | 10.1016/S0022-3093(01)00364-7 | Si–O–Ce, removal dạng lump |
| R3 | "The Effect of Sodium Hexametaphosphate on the Dispersion and Polishing Performance of Lanthanum–Cerium-Based Slurry", Materials 17(19) (2024) 4901 | https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11477672/ (DOI dự kiến 10.3390/ma17194901 — cần xác minh) | SHMP tăng |zeta|, cơ chế complexation; K9 glass |
| R4 | A. Sehgal, Y. Lalatonne, J.-F. Berret, M. Morvan, "Precipitation–redispersion of cerium oxide nanoparticles with poly(acrylic acid): toward stable dispersions", Langmuir 21 (2005) 9359–9364 | 10.1021/la0513757 · arXiv: cond-mat/0507238 | PAA–ceria phụ thuộc pH |
| R5 | C.M. Netzband, K. Dunn, ECS J. Solid State Sci. Technol. (2019) — Ce3+/Ce4+ và removal SiO2 | 10.1149/2.0311910jss | Surfactant giảm Ce3+/Ce4+; H2O2 tác động phụ thuộc nồng độ; Ce3+ không quyết định RR (cần đọc full text) |
| R6 | "Photo-oxidative degradation of polyacids derived ceria nanoparticle modulation for chemical mechanical polishing", Scientific Reports (2021) | https://www.nature.com/articles/s41598-021-03866-9 (DOI 10.1038/s41598-021-03866-9 suy ra từ URL — cần xác minh) | Polyacid Mw thấp hơn, Ce3+ cao hơn → RR cao hơn |
| R7 | "Effects of abrasive particle size and molecular weight of polyacrylic acid in ceria slurry on removal selectivity of SiO2/Si3N4 films in STI CMP", J. Mater. Res. | Cambridge Core (DOI chưa xác minh) | Mw PAA cao giảm lượng removal |
| R8 | ICPT 2022 presentation (Session G3) — PAA adsorption trên ceria | https://nccavs-usergroups.avs.org/wp-content/uploads/2023/01/ICPT22-Session-G3-Muskan.pdf | Tài liệu hội nghị, không peer-reviewed |
| R9 | F.W. Preston, "The theory and design of plate glass polishing machines", J. Soc. Glass Technol. 11 (1927) 214–256 | (không có DOI) | Preston equation |
| R10 | Một patent CMP composition trong kết quả tìm kiếm USPTO ghi nhận "hydrogen peroxide does suffer from poor long term stability when mixed with slurry mixtures" — chưa xác định chắc số patent (ứng viên trong kết quả: US 6,313,039; US 7,276,180; US 7,033,942) | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6313039 | **Cần đọc full text để xác định đúng patent trước khi trích dẫn** |
| R11 | J. Luo, D.A. Dornfeld, "Material removal mechanism in chemical mechanical polishing: theory and modeling", IEEE Trans. Semicond. Manuf. 14(2) (2001) 112–133 | 10.1109/66.920723 | Mô hình removal, giới hạn Preston |
| R12 | Chen et al., "Numerical Analysis in Double-Sided Polishing: Mechanism Exploration of Edge Roll-Off", Materials 17 (2024) 4761 | 10.3390/ma17194761 | FEM edge roll-off DSP (silicon wafer) |
| R13 | Nhóm US patents về glass substrate cho magnetic disk liên quan dub-off/roll-off và pad (kết quả USPTO: US 8,092,280; US 8,979,611; US 7,927,186) | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8092280 · .../8979611 · .../7927186 | Mô tả glass lún vào pad kéo dài vùng tiếp xúc cạnh → tăng dub-off; áp suất cục bộ cao tại cạnh; khoảng áp suất đề xuất. **Cần đọc full text để gán đúng nội dung cho từng số patent** |
| R14 | Zhang, Yang, Qiu, Int. J. Adv. Manuf. Technol. 118 (2022) 3983–3993 — kinematics DSP, speed ratio | 10.1007/s00170-021-08186-w | SiC; phương trình kinematics, tỷ số tốc độ gear |
| R15 | Satake, Seguchi, Enomoto, "Kinetic analysis of workpiece rotation behavior during double-sided polishing", CIRP Annals 74(1) (2025) 435–439 | https://ir.library.osaka-u.ac.jp/repo/ouka/all/102603/CIRPAnn_74_1_435.pdf (DOI cần xác minh) | Sự tự xoay workpiece trong carrier |
| — | Sách tham khảo nền: J. Israelachvili, *Intermolecular and Surface Forces*; P.C. Hiemenz & R. Rajagopalan, *Principles of Colloid and Surface Chemistry*; D.H. Napper, *Polymeric Stabilization of Colloidal Dispersions*; D.C. Montgomery, *Design and Analysis of Experiments* | — | DLVO, electrosteric, bridging/depletion; DOE, RSM, desirability |

**Từ khóa tra cứu bổ sung đề xuất** (chưa có nguồn xác minh trong tài liệu này): "phosphate adsorption ceria isoelectric point", "ceria slurry dispersant glass hard disk substrate patent", "hydrogen peroxide ceria oxide CMP removal rate", "double side polishing glass substrate magnetic disk edge shape carrier", "pad compressibility edge roll-off glass".
